# bilgicoderteam/Mozaik-20M-Pilot-Base

## Resumen
Mozaik-20M-Pilot-Base es el modelo piloto del proyecto Mozaik, un desarrollo de bilgicoderteam que explora una arquitectura de lenguaje *sin tokenizer*, operando directamente sobre bytes UTF-8. Con 22,74 millones de parámetros, es una versión reducida del futuro Mozaik-300M y sirve como prueba de concepto integral (pipeline de datos, entrenamiento, checkpoints e inferencia) antes del entrenamiento a gran escala.

El modelo es bilingüe turco-inglés, con una mezcla de datos aproximadamente 50/50, y está entrenado desde cero sobre un corpus piloto de unos 2 GB procedente de más de quince datasets públicos y sintéticos. Su innovación principal es un codificador jerárquico de bytes que comprime la secuencia en dos etapas (4 bytes → 1 unidad, 4 unidades → 1 bloque), de modo que el transformer global opera sobre secuencias 16 veces más cortas que el texto original, mientras un decodificador local expansivo reconstruye la salida atributo a atributo.

Es relevante ahora porque demuestra que un modelo de lenguaje puede prescindir por completo del tokenizer y mantener una causalidad estricta, con una ventana de 16.384 bytes (1.024 bloques) y una caché KV limitada solo a bloques. No obstante, el propio autor lo describe como un artefacto de investigación, no como un asistente útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerárquico byte-level sin tokenizer (encoder de bytes, transformer global sobre bloques, decoder expansivo; convoluciones causales depthwise con kernels 7 y 5) |
| Parametros totales | 22.736.640 (22,74 M), en fp32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 bytes = 1.024 bloques (4.096 unidades) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Turco y inglés (~50% / 50%) |
| Licencia | Apache 2.0 |
| Formato de pesos | `mozaik-20m-base.pt` (config + pesos) y `model.safetensors`; `config.json`; `samples.json` |

## Arquitectura y entrenamiento
Mozaik no utiliza tokenizer. Un pequeño encoder a nivel de byte comprime el texto en dos etapas: cada 4 bytes se convierten en 1 unidad y cada 4 unidades en 1 bloque, logrando una compresión total de 16×. El transformer global —de 6 capas, con atención GQA de 8 cabezas de query y 2 de KV, anchura 512 y ventana de 1.024 bloques— procesa la secuencia comprimida. A continuación, un decoder local autoregresivo expande cada bloque en unidades y estas en bytes. Todo el sistema es estrictamente causal, de forma que ninguna parte ve los bytes que está prediciendo.

Otros detalles técnicos: RMSNorm, SwiGLU, RoPE y convoluciones causales depthwise con estado en el encoder y decoder locales (kernels de tamaño 7 y 5). El ancho por nivel es de 192 (byte), 320 (unidad) y 512 (global); el encoder y el decoder tienen 2+2 capas para byte y unidad. El vocabulario es de 272 entradas (256 bytes + tokens especiales). El entrenamiento consta de 7.630 pasos sobre una mezcla piloto de ~2 GB (cada byte visto una vez), usando 1 GPU NVIDIA L4 en bf16. El corpus procede de FineWeb2-HQ, BILGE-Wiki-Tr-Plus, finepdfs-edu, Havadis, ForumSohbetleri, OzenliDerlem, Wikisource, BILGE-Synthetic-Stories, BILGE-Synthetic-Math, Turkish-Recipe-Corpus, fineweb-edu, cosmopedia, Wikipedia, Project Gutenberg y finemath. No se documenta RLHF, DPO ni ajuste de instrucciones: es un modelo base.

## Capacidades
- Generación de texto autoregresiva a nivel de byte, sin dependencia de tokenizer.
- Continuación de texto en turco e inglés a partir de prompts en language natural.
- Representación de cualquier secuencia UTF-8, incluyendo bytes fuera del vocabulario habitual de un tokenizer.
- Procesamiento con ventana de 16.384 bytes (1.024 bloques) y caché KV solo para bloques.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No dispone de visión, audio ni multimodalidad.

## Casos de uso
- Investigación sobre modelos sin tokenizer: permite reproducir y estudiar el diseño jerárquico de bytes a bloques para validar la viabilidad del enfoque antes del Mozaik-300M en un entorno de menor coste computacional.
- Pruebas de compresión y reconstrucción: como piloto de un encoder/decoder de 16×, sirve para medir la fidelidad de reconstrucción de bytes y el comportamiento de la expansión jerárquica en turco e inglés.
- Análisis de causalidad estricta: los investigadores pueden verificar que ninguna parte del modelo accede a bytes futuros, útil para estudiar sesgos de fuga de información en arquitecturas byte-level.
- Generación de datos sintéticos de baja escala: con los parámetros de muestreo del propio autor (temperatura 0,7, top-p 0,9, penalización de repetición 1,1), puede producir continuaciones para estudiar variabilidad léxica, aunque con calidad limitada.
- Pruebas de pipeline end-to-end: sirve para validar el flujo de datos, checkpoints, exportación a safetensors e inferencia en CPU antes de desplegar el modelo grande.
- Benchmarking de arquitecturas alternativas: útil como línea base de 22,7 M de parámetros para comparar el enfoque jerárquico frente a transformers byte-level convencionales en tareas de modelado de lenguaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo muestra continuaciones cualitativas de muestra con temperatura 0,7, top-p 0,9 y penalización de repetición 1,1 en CPU, sin métricas cuantitativas (como perplejidad, MMLU, HumanEval o GSM8K).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,1 GB en fp32 (22,74 M de parámetros); menor si se convierte a bf16 o fp16.
- GPU recomendadas: una NVIDIA L4 (usada en el entrenamiento en bf16) es suficiente; el modelo cabe holgadamente en cualquier GPU consumer, incluida una RTX 4090, RTX 3090, RTX 3060 o incluso modelos con 4 GB de VRAM.
- Cabe en GPU consumer y en CPU: la model card muestra salidas de 200 bytes generadas en CPU.
- Opciones de despliegue: no es compatible con `transformers`; requiere el paquete `mozaik` del repositorio de GitHub (clonación, instalación con `pip install -e ".[hf]"` y descarga del `.pt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La caché KV solo se guarda para bloques, lo que reduce el coste en ventanas largas (16.384 bytes), pero no se publican cifras de velocidad.

## Comparativa con modelos similares
No se han encontrado comparativas publicadas por el autor entre Mozaik-20M y modelos de tamaño o enfoque similares. Como referencia estructural, destacan:

| Aspecto | Mozaik-20M-Pilot-Base | Byte-level borrowers (referencia) | Transformer con tokenizer de ~22M (referencia) |
|---|---|---|---|
| Parámetros | 22,74 M | no disponible | no disponible |
| Contexto | 16.384 bytes | no disponible | no disponible |
| Tokenizer | Ninguno (bytes UTF-8) | Varía | Sí |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Rendimiento | Sin benchmarks publicados | no disponible | no disponible |

Cualquier comparativa numérica adicional: no disponible.

## Limitaciones y advertencias
- Es un modelo base de pretraining, sin ajuste de instrucciones ni conversación: no debe usarse como asistente.
- El propio autor lo califica como artefacto de investigación y no como un modelo útil para producción.
- Las continuaciones de muestra indican coherencia limitada y tendencia a divagar, propias de 22,7 M de parámetros y ~2 GB de datos.
- Riesgo de alucinación elevado: sin datos de evaluaci ón, el modelo no presenta fiabilidad factual.
- Limitaciones de idioma: entrenado solo con turco e inglés, y no se documenta cobertura gramatical ni ortográfica fuera de esos idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo carece de garantías y su calidad es experimental.
- No es compatible con `transformers`; cualquier despliegue requiere el código específico del repositorio `nulyx/mozaik`.
- La información sobre cuantizaciones, latencia y throughput no está disponible, lo que dificulta planificar despliegues reales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bilgicoderteam/Mozaik-20M-Pilot-Base
- Repositorio GitHub: https://github.com/nulyx/mozaik
- Release del modelo: https://github.com/nulyx/mozaik/releases/tag/mozaik-20m-v1
- Documentación de arquitectura (en turco): https://github.com/nulyx/mozaik/blob/main/docs/tasarim/mimari.md
- Datasets citados: epfml/FineWeb2-HQ, BILGEM-AI/BILGE-Wiki-Tr-Plus, HuggingFaceFW/finepdfs-edu, turkish-nlp-suite/Havadis, turkish-nlp-suite/ForumSohbetleri, turkish-nlp-suite/OzenliDerlem, wikimedia/wikisource, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Math, Ethosoft/Turkish-Recipe-Corpus, HuggingFaceFW/fineweb-edu, HuggingFaceTB/cosmopedia, wikimedia/wikipedia, manu/project_gutenberg, HuggingFaceTB/finemath.
