# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits para MLX del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, previsualizacion). Se trata de un modelo de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B parametros activos, ventana de contexto de 1M tokens y capacidad multimodal de entrada texto e imagen con salida de texto. La variante Uncensored ha sido sometida a un proceso de abliteration de rechazo en dos pasadas.

El repositorio, publicado por el usuario hletrd, ofrece pesos cuantizados a 2 bits (con capas residuales en 4/8 bits y pesos de vision mantenidos en BF16) que caben en 36 GB de memoria unificada de Apple Silicon, lo que permite ejecutar un modelo de 95B en equipos Mac de gama alta. La cuantizacion reporta una divergencia KL media de 0.26538 frente al modelo nativo de referencia y una tasa de acuerdo Top-1 del 80.22%.

Su relevancia radica en dos factores: permite ejecutar localmente en hardware Apple un modelo frontier de la familia Mistral 5 con contexto de 1M tokens, y ofrece una variante sin filtros de rechazo para casos de uso de investigacion o aplicaciones que requieren menor censura en las respuestas. El soporte upstream de mlx-lm para la arquitectura mistral_large5 aun esta pendiente, por lo que el repositorio incluye un cargador Metal independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia mistral_large5 |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits (con capas residuales en 4/8 bits); pesos de vision en BF16 |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors para MLX; tokenizer tekken.json; 32.5 GB de tamano de repositorio |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware de referencia (modelo base) | 1x H100 o 1x H200 en FP8; esta variante cabe en 36 GB de memoria unificada Apple Silicon |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.2B parametros totales y 6.7B activos por token, lo que reduce el coste de inferencia en cargas de alto volumen. Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition. El modelo base emplea precision MXFP4 en su distribucion original y un tokenizer n4-v6 con vocabulario de aproximadamente 262k tokens.

La variante Uncensored de Xylolabs aplica un proceso de abliteration de rechazo en dos pasadas sobre el modelo base (revision b53157c9e7). Esta cuantizacion MLX-2bit de hletrd reduce los pesos a 2 bits con capas residuales en 4/8 bits, mantiene los pesos de vision en BF16 y logra un tamano de 32.48 GB con 2.59 bits por peso (bpw). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento configurable (low, high, max) por peticion.
- Procesamiento multimodal: entrada de texto e imagen, salida de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidad de codigo y matematicas (segun los benchmarks del modelo base: MMLU 83.43%, GSM8K 93.86% en el base).
- Seguimiento de instrucciones (IFEval 72.64% prompt strict / 79.26% inst strict en el base).
- Variante abliterated que reduce los rechazos del modelo en respuestas.
- No se dispone de informacion explicita sobre soporte de tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo cabe en 36 GB de memoria unificada, lo que permite desplegar un MoE de 95B en Mac Studio o MacBook Pro de gama alta sin GPU dedicada, usando el cargador Metal incluido.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Sesiones agenticas de larga duracion: el contexto de 1M tokens y el esfuerzo de razonamiento configurable facilitan flujos multi-paso con historial extenso.
- Asistentes con entrada de imagen: la capacidad image-text-to-text permite describir capturas, diagramas o documentos escaneados y generar texto a partir de ellos.
- Investigacion sobre alineacion y censura: la variante abliterated sirve para estudiar el comportamiento del modelo con y sin filtros de rechazo, comparando con el base no modificado.
- Generacion de codigo y matematicas: los resultados del base en GSM8K (93.86%) y MMLU (83.43%) lo hacen adecuado para tareas de razonamiento tecnico, siempre que se acepte la perdida de calidad de la cuantizacion a 2 bits.
- Traduccion y resumen multilingue: el soporte de aproximadamente 50 idiomas y el contexto largo permiten resumir o traducir documentos completos.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente al modelo nativo mistralai/NemoChonk-Nano-95B-A7B-Preview (WikiText-2, Mistral v15 chat y texto held-out, 160x512 tokens, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32.48 GB | 2.59 | 0.26538 | 0.26702 | 0.21294 | 0.31618 | 80.22% | 7/7 |

Capacidad frente al modelo base (evaluado en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy, reasoning_effort low, etiquetas think cerradas, max_length 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

## Requisitos de hardware

- VRAM/memoria: la cuantizacion MLX-2bit ocupa 32.48 GB y esta disenada para caber en 36 GB de memoria unificada de Apple Silicon.
- Hardware objetivo: equipos Apple Silicon con al menos 36 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta).
- El modelo base sin cuantizar requiere 1x H100 o 1x H200 en FP8 segun la model card de Mistral.
- No cabe en GPU consumer de NVIDIA con VRAM estandar (24 GB o menos) en esta cuantizacion de 32.48 GB; se requiere hardware con al menos 36 GB o mas.
- Despliegue: libreria MLX con cargador Metal independiente incluido (mlx_mistral_large5.py); soporte upstream de mlx-lm para mistral_large5 pendiente.
- Dependencias de uso: mlx, mistral-common, huggingface-hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit) | 95.2B totales / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX | Cuantizacion 2-bit, abliterated, 32.48 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B totales / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Modelo base sin cuantizar, precision MXFP4, requiere H100/H200 |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95.2B totales / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Variante abliterated sin cuantizar a 2 bits |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos adicionales en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de calidad medible: divergencia KL media de 0.26538 y acuerdo Top-1 del 80.22% frente al modelo nativo.
- La abliteration de rechazo reduce el rendimiento en algunas tareas: -1.82 pp en MMLU, -1.21 pp en GSM8K strict y -9.78 pp en GSM8K flex respecto al base.
- El modelo esta marcado como "uncensored" y "abliterated": puede generar contenido que el modelo base rechazaria, lo que exige revision y politicas de seguridad propias en produccion.
- La model card del modelo base advierte que no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- El soporte upstream de mlx-lm para mistral_large5 esta pendiente; el uso depende de un cargador Metal incluido en el repositorio, con el riesgo de mantenimiento que ello implica.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones especificas de uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- El modelo es una previsualizacion (Preview) y puede cambiar en versiones futuras.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad especificas en la documentacion proporcionada.
- Los idiomas concretos soportados no estan listados; solo se indica aproximadamente 50 idiomas en la model card del base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
