# mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion estatica en formato GGUF del modelo Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, publicado por el usuario mradermacher. Se trata de un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE), con aproximadamente 56.400 millones de parametros totales y unos 35.000 millones activos por token segun la nomenclatura del nombre (35B-A3B). El modelo base fue publicado por mr-andrey-isachenko y este repositorio ofrece los pesos ya convertidos a GGUF para su uso en llama.cpp y entornos compatibles.

El nombre del modelo sugiere un proceso de ajuste orientado a eliminar comportamientos de rechazo o filtros de alineacion ("abliterated") y a reducir respuestas excesivamente formateadas o vacias ("unslop"), lo que lo situa en la categoria de modelos conversacionales con alineacion modificada. No obstante, la model card del repositorio GGUF no documenta detalles sobre el dataset de entrenamiento, el proceso de ajuste ni las capacidades finales, por lo que buena parte de las especificaciones tecnicas deben considerarse no disponibles.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 7 de diciembre de 2026 y ocupa 36,7 GB. Incluye las cuantizaciones x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS, lo que permite desplegarlo en un rango amplio de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun nomenclatura del nombre (35B-A3B) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 35.000 millones, segun el sufijo "35B" del nombre (dato no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo sigue una arquitectura Mixture of Experts con aproximadamente 56.400 millones de parametros totales y un nombre que sugiere unos 35.000 millones activos por token. No se detalla el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el tipo de atencion (completa, lineal o hibrida). El repositorio GGUF no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El sufijo "Abliterated-Unslop-v3" apunta a un ajuste fino sobre el modelo base orientado a modificar la alineacion conversacional: "abliterated" suele referirse a la eliminacion de la direccion de rechazo en el espacio de activaciones, y "unslop" a la reduccion de respuestas con formato excesivo o plantillas repetitivas. No obstante, estos extremos no estan documentados en la informacion proporcionada y deben tratarse como inferencias a partir del nombre, no como hechos verificados. La model card solo lista metadatos de la conversion a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf) sin detalles adicionales.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; no se menciona ningun modulo multimodal.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ofrecerse en cuantizaciones desde Q2_K hasta Q8_0, el modelo puede ejecutarse en llama.cpp sobre hardware de gama alta de consumo, lo que permite experimentar con un MoE de gran tamano sin infraestructura de centro de datos.
- Prototipado de asistentes conversacionales: el tag "conversational" y el ajuste "unslop" sugieren un uso orientado a dialogos, adecuado para probar interfaces de chat en local antes de escalar a produccion.
- Evaluacion de modelos con alineacion modificada: investigadores interesados en estudiar el efecto de tecnicas de abliteration pueden comparar este modelo con su base Qwen4 original en tareas de rechazo y formato.
- Fine-tuning posterior sobre GGUF o safetensors: el modelo base en safetensors permite ajustes adicionales con LoRA, mientras que las cuantizaciones GGUF sirven para validar el comportamiento tras el ajuste.
- Servicio de inferencia con endpoints compatibles: el tag "endpoints_compatible" indica que puede desplegarse detras de APIs compatibles con el formato de Hugging Face, util para entornos de prueba internos.
- Investigacion sobre eficiencia de MoE: con 56.400 millones de parametros totales y aproximadamente 35.000 millones activos, permite medir el equilibrio entre calidad y coste computacional en comparacion con modelos densos de tamano similar.
- Generacion de texto en lote sin conexion: el formato GGUF facilita ejecutar el modelo en entornos aislados o sin acceso a la nube, por ejemplo para procesamiento de documentos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-22 GB para Q4_K_M (36,7 GB de repo total, pero cada cuantizacion ocupa una fraccion); en torno a 12-14 GB para Q2_K; alrededor de 36-40 GB para Q8_0; y aproximadamente 70 GB para x-f16.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes; para Q8_0 se recomienda A100 40 GB o H100; para x-f16, A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M en GPUs con 12-24 GB de VRAM; las cuantizaciones Q5 y superiores requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; tambien es posible usar vLLM o TGI con el modelo base en safetensors, aunque no se documenta soporte especifico para esta arquitectura MoE.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con unos 35.000 millones de parametros activos, el coste por token es inferior al de un modelo denso de 56.400 millones, pero no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 56.376.690.560 | ~35.000 millones (segun nombre) | no disponible | no disponible | GGUF |
| Qwen4-35B-A3B (base, referencia) | no disponible | no disponible | no disponible | no disponible | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables sobre el modelo base Qwen4-35B-A3B ni sobre alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Alineacion modificada: el sufijo "Abliterated" sugiere que se han reducido los mecanismos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o danino sin filtros.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion; al tratarse de un ajuste fino no documentado, el riesgo puede diferir del modelo base.
- Idiomas no especificados: se desconoce el soporte multilingue real y la calidad en castellano.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar casos de uso con documentos largos.
- Sin benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que la calidad del modelo no puede contrastarse objetivamente.
- Repositorio sin traccion: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; conviene tratarlo como experimental.
- Cuantizaciones bajas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y codigo.
- Procedencia del ajuste: el proceso "Abliterated-Unslop-v3" no esta documentado, por lo que se desconoce que datos se usaron y si introducen sesgos adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
