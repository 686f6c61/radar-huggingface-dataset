# debdut/koyal-ml-120m-fp16

## Resumen

koyal-ml-120m-fp16 es una conversión a precisión fp16 del modelo de reconocimiento automático del habla (ASR) `adalat-ai/koyal-ml-120m-1.0`, publicada por el usuario debdut en Hugging Face. Se trata de un modelo especializado en malabar (script malabar), con 119.809.670 parámetros y un repositorio de 0,2 GB, pensado para transcripción offline de audio mono a 16 kHz con decodificación greedy TDT.

El modelo emplea una arquitectura híbrida Conformer con cabezales TDT-CTC de 17 capas y dimensión de modelo 512, con 80 filtros mel y un factor de striding de 4. La model card reporta un WER global del 16,67 % y un CER del 2,58 %, además de un RTFx de 136,7x y un pico de memoria de 837,3 MB, lo que lo sitúa como una opción ligera para despliegues en entornos con recursos limitados.

Su relevancia radica en que cubre un idioma de bajos recursos como el malabar con un modelo compacto y eficiente, aunque la información pública disponible es escasa y no se detallan la licencia ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.809.670 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR offline, no de contexto textual) |
| Tipos de cuantizacion | fp16 (variante publicada); no se detallan otras |
| Idiomas soportados | Malabar (script malabar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Conformer híbrido con cabezales TDT (Token-and-Duration Transducer) y CTC. Consta de 17 capas con dimensión de modelo 512, extracción de características con 80 filtros mel, striding x4 y un rango de duraciones de 0 a 4. El modelo está diseñado para decodificación greedy TDT sobre audio offline mono a 16 kHz, preservando ortografía rica en puntuación y numerales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que esta versión es una conversión y cuantización a fp16 del modelo original `adalat-ai/koyal-ml-120m-1.0`.

## Capacidades

- Reconocimiento automático del habla en malabar (script malabar).
- Decodificación TDT greedy con duraciones 0-4.
- Preservación de ortografía rica: puntuación y numerales.
- Procesamiento de audio offline mono a 16 kHz.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en malabar para archivos y grabaciones offline: el modelo procesa audio mono a 16 kHz con decodificación greedy TDT, adecuado para pipelines de transcripción por lotes gracias a su RTFx de 136,7x.
- Subtitulado y documentación de contenido en malabar: la preservación de puntuación y numerales facilita generar transcripciones legibles para vídeos o podcasts.
- Integración en aplicaciones de accesibilidad: con un pico de memoria de 837,3 MB y un tiempo de carga de 0,12 s, puede desplegarse en dispositivos con recursos moderados para dictado o lectura asistida.
- Procesamiento en el borde (edge): su tamaño de 240 MB en disco y su huella de memoria lo hacen viable en entornos con GPU de gama media o incluso CPU.
- Evaluación y benchmarking de ASR en malabar: el modelo sirve como referencia ligera con métricas publicadas (WER 16,67 %, CER 2,58 %) para comparar sistemas.
- Transcripción de llamadas o atención al cliente en malabar: puede integrarse en flujos de análisis de conversaciones grabadas, siempre que se validen los sesgos y la precisión en el dominio concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 16,67 % |
| CER global | 2,58 % |
| RTFx | 136,7x |
| Tiempo de carga | 0,12 s |
| Pico de memoria | 837,3 MB |
| Tamano en disco | 240,0 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria reportado es de 837,3 MB, lo que sugiere que cabe en GPUs con 1-2 GB de VRAM.
- GPU recomendadas: no se especifican; por su huella, es viable en GPUs consumer de gama media y baja (por ejemplo, series GTX/RTX con al menos 2 GB), aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, según el pico de memoria de 837,3 MB.
- Opciones de despliegue: la model card muestra un flujo con `hf download` y un binario `KoyalBench` (Swift) para evaluación; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 136,7x; tiempo de carga de 0,12 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-ml-120m-fp16 | 119.809.670 | no disponible | WER 16,67 %, CER 2,58 % | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; al ser un modelo ASR, el riesgo se manifiesta como errores de transcripción (WER 16,67 %).
- Limitaciones de idioma: solo soporta malabar (script malabar); no se documentan otros idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que el uso comercial no puede confirmarse sin consultar al autor original.
- Caveats para producción: la información pública es escasa (sin datos de entrenamiento, dataset ni evaluación por dominios); el flujo de uso documentado depende de un binario Swift específico (`KoyalBench`), lo que puede limitar la portabilidad.
- El modelo está orientado a audio offline mono a 16 kHz; no se documenta soporte para streaming ni para audio multicanal.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-fp16
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
