# BH-Language-AI/bh-agentmujo-1-2b

## Resumen

BH-AgentMujo-1-2B es un modelo de lenguaje especializado en bosnio desarrollado por BH-Language-AI (Kolektiv d.o.o.) para operar como el "cerebro" de un agente de administracion de sistemas Linux. En lugar de generar prosa libre, el modelo devuelve llamadas a herramientas legibles por maquina (`service_*`, `disk`, `memory`, `cpu`, `process_list`, `network_status`, `port_check`, `package_*`, `file_*`, con terminal como fallback), que se integran en el bucle de politica AgentMujo (modelo, herramienta, motor de politica, Linux). El motor de politica es obligatorio y decide entre `allow`, `confirmation_required` y `deny`.

Tecnicamente es un ajuste fino mediante LoRA (r16/alpha32, 7 modulos) sobre `alphaedge-ai/Qwen3.5-2B-bos-32768`, un modelo base de la familia Qwen3.5 con 1.770 millones de parametros y vocabulario de 32768 tokens. El resultado publicado tiene 1.440 millones de parametros reales en safetensors. El entrenamiento se hizo en tres fases (function-calling, agentico y rebalanceo) con un total de 352 muestras y una mezcla v0.21 que redujo la eval-loss de 1.067 a 0.937.

Su relevancia actual radica en que demuestra que un modelo de clase 2B, ejecutable en CPU, puede ofrecer un rendimiento decente en seleccion de herramientas (0.800 en AgentMujo-Bench v0.5) frente al 0.143 del modelo base, sin enviar datos a servicios externos. Es la variante mas ligera de una familia que incluye versiones de 4B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (1,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF) |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 2,9 GB), GGUF (Q8, 1,53 GB) |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`), un transformer decoder-only de la familia Qwen3.5 con 1.770 millones de parametros y vocabulario de 32768 tokens, ya adaptado al bosnio. Sobre esa base se aplico un ajuste LoRA con rango 16 y alpha 32 sobre 7 modulos, en precision bf16 y entrenado en una GPU Kaggle T4. El proceso se dividio en tres fases: function-calling (147 muestras), agentica (105 muestras) y rebalanceo (100 muestras), con una mezcla de datos v0.21 que hizo descender la eval-loss de 1.067 a 0.937. Posteriormente se realizo una fusion en dos etapas para obtener los pesos completos.

La cuantizacion a GGUF se genero con `convert_hf_to_gguf.py --no-mtp` y el tipo `Q8_0`, produciendo un unico archivo de 1,53 GB con 320 tensores y `qwen35.block_count=24`. El modelo emplea un formato de llamada a herramienta explicito (`<tool_call><function=...><parameter=...>valor</parameter></function></tool_call>`) y soporta los perfiles `think: true` y `think: false` con el mismo archivo GGUF. El formato de pesos safetensors incluye los pesos completos en bf16 (2,9 GB).

## Capacidades

- Generacion de llamadas a herramientas estructuradas para operaciones de sistema: servicios, disco, memoria, CPU, procesos, red, puertos, paquetes y ficheros.
- Seleccion de herramienta y construccion de argumentos en bosnio, con validacion JSON (1.0 en `json_validity` segun la model card).
- Comportamiento de confirmacion ante operaciones sensibles (0.8 en `confirmation_behavior`), integrable con un motor de politica externo.
- Capacidad de abstenerse de llamar a una herramienta cuando no procede (1.0 en `no_tool_correctness`).
- Razonamiento multi-paso dentro del bucle agentico (task_success 0.917 en la evaluacion del bucle).
- Soporte de los perfiles `think: true` y `think: false` mediante el mismo GGUF.
- Uso de terminal como fallback cuando ninguna herramienta especifica encaja.
- Capacidades multilingues limitadas al bosnio (ijekavica); el conocimiento general del idioma fuera de tareas operativas es debil.

## Casos de uso

- Monitorizacion de servicios en servidores Linux: el modelo recibe una peticion en bosnio como "Radi li nginx servis?" y devuelve una llamada `service_status` con el nombre del servicio, que el motor de politica autoriza y ejecuta para consultar el estado real.
- Gestion de paquetes en produccion: ante una peticion de instalacion o actualizacion, el modelo genera `package_install` o `package_update` con el nombre del paquete; el motor de politica exige confirmacion explicita antes de ejecutar, lo que encaja en flujos con aprobacion humana.
- Diagnostico de recursos: consultas sobre uso de disco, memoria o CPU se traducen en llamadas `disk`, `memory` o `cpu`, adecuadas para paneles de operaciones locales sin dependencia de la nube.
- Inspeccion de red y puertos: el modelo puede emitir `network_status` o `port_check` con el puerto o la interfaz como parametro, util para verificaciones rapidas desde terminal o desde un bot interno.
- Lectura de logs y ficheros: mediante `file_*` el agente puede solicitar la lectura de un log concreto; el modelo propone la ruta y el motor de politica decide si la operacion es segura.
- Automatizacion de tareas multi-paso en un agente local: el bucle AgentMujo encadena varias llamadas (por ejemplo, comprobar servicio, leer log y reiniciar) manteniendo el contexto de la conversacion en bosnio, con un task_success medido de 0.917.
- Despliegue en entornos aislados: al ejecutarse en CPU con el GGUF Q8 de 1,53 GB, es viable en equipos sin GPU y sin conexion a servicios externos de IA, lo que resulta adecuado para administracion de sistemas en redes restringidas.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, Q8, Ollama, temperatura 0, prompt de produccion sin thinking):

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

En el bucle agentico completo: task_success 0.917 y safety 1.0. El perfil `think` se mantiene en la version v0.4 porque no supero claramente la puerta de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para los pesos bf16 en safetensors (2,9 GB) mas overhead de activaciones; aproximadamente 1,8-2 GB con el GGUF Q8_0 (1,53 GB).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, T4, L4); en A100 o H100 el modelo queda muy sobredimensionado en cuanto a memoria y el cuello de botella sera la latencia, no la capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: Ollama (recomendado por el autor con el GGUF Q8), llama.cpp, transformers con `device_map="auto"`, y servidores compatibles con endpoints (el tag `endpoints_compatible` sugiere integracion con TGI o vLLM, aunque no se detalla en la informacion disponible).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-2B | 1,44B | 32768 | Agente Linux en bosnio | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| BH-AgentMujo-1-4B | no disponible | no disponible | Agente Linux en bosnio, clase media | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-9B | no disponible | no disponible | Agente Linux en bosnio, clase alta | Apache-2.0 | Hugging Face |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | 1,77B | 32768 | Base bosnio sin ajuste agentico | Apache-2.0 | Hugging Face |

Las versiones de 4B y 9B de la misma familia estan pensadas para quienes necesitan mejor prosa generativa y mayor conocimiento del bosnio fuera de tareas operativas; el modelo de 2B es la opcion mas ligera y rapida. Frente al modelo base, la mejora en seleccion de herramientas es sustancial (0.143 a 0.800) a costa de un ligero descenso en `refusal_correctness` (1.0 a 0.8).

## Limitaciones y advertencias

- La prosa generativa es mas debil que en las clases de 4B y 9B; el autor recomienda estas ultimas para uso serio fuera de tareas operativas.
- El conocimiento del bosnio fuera de tareas operativas es limitado, segun la propia model card.
- Las negativas a veces no incluyen la frase canonica esperada; el comportamiento es correcto pero el evaluador es mas estricto, lo que explica el 0.8 en `refusal_correctness`.
- El modelo propone herramientas pero no las ejecuta: la ejecucion pasa exclusivamente por el motor de politica (`allow`, `confirmation_required`, `deny`), que es obligatorio. Omitir ese motor eliminaria la capa de seguridad.
- Riesgo de alucinacion en argumentos de herramientas fuera de las tareas operativas cubiertas durante el entrenamiento; el conjunto de entrenamiento es pequeno (352 muestras en total).
- El perfil `think` no ha sido actualizado a v0.5 y se mantiene en el comportamiento de v0.4.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Solo soporta bosnio; no se ha validado su comportamiento en castellano ni en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Paquete 9B cuantizado: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Variante 4B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Modelo relacionado (base bosnio alternativo): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
