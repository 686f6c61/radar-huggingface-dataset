# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit

## Resumen

Qwen4-35B-A3B-Korean-v2-Splash-8bit es un ajuste fino en coreano del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por Corpus-Lab y optimizado para Apple Silicon mediante el formato MLX en cuantización MXFP8 de 8 bits. El modelo está especializado en extracción de evidencia documental en coreano, cumplimiento estricto de reservas designadas ("확인 불가") y trazabilidad de historiales de revisión.

Se distribuye como un artefacto MLX acompañado de un arnés de ejecución propio (`splash_ko_serve.py` v4.7) que expone un proxy OpenAI en un único puerto, con perfiles `document` (temperatura 0 por defecto) y `writing`, además de pruebas de regresión y endurecimiento de seguridad. El repositorio ocupa 58,2 GB y está pensado para equipos Apple Silicon con 96 GB o más de memoria unificada.

El ajuste se realizó en dos etapas (SFT y DPO) sobre el modelo base, con LoRA de 390 módulos y 46,4 millones de parámetros, y posterior fusión en BF16. Su relevancia actual radica en que combina un MoE de gran tamaño con decodificación especulativa DFlash 2 para alcanzar velocidades de inferencia altas en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre) |
| Longitud de contexto | 32.768 tokens (configuración por defecto del arnés) |
| Tipos de cuantizacion | MXFP8 8-bit (MLX); el repositorio hermano ofrece GGUF Q4_K_M, MXFP8 y NVFP4 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 58,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Corpus-Lab realizó un ajuste fino independiente en dos etapas: Stage 1 de SFT y Stage 2 de DPO, usando LoRA `core_plus_router` sobre 390 módulos (46,4 millones de parámetros entrenables), con 1.479 pares de preferencia y 93 pasos de entrenamiento. Posteriormente se fusionaron los pesos en BF16 antes de cuantizar a MXFP8 de 8 bits para MLX.

La innovación técnica destacada es la integración con DFlash 2, un modelo borrador externo (`incoai/Qwen4-35B-A3B-DFlash2`, revisión `c5a91526`) que habilita decodificación especulativa. El arnés permite reutilización de caché de prefijo con `--kv-format int8` y ofrece perfiles de ejecución diferenciados. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de imagen y texto, aunque la model card se centra en tareas documentales en coreano.

## Capacidades

- Generación de texto en coreano e inglés con especialización en extracción de evidencia documental.
- Cumplimiento estricto de etiquetas de reserva designadas ("확인 불가") con tasa de adherencia del 100 % en la evaluación interna H2.
- Trazabilidad de revisiones y rollbacks documentales (100 % en H5 Revision).
- Extracción JSON a nivel de documento con recuperación de las tres ranuras obligatorias (80 % en H1 Full).
- Comprensión lectora en coreano (KorQuAD, Belebele) y resumen de documentos largos con fundamentación numérica.
- Capacidad multimodal imagen-texto según el pipeline declarado.
- Servidor compatible con la API OpenAI mediante el arnés incluido (`splash_ko_serve.py`), con perfiles `document` y `writing`.
- Decodificación especulativa con DFlash 2 para acelerar la inferencia.
- Perfil `writing` con guardas de higiene de prosa coreana y eliminación automática de caracteres entre paréntesis.

## Casos de uso

- Extracción de evidencia documental en coreano: el modelo devuelve citas literales verificables con una tasa de coincidencia verbatim del 99,44 % en la evaluación interna, adecuado para sistemas de cumplimiento normativo que exigen trazabilidad de la fuente.
- Atención al cliente con reserva explícita: cuando la información no está en la base documental, el modelo responde "확인 불가" en lugar de inventar, gracias a su entrenamiento DPO específico para este comportamiento.
- Gestión de versiones y auditoría documental: su 100 % de precisión en seguimiento de revisiones y rollbacks lo hace apto para sistemas que deben distinguir la versión vigente de valores obsoletos.
- Resumen de documentos largos con fundamentación numérica: útil en informes financieros o técnicos donde cada cifra debe estar respaldada por el texto original.
- Asistente de redacción en coreano: el perfil `writing` del arnés aplica guardas de higiene de prosa y elimina caracteres entre paréntesis automáticamente.
- Despliegue local en estaciones de trabajo Apple Silicon: con 96 GB o más de memoria unificada, el modelo corre a 89,71 tok/s en streaming de prosa coreana en un Mac Studio M4 Max, adecuado para entornos con requisitos de privacidad que impiden usar la nube.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de documentos escaneados combinando texto e imagen.

## Benchmarks y rendimiento

Los datos siguientes corresponden a la evaluación interna del autor (`Hard/Dev v2.12`, guardas desactivadas) sobre los pesos BF16 Step D-93 en GGUF Q4_K_M, y se ofrecen como referencia genealógica, no como medición directa de este artefacto MLX.

| Benchmark | Qwen4 base Q4 | Temporada 1 | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia literal) | 95,56 % | 96,11 % | 99,44 % (179/180) |
| H1 Full (JSON por documento) | 61,67 % | 71,67 % | 78,33 % (47/60) |
| H5 Revision (seguimiento de revisiones) | 92,5 % | 95,0 % | 100,0 % (40/40) |
| H2 strict (etiqueta "확인 불가") | 17,5 % | 100,0 % | 100,0 % (40/40) |
| H3 (restricciones relacionales / enlace de entidades) | 100,0 % / 92,5 % | 95,0 % / 93,75 % | 100,0 % / 85,0 % |
| KorQuAD (subconjunto 278 preguntas, EM/F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele coreano (200 preguntas, libre/forzado) | 87,0 % / 77,5 % | 87,5 % / 86,5 % | 89,0 % / 87,5 % |
| LongSum (36 preguntas, ≤5,5K secciones) | 24,07 % / 83,33 % | 25,00 % / 80,56 % | 32,41 % / 91,67 % |

Mediciones en vivo del artefacto MLX 8-bit en Mac Studio M4 Max con Splash 1.8.0 y DFlash 2: carga en 2,59 s, streaming de prosa coreana a 89,71 tok/s con TTFT de 0,083 s, y pico de 287,9 tok/s en H1 JSON (5,8–6,8 tokens por ciclo). En QA en vivo: H1 4/4, H2 3/3, H5 3/3 y pureza de prosa 3/4. Los conjuntos ciegos `Blind-v2.0` y `Blind-Hard-v2.1` no han sido medidos.

## Requisitos de hardware

- Memoria unificada estimada: el repositorio ocupa 58,2 GB y el formato MLX 8-bit se distribuye como 54,16 GiB, por lo que se recomienda Apple Silicon con 96 GB o más (Mac Studio M4 Max y similares).
- GPU recomendadas: Apple Silicon de gama alta (M4 Max, M3 Ultra). La variante hermana Basalt MXFP8/NVFP4 está pensada para NVIDIA Blackwell (RTX 5090, DGX Spark, RTX PRO 6000); la variante GGUF Q4_K_M (30,64 GiB) es la opción para hardware con menos memoria.
- Cabe en GPU de consumo: no en el sentido tradicional (RTX 4090 no dispone de memoria suficiente para 8 bits a este tamaño); la variante GGUF Q4_K_M de 30,64 GiB puede caber en configuraciones de 48 GB o más, y la variante Splash MLX 4-bit (28,31 GiB) está pensada para Apple Silicon de 48–64 GB.
- Opciones de despliegue: MLX con el arnés `splash_ko_serve.py` v4.7 (servidor OpenAI en `:18480`), llama.cpp b12977+ para la variante GGUF, y Basalt para Blackwell. No se menciona soporte de vLLM, Ollama ni TGI.
- Rendimiento estimado: 89,71 tok/s en prosa coreana y pico de 287,9 tok/s en JSON en M4 Max con DFlash 2; la variante 4-bit alcanza 122,81 tok/s en prosa y pico de 362,8 tok/s. En la variante Basalt para RTX 5090 se reportan 263,6 tok/s con pico de 896,4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit | 35B (A3B activos) | 32.768 | Apache 2.0 | MLX 8-bit (safetensors) | Hugging Face |
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit | 35B (A3B activos) | 32.768 | Apache 2.0 | MLX 4-bit | Hugging Face |
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF | 35B (A3B activos) | no disponible | Apache 2.0 | GGUF Q4_K_M (30,64 GiB) | Hugging Face |
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt | 35B (A3B activos) | no disponible | Apache 2.0 | Basalt MXFP8 / NVFP4 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B activos) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |

Los cuatro artefactos de Corpus-Lab comparten los mismos pesos BF16 Step D-93 y difieren en formato y hardware objetivo. El modelo base Qwen4-35B-A3B no está ajustado para tareas documentales en coreano. No se dispone de comparación con otros modelos de la misma categoría fuera de esta familia.

## Limitaciones y advertencias

- Los conjuntos ciegos `Blind-v2.0` y `Blind-Hard-v2.1` no han sido medidos; las cifras presentadas provienen de evaluaciones internas del autor.
- La reproducibilidad determinista con `temp=0` bajo `--kv-format int8` y reutilización de caché de prefijo se reportó como FAIL en las pruebas del autor.
- El modelo está etiquetado como experimental; el propio autor recomienda usar la temporada 1 para ensayos libres y el modelo original para programación.
- El enlace de entidades (H3) cae 8,75 puntos porcentuales respecto a la temporada 1, hasta el 85 %.
- El soporte de idiomas se limita a coreano e inglés; no hay datos sobre otros idiomas.
- La cuantización MXFP8 de 8 bits puede introducir degradación respecto a BF16, aunque no se reportan métricas comparativas directas del artefacto MLX frente a la referencia GGUF.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El arnés incluido fija `temperature=0` por defecto en el perfil `document`; los usuarios que necesiten variabilidad deben cambiar de perfil o sobrescribir el parámetro.
- El tamaño de 58,2 GB impide su despliegue en GPUs de consumo convencionales; requiere Apple Silicon con 96 GB o más, o bien las variantes GGUF, Basalt o 4-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt MXFP8/NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo borrador DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2 (revisión `c5a9152602aa9af9165e518f1df3aa09688217fe`)
