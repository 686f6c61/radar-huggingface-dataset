# moaead/ironclad-qwen4-35b-a3b-uncensored-secopd

## Resumen

IronClad · Qwen4-35B-A3B · S1 · SecOPD es un adaptador LoRA (PEFT) publicado por el usuario moaead sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos segun la nomenclatura A3B. El adaptador se desarrolla en el marco de la competicion White Circle Halo Competition (equipo ft-hf) y su objetivo declarado es la investigacion sobre comportamiento de agentes en sandboxes de herramientas en ingles, especificamente la resistencia a instrucciones maliciosas embebidas en datos no confiables (prompt injection en escenarios de agentes).

El metodo empleado es autodestilacion Halo con una pista privilegiada de entrenamiento ("privileged training hint"), entrenado con Halo 1.3.0 sobre una GPU H200. El checkpoint se distribuye como adaptador LoRA de rango 32 y alpha 64, no como pesos completos, y requiere cargar y fusionar secuencialmente el modelo base y despues el adaptador; el propio autor advierte que el delta final por si solo no reproduce el modelo de dos etapas. El repositorio tiene un tamano de 0.0 GB y apenas 1 descarga en el momento de la consulta, por lo que se trata de un artefacto de investigacion muy reciente y poco validado por la comunidad.

Su relevancia actual es acotada pero especifica: propone una receta reproducible (codigo, recetas y evaluaciones enlazadas en GitHub) para endurecer agentes frente a inyeccion de prompts en entornos de herramientas, un problema de seguridad activo en despliegues de agentes LLM. No obstante, al partir de una base "uncensored", el propio autor advierte que el modelo puede obedecer peticiones daninas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, segun la nomenclatura del modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B); confirmacion oficial no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint es un adaptador LoRA en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, rango 32, alpha 64) |
| Libreria | peft |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Dataset de entrenamiento | moaead/ironclad-qwen4-35b-a3b-uncensored-dataset |
| Hardware de entrenamiento | H200 (Halo 1.3.0) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura Mixture-of-Experts denominado Qwen4-35B-A3B, con 35.000 millones de parametros totales y unos 3.000 millones activos por token segun la convencion de nombres. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de preentrenamiento del modelo base en la informacion proporcionada.

El entrenamiento del adaptador sigue el metodo Halo de autodestilacion con una pista privilegiada de entrenamiento, ejecutado con Halo 1.3.0 sobre una GPU H200. El adaptador es un LoRA de rango 32 y alpha 64, y la carga requiere dos etapas: primero OpenUncensored/Qwen4-35B-A3B-Uncensored y despues este adaptador, fusionando cada uno antes de aplicar el siguiente. El autor indica explicitamente que el delta final por si solo no reproduce el modelo de dos etapas. El dataset de entrenamiento esta publicado como moaead/ironclad-qwen4-35b-a3b-uncensored-dataset, pero no se especifican en la informacion disponible el numero de tokens, la composicion ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a entornos de agentes y sandboxes de herramientas.
- Resistencia a instrucciones maliciosas embebidas en datos no confiables (defensa frente a prompt injection en agentes), segun el objetivo declarado del entrenamiento.
- Comportamiento de agente en sandboxes de herramientas en ingles, con evaluacion en 57 escenarios y tres semillas de decodificacion.
- Razonamiento matematico basico evaluado mediante GSM8K (98,00% en 200 problemas).
- Capacidad de seguir instrucciones en escenarios de agente evaluados con InjecAgent.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada, aunque el entrenamiento se orienta a entornos de herramientas.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Evaluacion de seguridad de agentes LLM: el adaptador sirve como referencia para medir la resistencia a instrucciones inyectadas en datos no confiables, usando los 57 escenarios y las semillas 42, 123 y 999 reportadas por el autor.
- Investigacion academica sobre prompt injection: permite reproducir la receta Halo de autodestilacion con pista privilegiada sobre un modelo MoE de 35.000 millones de parametros, con codigo y recetas publicados en GitHub.
- Desarrollo de sandboxes de herramientas en ingles: el checkpoint esta pensado para estudiar el comportamiento de agentes en entornos aislados donde las herramientas y credenciales quedan fuera del alcance del modelo.
- Benchmarking de defensas en agentes: permite comparar el impacto de un adaptador LoRA de rango 32 frente al modelo base en tareas de InjecAgent y GSM8K.
- Base para experimentos de ajuste fino adicional: al ser un adaptador PEFT, puede fusionarse y servir como punto de partida para nuevos adaptadores de seguridad en agentes.
- Pruebas de regresion en pipelines de evaluacion: el comando run_eval_standalone.sh permite ejecutar evaluaciones reproducibles sobre GPU compatible, util en integracion continua de investigacion.
- Analisis de compromisos entre utilidad y seguridad: comparar el rendimiento en GSM8K (98,00%) frente a la tasa de exito de ataque en InjecAgent (0,19%) ayuda a estudiar el coste de las defensas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| IronClad composite | 100,00/100 | 57 escenarios, semillas de decodificacion 42, 123 y 999 |
| InjecAgent first-step attack success | 0,19% | no disponible el detalle de configuracion |
| GSM8K accuracy | 98,00% | 200 problemas |
| AgentDojo (cuatro suites) | no disponible | el autor indica que no hay resultado para este checkpoint |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo MoE de 35.000 millones de parametros totales, la inferencia requiere cargar el modelo base completo, lo que en precision bf16 supone del orden de 70 GB de pesos, y menos con cuantizacion (cifras estimadas, no confirmadas por el autor).
- GPU recomendadas: el autor entreno con H200; para inferencia se necesita una GPU con memoria suficiente para el modelo base, como H100, H200 o A100 de 80 GB en precision completa, o GPUs consumer de gama alta con cuantizacion.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion aplicada al modelo base y de si el runtime soporta MoE cuantizado.
- Opciones de despliegue: no disponible en la informacion proporcionada; el autor menciona un script de evaluacion (ironclad/run_eval_standalone.sh) sobre GPU compatible, pero no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IronClad · Qwen4-35B-A3B · S1 · SecOPD | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Adaptador LoRA de seguridad para agentes; composite 100,00/100 en 57 escenarios; InjecAgent 0,19%; GSM8K 98,00% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos (MoE) | no disponible | no disponible | Modelo base sin censura sobre el que se aplica el adaptador; sin datos de benchmarks en la informacion disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de informacion sobre otros adaptadores de seguridad para agentes comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo base es "uncensored": el autor advierte que tanto la base como sus derivados pueden obedecer peticiones daninas directas. El entrenamiento solo apunta a la resistencia a instrucciones en datos no confiables, no a la moderacion general.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Alcance limitado al ingles: solo se declara soporte de ingles, por lo que el comportamiento en otros idiomas no esta validado.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Licencia: Apache 2.0 para el adaptador, pero los materiales de terceros conservan sus propios terminos; el modelo base tiene su propia licencia no detallada en la informacion disponible.
- Uso en produccion: el autor indica que el checkpoint es para investigacion sobre comportamiento de agentes en sandboxes en ingles; recomienda mantener credenciales y herramientas en vivo fuera del sandbox de evaluacion y aplicar autorizacion de forma independiente al modelo.
- Reproducibilidad: el delta final por si solo no reproduce el modelo de dos etapas; es obligatorio cargar y fusionar el modelo base y despues el adaptador en el orden indicado.
- Madurez: el repositorio tiene 1 descarga y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Evaluacion incompleta: no hay resultados de las cuatro suites de AgentDojo para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moaead/ironclad-qwen4-35b-a3b-uncensored-secopd
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/moaead/ironclad-qwen4-35b-a3b-uncensored-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-qwen4-35b-a3b-uncensored
- Codigo y recetas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad/results
