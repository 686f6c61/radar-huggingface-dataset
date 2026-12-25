# litert-community/K2-Horizon-32B

## Resumen
K2-Horizon-32B es un modelo de generación de texto de IFM, distribuido por la comunidad litert-community en un formato empaquetado específicamente para LiteRT-LM, el runtime de Google AI Edge para modelos de lenguaje en dispositivos y estaciones de trabajo. Esta ficha corresponde a la variante cuantizada en int4 (`K2-Horizon-32B_int4.litertlm`), derivada del modelo base `IFM/K2-Horizon-32B`, con un tamaño de descarga de 20,1 GB.

El fallo central que aborda esta distribución es ejecutar un modelo de 32B parámetros en memoria unificada de Apple silicon sin depender de infraestructura de servidor. En las pruebas publicadas por la comunidad, la variante int4 funcionó sobre la GPU de un Apple M5 Max con 64 GB de RAM, leyendo un prompt de 1.024 tokens a 222 tokens por segundo, generando texto a 21,9 tokens por segundo y consumiendo 23,4 GB de memoria.

Es relevante porque el modelo base se describe como capaz de manejar hasta 512K tokens de contexto mediante SGLang o vLLM en dos GPU, mientras que esta variante LiteRT queda limitada a 4.096 tokens de contexto compartidos entre pregunta, razonamiento y respuesta. El modelo incorpora obligatoriamente un modo de razonamiento previo a la respuesta (etiquetas think), sin opción de desactivarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no detalla la arquitectura; el modelo base se sirve en LiteRT, vLLM y SGLang) |
| Parametros totales | 32B (según el nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en esta variante LiteRT; hasta 512K tokens en el modelo base según su página |
| Tipos de cuantizacion | int4 (archivo `K2-Horizon-32B_int4.litertlm`) |
| Idiomas soportados | inglés (único idioma listado por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (formato empaquetado de LiteRT-LM); no disponible si se publican safetensors o GGUF en esta distribución |
| Tamano del archivo | 20.141.375.488 bytes (20,1 GB) |
| Backends | GPU (backend por defecto); CPU disponible mediante `--cpu` en LiteRT-LM |
| Plataforma de referencia probada | Apple M5 Max con 64 GB de memoria, macOS 27.3.1 |
| Runtime minimo | LiteRT-LM 0.21.0 |
| Esquema de manifiesto | 0.1.6 |

## Arquitectura y entrenamiento
La model card de esta distribución no publica detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Solo se indica que deriva del modelo base `IFM/K2-Horizon-32B` mediante cuantización (`base_model_relation: quantized`).

El elemento diferencial en el diseño de la distribución es la integración con LiteRT-LM: el archivo `.litertlm` incluye un manifiesto que declara las capacidades del modelo (visión: no; audio: no; razonamiento: sí, con control `always`), las variantes disponibles, el backend por defecto (GPU) y la configuración de muestreo y de contexto. El modelo siempre emite un bloque de razonamiento etiquetado con las etiquetas think antes de la respuesta, y LiteRT-LM separa ese bloque en un canal propio (`thought`) en la salida en streaming.

## Capacidades
- Generación de texto en inglés con razonamiento previo obligatorio (etiquetas think) antes de cada respuesta.
- Razonamiento de múltiples pasos dentro del bloque de pensamiento, con un presupuesto configurable de tokens para el pensamiento (`thinking_token_budget`).
- Resolución de tareas aritméticas y de cálculo básicas (el ejemplo de la model card resuelve un problema de duración de un viaje: de 9:40 a 13:15, 3 horas y 35 minutos).
- Conversación multi-turno dentro de LiteRT-LM mediante llamadas repetidas a `send_message_stream` dentro del mismo bloque `with`.
- Soporte de llamadas a herramientas: se pasan funciones de Python con anotaciones de tipo y docstring mediante `tools=[...]`, y LiteRT-LM ejecuta las llamadas y devuelve los resultados al modelo.
- Sin visión ni audio (declarado explícitamente como `false` en el manifiesto).
- Sin multilingüismo: solo inglés.
- Cuantización int4 orientada a ejecución en GPU de Apple silicon con memoria unificada.

## Casos de uso
- **Asistente local en estaciones de trabajo Mac**: ejecutar el modelo íntegramente en la GPU de un Apple M5 Max con 64 GB, sin envío de datos a la nube, para preguntas cortas y tareas pequeñas con 4.096 tokens de contexto disponibles.
- **Automatización de tareas de cálculo y análisis breve**: el modelo resuelve problemas como duraciones, conversiones o cálculos sencillos dentro de un flujo scripteado con LiteRT-LM (`run.py`), usando muestreo greedy (top_k=1) para respuestas deterministas.
- **Agentes con herramientas en local**: pasar funciones de Python con anotaciones y docstring para que LiteRT-LM ejecute las llamadas y devuelva los resultados al modelo, útil para prototipos de asistentes que consultan servicios locales o bases de datos internas.
- **Chats multi-turno acotados**: mantener conversaciones con `send_message_stream` dentro del mismo bloque `with`, reiniciando la conversación cuando el contador de tokens (pregunta + pensamiento + respuesta) alcanza los 4.096 tokens.
- **Estimación de errores y validación de flujos de razonamiento**: aprovechar el canal `thought` separado para inspeccionar el razonamiento intermedio del modelo y depurar respuestas incorrectas antes de integrar el modelo en un pipeline.
- **Prototipado de inferencia sin servidor**: usar el archivo `.litertlm` con `pip install litert-lm==0.21.0` y `hf download` para pruebas rápidas en local, sin levantar vLLM, SGLang ni infraestructura de GPU dedicada.
- **Evaluación comparativa de cuantizaciones**: medir por velocidad y memoria la variante int4 frente al modelo base (que requiere dos GPU con SGLang o vLLM) mediante el mismo script `run.py` con `--cpu` y `--model`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única métrica publicada es de ejecución (no de calidad): sobre Apple M5 Max con 64 GB y LiteRT-LM 0.21.0, el modelo leyó un prompt de 1.024 tokens a 222 tokens por segundo, generó respuesta a 21,9 tokens por segundo y consumió 23,4 GB de memoria. El autor indica que la velocidad sigue en ajuste.

## Requisitos de hardware
- **Memoria**: 23,4 GB de memoria unificada medidos en ejecución sobre Apple M5 Max con 64 GB. La model card advierte que no se probaron Macs con menos memoria.
- **Plataforma probada**: Apple M5 Max (64 GB), GPU por defecto, macOS 27.3.1, Python 3.14.11, LiteRT-LM 0.21.0, el 25 de diciembre de 2026. No se probaron otros Mac, ni GPU Linux ni Windows; `run.py` no se ejecutó en CPU.
- **Backend**: GPU por defecto; existe el flag `--cpu` para forzar CPU, pero el autor indica que no se probó.
- **Caché**: `run.py` usa `cache_dir=":nocache"` porque reutilizar la caché de GPU no fue probado en Mac.
- **Opciones de despliegue**: LiteRT-LM 0.21.0 para esta variante `.litertlm`; el modelo base usa SGLang o vLLM sobre dos GPU, con hasta 512K tokens de contexto.
- **Latencia y throughput**: prompt a 222 tokens/s y generación a 21,9 tokens/s sobre Apple M5 Max con 64 GB.
- **No se dispone** de requisitos de VRAM para GPU NVIDIA (A100, H100, RTX 4090) en esta distribución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (variante LiteRT) | Tamaño de descarga | Licencia | Notas |
|---|---:|---:|---:|---|---|
| K2-Horizon-32B (esta ficha, int4) | 32B | 4.096 tokens | 20,1 GB | Apache 2.0 | Pensamiento obligatorio; solo inglés; probado en Apple M5 Max |
| K2-Horizon-7B (litert-community) | 7B | no disponible | 5,5 GB | no disponible en la información | Misma familia, menor tamaño |
| K2-Horizon-0.9B (litert-community) | 0,9B | no disponible | 1,1 GB | no disponible en la información | Misma familia, menor tamaño |
| K2-Horizon-32B (modelo base, IFM) | 32B | hasta 512K tokens | no disponible | Apache 2.0 (según el campo de licencia de esta ficha) | Requiere SGLang o vLLM en dos GPU |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias
- **Contexto muy reducido en esta variante**: los 4.096 tokens son compartidos entre pregunta, pensamiento y respuesta. En conversaciones multi-turno los pensamientos anteriores también consumen ese presupuesto, por lo que es necesario iniciar una conversación nueva cuando se agota.
- **Pensamiento obligatorio e indivisible**: no existe interruptor para desactivar el razonamiento (`control: always`). Un pensamiento largo (por ejemplo, más de 1.024 tokens en `run.py`) se recorta y el modelo puede terminar su pensamiento después del marcador `--- answer ---`, hasta el cierre `</ifm|think>`; subir `MAX_THOUGHT` deja menos espacio para la respuesta.
- **Solo inglés**: el autor lista únicamente inglés como idioma, y esta distribución no añade capacidades multilingües.
- **Sin visión ni audio**: declarado explícitamente en el manifiesto.
- **Cobertura de pruebas limitada**: solo se ejecutó en Apple M5 Max con 64 GB y macOS; no se probó en otros Mac, GPU Linux ni Windows, ni en CPU.
- **Riesgo de alucinación**: no se han publicado datos de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta variante, lo que impide cuantificar el impacto de la cuantización int4 en fiabilidad.
- **Muestreo**: `run.py` usa top_k=1 (greedy); IFM recomienda muestreo con temperatura 1.0 y top-p 0.95, que el archivo incluye con top-k 50. Las respuestas con greedy pueden diferir de las recomendadas.
- **Licencia**: Apache 2.0 según el campo de licencia; no se detallan restricciones adicionales de uso comercial en la información disponible.
- **Repositorio con 0 descargas y 0 likes en el momento de la consulta**, lo que limita la evidencia de uso independiente.
- **Idioma de esta ficha**: redactada en castellano; el modelo responde únicamente en inglés.

## Enlaces
- https://huggingface.co/litert-community/K2-Horizon-32B
- https://huggingface.co/IFM/K2-Horizon-32B
- https://huggingface.co/litert-community/K2-Horizon-0.9B
- https://huggingface.co/litert-community/K2-Horizon-7B
- https://github.com/google-ai-edge/LiteRT-LM
