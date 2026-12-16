# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_ed7b49c1

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_ed7b49c1 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup. Con aproximadamente 4,75 millones de parametros, esta disenado para la generacion de moleculas representadas como cadenas SMILES, un formato textual estandar para codificar estructuras quimicas. El modelo emplea una tokenizacion atomwise, es decir, descompone las moleculas en atomos individuales y sus relaciones, lo que permite un control mas fino sobre la estructura generada.

La relevancia de este checkpoint radica en su enfoque de entrenamiento bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre modelos de distintos anchos. El checkpoint tiene un ancho de modelo (d_model) de 192, inferior al ancho base de 384 usado en el entrenamiento muP, por lo que requiere aplicar un multiplicador de logits de 2 (384/192) durante la inferencia para mantener la temperatura efectiva correcta. Este detalle tecnico es critico para cualquier uso en produccion.

El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a tareas de generacion molecular, un nicho de aplicacion de modelos de lenguaje en quimica computacional y descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con un ancho de modelo (d_model) de 192 y aproximadamente 4,75 millones de parametros totales. El entrenamiento se realizo bajo maximal-update parameterization (muP) con un ancho base de 384, lo que implica que los logits en crudo deben multiplicarse por 384/192 = 2 para obtener la temperatura efectiva correcta durante la inferencia. Esta parametrizacion permite que los hiperparametros de entrenamiento (learning rate, inicializacion, etc.) sean transferibles entre modelos de distinto tamano dentro de la misma familia.

La tokenizacion es atomwise, lo que significa que el modelo procesa las moleculas como secuencias de atomos y sus conexiones, en lugar de tratar cada caracter SMILES de forma independiente. Esto facilita la generacion de estructuras quimicas validas y coherentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializado en quimica: produce cadenas SMILES que representan moleculas.
- Generacion molecular atomwise: descompone y genera estructuras a nivel de atomo, lo que permite mayor control sobre la validez quimica.
- Modelado de lenguaje causal: al estar basado en Qwen3, es un modelo autoregresivo apto para generacion de secuencias.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre capacidades multilingues; el dominio es exclusivamente quimico.
- No se dispone de informacion sobre modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo puede generar cadenas SMILES validas que representen compuestos quimicos, utiles como punto de partida para cribado virtual y evaluacion de propiedades.
- Aumento de datos en quimica computacional: se pueden generar variantes estructurales de moleculas existentes para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico: dado un prefijo SMILES, el modelo puede completar la estructura, permitiendo explorar regiones del espacio quimico no cubiertas por bases de datos existentes.
- Filtrado y priorizacion de compuestos: integrado en pipelines de generacion-filtrado, el modelo produce candidatos que luego se evaluan con modelos de docking o predictores de ADMET.
- Educacion e investigacion en quimica: util para demostrar tecnicas de modelado de lenguaje aplicadas a dominios cientificos y para estudiar el comportamiento de modelos muP en tareas de generacion estructurada.
- Prototipado de pipelines de generacion molecular: al ser un checkpoint pequeno (4,75M parametros), es adecuado para experimentar con tecnicas de decodificacion, muestreo y escalado muP antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,75 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 19 MB para los pesos, mas el overhead de activaciones y cache KV. En la practica, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; incluso CPU es viable para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: transformers (con la funcion load_novomolgen del repositorio del autor para aplicar el escalado muP), text-generation-inference (el modelo tiene tag endpoints_compatible). No se dispone de informacion sobre soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible. Dado el tamano reducido, se espera baja latencia, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia general, existen otros modelos de lenguaje para generacion molecular (como ChemGPT o MolT5), pero no se han proporcionado datos que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- El uso directo con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 2 para d_model = 192) produce logits con temperatura efectiva incorrecta, lo que degrada la calidad de la generacion. Es obligatorio cargar el modelo mediante load_novomolgen o aplicar manualmente el escalado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o validez quimica de las moleculas generadas; en produccion seria necesario validar las estructuras con herramientas de quimica computacional (por ejemplo, RDKit).
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita el diseno de aplicaciones que requieran secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero no se dispone de informacion sobre restricciones adicionales del autor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; se recomienda precaucion antes de usarlo en produccion.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que impide evaluar la cobertura del espacio quimico y posibles sesgos hacia ciertas clases de compuestos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_ed7b49c1
