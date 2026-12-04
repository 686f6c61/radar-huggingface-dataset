# ebueltemeyer/Swift-1.5-Ornith-9B-openvino

## Resumen

Swift-1.5-Ornith-9B-openvino es la exportacion a formato OpenVINO del modelo ukisai/Swift-1.5-Ornith-9B, un modelo multimodal de tipo image-text-to-text de aproximadamente 9.000 millones de parametros construido sobre la familia arquitectonica Qwen 3.5. La conversion la ha realizado el usuario ebueltemeyer mediante optimum-intel, con el objetivo de permitir la inferencia optimizada en hardware Intel (CPU, iGPU y NPU) sin necesidad de GPUs dedicadas. El modelo original procede de un post-entrenamiento sobre el dataset ukisai/Qwen3.8-27B-multi-turn-agent-sft, orientado a conversaciones multi-turno y uso como agente.

La propuesta de valor del modelo reside en su enfoque en eficiencia de tokens y razonamiento ("efficient-thinking", "token-efficient"), segun las etiquetas de la model card. Esto lo hace interesante para despliegues donde el coste por token o la latencia en entornos con recursos limitados son criticos. Al estar exportado a OpenVINO, se puede ejecutar en equipos sin GPU NVIDIA, lo que amplia el espectro de hardware compatible mas alla del ecosistema CUDA habitual.

No obstante, la informacion publicada es muy limitada: la model card solo documenta el proceso de conversion y el codigo de carga, sin detallar composicion del dataset de entrenamiento, numero de tokens, resultados de benchmarks ni lista de idiomas soportados. Se trata, ademas, de un modelo experimental con solo 27 descargas y sin likes en el momento de redactar esta ficha, lo que aconseja tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.5 |
| Parametros totales | Aproximadamente 9.000 millones (por el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion OpenVINO; el repo pesa 10,4 GB en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con exportacion OpenVINO (via optimum-intel) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5, segun la etiqueta `qwen3_5` del repositorio, y es de tipo multimodal image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje. El pipeline declarado en Hugging Face es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y genera texto. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante de atencion lineal o hibrida.

En cuanto al entrenamiento, la model card indica que el modelo base ukisai/Swift-1.5-Ornith-9B fue sometido a un post-entrenamiento (fine-tuning) sobre el dataset ukisai/Qwen3.8-27B-multi-turn-agent-sft, orientado a conversaciones multi-turno y comportamiento de agente. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas "reasoning", "efficient-thinking" y "token-efficient" sugieren un entrenamiento orientado a producir cadenas de razonamiento compactas, pero no se aportan detalles tecnicos sobre como se logra. La conversion a OpenVINO se realizo con optimum-intel a traves del espacio openvino-export de Hugging Face.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el dataset de post-entrenamiento empleado.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite tareas de comprension visual.
- Razonamiento con enfasis en eficiencia de tokens ("efficient-thinking", "token-efficient"), orientado a reducir la longitud de las cadenas de razonamiento.
- Comportamiento de agente y conversacion multi-paso, derivado del dataset de SFT de agentes multi-turno.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue como servicio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Intel sin GPU dedicada: gracias a la exportacion OpenVINO, el modelo puede ejecutarse en CPUs Intel, iGPU o NPU, lo que permite montar un asistente conversacional en equipos de sobremesa o portatiles sin tarjeta grafica NVIDIA.
- Asistente conversacional multi-turno: el post-entrenamiento sobre un dataset de agentes multi-turno lo hace adecuado para dialogos con memoria de contexto en atencion al cliente o asistentes internos, siempre que se valide su calidad real.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer informacion de capturas, formularios o diagramas combinados con instrucciones textuales.
- Prototipado de agentes con razonamiento eficiente: su enfoque en eficiencia de tokens reduce el coste por consulta en pipelines de agentes donde cada paso genera una cadena de razonamiento, util en entornos con presupuesto de tokens ajustado.
- Inferencia en el borde (edge computing): la exportacion OpenVINO y el tamano de aproximadamente 9B lo hacen candidato para despliegues en dispositivos Intel con recursos moderados, como cajas industriales o mini-PCs.
- Evaluacion comparativa de tecnicas de eficiencia: investigadores que estudien tecnicas de razonamiento token-efficient pueden usar este modelo como referencia experimental frente a modelos de razonamiento convencionales.
- Integracion en servicios compatibles con endpoints: la etiqueta `endpoints_compatible` permite servirlo detras de una API compatible con el ecosistema Hugging Face para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 10,4 GB en safetensors; en OpenVINO la huella depende de la precision de exportacion (no documentada). Como referencia, un modelo de aproximadamente 9B en FP16 requiere en torno a 18 GB, en INT8 unos 9-10 GB y en INT4 unos 5-6 GB, aunque estos valores son estimaciones generales y no estan confirmados para esta exportacion concreta.
- GPU recomendadas: al ser una exportacion OpenVINO, el objetivo principal es hardware Intel (CPU, iGPU Arc, NPU). Tambien puede ejecutarse en GPUs NVIDIA mediante el runtime de OpenVINO, pero no es su via optimizada.
- Compatibilidad con GPU de consumo: si, en principio cabe en GPUs de consumo con 8-16 GB si se usa cuantizacion INT8 o INT4, aunque no se documenta el soporte exacto.
- Opciones de despliegue: optimum-intel con `OVModelForVisualCausalLM` (metodo documentado en la model card); tambien es posible servir el modelo original con vLLM, llama.cpp o TGI, pero no la version OpenVINO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-openvino | ~9B | no disponible | image-text-to-text | Apache 2.0 | Exportacion OpenVINO, experimental, sin benchmarks publicados |
| Qwen2.5-VL-7B | ~7B | 128K (segun model card publica) | image-text-to-text | Apache 2.0 | Referencia consolidada de la familia Qwen con benchmarks publicados |
| Llama 3.2 11B Vision | ~11B | 128K (segun model card publica) | image-text-to-text | Llama 3.2 Community License | Ampliamente adoptado, con restricciones de licencia para uso comercial a gran escala |

La comparacion con alternativas consolidadas es limitada porque no se dispone de datos de rendimiento del modelo evaluado. Los datos de contexto y parametros de los modelos alternativos provienen de sus model cards publicas y pueden variar; conviene verificarlos antes de tomar decisiones.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental", con solo 27 descargas y sin validacion comunitaria, por lo que su calidad no esta contrastada.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, lo que impide valorar su rendimiento real frente a alternativas.
- Idiomas no documentados: se desconoce que idiomas soporta y con que calidad, lo que desaconseja su uso en produccion multilingue sin evaluacion previa.
- Riesgo de alucinacion: al ser un modelo de lenguaje generativo sin datos de evaluacion, el riesgo de alucinacion no esta cuantificado.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Restricciones de licencia: la licencia es Apache 2.0, permisiva para uso comercial, pero se recomienda revisar el fichero LICENSE del modelo base para confirmar condiciones.
- Dependencia de OpenVINO: la exportacion esta ligada al runtime de Intel; para otros entornos conviene usar el modelo base original.
- Contexto desconocido: al no documentarse la longitud de contexto, no se puede garantizar el manejo de conversaciones o documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebueltemeyer/Swift-1.5-Ornith-9B-openvino
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
- Dataset de post-entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Repositorio optimum-intel: https://github.com/huggingface/optimum-intel
- Espacio de exportacion OpenVINO: https://huggingface.co/spaces/echarlaix/openvino-export
