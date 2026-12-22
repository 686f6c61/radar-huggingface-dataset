# KingsonHO/Qwen4-35B-A3B-w4a8-mtp

## Resumen

Qwen4-35B-A3B-w4a8-mtp es una version cuantizada del modelo Qwen4-35B-A3B, publicada por el usuario KingsonHO en Hugging Face. Se trata de una cuantizacion W4A8 (pesos de 4 bits, activaciones de 8 bits) generada con la herramienta msModelSlim 26.1.0 de Ascend, orientada a la ejecucion eficiente en aceleradores NPU y en entornos con memoria limitada. El sufijo "mtp" del nombre sugiere soporte experimental de multi-token prediction, aunque la model card no lo detalla.

El modelo base es un MoE (mixture of experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos, segun la nomenclatura "35B-A3B". La model card original apunta a tareas de image-text-to-text, lo que indica capacidades multimodales de vision y lenguaje. La cuantizacion reduce el peso del repositorio a 46,7 GB, lo que facilita su despliegue frente a los pesos en precision completa.

Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano en hardware con menos memoria, manteniendo una precision declarada cercana a la del modelo original en GPQA (87,4 % frente a 86,9 % oficial). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 46,7 GB; cuantizacion generada con msModelSlim) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. La model card indica la tarea image-text-to-text, por lo que integra un codificador de vision junto al modelo de lenguaje.

La version publicada por KingsonHO es una cuantizacion W4A8 obtenida con msModelSlim 26.1.0 (commit de referencia 79ff8c1f1f43ffd0b5ba3bae21262bd397528a2d). El proceso se ejecuta en dispositivo NPU con el tipo de modelo Qwen3.8-Flash-Next y un fichero de configuracion W4A8 INT. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "mtp" sugiere decodificacion con multi-token prediction, pero no hay documentacion tecnica que lo confirme.

## Capacidades

- Generacion de texto y razonamiento, con resultados declarados en GPQA del 87,4 %.
- Capacidades multimodales de vision y lenguaje (tarea image-text-to-text).
- Procesamiento de imagenes junto a texto en la misma peticion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Decodificacion con multi-token prediction (mtp): indicado solo por el nombre del modelo, sin documentacion.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto a una pregunta en texto y devolver una respuesta razonada, gracias a su tarea image-text-to-text.
- Asistente de soporte tecnico con imagenes: un usuario envia una captura de error y el modelo identifica el problema y propone pasos de resolucion, combinando vision y generacion de texto.
- Despliegue en hardware NPU Ascend: al estar cuantizado con msModelSlim y pensado para dispositivo npu, es adecuado para entornos con aceleradores Ascend donde se busca reducir huella de memoria.
- Inferencia en servidores con VRAM limitada: la cuantizacion W4A8 reduce el peso a 46,7 GB, permitiendo servir el modelo en GPUs de 48 GB o superiores con menos presion de memoria que los pesos en precision completa.
- Evaluacion de razonamiento cientifico: con un 87,4 % en GPQA, puede emplearse en tareas de pregunta-respuesta de nivel experto en ciencia como componente de un pipeline de evaluacion.
- Prototipado de aplicaciones multimodales: desarrolladores que necesitan probar flujos de vision-lenguaje pueden usar esta version cuantizada para iterar con menor coste de infraestructura antes de pasar a pesos completos.
- Generacion de codigo y matematicas: no hay evidencia en la informacion disponible que confirme estas capacidades de forma especifica.

## Benchmarks y rendimiento

| Modelo | Dataset | Precision (%) | Precision oficial (%) |
|---|---|---|---|
| Qwen4-35B-A3B-w4a8-mtp | GPQA | 87,4 | 86,9 |

La model card advierte de que la precision presenta fluctuaciones y recomienda repetir las pruebas varias veces. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,7 GB en pesos W4A8; se necesita al menos esa cantidad de memoria mas el espacio para el contexto y las activaciones, por lo que se recomienda un entorno de 48 GB o mas.
- GPU recomendadas: no disponible de forma especifica; por tamano, encaja en A100 80 GB, H100 80 GB o GPUs de 48 GB como A6000 o L40S.
- Cabe en GPU de consumo: no de forma holgada; las RTX 4090 (24 GB) no tienen memoria suficiente para los 46,7 GB de pesos.
- Opciones de despliegue: el flujo documentado usa msModelSlim sobre dispositivo NPU (Ascend). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato cuantizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-w4a8-mtp (este) | 35B totales / 3B activos | no disponible | GPQA 87,4 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | GPQA 86,9 % oficial | Apache 2.0 | ModelScope |
| Alternativas de mismo tamano MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre otros modelos comparables en la informacion proporcionada para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- La model card califica el soporte como "experimental" (实验性支持), por lo que no debe asumirse estabilidad para produccion sin validacion propia.
- La precision en GPQA presenta fluctuaciones segun el propio autor, que recomienda repetir las pruebas.
- El proceso de cuantizacion W4A8 puede degradar tareas distintas de GPQA; no hay evaluaciones publicadas para codigo, matematicas ni vision.
- El despliegue documentado depende de msModelSlim y de hardware NPU Ascend; el soporte en GPUs u otros runtimes no esta confirmado.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad multilingue o para contextos largos.
- Riesgo de alucinacion: no hay datos especificos; aplican las advertencias habituales de los modelos generativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingsonHO/Qwen4-35B-A3B-w4a8-mtp
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion msModelSlim: https://gitcode.com/Ascend/msmodelslim
- Commit de referencia de msModelSlim: https://gitcode.com/Ascend/msmodelslim/commit/79ff8c1f1f43ffd0b5ba3bae21262bd397528a2d
