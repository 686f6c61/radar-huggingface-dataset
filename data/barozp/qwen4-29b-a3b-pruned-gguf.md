# barozp/Qwen4-29B-A3B-Pruned-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-GGUF es una distribucion en formato GGUF de un modelo Qwen4-35B-A3B al que se le ha practicado una poda de expertos (expert pruning) del 20 %. El autor, barozp, parte del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token) y elimina 51 de los 256 expertos enrutados de cada una de las 40 capas mas la capa MTP, dejando 205 expertos por capa. El resultado es un modelo con 20.480.458.752 parametros reales en safetensors, publicado bajo licencia Apache 2.0.

La relevancia de esta ficha esta en el metodo: la seleccion de expertos se hace sin reentrenamiento, usando estadisticas de calibracion sobre seis dominios (genmath, code, turco, tools, chat y multilingue) y los contadores publicos de imatrix de Unsloth. Para cada experto se acumula la energia definida como la suma de los segundos momentos de la imatrix de la entrada de la proyeccion down multiplicados por la norma al cuadrado de las columnas de los pesos down del experto, normalizada por capa y dominio; se descartan los 51 expertos con menor media entre dominios. No hay ponderacion del router-gate ni ajuste fino posterior.

El paquete incluye cuantizaciones GGUF para llama.cpp, con el backbone y el engram (embedding de token por capa) en archivos separados, ademas de un proyector de vision `mmproj-F16.gguf`. La evaluacion publicada es preliminar (16.000 tokens de texto held-out) y los benchmarks contra el modelo original estan en curso, por lo que debe tratarse como una version experimental orientada a reducir huella de memoria manteniendo el comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP y engram de embedding por capa |
| Parametros totales | 20.480.458.752 (modelo podado, safetensors); el base Qwen4-35B-A3B declara 35B |
| Parametros activos | 3B (heredado de la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_XL, Q8_0, IQ4_NL (engram), F16 (proyector de vision) |
| Idiomas soportados | no disponible (la calibracion incluye turco, ingles implicito en code/tools/chat y dominio multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del repo | 27,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Expertos por capa | 205 de 256 (51 podados, 20 %) |
| Capas con poda | 40 capas mas la capa MTP |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con enrutamiento por token: cada capa contiene 256 expertos, de los que se activa un subconjunto por token (de ahi los 3B activos sobre 35B totales en el base). Qwen4 incorpora ademas una capa MTP (multi-token prediction) para decodificacion especulativa y un "engram", un embedding de token por capa de gran tamano que se distribuye en un archivo separado y se carga con la opcion `--ple` de llama.cpp. Esa separacion es importante en produccion: el backbone y el engram deben cargarse conjuntamente o el modelo no reproduce el comportamiento esperado.

El entrenamiento original del base no se detalla en la informacion disponible. Lo que si documenta el autor es el proceso de poda: se calculan estadisticas de uso de expertos sobre seis dominios de calibracion (genmath 163k tokens, code 164k, turco 164k, tools 164k, chat 165k, multi 163k), se combinan con los contadores publicos de imatrix de Unsloth y se ordenan los expertos por energia media entre dominios, descartando el 20 % inferior. No hay reentrenamiento ni ajuste del router. La imatrix final (`imatrix_pruned.gguf`) se calcula sobre el modelo ya podado (Q8_0 mas engram) con los mismos seis dominios, fragmentos de 4096 tokens e incluyendo estadisticas de MTP. Los layouts de cuantizacion por tensor siguen los de Unsloth para Qwen4-35B-A3B, aplicados al modelo podado con imatrix propia.

## Capacidades

- Generacion de texto y razonamiento en modo chat, con plantilla de chat propia del modelo base.
- Razonamiento matematico y de codigo, reforzado por los dominios de calibracion genmath y code.
- Tool calling y function calling, calibrado explicitamente con el dominio tools.
- Soporte multilingue, con calibracion especifica en turco y un dominio multilingue generico.
- Vision: incluye `mmproj-F16.gguf` como proyector, por lo que el paquete admite entrada de imagenes en llama.cpp.
- Decodificacion especulativa MTP opcional mediante `--spec-type draft-mtp`; desactivada por defecto.
- Razonamiento multi-paso y uso como agente, heredado del modelo base (no validado de forma independiente en la informacion disponible).

## Casos de uso

- Despliegue en hardware con VRAM limitada: la poda del 20 % de expertos y las cuantizaciones Q4_K_XL e IQ4_NL reducen la huella frente al Qwen4-35B-A3B original, lo que permite servir el modelo en una unica GPU de 24-48 GB segun configuracion.
- Razonamiento matematico en local: el dominio genmath usado en la calibracion preserva los expertos mas utilizados en este tipo de tareas, por lo que es adecuado para asistentes de resolucion de problemas paso a paso.
- Generacion y revision de codigo: el dominio code de calibracion y el soporte de tool calling permiten integrarlo en pipelines de CI/CD como revisor de parches o generador de tests.
- Agentes con llamadas a herramientas: el dominio tools preserva los expertos implicados en function calling, util para orquestadores que encadenan APIs.
- Procesamiento de documentos con imagenes: gracias al proyector `mmproj-F16.gguf`, puede emplearse en extraccion de informacion de capturas, formularios o diagramas.
- Atencion multilingue con foco en turco: el dominio tr de calibracion hace que esta variante sea especialmente indicada para cargas de trabajo en turco, algo poco comun en modelos abiertos.
- Prototipado e investigacion sobre poda de MoE: el paquete publica la metodologia y la imatrix, por lo que sirve como referencia reproducible para estudiar el impacto de la poda de expertos.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre texto held-out (turco, razonamiento de codigo, tool calling y chat general; 8 x 2048 tokens, 16.000 tokens en total) frente al modelo sin podar en Q8_0:

| Metrica | Valor (Q8_0 podado, espacio GGUF) |
|---|---|
| KLD medio | 0,0781 |
| Acuerdo top-1 | 92,99 % |
| Perplejidad (PPL) | 2,634 |

El propio autor advierte que la muestra es de solo 16.000 tokens y que debe usarse para comparacion relativa, no como benchmark absoluto. Los benchmarks contra el modelo original estan en curso y no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 27,8 GB; la cuantizacion Q4_K_XL del backbone mas el engram IQ4_NL deberia situarse en torno a 15-20 GB, mientras que Q8_0 se aproxima al tamano del repo. Cifras exactas por archivo no disponibles.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para Q4_K_XL; GPUs de 16 GB probablemente insuficientes para el backbone completo mas engram.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_XL y contexto moderado; el engram debe cargarse aparte con `--ple`.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede activarse con `--spec-type draft-mtp` para mejorar throughput, a costa de memoria adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned (este) | 20,5B reales | 3B | no disponible | Apache 2.0 | Poda del 20 % de expertos, GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Sin poda, referencia de calidad |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B | 3B | no disponible | Apache 2.0 | Cuantizaciones GGUF del base, layouts reutilizados aqui |

No se dispone de datos de benchmarks comparativos publicados entre estas variantes mas alla de la evaluacion relativa del autor.

## Limitaciones y advertencias

- La poda elimina el 20 % de expertos sin reentrenamiento; puede degradar dominios poco representados en la calibracion (por ejemplo, idiomas distintos del turco o tareas especializadas).
- La evaluacion se basa en solo 16.000 tokens held-out; los benchmarks formales contra el modelo original estan pendientes, por lo que la calidad real en produccion no esta cuantificada.
- Riesgo de alucinacion inherente al modelo base; no se ha medido el efecto de la poda sobre la tasa de alucinacion.
- La carga requiere dos archivos (backbone y engram) y el flag `--ple`; omitir el engram produce un modelo incorrecto. El MTP esta desactivado por defecto.
- Idiomas soportados no documentados oficialmente; la calibracion prioriza turco, code, tools, chat, genmath y multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los layouts de Unsloth reutilizados.
- Repo con 0 descargas y 1 like en el momento de la consulta: sin validacion de la comunidad, tratar como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Layouts de cuantizacion de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
