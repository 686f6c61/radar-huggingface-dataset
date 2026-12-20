# ggufvault/Affine-I-9B-GGUF

## Resumen

Affine-I-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Affine-I-9B, publicada por el usuario ggufvault. El modelo base, affine-sn120/Affine-I-9B, procede de la linea de destilacion XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y esta orientado a tareas de agente, programacion y razonamiento de contexto largo. Esta version GGUF permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles.

El modelo combina entrada de texto e imagen (pipeline image-text-to-text) con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 9.400 millones de parametros. La cuantizacion se realiza mediante conversion estatica K-Quant de llama.cpp en variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M, con un corpus de calibracion hibrido que mezcla chat multi-turno, llamadas a funciones, codigo y razonamiento matematico.

Su relevancia practica radica en que ofrece capacidades de agente (tool calling, ejecucion multi-paso) y vision en un tamano de 9B que puede desplegarse en hardware de consumo, con licencia MIT y plantilla de chat ChatML compatible con modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de vision y proyector mmproj que permite procesar imagenes y video junto a texto. La plantilla de chat embebida en el GGUF es ChatML (Qwen / Thinking-Ready) con soporte de tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y audio (`<|mimo_audio_start|>`, `<|audio_pad|>`, `<|mimo_audio_end|>`), lo que indica que el modelo base hereda capacidad de procesamiento de audio del linaje MiMo.

La destilacion proviene de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo ajustado con SFT orientado a tareas de agente, programacion y automatizacion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La cuantizacion GGUF emplea un corpus de calibracion denominado bartowski_v6 (mezcla de Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca), disenado para preservar precision en chat, tool calling, codigo y razonamiento matematico.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think en la plantilla).
- Procesamiento de imagen y video (pipeline image-text-to-text, requiere mmproj).
- Soporte de audio segun los tokens especiales de la plantilla heredados de MiMo.
- Tool calling y function calling con formato estructurado `<tool_call>`.
- Capacidades de agente: automatizacion, uso de terminal y tareas multi-paso.
- Generacion y edicion de codigo con enfasis en tareas tipo SWE.
- Razonamiento matematico (calibrado con GSM8K).
- Contexto largo (etiqueta long-context en el modelo base, longitud concreta no disponible).
- Conversacion multi-turno en formato ChatML.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y permite adjuntar imagenes del usuario (por ejemplo, capturas de error) gracias a su torre de vision.
- Agente de automatizacion en terminal: con soporte de tool calling y buen rendimiento en Terminal Bench, puede integrarse en flujos que ejecutan comandos y deciden acciones secuenciales.
- Generacion y revision de codigo en CI/CD: el modelo puede invocarse desde pipelines para revisar diffs, proponer parches o ejecutar tareas tipo SWE con llamadas a herramientas.
- Asistente de analisis de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o tablas escaneadas.
- Razonamiento matematico asistido: util en tutoria o resolucion de problemas paso a paso, aprovechando la calibracion con GSM8K y el modo de pensamiento.
- Despliegue local en estaciones de trabajo: al estar en GGUF Q4_K_M, puede ejecutarse en Ollama o LM Studio en equipos con GPU de consumo para prototipado y uso personal.
- Automatizacion de tareas ofimaticas: el rendimiento en OfficeQA y JobBench del modelo base lo hace adecuado para asistentes que manipulan documentos y correos mediante herramientas.

## Benchmarks y rendimiento

Datos copiados del modelo base (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B), previos a la cuantizacion:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB en Q8_0, 8 GB en Q6_K, 7 GB en Q5_K_M y 6 GB en Q4_K_M, mas overhead del contexto y del proyector mmproj (estimacion orientativa para 9.4B parametros; no confirmada en la documentacion).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080 o RTX 3090 para uso local.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M en tarjetas con 8-12 GB de VRAM; Q6_K y Q8_0 requieren 10-12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con GGUF; requiere archivo mmproj para vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Affine-I-9B-GGUF | 9.41B | no disponible | MIT | GGUF (Q8_0 a Q4_K_M) |
| Qwen3.5-9B | ~9B | no disponible | no disponible | referencia de benchmarks del modelo base |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | pesos originales en Hugging Face |
| Affine-I-9B (base) | 9.41B | no disponible | MIT | safetensors / transformers |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el modo de pensamiento puede mitigar parcialmente pero no elimina el riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no se especifican.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base y del linaje MiMo.
- La cuantizacion introduce perdida de precision respecto al modelo original; los benchmarks mostrados corresponden al modelo base sin cuantizar.
- El soporte multimodal requiere cargar el archivo mmproj junto al GGUF; sin el, la entrada de imagen no funciona.
- El uso de audio depende de que el runtime y el tokenizer manejen los tokens especiales de MiMo; no esta confirmado en llama.cpp.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la calidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variantes iQuant: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
