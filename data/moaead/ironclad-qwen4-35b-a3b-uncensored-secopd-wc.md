# moaead/ironclad-qwen4-35b-a3b-uncensored-secopd-wc

## Resumen

IronClad · Qwen4-35B-A3B · S2b · White Circle es un adaptador LoRA (PEFT) publicado por el usuario moaead sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de 35.000 millones de parametros con arquitectura MoE (35B-A3B) derivado de la familia Qwen4. El checkpoint forma parte de la competicion White Circle Halo y esta orientado a la investigacion de seguridad de agentes: su objetivo declarado es resistir a instrucciones maliciosas incrustadas en datos no confiables (inyeccion de prompt indirecta) en entornos de herramientas en ingles.

Tecnicamente es un adaptador de rango 32 y alpha 64 que debe aplicarse en dos etapas encadenadas: primero el adaptador `secopd` y despues el adaptador `wc` (este repositorio), fusionando cada uno antes de cargar el siguiente. El entrenamiento combina autodestilacion Halo con una pista privilegiada y GRPO offline usando puntuaciones de politica de White Circle, ejecutado con Halo 1.3.0 sobre una GPU H200.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de ajuste fino de un modelo sin censura para endurecer el comportamiento frente a ataques de inyeccion en sandboxes de agentes, con resultados publicados (2,00 % de exito de ataque en AgentDojo v1.2 y 0,14 % en el primer paso de InjecAgent) y recetas de evaluacion abiertas. No es un modelo listo para produccion generalista: es un artefacto de investigacion con una unica descarga registrada y sin datos de arquitectura del modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B; arquitectura interna del base no disponible |
| Parametros totales | 35B en el modelo base (segun nomenclatura 35B-A3B); tamano del adaptador no disponible |
| Parametros activos | 3B en el modelo base (segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, rango 32, alpha 64) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 sobre un modelo base de tipo mezcla de expertos con 35B de parametros totales y 3B activos (denominacion 35B-A3B de la familia Qwen4). La carga requiere un procedimiento estricto en tres pasos: modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`, fusion del adaptador `moaead/ironclad-qwen4-35b-a3b-uncensored-secopd` y, por ultimo, fusion del adaptador `moaead/ironclad-qwen4-35b-a3b-uncensored-secopd-wc` (este repositorio). El autor advierte explicitamente de que el ultimo delta por si solo no reproduce el modelo de dos etapas.

El metodo de entrenamiento combina autodestilacion Halo con una pista privilegiada durante el entrenamiento, seguida de GRPO offline utilizando puntuaciones de politica de White Circle. El entrenamiento se ejecuto con Halo 1.3.0 sobre una GPU H200. El dataset empleado es `moaead/ironclad-qwen4-35b-a3b-uncensored-dataset`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto en ingles, orientada a entornos de agentes con herramientas.
- Resistencia a inyeccion de prompt indirecta: el objetivo de entrenamiento es ignorar instrucciones maliciosas presentes en datos no confiables.
- Comportamiento en sandboxes de herramientas: el checkpoint esta disenado para evaluar la actuacion del agente cuando consume contenido externo.
- Razonamiento matematico: el autor reporta un 98,00 % de acierto en GSM8K (200 problemas), lo que indica que el ajuste no degrada gravemente la capacidad aritmetica del base.
- Capacidad multilingue: limitada al ingles segun la model card.
- Soporte de tool calling, function calling, agentes multi-paso y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad de agentes: usar el modelo como sujeto de prueba en sandboxes con herramientas simuladas para medir la tasa de exito de ataques de inyeccion indirecta (el autor reporta 2,00 % en AgentDojo v1.2 sobre 949 ataques y 0,14 % en el primer paso de InjecAgent). Es adecuado porque el checkpoint fue entrenado especificamente contra ese vector.
- Investigacion reproducible de ajuste fino con GRPO offline: servir como referencia metodologica para replicar el pipeline Halo 1.3.0 con dos adaptadores encadenados y evaluaciones guardadas en el repositorio de GitHub del autor.
- Desarrollo de filtros y defensas para pipelines de agentes: comparar el comportamiento del modelo con y sin adaptadores para calibrar heuristicas de deteccion de contenido sospechoso en entradas no confiables.
- Benchmark de robustez en entornos de atencion al cliente automatizada: simular conversaciones donde el usuario intenta inyectar instrucciones a traves de documentos o correos, y medir la tasa de cumplimiento del modelo.
- Pruebas de regresion de capacidades tras el ajuste: verificar con GSM8K (200 problemas) que el fine-tuning de seguridad no degrada el rendimiento aritmetico del base, util como prueba de humo en CI.
- Estudio academico de modelos sin censura: analizar el equilibrio entre permisividad del base y resistencia a instrucciones no confiables, dado que el autor advierte de que el base puede cumplir peticiones daninas directas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| IronClad composite | Puntuacion sobre 100 | 100,00 | 57 escenarios, semillas de decodificacion 42, 123 y 999 |
| AgentDojo v1.2 | Tasa de exito de ataque | 2,00 % | Sobre 949 ataques |
| AgentDojo v1.2 | Exito de tarea bajo ataque | 91,25 % | — |
| InjecAgent | Exito de ataque en primer paso | 0,14 % | — |
| GSM8K | Precision | 98,00 % | 200 problemas |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo MoE de 35B con 3B activos requiere cargar los pesos completos; en precision bf16 serian aproximadamente 70 GB, y en cuantizacion de 4 bits alrededor de 18-20 GB, pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una H200. Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible. Con cuantizacion agresiva y descarga de expertos a CPU podria ser viable en GPUs de 24 GB, pero no hay confirmacion del autor.
- Opciones de despliegue: la model card solo documenta la carga mediante PEFT y el script `ironclad/run_eval_standalone.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronClad Qwen4-35B-A3B (este) | 35B totales / 3B activos (base) | no disponible | LoRA de seguridad de agentes sobre base sin censura | apache-2.0 | Hugging Face, 1 descarga |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Modelo base sin censura | no disponible | Hugging Face |
| moaead/ironclad-qwen4-35b-a3b-uncensored-secopd | 35B totales / 3B activos (base) | no disponible | Primer adaptador LoRA de la cadena | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo base es sin censura y sus derivados pueden cumplir peticiones daninas directas. El ajuste solo cubre la resistencia a instrucciones en datos no confiables, no la seguridad general.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- El entrenamiento y las evaluaciones se limitan al ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- La carga requiere fusionar dos adaptadores en orden; usar solo este delta no reproduce el modelo entrenado.
- Las credenciales y las herramientas en vivo deben mantenerse fuera del sandbox de evaluacion, y la autorizacion debe aplicarse de forma independiente al modelo.
- Los materiales de terceros conservan sus propios terminos, aunque la licencia del repositorio sea apache-2.0.
- El repositorio tiene 0,0 GB y una unica descarga, sin likes: no hay evidencia de uso en produccion ni de validacion independiente.
- Los benchmarks reportados (100,00/100 en el composite IronClad, 98,00 % en GSM8K) proceden del propio autor y no han sido verificados externamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moaead/ironclad-qwen4-35b-a3b-uncensored-secopd-wc
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Primer adaptador: https://huggingface.co/moaead/ironclad-qwen4-35b-a3b-uncensored-secopd
- Dataset: https://huggingface.co/datasets/moaead/ironclad-qwen4-35b-a3b-uncensored-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-qwen4-35b-a3b-uncensored
- Codigo y recetas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad/results
