# cpral/HomeIMG-1.2B-PL-EN-epoch22-OPD300

## Resumen

HomeIMG-1.2B-PL-EN-epoch22-OPD300 es un modelo de difusión texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario cpral. Se trata de un experimento de destilación on-policy aplicada sobre el checkpoint HomeIMG-1.2B-PL-EN-epoch22, que a su vez deriva del modelo base FLUX.2 [klein] base 4B de Black Forest Labs. El objetivo concreto es incorporar el guidance classifier-free (CFG 4) del profesor dentro de la velocidad condicional del alumno, de modo que la inferencia pueda ejecutarse con `guidance_scale=1.0` y un solo paso de denoiser por iteración, reduciendo a la mitad el coste computacional.

El modelo emplea una arquitectura diffusion transformer con flow matching (rectified flow) sobre el espacio latente del VAE de FLUX.2, con 1.235.000.832 parámetros totales y un encoder de texto basado en Qwen3 (componente Poziomka). La destilación consistió en 300 pasos de entrenamiento (aproximadamente 69 minutos en 8× RTX 3090 Ti) siguiendo el marco DiffusionOPD, generando 14.400 trayectorias y evaluando 115.200 estados con el profesor.

Es relevante porque demuestra una vía práctica para abaratar la inferencia de modelos de difusión sin recurrir a destilación de número de pasos (tipo DMD2): el modelo sigue muestreándose en 50 pasos Euler, pero cada paso requiere una sola evaluación de red en lugar de dos. Es un modelo experimental, entrenado exclusivamente a 256×256 y evaluado solo de forma cualitativa, por lo que su interés es principalmente metodológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con flow matching (rectified flow); pipeline `AuroraIMG2Pipeline` |
| Parametros totales | 1.235.000.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | bf16 en el repositorio; expertos del text encoder en int8; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 (refiner, denoiser y codigo); text encoder bajo openmdw-1.1; VAE Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer que opera en el espacio latente del VAE de FLUX.2 (decoder small, sin modificaciones) y aprende un campo de velocidad mediante flow matching. El text encoder es el componente Poziomka, derivado de Poziomka-Baza-2026-09-05, en bf16 con expertos cuantizados a int8 y tokenizer propio. El repositorio ocupa 9,8 GB e incluye refiner, denoiser, VAE y text encoder.

El entrenamiento parte de las weights EMA de HomeIMG-1.2B-PL-EN-epoch22 y aplica destilación on-policy según DiffusionOPD (arXiv 2605.15055). En cada paso, el alumno genera sus propias trayectorias desde ruido con 50 pasos Euler usando solo velocidad condicional (sin CFG); de cada trayectoria se muestrean 8 estados con un desplazamiento temporal aleatorio para cubrir el intervalo [0,1]. El profesor FLUX.2 [klein] base 4B evalúa esos estados devolviendo su velocidad con CFG 4 sobre el caption original en inglés, incluso cuando el alumno recibió la traducción polaca. La pérdida es el error cuadrático entre la velocidad del alumno y la del profesor. Se realizaron 300 pasos × 48 prompts = 14.400 trayectorias y 115.200 estados evaluados, con optimizador MuLoCo (Muon/CMuon con normalización espectral cada 3 pasos y AdamW, lr de Muon 1e-3). El 50% de los prompts del alumno fueron en polaco. La pérdida OPD bajó de 0,32 a aproximadamente 0,19, mientras que val/loss subió de 0,6170 a 0,6594, comportamiento esperado al aprender una velocidad con CFG incorporado.

## Capacidades

- Generación de imágenes texto-a-imagen a 256×256 en polaco e inglés.
- Inferencia con `guidance_scale=1.0`, un solo paso de denoiser por iteración (2× más rápido que el modelo base con CFG 3).
- Muestreo estándar en 50 pasos Euler con scheduler compatible.
- Soporte de seed determinista mediante `torch.Generator` para reproducibilidad.
- Parámetro `resolution=` en el pipeline (cuadrado, múltiplo de 16), aunque solo se entrenó a 256×256.
- Integración con diffusers mediante `DiffusionPipeline` con `custom_pipeline` y `trust_remote_code=True`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Prototipado rápido de generación de imágenes en polaco: el modelo acepta prompts nativos en polaco sin traducción previa, útil para equipos que trabajan en ese idioma y necesitan iterar sobre conceptos visuales a bajo coste.
- Investigación en destilación de modelos de difusión: sirve como referencia reproducible del método DiffusionOPD, con código de entrenamiento publicado y resultados de pérdida documentados.
- Despliegue en hardware limitado: con 1,2B parámetros y CFG 1, la inferencia requiere una sola pasada por paso, lo que reduce VRAM y latencia frente al profesor de 4B.
- Generación de miniaturas o avatares a 256×256: el tamaño nativo de entrenamiento encaja con iconos, sprites o imágenes de perfil de baja resolución.
- Aplicaciones móviles: existe una build para Android (Nightmare Mobile para HomeIMG) que demuestra la viabilidad de ejecución en dispositivo.
- Experimentos bilingües controlados: permite comparar la misma semilla y prompt en polaco e inglés para estudiar el comportamiento del modelo entre idiomas.
- Docencia y demostraciones de flow matching: la simplicidad del pipeline y la licencia Apache-2.0 facilitan su uso en materiales formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida OPD de 0,32 a 0,19 y val/loss de 0,6170 a 0,6594. La evaluación cualitativa se limita a una rejilla de 8 prompts con seed 0, 50 pasos Euler y CFG 1, comparada con el modelo base con CFG 3, con conclusiones de calidad similar y peor resultado en algunos prompts (letreros de neón, cometa). FD-DINOv2 no fue medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,2B parámetros en bf16 y un text encoder adicional, se sitúa previsiblemente en el rango de 8-16 GB, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: el entrenamiento se realizó en 8× RTX 3090 Ti (3 para alumno, 4 para profesor, 1 para el text encoder), lo que indica compatibilidad con GPUs de 24 GB.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; se ha desplegado en Android mediante Nightmare Mobile, aunque sin cifras de latencia publicadas.
- Opciones de despliegue: diffusers con `custom_pipeline` y `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles; la model card solo afirma una mejora de 2× frente al modelo base con CFG 3 por usar un único paso de denoiser.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | CFG en inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch22-OPD300 | 1,235B | 256×256 | 1.0 (incorporado) | Apache-2.0 (con text encoder openmdw-1.1) | Hugging Face, 46 descargas |
| FLUX.2 [klein] base 4B (profesor) | 4B | no disponible en la informacion | 4 | Apache-2.0 | Hugging Face (Black Forest Labs) |
| HomeIMG-1.2B-PL-EN-epoch22 (padre) | 1,235B | 256×256 | 3 | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos citados en la documentación; no se dispone de datos de benchmarks que permitan contrastar calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: destilación de solo una hora y evaluación exclusivamente cualitativa sobre 8 prompts.
- Resolución fija de 256×256; otras resoluciones producen resultados deficientes según el autor.
- Texto dentro de la imagen ilegible y rostros frecuentemente distorsionados.
- Posible pérdida de diversidad respecto al modelo base, típica de la destilación, no cuantificada.
- `guidance_scale` debe ser 1.0; valores superiores aplican un segundo CFG sobre el incorporado y saturan la imagen.
- Entrenado sobre aproximadamente 6 millones de imágenes sintéticas generadas por FLUX, con los sesgos que ello implica.
- El text encoder incorpora pesos de Poziomka-Baza bajo licencia openmdw-1.1, distinta de la Apache-2.0 del resto; revisar condiciones para uso comercial.
- Los datasets empleados tienen sus propios términos de uso.
- Riesgo de alucinación visual y de interpretación errónea de prompts complejos, sin métricas publicadas que lo acoten.
- Soporte limitado a polaco e inglés; otros idiomas no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22-OPD300
- Modelo padre: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Profesor FLUX.2 [klein] base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Text encoder Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Paper DiffusionOPD: https://arxiv.org/abs/2605.15055
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- App Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
