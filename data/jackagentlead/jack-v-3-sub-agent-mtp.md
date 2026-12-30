# JackAgentLead/Jack-v.3-Sub-Agent-MTP

## Resumen

Jack-v.3-Sub-Agent-MTP es un modelo de lenguaje y vision (pipeline image-text-to-text) publicado por el autor independiente JackAgentLead (Jonathan Michael Langford) en formato GGUF y pensado para su uso con llama.cpp. Se presenta como un fine-tuning agresivamente cuantizado de 27B de parametros derivado de dos referencias: Qwen/Qwen3.8-27B como modelo base y prism-ml/Ternary-Bonsai-2.5-27B-GGUF como linaje de cuantizacion ternaria. Su foco es el trabajo agentico: llamadas a herramientas, razonamiento multi-turno y orquestacion de subagentes con una capa MTP (multi-token prediction) incluida en el artefacto.

El modelo resuelve un problema muy concreto documentado en su propia ficha tecnica: los modelos de razonamiento cuantizados a ~2 bits degradan en sesiones agenticas de lazo cerrado aunque mantengan metricas teacher-forced aceptables. Segun el autor, el ajuste combina una plantilla de chat "lean" sin etiquetas literales think con el reescalado de filas de `output.weight` (14 de 248.320 filas, un 0,0056%), lo que reporta 15/15 de exito en pruebas de protocolos de herramientas frente a 14/15 y 13/15 en las variantes de control.

Es relevante ahora por su enfoque poco comun: en lugar de reentrenar, aplica higiene de plantilla y cirugia minima de pesos sobre un GGUF ternario para recuperar estabilidad en agentes. El repositorio ocupa 8,8 GB, acumula 1.937 descargas y 1 like, y fue creado el 23 de diciembre de 2026 con la ultima actualizacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (multi-token prediction) y proyector multimodal; 866 tensores, 49 pares KV, 1 capa MTP en el artefacto publicado |
| Parametros totales | 27B nominales segun el modelo base (Qwen/Qwen3.8-27B); recuento sin verificar; no disponible el numero exacto |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens segun la nota del autor sobre la configuracion probada (20 concurrencias con KV cache Q4 en 16 GB de VRAM) |
| Tipos de cuantizacion | Cuantizacion ternaria / ~2 bits por peso en la proyeccion de salida (2,25 bits/peso reportados); KV cache Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto validado: Jack-v.3-Sub-Agent-MTP.gguf, 7,37 GiB, probado como Jack-LeanTemplate.gguf); incluye encoder de vision y proyector multimodal |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 27B derivado de Qwen/Qwen3.8-27B al que se anade una capa MTP para prediccion multi-token, ademas de un encoder de vision y un proyector multimodal que deben cargarse para habilitar las capacidades de lenguaje-visual. El artefacto publicado contiene 866 tensores y 49 pares KV, y el autor recomienda ajustes de muestreo especificos: repeat penalty 1,1, top-k 20, MTP max 2 y MTP min 0.

No hay informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO; el modelo hereda el entrenamiento de Qwen/Qwen3.8-27B y sobre el linaje cuantizado prism-ml/Ternary-Bonsai-2.5-27B-GGUF. La innovacion declarada es metodologica y se aplica en tiempo de artefacto, sin reentrenamiento: por un lado, una plantilla de chat "lean" (SHA-256 3103d9d3f834b75a) liberada de etiquetas literales think en el texto y de narracion residual de turnos de herramienta; por otro, el reescalado de block-scale en FP16 de 14 filas de las 248.320 de `output.weight` (0,0056%). El autor argumenta que los tokens de flujo de control, que representan menos del 1% del vocabulario, concentran un poder de direccion desproporcionado durante el razonamiento y son los primeros en romperse al cuantizar.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y modo sin thinking, con orquestacion mixta de ambos.
- Llamadas a herramientas (tool calling / function calling) con protocolos multi-turno de herramientas y sesiones tipo MCP.
- Trabajo agentico y razonamiento multi-paso, con soporte explicito para subagentes y concurrencia (probado con 20 concurrencias).
- Capacidades de lenguaje-visual (image-text-to-text): necesidad de cargar el encoder de vision y el proyector multimodal incluidos.
- Decodificacion especulativa basada en MTP, con el control MTP max/min que expone la configuracion recomendada.
- Generacion de codigo y matematicas: no se detalla de forma explicita en la informacion disponible mas alla de la herencia de Qwen/Qwen3.8-27B.
- Multilingue: no disponible.

## Casos de uso

- Orquestacion de subagentes en local: el modelo esta disenado para coordinar subagentes con llamadas conferidas en secuencia; sus reglas de plantilla evitan fugas de prosa entre turnos de herramienta, lo que reduce el fallo de protocolo mas frecuente en cifras como las reportadas (0 fugas, 0 llamadas stub en 15/15 ejecuciones).
- Agente de escritorio con herramientas MCP: con 256.000 tokens de contexto y KV cache Q4 cabe en una GPU de 16 GB, cosa que permite mantener sesiones largas de MCP con muchas herramientas declaradas sin recortar el historial.
- Asistente de atencion de cliente multi-turno: la ventana de 256k y el control de bucles de autoduda permiten conversaciones largas con consultas a sistemas internos sin que el modelo reabra decisiones ya cerradas.
- Automatizacion de pipelines de CI/CD con llamadas a API: el modelo puede encadenar lectura de logs, llamada a herramientas de despliegue y verificacion, siempre que se respete el ajuste de muestreo recomendado (top-k 20, repeat penalty 1,1).
- Tareas con imagenes en local: al incluir encoder de vision y proyector multimodal, admite descripcion de capturas, extraccion de datos de facturas o diagramas tecnicos para alimentar flujos agenticos ligeros.
- Prototipado de investigacion sobre cuantizacion extrema: el whitepaper Trace-Driven Anchor Calibration y el artefacto permiten reproducir experimentos de 5 brazos sobre cuantizacion de 2 bits y estabilidad en lazos cerrados, con seeds 6, 523 y 911.
- Generacion asistida de codigo en editor local: hereda capacidades de Qwen/Qwen3.8-27B, con tool calling para ir a buscar definiciones y ejecutar pruebas dentro del IDE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor incluye una broma "Trust Me, Bro: 110%" y los siguientes datos de evaluacion propios, no comparables con benchmarks publicos:

| Arm | Seeds | Ejecuciones | Acierto | Tokens de razonamiento | Fugras de prosa | Llamadas stub | Tiempo agotado |
|---|---|---|---|---|---|---|---|
| Lean template + 14 filas ajustadas | 6, 523, 911 | 15/15 | 100,0% | 49.972 | 0 | 0 | 0 |
| Base bloqueado xhigh | 6, 523, 911 | 14/15 | 93,3% | 50.944 | 10 | no disponible | no disponible |
| Solo plantilla lean, 0 filas ajustadas | 6, 523, 911 | 13/15 | 86,7% | 79.572 | 0 | no disponible | no disponible |

Condiciones: 3 seeds, 15 ejecuciones por brazo, top_k = 20, max_tokens = 32.768.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta que 20 concurrencias con contexto maximo de 256.000 tokens y KV cache Q4 han funcionado en una GPU de 16 GB de VRAM; el artefacto GGUF pesa 7,37 GiB, por lo que en cuantizaciones mas altas se requiere mas memoria.
- GPU recomendadas: no disponible una lista oficial; por tamano de artefacto, el modelo cabe en el rango de 16 GB de VRAM (RTX 4080/4090, RTX 5080, A4000 o superiores). Para servir 20 concurrencias a 256k conviene una GPU con 24 GB o mas si se usa KV cache en mayor precision.
- Cabe en GPU de consumo: si, segun la nota del autor con KV cache Q4 en 16 GB; el modelo completo de 27B en bf16 (unos 54 GB) no.
- Opciones de despliegue: llama.cpp (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La capa MTP con parametros de 2/0 deberia acelerar la decodificacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack-v.3-Sub-Agent-MTP | 27B (sin verificar) | 256.000 tokens (reportado) | Agentic + vision, cuantizacion ternaria, MTP | Apache-2.0 | GGUF en Hugging Face (1.937 descargas) |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo base generalista | no disponible | modelo base principal |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | Cuantizacion ternaria, GGUF | no disponible | fuente del linaje cuantizado |
| Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf | 27B | no disponible | Referencia base de comparacion | no disponible | usado como control en el whitepaper |

No hay modelos de terceros comparables con datos suficientes en la informacion proporcionada; la comparativa se limita a la familia de origen.

## Limitaciones y advertencias

- Los resultados de rendimiento publicados (15/15) son pruebas internas del autor con 3 seeds y 15 ejecuciones por brazo; no hay benchmarks independientes. La cifra "Trust Me, Bro: 110%" es una broma, no un resultado.
- Los parametros totales no estan verificados y el propio autor advierte que el recuento no debe usarse para inferir tamano de pesos ni VRAM; el artefacto pesa 7,37 GiB.
- La cuantizacion a ~2 bits/ternaria tiene un riesgo documentado de bucles de autoduda y de ruptura de protocolos de herramientas en lazo cerrado; el ajuste declarado mitiga, no elimina, ese comportamiento.
- La plantilla lean puede alterar el formato esperado por algunos clientes de API; el ajuste de muestreo (top-k 20, repeat penalty 1,1, MTP 2/0) y la carga del proyector de vision son condiciones practicas no opcionales.
- El repositorio pertenece a un autor independiente sin proceso de publicacion revisada por pares; el whitepaper no se ha revisado externamente.
- La informacion de idiomas no esta disponible; no se garantiza un buen rendimiento multilingue mas alla de la herencia de Qwen/Qwen3.8-27B.
- Riesgo de alucinacion general de modelos de lenguaje: no hay datos cuantitativos de evaluacion de fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de las dos fuentes (Qwen/Qwen3.8-27B y prism-ml/Ternary-Bonsai-2.5-27B-GGUF) no se detallan; conviene verificar las licencias de origen antes de producción.
- El proyecto Jack Kernel se anuncia como "coming soon" en GitHub, por lo que el ecosistema de soporte es incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-Sub-Agent-MTP
- Repositorio GitHub de Jack Kernel: https://github.com/mlangford75-lgtm/Jack-Kernel
- Modelo base Qwen/Qwen3.8-27B: no se ha proporcionado URL directa en la informacion disponible
- Referencia cuantizada prism-ml/Ternary-Bonsai-2.5-27B-GGUF: no se ha proporcionado URL directa en la informacion disponible
- Whitepaper Trace-Driven Anchor Calibration: incluido en la model card del modelo en Hugging Face
