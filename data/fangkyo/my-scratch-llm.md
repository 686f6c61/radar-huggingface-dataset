# fangkyo/my-scratch-llm

## Resumen

`fangkyo/my-scratch-llm` es un modelo de generacion de texto publicado en Hugging Face por el usuario fangkyo el 29 de diciembre de 2026. Se trata de un checkpoint de tipo Llama con 27.527.424 parametros en pesos completos (unos 27,5 millones), empaquetado en formato safetensors y con un tamano de repositorio de 0,1 GB. El pipeline declarado es `text-generation` y es compatible con `text-generation-inference` y con endpoints de Inferencia.

La model card es la plantilla autogenerada por el Hub y no contiene informacion tecnica real: todos los campos de descripcion, entrenamiento, datos, evaluacion y licencia aparecen como "More Information Needed". Por el nombre del repositorio ("my-scratch-llm") y el tamano, todo apunta a un experimento personal de preentrenamiento o ajuste desde cero, no a un modelo listo para produccion.

Su relevancia es, por tanto, limitada: resulta interesante como ejemplo de publicacion de un modelo pequeno de arquitectura Llama en el Hub, pero no hay evidencia publicada de calidad, datos de entrenamiento ni licencia que permita evaluarlo para uso real. Las descargas y likes son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tag `llama`) |
| Parametros totales | 27.527.424 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16; no se confirma) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El unico dato estructural fiable es la etiqueta `llama` y el numero de parametros del Hub (27.527.424). Eso sugiere un transformer decoder-only con atencion causal y normalizacion RMSNorm, aunque la model card no confirma configuracion de capas, dimensiones, cabezas de atencion ni vocabulario. No hay informacion sobre si usa atencion agrupada (GQA), RoPE u otras variantes.

No se dispone de informacion sobre datos de entrenamiento: ni numero de tokens, ni composicion del corpus, ni si hubo instruccion tuning, RLHF o DPO. Tampoco se documentan innovaciones tecnicas. La unica referencia externa vinculada al repositorio es el paper de Lacoste et al. (2019) sobre impacto ambiental, citado en la plantilla estandar y ajeno al modelo.

## Capacidades

- Generacion de texto autoregresiva basica, segun el pipeline `text-generation`.
- Compatibilidad declarada con `text-generation-inference` y con endpoints compatibles del Hub.
- No hay evidencia publicada de razonamiento, matematicas, generacion de codigo ni capacidades multilingues.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni ninguna capacidad multimodal.
- No se documenta una longitud de contexto concreta, por lo que no se puede garantizar el manejo de secuencias largas.

## Casos de uso

- Prototipado y experimentacion personal: el modelo cabe en un repositorio de 0,1 GB y se puede cargar con `AutoModelForCausalLM` para probar pipelines de generacion en local sin apenas recursos.
- Aprendizaje sobre el ciclo de vida de un modelo: util como ejemplo didactico de como se sube un checkpoint Llama a Hugging Face, que metadatos genera el Hub y como se estructura una model card.
- Base para fine-tuning experimental: sus 27,5 millones de parametros permiten ajustarlo en una GPU de gama media con un dataset pequeno, siempre que se asuma que no hay garantias de calidad en la base.
- Pruebas de integracion de infraestructura: sirve para validar despliegues con TGI o endpoints del Hub (carga de safetensors, tokenizador y configuracion) antes de pasar a un modelo mayor.
- Generacion de texto en entornos de muy baja VRAM: al ser un modelo diminuto, puede ejecutarse en CPU o en GPU con pocos GB, aunque los resultados seran de calidad limitada.
- Reproduccion de experimentos academicos sobre modelos pequenos: permite comparar curvas de perdida o comportamiento de escalado frente a otros modelos de decenas de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada (todos los campos aparecen como "More Information Needed"), y no existen datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 110 MB en fp32 para los 27,5 millones de parametros, mas el overhead del runtime y la cache KV; en bf16/fp16 rondaria los 55 MB. Es una estimacion derivada del numero de parametros, no un dato publicado.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada son suficientes.
- Cabe en consumer GPU sin problema: si, en practicamente cualquier GPU con mas de 1 GB de VRAM.
- Opciones de despliegue: `transformers` de forma nativa (libreria declarada); `text-generation-inference` es compatible segun los tags; la conversión a GGUF para `llama.cpp` u `Ollama` es plausible por la arquitectura Llama, pero no esta confirmada en el repositorio.
- Latencia y throughput estimados: no disponibles. Con 27,5 millones de parametros se esperarian latencias muy bajas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fangkyo/my-scratch-llm | 27,5 M | no disponible | no disponible | Hugging Face (0 descargas) | Model card vacia, sin benchmarks |
| TinyLlama-1.1B | 1,1 B | 2.048 (segun su model card) | Apache 2.0 | Hugging Face | Modelo pequeno con entrenamiento documentado |
| GPT-2 (small) | 124 M | 1.024 | MIT | Hugging Face | Referencia clasica de modelo pequeno |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face | Alternativa moderna de tamano similar |

La comparativa es orientativa: los modelos de referencia tienen licencias claras y documentacion publicada, mientras que `my-scratch-llm` no ofrece ninguno de esos datos. No se dispone de benchmarks para situarlo frente a ellos en calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento ni analisis de sesgo.
- Riesgo de alucinacion: alto en la practica por la ausencia de evaluacion y de documentacion sobre alineamiento; un modelo de 27,5 millones de parametros sin datos de entrenamiento declarados no ofrece garantias.
- Limitaciones de contexto o idioma: se desconoce la longitud de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial permitido. Conviene contactar con el autor antes de cualquier uso en produccion.
- Caveat de produccion: la model card es la plantilla autogenerada sin rellenar; no hay tokenizador documentado, ni configuracion de generacion, ni ejemplo de uso ("How to Get Started" vacio). No se recomienda su uso fuera de experimentacion.
- El checkpoint tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fangkyo/my-scratch-llm
- Paper citado en la plantilla de la model card (impacto ambiental, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de Machine Learning: https://mlco2.github.io/impact#compute
