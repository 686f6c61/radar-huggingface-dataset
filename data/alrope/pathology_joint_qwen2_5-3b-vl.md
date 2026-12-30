# alrope/pathology_joint_qwen2_5-3b-vl

## Resumen

`alrope/pathology_joint_qwen2_5-3b-vl` es un ajuste fino supervisado (SFT) del modelo vision-lenguaje Qwen2.5-VL-3B-Instruct de Alibaba, especializado en respuesta a preguntas sobre imagenes de patologia (image-text-to-text). Lo desarrolla el usuario alrope y se distribuye en Hugging Face con pesos en safetensors y soporte para transformers y text-generation-inference.

El modelo parte de los 3.754.622.976 parametros del Qwen2.5-VL-3B-Instruct original y se ha entrenado con 1.193.318 ejemplos procedentes de los conjuntos PathGen, PathInstruct y CLOVER durante una epoca (6.216 pasos de optimizador, batch global de 192, perdida media de 1,0438). El entrenamiento uso pesos entrenables en FP32 con autocast BF16 y exporto los pesos finales en BF16.

Es relevante porque cubre un nicho concreto, la interpretacion de imagenes histologicas mediante preguntas en lenguaje natural, sobre una base multimodal ya consolidada. Su licencia Qwen Research restringe el uso a investigacion y evaluacion no comercial, por lo que su interes principal es academico y de prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje de Qwen2.5-VL |
| Parametros totales | 3.754.622.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se distribuyen cuantizaciones; pesos exportados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (other, qwen-research); solo investigacion y evaluacion no comercial |
| Formato de pesos | safetensors (BF16), repo de 15,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL de Qwen, un transformer multimodal que procesa imagenes y texto para tareas de image-text-to-text. La configuracion y el tokenizador fueron reexportados para este checkpoint, y los archivos se cargan mediante `from_pretrained` desde el repositorio `alrope/pathology_joint_qwen2_5-3b-vl`.

El ajuste fino fue supervisado sobre 1.193.318 ejemplos agregados de PathGen, PathInstruct y CLOVER. Se ejecuto una epoca completa en 6.216 pasos de optimizador con batch global de 192, con pesos entrenables en FP32 y autocast BF16; los pesos finales se exportaron en BF16 y la perdida media de entrenamiento fue de 1,0438. La model card no detalla la composicion exacta de cada dataset, el numero de tokens vistos ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion condicionada por imagen y texto orientada a patologia: el modelo responde a preguntas sobre imagenes histologicas.
- Comprension de imagenes y texto de forma conjunta, heredada de Qwen2.5-VL-3B-Instruct.
- Conversacion multiturno en formato multimodal.
- Generacion de texto en lenguaje natural como respuesta a una imagen.
- Capacidades generales del modelo base (razonamiento, codigo, matematicas, tool calling) no estan documentadas explicitamente para este ajuste; la model card no las confirma.

## Casos de uso

- Investigacion academica en patologia computacional: evaluar preguntas y respuestas sobre imagenes histologicas usando los conjuntos PathGen, PathInstruct o CLOVER como referencia.
- Validacion de pipelines de VQA medica: prototipar un asistente que recibe una imagen de tejido y una consulta del patologo en un entorno de investigacion no comercial.
- Comparativa de metodos de ajuste fino en modelos de 3.000 millones de parametros: el checkpoint sirve como referencia frente a la base Qwen2.5-VL-3B-Instruct.
- Desarrollo de demos interactivas: al ser compatible con transformers y text-generation-inference, permite desplegar una interfaz de demostracion con imagenes y texto.
- Estudio de dominio y sesgos en modelos multimodales: analizar como un SFT especifico afecta al comportamiento del modelo base fuera del dominio de patologia.
- Preprocesamiento asistido de conjuntos de datos: generar descripciones o respuestas candidatas a partir de imagenes para revision manual en investigacion.
- Evaluacion de protocolos de entrenamiento en FP32 con autocast BF16: permite reproducir y comparar el esquema de entrenamiento documentado (batch 192, 6.216 pasos, perdida media 1,0438).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 15,0 GB con pesos en BF16 y 3.754.622.976 parametros; en BF16 la inferencia requiere del orden de la carga completa de los pesos mas memoria para activaciones y vision encoder (cifra exacta de VRAM no disponible).
- GPU recomendadas: no disponible, aunque por tamano es adecuado un entorno de una sola GPU de gama alta; no se han publicado configuraciones probadas.
- viabilidad en GPU de consumo: no disponible; el tamano de 3,75 mil millones de parametros es compatible con GPUs de consumo de gama alta con memoria suficiente, pero no se ha verificado.
- Opciones de despliegue: transformers (uso indicado en la model card) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se mencionan GGUF, llama.cpp, Ollama ni cuantizaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alrope/pathology_joint_qwen2_5-3b-vl | 3.754.622.976 | No disponible | Qwen Research (no comercial) | Hugging Face, repo de 15,0 GB |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | No disponible en la informacion | No disponible | Qwen Research | Hugging Face |
| Otras alternativas de VQA en patologia | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License, solo para investigacion y evaluacion no comercial; no autoriza uso comercial.
- Modelo especializado en patologia: su comportamiento fuera de ese dominio no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: de un modelo de 3.750 millones de parametros ajustado por SFT se espera riesgo de respuestas incorrectas en contextos clinicos; no se han publicado evaluaciones independientes.
- No disponible informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- No se distribuyen cuantizaciones ligeras ni versiones GGUF, lo que limita el despliegue en entornos de recursos reducidos.
- El entrenamiento se realizo en una epoca sobre datos agregados de tres conjuntos; no se documentan controles de sobreajuste ni evaluacion fuera de dominio.
- Uso medico: el modelo se publica para investigacion y evaluacion, no como herramienta de diagnostico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alrope/pathology_joint_qwen2_5-3b-vl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia: https://huggingface.co/alrope/pathology_joint_qwen2_5-3b-vl/blob/main/LICENSE
- Atribucion: https://huggingface.co/alrope/pathology_joint_qwen2_5-3b-vl/blob/main/NOTICE
