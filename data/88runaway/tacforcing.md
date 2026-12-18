# 88runaway/TacForcing

## Resumen

TacForcing es un conjunto de seis políticas robóticas de tarea única (single-task policies) desarrolladas por el autor 88runaway para el entorno de simulación UniVTAC. Cada checkpoint implementa una política de generación de acciones en streaming que incorpora retroalimentación táctil en tiempo de ejecución (execution-time tactile feedback), una aproximación relevante para el control de robots manipuladores donde la información visual sola resulta insuficiente. El modelo se construye sobre π0.5 Base de Physical Intelligence, un modelo visión-lenguaje-acción (VLA) que el autor ha ajustado fino sobre UniVTAC e integrado con un codificador táctil específico denominado FTP-1.

El repositorio contiene seis tareas concretas de manipulación: insertar una clavija en un agujero, insertar un tubo en un conector, levantar una botella, levantar una lata, sacar una llave y colocar una botella en una estantería. Cada tarea ocupa aproximadamente 12,8 GB en formato JAX/Orbax, lo que da un total de 76,6 GB para el repositorio completo. La relevancia de TacForcing radica en su enfoque de streaming con retroalimentación táctil, que permite a la política reaccionar a señales de contacto durante la ejecución en lugar de depender únicamente de la observación visual previa.

La licencia es personalizada (`tacforcing-model-terms`) y los pesos derivados de PaliGemma están sujetos a los Gemma Terms of Use, lo que impone restricciones adicionales para uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π0.5 Base de Physical Intelligence, con codificador táctil FTP-1 integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato JAX/Orbax) |
| Idiomas soportados | no disponible |
| Licencia | tacforcing-model-terms (con restricciones adicionales de Gemma Terms of Use) |
| Formato de pesos | JAX/Orbax (`params/` por tarea) más `assets/norm_stats.json` |

## Arquitectura y entrenamiento

TacForcing se basa en π0.5 Base, un modelo visión-lenguaje-acción de Physical Intelligence que combina un backbone de visión-lenguaje con un "action expert" para la generación de acciones. Sobre esta base, los autores han integrado un codificador táctil específico de tarea denominado FTP-1 y han ajustado fino el conjunto sobre el simulador UniVTAC. Cada uno de los seis checkpoints corresponde a una política de tarea única y contiene el modelo visión-lenguaje, el action expert y el codificador táctil FTP-1 en un único paquete de parámetros.

El rasgo técnico distintivo es la generación de acciones en streaming con retroalimentación táctil en tiempo de ejecución: la política puede incorporar señales de contacto durante la ejecución de la trayectoria, en lugar de planificar únicamente a partir de la observación visual. El tokenizador empleado es el de PaliGemma, compartido por las seis políticas. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en streaming para tareas de manipulación en simulación (UniVTAC).
- Integración de retroalimentación táctil en tiempo de ejecución mediante el codificador FTP-1.
- Percepción visual a través del backbone visión-lenguaje heredado de π0.5 Base.
- Políticas de tarea única: cada checkpoint está especializado en una tarea concreta (insert_hole, insert_tube, lift_bottle, lift_can, pull_out_key, put_bottle_in_shelf).
- Evaluación en el simulador UniVTAC mediante el script `scripts/eval.py` del repositorio de código.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícitos.

## Casos de uso

- Inserción de precisión en ensamblaje simulado: la política `insert_hole` puede ejecutar la tarea de insertar una clavija en un agujero aprovechando la retroalimentación táctil para detectar el contacto y corregir la trayectoria, algo crítico cuando la tolerancia visual es insuficiente.
- Conexión de componentes en líneas de montaje simuladas: `insert_tube` permite insertar un tubo en un conector, un escenario representativo de tareas de ensamblaje donde el contacto físico guía la alineación final.
- Manipulación de objetos deformables o ligeros: `lift_bottle` y `lift_can` cubren el levantamiento de botellas y latas, tareas de pick-and-place donde la señal táctil ayuda a confirmar el agarre antes de elevar.
- Extracción de objetos insertados: `pull_out_key` modela la extracción de una llave, una tarea de tracción que requiere detectar la resistencia y ajustar la fuerza aplicada.
- Colocación en estanterías: `put_bottle_in_shelf` aborda la colocación de una botella en una estantería, útil para evaluar el control de posición final y la liberación del objeto.
- Investigación en aprendizaje por refuerzo y VLA: los seis checkpoints sirven como línea base reproducible para comparar políticas con y sin retroalimentación táctil en el benchmark UniVTAC.
- Evaluación de codificadores táctiles: el codificador FTP-1 integrado permite estudiar el impacto de distintas representaciones táctiles en el rendimiento de políticas VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Cada checkpoint de tarea ocupa aproximadamente 12,8 GB en disco en formato JAX/Orbax; el repositorio completo suma 76,6 GB.
- La inferencia se ejecuta en JAX/Orbax, por lo que se recomienda GPU con soporte para JAX (por ejemplo, NVIDIA A100 o H100 para entrenamiento y evaluación a escala; GPUs consumer compatibles con JAX para pruebas puntuales).
- No se especifica en la información disponible la VRAM exacta necesaria para inferencia ni si el modelo cabe en GPUs consumer concretas.
- El despliegue se realiza mediante el repositorio de código de TacForcing y el simulador UniVTAC, con el script `scripts/eval.py`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TacForcing | VLA de tarea única con feedback táctil | no disponible | no disponible | tacforcing-model-terms + Gemma Terms | Hugging Face (88runaway/TacForcing) |
| π0.5 Base (Physical Intelligence) | VLA base | no disponible | no disponible | según términos de Physical Intelligence | Repositorio openpi |
| FTP-1 | Codificador táctil | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre TacForcing y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Políticas de tarea única: cada checkpoint solo resuelve una tarea concreta; no hay un modelo generalista que cubra las seis tareas con un único conjunto de pesos.
- Entrenadas y evaluadas en el simulador UniVTAC; no se documenta validación en robot físico ni transferencia sim-to-real.
- Licencia restrictiva: los pesos derivados de PaliGemma están sujetos a los Gemma Terms of Use, incluida la sección 3.2 y la Gemma Prohibited Use Policy, que son condiciones vinculantes de los términos del checkpoint. Es obligatorio conservar los archivos de licencia al redistribuir.
- Requiere mantener juntos `params/` y `assets/norm_stats.json` para cada tarea; separarlos invalida la política.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Para entrenamiento se requieren descargas separadas de π0.5 Base y FTP-1; los checkpoints publicados ya los incluyen para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/88runaway/TacForcing
- Repositorio de código de TacForcing: referenciado en la model card como "TacForcing code repository" (URL no disponible)
- Simulador UniVTAC: referenciado como `../tacforcing-sim/UniVTAC` (URL no disponible)
- π0.5 Base / openpi: https://github.com/Physical-Intelligence/openpi#base-models
- Gemma Terms of Use: https://gemma.ai/resources/prohibited-use/
- Tokenizador PaliGemma: https://storage.googleapis.com/big_vision/paligemma_tokenizer.model
