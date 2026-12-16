# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_a0e4da37

## Resumen

NovoMolGen_qwen3_32m_selfies_atomwise_a0e4da37 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con aproximadamente 33,7 millones de parametros, disenado especificamente para la generacion de moleculas representadas en formato SELFIES (una representacion textual de moleculas que garantiza validez sintactica).

El modelo emplea una tokenizacion "atomwise" y se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`. Esta tecnica permite transferir hiperparametros entre anchuras de modelo, lo que facilita el escalado y la reutilizacion de configuraciones de entrenamiento. El checkpoint concreto tiene `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1.

Su relevancia radica en que ofrece un modelo ligero (0,1 GB de repositorio) para generacion molecular en entornos con recursos limitados, util como base para fine-tuning en tareas de diseno de farmacos, cribado virtual o exploracion de espacio quimico. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 33.715.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Con 33,7 millones de parametros y `d_model = 384`, es un modelo de escala pequena orientado a generacion de secuencias SELFIES. La tokenizacion es "atomwise", lo que implica que los tokens corresponden a atomos o fragmentos atomicos en lugar de subpalabras de lenguaje natural.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con anchura base 384. Bajo muP, la lectura de logits debe escalarse por `logit_mult = 384 / d_model`; para este checkpoint concreto el factor es 1, pero la model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva seria incorrecta. Se recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de contexto textual o condicionado.
- Generacion de texto de dominio quimico (representaciones moleculares).
- Modelo base para fine-tuning en tareas de diseno molecular y cribado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (modelo de dominio especifico, no de lenguaje natural).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear secuencias SELFIES validas que se convierten a estructuras moleculares para evaluar propiedades farmacocineticas, aprovechando su tokenizacion atomwise y su ligereza para generar miles de candidatos en GPU consumer.
- Fine-tuning para diseno de farmacos: al ser un checkpoint base preentrenado bajo muP, permite ajustar hiperparametros de forma consistente al escalar la anchura y adaptarse a objetivos quimicos concretos (por ejemplo, inhibidores de una diana).
- Exploracion de espacio quimico en investigacion: su tamano reducido (33,7 M de parametros, 0,1 GB) facilita ejecutar experimentos de generacion condicionada en entornos academicos con recursos limitados.
- Generacion condicionada por propiedades: partiendo de prompts que describen propiedades deseadas, el modelo puede producir moleculas candidatas para validacion posterior con software de quimica computacional (RDKit, etc.).
- Prototipado de pipelines de generacion molecular: integrable en flujos de trabajo de transformers con text-generation-inference y endpoints compatibles, util para validar ideas antes de escalar a modelos mayores.
- Base para modelos especializados en SELFIES: sirve como punto de partida para fine-tuning en tareas como generacion de moleculas con restricciones de valencia o scaffolds especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,7 M de parametros en fp32 ocupan aproximadamente 135 MB; en fp16, unos 67 MB), mas el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_atomwise_a0e4da37 | 33,7 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); hacerlo produce temperaturas efectivas incorrectas en anchuras distintas de 384. Para este checkpoint el factor es 1, pero la carga debe hacerse via `load_novomolgen` para garantizar el hook.
- Al ser un modelo de dominio quimico, no es adecuado para tareas de lenguaje natural general.
- No se documentan sesgos conocidos ni tasas de alucinacion; en generacion molecular, la validez sintactica de SELFIES no garantiza viabilidad quimica ni propiedades deseadas, por lo que se requiere validacion posterior.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero se recomienda revisar los terminos completos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documenta soporte de cuantizacion ni de motores de inferencia alternativos (llama.cpp, vLLM, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_a0e4da37
