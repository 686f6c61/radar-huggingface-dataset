# allakrie/gemma4-26b-vesper-merged-16bit

## Resumen

`allakrie/gemma4-26b-vesper-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 26B A4B de Google, publicado por el usuario allakrie en Hugging Face. El modelo parte del checkpoint cuantizado y luego des-cuantizado de Unsloth (`unsloth/gemma-4-26B-A4B-it-qat-q4_0-unquantized`), que a su vez deriva de la version instruct con cuantizacion consciente del entrenamiento (QAT) de Gemma 4. Se distribuye como pesos de 16 bits en formato transformers, lo que sugiere un proceso de fusion (merge) de adaptadores entrenados con Unsloth y TRL.

La relevancia del modelo es limitada: se trata de un finetune comunitario sin documentacion tecnica detallada, sin resultados de benchmarks publicados y con cero descargas en el momento de redactar esta ficha. La model card es practicamente una plantilla generada automaticamente por Unsloth, sin informacion sobre el dataset de entrenamiento, los hiperparametros ni los objetivos del ajuste. El nombre "vesper" sugiere un uso o personaje concreto, pero no se documenta.

La arquitectura subyacente es la de Gemma 4 26B A4B: un modelo Mixture of Experts (MoE) con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token (de ahi "A4B"). La informacion disponible no permite confirmar la longitud de contexto, los idiomas soportados mas alla del ingles ni las capacidades exactas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 26B A4B |
| Parametros totales | ~26 mil millones (segun nomenclatura del modelo base) |
| Parametros activos | ~4 mil millones (segun nomenclatura "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 16 bits; el base es QAT q4_0; no se documentan otras variantes |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 26B A4B, con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token. El checkpoint de partida es la version instruct con QAT (quantization-aware training) en q4_0, posteriormente des-cuantizada por Unsloth para permitir el ajuste fino en precision completa. El resultado publicado es un merge en 16 bits.

El proceso de ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni los hiperparametros utilizados. Tampoco se detalla la innovacion tecnica del entrenamiento mas alla de la mencion a Unsloth, que permite entrenar aproximadamente 2 veces mas rapido mediante kernels optimizados y gestion de memoria.

## Capacidades

- Generacion de texto en ingles, heredada del modelo instruct base Gemma 4.
- Razonamiento y respuesta a instrucciones, presumiblemente conservados del checkpoint instruct original, aunque no se documenta el efecto del finetune.
- Capacidades de codigo y matematicas: no confirmadas para este finetune concreto; el modelo base Gemma 4 las soporta, pero el ajuste puede haberlas alterado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion e investigacion sobre finetunes comunitarios: util para estudiar como un ajuste con Unsloth sobre un checkpoint QAT des-cuantizado afecta al comportamiento del modelo base, comparando salidas antes y despues del merge.
- Generacion de texto en ingles en entornos de prototipado: adecuado para pruebas de concepto donde se prioriza disponibilidad de pesos en 16 bits frente a benchmarks formales.
- Base para nuevos ajustes finos: al estar en 16 bits y en formato transformers, sirve como punto de partida para LoRA o QLoRA con Unsloth u otras herramientas.
- Evaluacion comparativa de tecnicas de cuantizacion: permite contrastar el comportamiento del modelo QAT q4_0 original frente a la version des-cuantizada y fusionada en 16 bits.
- Despliegue en pipelines de text-generation-inference: la tag `text-generation-inference` sugiere compatibilidad con TGI, util para servir el modelo en infraestructura estandar.
- Docencia y formacion: como ejemplo practico de flujo completo (modelo base QAT, des-cuantizacion, finetune con Unsloth, merge y publicacion) en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26 mil millones de parametros totales, en 16 bits se necesitan aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion 4 bits, unos 13-15 GB.
- GPU recomendadas: para 16 bits, A100 80 GB, H100 80 GB o multiples GPUs; para 4 bits, una RTX 4090 (24 GB) o A6000 (48 GB) pueden ser suficientes.
- Cabe en consumer GPU: en 16 bits no cabe en GPUs de consumo actuales; en 4 bits podria caber en RTX 4090 o RTX 3090 con contexto limitado.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| allakrie/gemma4-26b-vesper-merged-16bit | ~26B totales / ~4B activos | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-26B-A4B-it-qat-q4_0-unquantized | ~26B totales / ~4B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Gemma 4 26B A4B (original de Google) | ~26B totales / ~4B activos | no disponible | no disponible | Hugging Face / Kaggle |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe el dataset, los objetivos ni los hiperparametros del finetune, lo que impide evaluar su calidad o idoneidad.
- Sin benchmarks publicados: no hay evidencia de que el ajuste mejore o mantenga las capacidades del modelo base.
- Riesgo de degradacion: el proceso de des-cuantizacion desde QAT q4_0 y posterior merge en 16 bits puede introducir perdida de calidad respecto al modelo original.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en los datos de entrenamiento originales.
- Alucinacion: riesgo no cuantificado; sin evaluaciones, no es recomendable para produccion sin validacion previa.
- Licencia apache-2.0 declarada por el autor, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma, que puede imponer terminos adicionales de uso.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/allakrie/gemma4-26b-vesper-merged-16bit
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: no disponible en la informacion proporcionada
