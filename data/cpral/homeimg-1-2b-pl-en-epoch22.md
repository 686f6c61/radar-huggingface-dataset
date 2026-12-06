# cpral/HomeIMG-1.2B-PL-EN-epoch22

## Resumen

HomeIMG-1.2B-PL-EN-epoch22 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) de 256×256 píxeles desarrollado por el usuario independiente cpral. El modelo está compuesto por un denoiser DiT de 1.235 millones de parámetros condicionado por un codificador de texto congelado (Poziomka-Baza, un MoE de 4B en polaco e inglés) a través de un refiner entrenable de 72,1 millones de parámetros, y utiliza un decodificador FLUX.2 congelado para generar las imágenes finales.

La relevancia de este modelo radica en su enfoque de entrenamiento desde cero en hardware doméstico: ocho tarjetas gráficas de consumo. Emplea flow matching (rectified flow) y una arquitectura diffusion transformer. Esta versión concreta es una ampliación del modelo predecesor HomeIMG-641M-PL-EN-epoch19, que pasó de 6 a 12 bloques siguiendo la técnica de SANA 1.5, con los nuevos bloques inicializados como identidad para preservar el comportamiento previo.

El modelo alcanza un FD-DINOv2 de 26,35 en prompts polacos (frente a 29,29 del predecesor) y un val/loss de 0,6170, los mejores valores de la familia HomeIMG. Está publicado bajo licencia Apache 2.0 y es relevante para quienes investigan generación de imágenes bilingüe de bajo coste o entrenamiento de difusión en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching / rectified flow; denoiser de 12 bloques, anchura 2560, 20 cabezas (128), SwiGLU 6912, self-attention con RoPE 2D y QK-norm, cross-attention a texto (anchura 1280), adaIN-single estilo PixArt |
| Parametros totales | 1.235.000.832 (denoiser 1.235,0M; refiner 72,1M adicionales; text encoder y decodificador congelados) |
| Parametros activos | No aplica al denoiser; el text encoder Poziomka-Baza es MoE con 8 de 32 expertos activos (aprox. 450M activos) |
| Longitud de contexto | Hasta 255 tokens de prompt |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el text encoder usa int8 para pesos de expertos con multiplicaciones en bf16) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El denoiser es un DiT de 12 bloques con anchura 2560 y 20 cabezas de atención de dimensión 128. Cada bloque combina self-attention con RoPE 2D y QK-norm, cross-attention hacia las características de texto (anchura 1280) y una MLP SwiGLU de dimensión 6912. La condición temporal se inyecta mediante adaIN-single al estilo de PixArt. Los bloques 0 a 5 provienen del modelo predecesor HomeIMG-641M-PL-EN-epoch19; los bloques 6 a 11 son nuevos y se añadieron con las proyecciones de salida (`attn.out`, `cross.out`, `mlp.out_proj`) inicializadas a cero, de modo que al inicio del entrenamiento cada bloque nuevo actuaba como identidad, siguiendo el enfoque de SANA 1.5. No se copiaron bloques existentes.

El codificador de texto es Poziomka-Baza, un modelo de lenguaje MoE bilingüe de 4B con arquitectura BailingMoeV2 (16 capas, anchura 2048, 128 expertos, 8 de 32 activos por token). Está congelado y sus pesos de expertos se almacenan en int8 con escala por experto y columna, con multiplicaciones en bf16. Un refiner entrenable de 72,1M proyecta de 2048 a 1280 mediante 4 bloques transformer bidireccionales (20 cabezas q, 5 kv, RoPE 1D, SwiGLU 3456, RMSNorm) e incluye un prompt vacío aprendido para CFG. El decodificador es el FLUX.2 small decoder, congelado, que trabaja sobre latentes de 128×16×16.

El entrenamiento partió de los pesos EMA de la etapa 2 de HomeIMG-641M-PL-EN-epoch19 (val/loss 0,6284) ampliados a 12 bloques. Se usaron 5,88 millones de imágenes del dataset QLNI/FLUX-Reason-6M-flux2-latents, con un caption aleatorio por imagen y en el 50% de los casos traducido al polaco (dataset cpral/FLUX-Reason-6M-captions-pl, generado con Index-Translate-2B; aproximadamente el 0,3% de traducciones defectuosas se sustituyeron por el original inglés). El entrenamiento total fue de 3 épocas, 8750 pasos × 2016 = 17,6 millones de muestras. El denoiser acumula 22 épocas en total: 15 en inglés con Slayer149, 4 bilingües con Poziomka (6 bloques) y 3 bilingües tras la ampliación (12 bloques).

## Capacidades

- Generación de imágenes texto-a-imagen a resolución de 256×256 píxeles a partir de prompts en polaco o inglés.
- Comprensión de prompts bilingües sin necesidad de traducción previa, gracias al codificador Poziomka-Baza y al refiner entrenado con captions en ambos idiomas.
- Generación de escenas fotorrealistas y estilizadas: los ejemplos de la model card incluyen fotografía de naturaleza, paisajes urbanos futuristas, bodegones, acuarela, ilustración digital y gráficos con texto (por ejemplo, un letrero de neón con la palabra OPEN).
- Composición de escenas con múltiples elementos y relaciones espaciales (por ejemplo, dos niños volando una cometa en una colina).
- Control de la generación mediante semilla, pasos de muestreo y escala CFG; la model card documenta 50 pasos de Euler con CFG 3,0.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento; el modelo es exclusivamente de generación de imágenes.

## Casos de uso

- Generación de ilustraciones para aplicaciones y webs bilingües: el modelo produce imágenes coherentes a partir de prompts en polaco o inglés, lo que permite mantener un único pipeline para productos dirigidos a ambos mercados sin traducir los prompts.
- Prototipado rápido de conceptos visuales: con 1,2B parámetros y resolución 256×256, se pueden generar lotes de imágenes de baja resolución para explorar direcciones de diseño antes de escalar a modelos mayores.
- Investigación en entrenamiento de difusión con recursos limitados: sirve como referencia reproducible de cómo ampliar un DiT de 6 a 12 bloques con inicialización identidad (estilo SANA 1.5) y continuar el entrenamiento sin degradar el modelo base.
- Estudio de generación bilingüe: el par de datasets y la métrica FD-DINOv2 en polaco e inglés permiten analizar la calidad de la generación en una lengua de recursos medios frente al inglés.
- Generación de imágenes para contenido editorial o educativo en polaco: escenas descriptivas (naturaleza, objetos cotidianos, ilustraciones) con prompts en polaco sin depender de traducciones externas.
- Integración en pipelines de diffusers: al cargarse con la librería diffusers y el pipeline AuroraIMG2Pipeline, puede incorporarse a flujos de automatización que generen imágenes por lotes a partir de listas de captions.
- Experimentación con cuantización y despliegue en hardware de consumo: el tamaño del denoiser (1,2B) permite probar técnicas de cuantización y comparar la calidad resultante con las métricas publicadas.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. FD-DINOv2 (menor es mejor) se calculó sobre 4096 captions reservados, con 50 pasos de Euler, CFG 3,0, semillas fijas y características `vit_base_patch14_reg4_dinov2.lvd142m`; la referencia son los latentes reales decodificados con el mismo decodificador FLUX.2. La columna PL usa los mismos imágenes y ruido, con prompts traducidos al polaco. Los valores no son comparables con los FD-DINOv2 de publicaciones.

| Modelo | Bloques | val/loss | FD-DINOv2 (EN) | FD-DINOv2 (PL) |
|---|---|---|---|---|
| HomeIMG-641M-epoch15 (WSM, Slayer149) | 6 | 0,6297 | 27,66 | – |
| HomeIMG-641M-PL-EN-epoch19 (WSM) | 6 | 0,6277 | 28,90 | 29,29 |
| HomeIMG-1.2B-PL-EN-epoch22 (EMA) | 12 | 0,6170 | – | 26,35 |

El val/loss es el MSE de velocidad sobre los mismos 4096 imágenes con captions en inglés y ruido y t fijos. La model card indica que el val/loss descendía de forma uniforme hasta el último paso (0,6171 en el paso 8704 y 0,6170 en el 8750), por lo que el modelo no estaba saturado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 9,8 GB en safetensors; el denoiser de 1,2B en bf16 requiere aproximadamente 2,5 GB, a los que se suman el refiner (72,1M), el codificador de texto Poziomka-Baza (4B, con expertos en int8) y el decodificador FLUX.2.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo se entrenó en ocho tarjetas gráficas domésticas, lo que sugiere que la inferencia es viable en GPU de consumo, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño del codificador de texto (4B) es el componente que más VRAM exige.
- Opciones de despliegue: librería diffusers con el pipeline `AuroraIMG2Pipeline` (requiere `custom_code` y `trust_remote_code`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que en cualquier caso no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. La model card documenta 50 pasos de muestreo con el solver de Euler y CFG 3,0, pero no tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de prompt | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch22 | 1,235B (denoiser) + 72,1M (refiner) | 255 tokens | 256×256 | Apache 2.0 | Hugging Face (diffusers) |
| HomeIMG-641M-PL-EN-epoch19 | 641M (denoiser) | No disponible | 256×256 | Apache 2.0 | Hugging Face |
| HomeIMG-641M-epoch15 | 641M (denoiser) | No disponible | 256×256 | No disponible | Hugging Face |

La comparación se limita a las versiones anteriores de la misma familia, que son las únicas alternativas documentadas en la información disponible. Frente a HomeIMG-641M-PL-EN-epoch19, el modelo duplica los bloques del denoiser (6 a 12), mejora el val/loss de 0,6277 a 0,6170 y reduce el FD-DINOv2 en polaco de 29,29 a 26,35. No se dispone de datos para comparar con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- Resolución limitada a 256×256 píxeles, insuficiente para la mayoría de aplicaciones de producción que requieren imágenes de alta resolución.
- Cobertura lingüística restringida a polaco e inglés; no se documenta soporte de otros idiomas.
- Longitud máxima de prompt de 255 tokens, lo que limita la complejidad de las descripciones.
- El modelo se entrenó sobre el dataset FLUX-Reason-6M, cuyos sesgos y composición no se detallan en la información disponible; es probable que herede sesgos de representación de ese corpus.
- Riesgo de alucinación visual y de errores en la representación de texto dentro de las imágenes, aunque la model card incluye un ejemplo de letrero de neón con la palabra OPEN.
- El 50% de los captions de entrenamiento son traducciones automáticas (Index-Translate-2B), con un 0,3% marcadas como defectuosas y sustituidas por el original inglés; esto puede introducir artefactos en la generación a partir de prompts polacos.
- El modelo requiere `custom_code` y `trust_remote_code` para cargarse con diffusers, lo que implica ejecutar código del autor del repositorio.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo entrenado sobre un dataset de terceros conviene verificar las condiciones de dicho dataset antes de un despliegue comercial.
- El modelo es una instantánea de investigación (epoch22) con pocas descargas (51) y un solo like en el momento de la consulta; no hay evidencia de validación en producción.
- El val/loss seguía descendiendo al final del entrenamiento, lo que sugiere que el modelo no estaba saturado y que versiones posteriores podrían mejorar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Modelo predecesor: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-epoch19
- Modelo anterior en inglés: https://huggingface.co/cpral/HomeIMG-641M-epoch15
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper SANA 1.5: https://arxiv.org/abs/2501.18427
- Paper FD-DINOv2 (Stein et al. 2023): https://arxiv.org/abs/2306.04675
- Paper adicional referenciado en los tags (arxiv:2608.20818): https://arxiv.org/abs/2608.20818
