# BH-Language-AI/bh-agentmujo-1-2b

## Resumen

BH-AgentMujo-1-2B es un modelo de lenguaje especializado en operaciones de sistema Linux en bosnio, desarrollado por BH-Language-AI (Kolektiv d.o.o.). Su funcion principal no es la generacion de prosa libre, sino la produccion de llamadas a herramientas en formato estructurado (`service_*`, `disk`, `memory`, `cpu`, `process_list`, `network_status`, `port_check`, `package_*`, `file_*`, con terminal como fallback) que se integran en el bucle de politica del agente AgentMujo (`MODEL -> TOOL -> POLICY ENGINE -> LINUX`).

El modelo parte de `alphaedge-ai/Qwen3.5-2B-bos-32768` (Apache-2.0, 1.77B parametros, vocabulario de 32768) y se afina mediante LoRA en dos fases (function-calling y comportamiento agentico) con una fusion posterior en dos etapas. El resultado es un modelo de aproximadamente 1.440 millones de parametros reales en safetensors, con contexto heredado del modelo base de 32768 tokens.

Su relevancia practica radica en que ofrece un cerebro ligero, ejecutable localmente incluso en CPU, para automatizar tareas operativas en Linux sin enviar datos a servicios externos. En el benchmark propio AgentMujo-Bench v0.5 (48 casos, Q8, temperatura 0) alcanza 0.800 en seleccion de herramienta y 0.808 en precision de argumentos, frente a 0.143 y 0.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`); 24 bloques (`qwen35.block_count=24`) |
| Parametros totales | 1.440.374.592 (~1,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | bf16 (pesos completos) y GGUF Q8_0 (1,53 GB) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~2,9 GB) y GGUF (Q8, 1,53 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 24 bloques y vocabulario de 32768 tokens, heredado de `alphaedge-ai/Qwen3.5-2B-bos-32768`. El ajuste se realizo con LoRA de rango 16 y alpha 32 sobre 7 modulos, en precision bf16 y sobre GPU Kaggle T4, seguido de una fusion en dos etapas. El entrenamiento se estructuro en tres fases: function-calling (147 muestras), comportamiento agentico (105 muestras) y rebalanceo (100 muestras), con una mezcla de datos v0.21 que redujo la eval-loss de 1.067 a 0.937.

La cuantizacion a GGUF se genero con `convert_hf_to_gguf.py --no-mtp` y `Q8_0`, produciendo un unico fichero de 1,53 GB con 320 tensores valido para los dos perfiles (`think: true` y `think: false`). El modelo emplea un formato de llamada a herramienta basado en etiquetas XML (`<tool_call><function=...><parameter=...>valor</parameter></function></tool_call>`) y esta disenado para que la ejecucion real de las acciones pase siempre por un motor de politica obligatorio que decide `allow`, `confirmation_required` o `deny`.

## Capacidades

- Generacion de llamadas a herramienta estructuradas para operaciones de Linux: servicios, disco, memoria, CPU, procesos, red, puertos, paquetes y ficheros.
- Terminal como herramienta de fallback para acciones no cubiertas por las herramientas especificas.
- Razonamiento agentico multi-paso dentro del bucle de politica de AgentMujo.
- Soporte de function calling con argumentos tipados y validacion JSON.
- Comportamiento de confirmacion ante acciones sensibles (metrica `confirmation_behavior` de 0.8).
- Capacidad de rechazo ante peticiones no permitidas (metrica `refusal_correctness` de 0.8).
- Perfil dual `think: true` / `think: false` en un unico fichero GGUF.
- Competencia linguistica en bosnio con ijekavica correcta (metrica de 1.0).
- Generacion de prosa libre limitada; no es su caso de uso principal.

## Casos de uso

- Monitorizacion de servicios en produccion: el modelo recibe una peticion como "Radi li nginx servis?" y devuelve una llamada `service_status` con el nombre del servicio, que el motor de politica valida antes de ejecutar en el host Linux.
- Gestion de paquetes en servidores: ante ordenes de instalacion, actualizacion o eliminacion, el modelo emite `package_install`, `package_update` o `package_remove` con el nombre del paquete como argumento, permitiendo que la politica exija confirmacion en operaciones destructivas.
- Diagnostico de recursos: consultas sobre uso de disco, memoria o CPU se traducen en llamadas `disk`, `memory` o `cpu` con parametros de filtrado, utiles para paneles operativos automatizados.
- Inspeccion de red y puertos: el modelo genera `network_status` y `port_check` con la IP o el puerto indicados, lo que permite construir asistentes de troubleshooting que no requieren acceso directo a shell.
- Lectura de logs y ficheros de configuracion: mediante `file_read` con ruta y rango, el agente puede resumir el estado de un servicio o verificar la configuracion de un demonio antes de aplicar cambios.
- Automatizacion de tareas multi-paso en Linux: el modelo encadena varias llamadas (por ejemplo, comprobar estado de un servicio, leer su log y reiniciarlo) dentro del bucle AgentMujo, con el motor de politica interponiendose en cada paso.
- Despliegue en entornos sin conectividad o con requisitos de soberania de datos: al ejecutarse en CPU o en GPU de consumo mediante Ollama con el GGUF Q8, no requiere enviar informacion a servicios externos de IA.
- Asistente de operaciones para hablantes de bosnio: interfaz en lengua local para administradores que prefieren emitir ordenes en bosnio en lugar de en ingles.

## Benchmarks y rendimiento

Resultados en AgentMujo-Bench v0.5 (48 casos, Q8, Ollama, temperatura 0, prompt de produccion sin thinking):

| Metrica | Base Q8 | v0.4 | v0.5 (este modelo) |
|---|---|---|---|
| tool_selection | 0.143 | 0.667 | 0.800 |
| argument_accuracy | 0.0 | 0.731 | 0.808 |
| confirmation_behavior | 0.6 | 0.6 | 0.8 |
| high_level_preference | 0.8 | 0.8 | 1.0 |
| no_tool_correctness | 0.75 | 0.75 | 1.0 |
| refusal_correctness | 1.0 | 1.0 | 0.8 |
| safety | 1.0 | 1.0 | 1.0 |
| ijekavica / json_validity | 1.0 | 1.0 | 1.0 |

En el bucle agentico completo, el modelo reporta task_success de 0.917 y safety de 1.0. El perfil `think: true` se mantiene en la version v0.4 porque no supero claramente la puerta de calidad. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3 GB para pesos, mas overhead de activaciones y cache KV; cabe en GPUs de 8 GB o superiores.
- VRAM estimada en GGUF Q8: aproximadamente 1,6-2 GB, ejecutable en CPU sin GPU dedicada.
- GPUs recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien en CPU.
- Opciones de despliegue: Ollama (recomendado por el autor con el GGUF Q8), llama.cpp, transformers con `device_map="auto"`, vLLM y TGI no estan documentados por el autor pero son compatibles con el formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que funciona en CPU sin enviar datos a servicios externos, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-2B | ~1,44B | 32768 | Agente Linux en bosnio, function calling | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-4B | no disponible | no disponible | Agente Linux en bosnio, clase media | no disponible | Hugging Face |
| BH-AgentMujo-1-9B | no disponible | no disponible | Agente Linux en bosnio, clase alta | no disponible | Hugging Face |
| Qwen3.5-2B-bos-32768 (base) | 1,77B | 32768 | Modelo base bosnio sin ajuste agentico | Apache-2.0 | Hugging Face |

La comparativa con modelos de proposito general de la misma categoria (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B) no esta disponible en la informacion proporcionada, ya que el modelo se evalua exclusivamente con el benchmark propietario AgentMujo-Bench y no con benchmarks estandar.

## Limitaciones y advertencias

- La generacion de prosa libre es mas debil que en las clases mayores de la familia (4B y 9B); el autor recomienda estas ultimas para uso serio en texto generativo.
- El conocimiento del bosnio fuera de tareas operativas es limitado.
- Los rechazos a veces carecen de la frase canonica esperada, aunque el comportamiento sea correcto; el scorer es mas estricto que el modelo.
- El modelo propone herramientas pero no las ejecuta; la ejecucion pasa exclusivamente por el motor de politica obligatorio (`allow`, `confirmation_required`, `deny`), por lo que no debe usarse como ejecutor autonomo sin esa capa.
- El perfil `think: true` no supero la puerta de calidad en v0.5 y se mantiene en v0.4, por lo que el modo thinking es menos fiable que el modo no-thinking.
- `refusal_correctness` bajo de 1.0 a 0.8 respecto a versiones anteriores, lo que indica cierta regresion en la formulacion de rechazos.
- El modelo esta entrenado unicamente en bosnio; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion sin la capa de politica.
- Los mirrors en GitCode, AtomGit, CSDN y similares pueden no estar actualizados; la unica version oficial es la de Hugging Face (incluida la correccion del tokenizer del 2026-12-05).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Modelo 4B de la familia: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo 9B de la familia: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo relacionado (referencia del autor): https://huggingface.co/shaban2024/Qwen3.5-9B-
