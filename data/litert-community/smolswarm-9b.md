# litert-community/SmolSwarm-9B

## Resumen

SmolSwarm-9B es un modelo de lenguaje de 9.000 millones de parámetros desarrollado por HuggingFaceSwarms y entrenado específicamente para resolver matemáticas de competición mediante equipos de agentes. Esta ficha corresponde a la conversión cuantizada que el equipo de litert-community ha preparado para LiteRT-LM, el runtime on-device de Google para ejecutar modelos en el hardware local de un Mac.

El archivo distribuido, `SmolSwarm-9B_int4_gpu_32k.litertlm`, ocupa 4,89 GB, aplica cuantización de 4 bits y soporta una ventana de contexto de 32.768 tokens (prompt más respuesta). Incluye una capa de decodificación especulativa opcional que predice los tres tokens siguientes y los verifica en una sola pasada, acelerando entre 1,6 y 1,9 veces las llamadas a herramientas, los cálculos y la extracción de datos de un texto.

Su relevancia radica en que permite desplegar un enjambre de agentes multi-paso completamente en local, sin depender de la nube, sobre la GPU de un Mac, con soporte de tool calling y un servidor compatible con la API de OpenAI completions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolSwarm-9B; inferencia via LiteRT-LM) |
| Parametros totales | 9B |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int4 (archivo `.litertlm` de 4,89 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en HuggingFaceSwarms/SmolSwarm-9B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se especifica si es transformer denso, MoE o híbrido). Lo que sí se documenta es su propósito de entrenamiento: los creadores lo entrenaron para resolver matemáticas de competición en equipos de cuatro agentes iguales, sin coordinador, que comparten un tablero de mensajes. No se indican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable en esta conversión es la capa de decodificación especulativa: una capa adicional incluida en el archivo que adivina los tres tokens siguientes y permite al modelo verificarlos en una pasada. Está desactivada por defecto y se activa con `--speculative-decoding on` o mediante `SpeculativeDecodingConfig`. Según las pruebas del autor, acelera entre 1,6 y 1,9 veces las tool calls, las sumas y la extracción de hechos de un texto, pero no mejora la escritura libre y en un M4 Max resulta aproximadamente un 10 % más lenta en ese caso.

## Capacidades

- Generación de texto y razonamiento matemático, con foco en matemáticas de competición.
- Soporte de tool calling y function calling: el ejemplo de la model card muestra cómo el modelo invoca una función Python `is_prime` para verificar primalidad.
- Soporte de agentes y razonamiento multi-paso: diseñado para operar en un enjambre de agentes con tablero de mensajes compartido (pi-swarm sobre Pi).
- Modo de pensamiento (thinking) con control sobre el filtrado del contenido del canal en la caché KV.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Resolución de problemas de competición matemática en equipo: el modelo coordina o actúa como worker en un enjambre de agentes que reparten el problema, escriben scripts de verificación y contrastan resultados. Es adecuado porque fue entrenado para ese patrón de colaboración y soporta tool calling para ejecutar código.
- Agentes de código en local: integrado con Pi y pi-swarm, el modelo escribe y ejecuta comandos de shell dentro de un flujo de agentes que comparten tablero. Adecuado para entornos donde no se quiere enviar código a la nube.
- Asistente de cálculo con verificación externa: la aplicación invoca el modelo con herramientas Python (primalidad, aritmética, etc.) y el modelo decide cuándo llamarlas, reduciendo errores de cálculo.
- Extracción de datos de documentos largos: con 32.768 tokens de contexto y decodificación especulativa activada, la extracción de hechos de un texto es entre 1,6 y 1,9 veces más rápida.
- Servidor local compatible con OpenAI completions: `litert-lm serve` expone el modelo en `http://127.0.0.1:9379/v1`, lo que permite conectarlo a clientes existentes sin modificar el código de la aplicación.
- Prototipado de sistemas multi-agente en investigación: permite experimentar con enjambres de agentes en un único Mac, sin coste de API y con control total sobre los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los de la decodificación especulativa: entre 1,6 y 1,9 veces más rápido en tool calls, sumas y extracción de hechos, sin mejora en escritura libre (y aproximadamente un 10 % más lento en un M4 Max en ese caso).

## Requisitos de hardware

- VRAM/almacenamiento: el archivo `.litertlm` ocupa 4,89 GB; se necesitan 10 GB de disco libre porque el primer arranque escribe una caché junto al archivo.
- Backend: requiere GPU. El archivo no abre en CPU (LiteRT-LM 0.21.0 falla con `Main backend constraint mismatch`).
- GPU recomendadas: probado en Macs con 64 y 128 GB de memoria; no se ha probado en equipos con menos memoria.
- Cabe en consumer GPU: sí, en Macs con GPU y al menos 64 GB de memoria según las pruebas del autor; no hay datos para otros equipos.
- Opciones de despliegue: LiteRT-LM 0.21.0 (CLI `litert-lm run`, servidor `litert-lm serve` con API OpenAI completions) y la librería Python `litert_lm` con `Engine`, `Backend.GPU()` y `SpeculativeDecodingConfig`.
- Latencia y throughput: no disponibles como cifras absolutas; solo los factores de aceleración de la decodificación especulativa mencionados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (9B orientados a matemáticas o a enjambres de agentes) ni sus benchmarks, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al ser un modelo orientado a matemáticas con tool calling, conviene verificar resultados con herramientas externas.
- Limitaciones de contexto: 32.768 tokens de prompt más respuesta; el servidor responde a un agente cada vez y relee el texto completo de un agente tras el turno de otro, lo que introduce esperas de varios segundos con textos largos.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: los agentes ejecutan comandos de shell que escribe el modelo; pi-swarm describe la carpeta del agente como "una barrera, no un sandbox", así que debe arrancarse solo en entornos donde eso sea aceptable. El archivo no funciona en CPU. Los creadores entrenaron equipos de cuatro agentes iguales sin coordinador, mientras que el flujo documentado con Pi añade roles (coordinador, dos workers y verificador).
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/SmolSwarm-9B
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- pi-swarm: https://github.com/huggingface/pi-swarm
- Pi: https://github.com/earendil-works/pi
