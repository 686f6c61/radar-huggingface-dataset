# Artificially-Intelligent-Foundation/aif-moss

## Resumen

AIF Moss es un modelo de lenguajes de 1,7B parámetros desarrollado por la Artificially Intelligent Foundation (AIF) sobre la base de Spark-X2.6-1.7B. Su propuesta diferencial es el razonamiento en espacio latente: en lugar de emitir una cadena de pensamiento visible, el modelo procesa 32 vectores latentes aprendidos a través de su estado oculto antes de generar la primera palabra de la respuesta. El canal de pensamiento está desactivado y las etiquetas think están bloqueadas, de modo que el modelo responde de forma directa sin tokens de razonamiento visibles.

El modelo incorpora además "ráfagas adaptativas": cuando la probabilidad del siguiente token cae por debajo de un umbral, se inserta un bloque adicional de 32 tokens latentes y se recalcula antes de emitir el token. Según la model card, estas ráfagas se activan en pasos de matemáticas y dejan intactas las respuestas cortas. El checkpoint pesa 3,4 GB en fp16 y 1,2 GB en GGUF Q4_K_M, y está orientado a preguntas cortas de un solo turno en inglés.

Su relevancia radica en explorar una vía alternativa al chain-of-thought explícito, reduciendo el coste de tokens de salida y la exposición del proceso interno. La licencia, MITNC Strict (Zenith Source-Available No-Claude License v1.0), restringe usos concretos relacionados con Claude Code y modelos de Anthropic, un detalle importante para equipos que evalúen su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Spark-X2.6-1.7B) con razonamiento en espacio latente |
| Parametros totales | 1.976.223.744 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16; GGUF Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | MITNC Strict (Zenith Source-Available No-Claude License v1.0) |
| Formato de pesos | Safetensors; GGUF |

## Arquitectura y entrenamiento

AIF Moss parte de Spark-X2.6-1.7B y añade un mecanismo de razonamiento latente: tras la etiqueta de cierre think, el modelo ejecuta 32 vectores latentes aprendidos a través de su estado oculto antes de escribir la primera palabra. La plantilla de chat emite esos 32 tokens latentes y la cabeza de salida tiene prohibido emitirlos; además, `generation_config.json` suprime los 32 identificadores latentes durante el muestreo. El canal de pensamiento está desactivado y las etiquetas think están bloqueadas.

El mecanismo de ráfagas adaptativas inserta un bloque adicional de 32 tokens latentes cuando la probabilidad del siguiente token cae por debajo de un umbral, recalculando antes de emitir el token. En el subconjunto de ablación de 224 ejemplos estratificados, el modelo base con pensamiento desactivado obtiene 0,299 de precisión, AIF Moss con los tokens latentes anulados obtiene 0,929 y AIF Moss completo obtiene 0,951. La model card indica que la ganancia sobre el modelo base procede principalmente del comportamiento de respuesta entrenado y no solo de los vectores latentes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés con respuestas directas y sin cadena de pensamiento emitida.
- Razonamiento en espacio latente mediante 32 vectores aprendidos y ráfagas adaptativas activadas por umbral de confianza.
- Calibración explícita: emite "I don't know" ante preguntas personales, hechos en vivo, entradas ausentes o referencias ambiguas.
- Autoconocimiento: identifica su nombre, su modelo base (Spark-X2.6-1.7B) y sus límites (sin internet, sin memoria entre sesiones, sin imágenes, sin herramientas y sin reloj).
- Razonamiento lógico y comprensión lectora, con rendimiento reportado del 100 % en el conjunto de evaluación.
- Matemáticas básicas, aunque con menor precisión que el resto de tareas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades de visión, audio, navegación web ni memoria persistente entre sesiones.

## Casos de uso

- Asistentes de preguntas y respuestas de un solo turno: el modelo responde sin emitir tokens de razonamiento, lo que reduce la latencia de salida y el coste por consulta en aplicaciones donde no se requiere auditoría del proceso interno.
- Evaluación de investigaciones sobre razonamiento latente: su diseño con ablación publicada sobre tokens latentes anulados permite comparar el efecto del espacio latente frente a cadenas de pensamiento explícitas.
- Despliegue en entornos con recursos limitados: con 1,2 GB en GGUF Q4_K_M puede ejecutarse en GPU de consumo y en CPU mediante llama-server, siendo apto para prototipos y pruebas locales.
- Sistemas que requieren abstención ante incertidumbre: su comportamiento calibrado de "I don't know" resulta adecuado en asistentes internos que prefieren no responder a inventar datos sobre hechos en vivo o información ausente.
- Filtrado previo y triaje de consultas: el modelo puede clasificar o responder preguntas cortas en inglés, derivando las consultas largas o especializadas a modelos mayores por sus limitaciones declaradas.
- Educación y demostraciones sobre el funcionamiento de modelos: el autoconocimiento explícito de su base, límites y ausencia de herramientas lo hace útil en talleres y material didáctico sobre razonamiento sin chain-of-thought.

## Benchmarks y rendimiento

Conjunto de evaluación holdout de 482 ejemplos distribuidos en ocho tipos de tarea; precisión global de 0,938.

| Tarea | Precision |
|---|---|
| Identidad | 1,000 (136/136) |
| Calibracion ("I don't know") | 1,000 |
| Confianza / autocomprobacion | 1,000 |
| Logica | 1,000 |
| Lectura | 1,000 |
| Conocimiento | 0,961 |
| Instrucciones | 0,923 |
| Matematicas | 0,772 |

Ablación sobre subconjunto estratificado de 224 ejemplos:

| Modelo | Precision |
|---|---|
| Base Spark-1.7B, pensamiento desactivado | 0,299 |
| AIF Moss, tokens latentes anulados | 0,929 |
| AIF Moss | 0,951 |

Anular los 32 vectores latentes reduce la precisión 2,2 puntos en este subconjunto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en fp16 y 1,2 GB en GGUF Q4_K_M, más el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 o al menos 2 GB para Q4_K_M; apto para RTX 3060, RTX 4060 y superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo, incluidas GPU de gama media y baja, y puede ejecutarse en CPU con llama-server.
- Opciones de despliegue: llama-server con el GGUF (`llama-server -m gguf/aif-moss-Q4_K_M.gguf -c 2048 --port 8099`) y el flujo de quickstart de Hugging Face con `examples/demo.py`. No se documenta soporte para vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Importante: en GGUF es necesario pasar `"chat_template_kwargs": {"enable_thinking": false}` en la petición para que la plantilla emita los 32 tokens latentes tras la etiqueta think.

## Comparativa con modelos similares

| Aspecto | AIF Moss | Modelos comparables |
|---|---|---|
| Parametros | 1,7B | No disponible en la informacion |
| Contexto | No disponible | No disponible |
| Precisión | 0,938 en conjunto propio de 482 ejemplos | No disponible |
| Licencia | MITNC Strict (source-available) | No disponible |
| Formato | Safetensors y GGUF | No disponible |

No se dispone en la información proporcionada de datos sobre modelos alternativos de la misma categoría (mismo tamaño o misma tarea de razonamiento latente) con los que establecer una comparación cuantitativa; la model card únicamente compara con su propio modelo base Spark-1.7B en el experimento de ablación.

## Limitaciones y advertencias

- Evaluado únicamente en preguntas cortas, de un solo turno y en inglés; las cadenas largas, los hechos en vivo y el conocimiento especializado son puntos de fallo declarados.
- El comportamiento de "I don't know" está entrenado y puede fallar; el modelo no filtra sus propias respuestas.
- Los tokens latentes no son legibles: no hay registro de lo que el modelo calcula en su estado oculto, por lo que la respuesta debe tratarse como la totalidad del output y no es auditable paso a paso.
- No soporta herramientas, visión, memoria entre sesiones ni acceso a internet.
- Riesgo de alucinación no cuantificado más allá de los datos de calibración reportados.
- Licencia MITNC Strict: es source-available, no open source convencional. Claude Code, modelos y agentes de Anthropic y herramientas que transmitan material cubierto a Anthropic no están autorizados; revisar el LICENSE antes de cualquier uso comercial o integración.
- No se documentan sesgos conocidos, pero el entrenamiento solo en inglés implica limitaciones multilingües no evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-moss
- Organización AIF en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation
- Sitio del proyecto: https://aif.fuzzing.uk
- Repositorio GitHub y licencia: https://github.com/Artificially-Intelligent-Foundation/aif-moss/blob/main/LICENSE
- Repositorio GitHub (raíz): https://github.com/Artificially-Intelligent-Foundation/aif-moss
