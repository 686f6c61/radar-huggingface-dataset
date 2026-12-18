# aevionai/tinyverdicts-open-v0.1

## Resumen

`aevionai/tinyverdicts-open-v0.1` es un adaptador LoRA publicado por el usuario aevionai sobre el modelo base `google/gemma-3-4b-it` de Google. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion (repo de 1,1 GB en formato safetensors gestionado con la libreria PEFT) que debe cargarse junto al modelo base para funcionar. El pipeline declarado es `text-generation` y el entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL.

La relevancia de esta ficha es limitada: el repositorio se creo el 18 de diciembre de 2026, acumula 0 descargas y 0 likes, y la model card es practicamente la plantilla automatica generada por TRL, sin informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni proposito concreto del adaptador. El nombre "tinyverdicts" sugiere un ajuste orientado a emitir veredictos o juicios breves, pero no hay documentacion que lo confirme.

Al estar construido sobre Gemma 3 4B IT, hereda las capacidades del modelo base (generacion de texto conversacional, razonamiento, codigo, multilingue), aunque el ajuste fino puede alterar su comportamiento de forma no documentada. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-4b-it` |
| Parametros totales | No disponible (el adaptador pesa 1,1 GB en el repo; los parametros del modelo base Gemma 3 4B son ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; heredada del modelo base (Gemma 3 4B IT soporta hasta 128K tokens, segun documentacion de Google) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; la cuantizacion del base depende del despliegue) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Gemma 3 es multilingue (mas de 140 idiomas segun Google) |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin especificar; el modelo base Gemma 3 usa Gemma Terms of Use) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT sobre `google/gemma-3-4b-it` mediante TRL 1.20.0 y PEFT 0.22.0. El modelo base es un transformer decoder-only de aproximadamente 4.000 millones de parametros con soporte multimodal en su version original (Gemma 3 incluye vision en modelos de 4B y superiores), aunque el pipeline declarado aqui es solo `text-generation`. No se especifican rango del LoRA, modulos objetivo, numero de pasos, dataset de entrenamiento ni hiperparametros.

La model card no documenta ninguna innovacion tecnica propia: es la plantilla estandar de TRL con la seccion de procedimiento de entrenamiento vacia y una seccion de citas. Tampoco consta si el ajuste se realizo con datos sinteticos, anotaciones humanas o un dataset publico, ni si hubo etapas posteriores de preferencia (DPO/RLHF). La unica informacion de versiones es la del entorno: PEFT 0.22.0, TRL 1.20.0, Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Gemma 3 4B IT.
- Razonamiento, codigo y matematicas basicas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte multilingue: atribuible al modelo base (Gemma 3 cubre mas de 140 idiomas), no documentado para el adaptador.
- Tool calling y function calling: no documentado en la ficha; depende de las capacidades del modelo base y de que el ajuste no las degrade.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas; el pipeline declarado es solo texto.
- El nombre del repositorio ("tinyverdicts") sugiere una especializacion en emitir veredictos o juicios cortos, pero no hay evidencia en la model card.

## Casos de uso

- Evaluacion de respuestas cortas en pipelines de anotacion: si el adaptador realmente esta ajustado para emitir veredictos breves, podria usarse como clasificador generativo de pares pregunta-respuesta, aunque requeriria validacion propia.
- Prototipado de asistentes conversacionales ligeros: al montar sobre Gemma 3 4B IT, puede desplegarse en una unica GPU de consumo para demos de chat con contexto medio.
- Generacion de texto en entornos con recursos limitados: el modelo base de 4B cabe en GPUs de 8-16 GB con cuantizacion, lo que permite experimentar con el adaptador en estaciones de trabajo.
- Investigacion sobre fine-tuning eficiente: el repositorio sirve como ejemplo reproducible de un flujo SFT con TRL y PEFT sobre Gemma 3.
- Filtrado o moderacion de contenido: un adaptador entrenado para emitir juicios podria integrarse como paso previo a un LLM mayor, siempre que se evalue su precision.
- Educacion y experimentacion academica: util para estudiar como un LoRA de bajo coste modifica el comportamiento de un modelo base sin reentrenarlo.
- No se recomienda su uso en atencion al cliente, produccion regulada o tareas criticas sin una evaluacion exhaustiva previa, dado que no hay benchmarks ni documentacion del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 1,1 GB en disco; el modelo base Gemma 3 4B IT requiere aproximadamente 8-10 GB en fp16/bf16 y 3-5 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o similares con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion (4-bit u 8-bit) en tarjetas de 8-12 GB; en bf16 necesita al menos 16 GB.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador en un GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. En una RTX 4090 con 4-bit se esperan decenas de tokens por segundo para un modelo de 4B, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aevionai/tinyverdicts-open-v0.1 | Adaptador LoRA sobre Gemma 3 4B (~4B base) | No disponible (heredado de Gemma 3 4B: hasta 128K) | No disponible | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | ~4B | Hasta 128K | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3B | 32K (128K en variantes) | Apache 2.0 (segun version) | Hugging Face |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community License | Hugging Face |

El adaptador no aporta ventajas documentadas frente a los modelos base o alternativas de tamano similar; su interes es experimental. La ausencia de licencia explicita y de evaluaciones lo situa por debajo de las alternativas en madurez para produccion.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, proposito y evaluacion: el comportamiento tras el ajuste es impredecible.
- Licencia no especificada en la ficha; ademas, el uso comercial esta sujeto a los Gemma Terms of Use del modelo base, que imponen obligaciones adicionales.
- Riesgo de alucinacion heredado de un modelo de 4B, potencialmente agravado por un ajuste fino no evaluado.
- Sesgos desconocidos: no hay analisis de sesgo ni de seguridad del adaptador.
- Idiomas soportados no documentados para el adaptador; el multilingueismo depende del base y puede degradarse tras el SFT.
- Contexto efectivo no verificado tras el ajuste; el LoRA puede afectar al manejo de contextos largos.
- Repositorio con 0 descargas y 0 likes, creado en diciembre de 2026: sin comunidad ni soporte.
- La model card contiene la plantilla generica de TRL con campos vacios y referencias a "None" en el ejemplo de codigo, lo que indica poca revision por parte del autor.
- No apto para produccion sin evaluacion propia y sin aclaracion de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/aevionai/tinyverdicts-open-v0.1
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
