# EvilScript/Qwen3.6-27B-taboo-smile

## Resumen

EvilScript/Qwen3.6-27B-taboo-smile es un repositorio de pesos alojado en Hugging Face por el usuario EvilScript. Por el identificador se deduce que se trata de un modelo derivado de la familia Qwen3, con aproximadamente 27.000 millones de parametros, y el tag "unsloth" sugiere que el ajuste se realizo con la libreria Unsloth, especializada en fine-tuning eficiente de modelos de lenguaje. El sufijo "taboo-smile" indica un ajuste fino con un proposito especifico que el autor no documenta.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos de descripcion, entrenamiento, evaluacion y uso previsto figuran como "More Information Needed". No se declara licencia, idiomas, pipeline ni procedencia del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27B parametros en precision completa o bf16 (que requeriria decenas de GB), por lo que es probable que contenga solo una parte de los pesos, un adaptador o una cuantizacion parcial.

En consecuencia, esta ficha solo puede describir con rigor lo que consta en los metadatos del repositorio. Cualquier dato sobre arquitectura interna, datos de entrenamiento, rendimiento o capacidades reales debe considerarse no disponible y requeriria inspeccion directa de los ficheros de pesos y de la configuracion del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer derivado de Qwen3, por el identificador) |
| Parametros totales | no disponible (el identificador sugiere 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del repositorio); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura en la model card. El identificador "Qwen3.6-27B" apunta a un modelo de la familia Qwen3 con unos 27.000 millones de parametros, y el tag "unsloth" indica que el ajuste se llevo a cabo con Unsloth, una libreria de fine-tuning con LoRA/QLoRA optimizada para GPU de consumo. No se especifica si el resultado es un modelo fusionado completo o un adaptador, ni el dataset, el numero de tokens de entrenamiento, la presencia de RLHF/DPO o cualquier innovacion tecnica.

El tamano del repositorio (0,5 GB) es incompatible con un checkpoint completo de 27B en bf16 (que rondaria los 54 GB) o incluso en cuantizacion de 4 bits (unos 14-16 GB). Esto sugiere que el repositorio puede contener unicamente los ficheros de configuracion, un adaptador LoRA, un subconjunto de shards o una carga incompleta. Sin acceso a los ficheros no es posible confirmarlo.

## Capacidades

- Generacion de texto: no verificable con la informacion disponible; se presume heredada del modelo base Qwen3, pero no consta documentacion.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

No es posible recomendar casos de uso concretos con garantias, dado que no hay documentacion sobre el modelo, su licencia ni su calidad. A modo orientativo, y solo si se verifica previamente el contenido del repositorio y la licencia del modelo base:

- Experimentacion e investigacion: evaluar el efecto del ajuste "taboo-smile" sobre el modelo base Qwen3 en tareas controladas de laboratorio, comparando respuestas antes y despues del fine-tuning.
- Fine-tuning posterior: si el repositorio contiene un adaptador LoRA, podria servir como punto de partida para ajustes adicionales con Unsloth sobre el mismo modelo base.
- Pruebas de robustez y seguridad: analizar como un ajuste fino no documentado altera el comportamiento del modelo en temas sensibles, como parte de un estudio de alineamiento.
- Reproducibilidad de pipelines Unsloth: usar el repositorio como ejemplo de configuracion de entrenamiento con Unsloth, siempre que se publiquen los hiperparametros.
- Despliegue interno de bajo riesgo: solo tras verificar licencia, integridad de pesos y comportamiento, en entornos de prueba no productivos.
- Benchmarking comparativo: medir diferencias frente al Qwen3 original en tareas estandar, si se dispone de los pesos completos.

En ningun caso deberia desplegarse en produccion sin una auditoria previa de licencia, sesgos y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia teorica para un modelo de 27B: en bf16 requeriria del orden de 54 GB solo para pesos; en cuantizacion de 4 bits, alrededor de 14-16 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: no disponible. Para 27B en bf16 harian falta GPU de 80 GB (A100, H100) o configuraciones multi-GPU; en 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090, sujeto a verificacion.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (0,5 GB) impide saber si los pesos estan completos.
- Opciones de despliegue: no disponible; el tag indica compatibilidad con transformers y con endpoints_compatible, por lo que en principio podria servirse con TGI o vLLM si los pesos son validos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-smile | no disponible (presumiblemente 27B) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3 (familia oficial) | variable (incluye variantes ~30B) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Modelos de ~27-32B de otras familias | ~27-32B | no disponible | variable | Hugging Face |

La comparacion cuantitativa no es posible: no hay datos de rendimiento del modelo evaluado ni confirmacion de que los pesos esten completos.

## Limitaciones y advertencias

- Model card autogenerada sin informacion: no hay datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; debe verificarse la licencia del modelo base Qwen3 y la del ajuste.
- Tamano del repositorio (0,5 GB) inconsistente con un modelo de 27B completo: riesgo alto de pesos incompletos, adaptador suelto o cuantizacion parcial.
- Sin benchmarks ni evaluacion: riesgo de alucinacion, sesgos y comportamientos no caracterizados, especialmente dado el nombre "taboo-smile", que sugiere un ajuste orientado a temas sensibles.
- Idiomas no declarados: no puede garantizarse soporte multilingue.
- Sin trazabilidad del autor ni repositorio o paper de referencia: dificil auditar procedencia y reproducibilidad.
- 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- No apto para produccion sin auditoria previa de pesos, licencia y comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-smile
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Unsloth (libreria de fine-tuning referenciada por el tag): https://github.com/unslothai/unsloth
