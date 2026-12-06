# KingsonHO/Qwen4-35B-A3B-w4a8

## Resumen

Qwen4-35B-A3B-w4a8 es una cuantizacion del modelo Qwen4-35B-A3B, desarrollada por el usuario KingsonHO y publicada en Hugging Face. Se trata de una version con pesos cuantizados en formato w4a8 (pesos de 4 bits, activaciones de 8 bits) generada mediante la herramienta msmodelslim, orientada a la inferencia eficiente en hardware NPU. El modelo base es un Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura "35B-A3B".

La relevancia de esta publicacion radica en que reduce el peso del repositorio a 48,9 GB frente a los pesos en punto flotante del modelo original, lo que facilita el despliegue en entornos con memoria limitada. La model card reporta una precision del 86,4 % en GPQA frente al 86,9 % del modelo oficial, lo que sugiere una degradacion minima por la cuantizacion.

No obstante, la informacion disponible es muy limitada: no se detallan los idiomas soportados, la longitud de contexto, ni los datos de entrenamiento del modelo base. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales, aunque no se especifican mas detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a8 (pesos 4 bits, activaciones 8 bits); expertos en w4a8, atencion w8a8, salida en punto flotante, embeddings int8 (segun nombre del config) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 48,9 GB; generado con msmodelslim) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. El pipeline declarado es image-text-to-text, lo que apunta a capacidades multimodales (vision y texto), aunque la informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

Esta version concreta es una cuantizacion post-entrenamiento generada con msmodelslim sobre hardware NPU. El script de cuantizacion utiliza el config `qwen4_w4a8_experts_qsa_w8a8_o_fp_ple_int8.yaml`, que aplica cuantizacion w4a8 a los expertos, w8a8 a la atencion, mantiene la salida en punto flotante y cuantiza los embeddings a int8. No se trata de un modelo reentrenado, sino de una conversion de los pesos originales.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text, segun el pipeline declarado en la model card.
- Razonamiento cientifico y de dominio experto, evidenciado por el resultado en GPQA (86,4 %).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, pero plausibles dado el perfil del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo obtiene un 86,4 % en GPQA, por lo que es adecuado para responder preguntas de nivel experto en fisica, quimica y biologia en entornos de investigacion, con la ventaja de un coste de inferencia reducido gracias a sus 3B parametros activos.
- Despliegue en hardware NPU con memoria limitada: la cuantizacion w4a8 y el tamano de 48,9 GB permiten ejecutar el modelo en aceleradores con menos memoria que la requerida por los pesos en punto flotante, lo que facilita su integracion en infraestructura existente basada en NPU.
- Analisis de documentos con imagenes: dado el pipeline image-text-to-text, puede emplearse para extraer y razonar sobre informacion contenida en capturas, diagramas o documentos escaneados.
- Servicio de inferencia de bajo coste por token: al activar solo 3B parametros por token, el modelo ofrece un throughput alto en relacion con su tamano total, adecuado para APIs de generacion de texto con alta concurrencia.
- Prototipado de asistentes tecnicos: la combinacion de razonamiento experto y cuantizacion ligera permite iterar rapidamente en entornos de desarrollo con recursos acotados.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia para medir la degradacion de precision de la estrategia w4a8 frente al modelo original en tareas de razonamiento.

## Benchmarks y rendimiento

| Modelo | Dataset | Precision (%) | Precision oficial (%) |
|---|---|---:|---:|
| Qwen4-35B-A3B-w4a8 | GPQA | 86,4 | 86,9 |

La model card advierte que la precision presenta fluctuaciones y recomienda realizar multiples pruebas. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 48,9 GB, por lo que se requiere al menos esa cantidad de memoria en el acelerador, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; la cuantizacion se genero especificamente para dispositivo NPU.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 48,9 GB no cabe en GPUs consumer de 24 GB (RTX 4090) sin tecnicas adicionales de offloading; seria necesaria una GPU profesional con 48 GB o mas (A6000, A100 80 GB, H100).
- Opciones de despliegue: no disponible. El flujo documentado emplea msmodelslim sobre NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-w4a8 | 35B | 3B | no disponible | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | apache-2.0 | ModelScope |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar el rendimiento con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion de precision: 86,4 % frente a 86,9 % en GPQA, con fluctuaciones que el autor recomienda mitigar repitiendo las pruebas.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion por parte de la comunidad.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El flujo de cuantizacion esta orientado a NPU; su comportamiento en GPU no esta documentado y podria requerir conversion adicional de formatos.
- No se detalla el formato de pesos, lo que complica la integracion con runtimes de inferencia estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KingsonHO/Qwen4-35B-A3B-w4a8
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
