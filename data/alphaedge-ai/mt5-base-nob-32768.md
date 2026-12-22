# alphaedge-ai/mt5-base-nob-32768

## Resumen

`alphaedge-ai/mt5-base-nob-32768` es una version podada (trimmed) del modelo multilingue `google/mt5-base` de Google, especializada en noruego bokmal (`nb`) mediante la reduccion del vocabulario original de 250.112 tokens a 32.768. El modelo conserva la arquitectura encoder-decoder de tipo T5 original, pero reduce el numero de parametros de 582,4 millones a 248,6 millones, lo que supone una disminucion del 57,32% en tamano y del 86,90% en vocabulario.

La poda se realizo con el metodo trimming documentado por el equipo de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes del noruego bokmal. El resultado es un modelo mucho mas ligero en memoria que mantiene los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`, lo que permite seguir usando el modelo para tareas de tipo text-to-text y fill-mask dentro de ese idioma.

Su relevancia practica es acotada: al estar especializado en un unico idioma y derivar de un modelo base de 2020, no compite con los LLM generativos actuales, pero si resulta util como encoder-decoder compacto para tareas de relleno de mascaras, clasificacion o generacion corta en noruego bokmal con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5/mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mT5-base original soporta hasta 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | Noruego bokmal (`nb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5-base: un transformer encoder-decoder con atencion completa, pre-entrenado originalmente por Google sobre el corpus mC4 (multilingual C4) con el objetivo de span corruption. mT5 no aplica RLHF ni DPO; el pre-entrenamiento es puramente auto-supervisado con enmascaramiento de spans y tokens sentinela `<extra_id_N>`.

La innovacion de esta version concreta es la reduccion de vocabulario: se analizaron 200.000 textos en noruego bokmal del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens mas frecuentes, eliminando el resto del vocabulario de 250.112 tokens. El vocabulario resultante mantiene los 256 tokens de byte fallback y los 100 tokens sentinela, lo que preserva la funcionalidad de relleno de mascaras y la robustez ante caracteres desconocidos. No se ha realizado un re-entrenamiento adicional sobre el corpus noruego; la poda es estructural y los pesos se recortan en consecuencia.

## Capacidades

- Generacion de texto en noruego bokmal (tareas text-to-text).
- Relleno de mascaras (fill-mask) mediante los tokens sentinela `<extra_id_N>`.
- Tareas de comprension y generacion corta: resumen, parafraseo, clasificacion secuencia-a-secuencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue muy limitada: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del noruego bokmal sera degradado.
- No dispone de modo thinking ni capacidad de vision o audio.

## Casos de uso

- Relleno de mascaras en noruego bokmal: el modelo puede predecir tokens enmascarados en textos noruegos gracias a los tokens sentinela conservados, util en tareas de autocompletado o limpieza de datos.
- Clasificacion de texto noruego: se puede adaptar con fine-tuning ligero para tareas de moderacion de contenido, analisis de sentimiento o etiquetado de documentos en bokmal, aprovechando su tamano reducido.
- Generacion de resumenes cortos: para articulos o parrafos en noruego bokmal, el modelo encoder-decoder puede producir resumenes de hasta 512 tokens.
- Preprocesamiento en pipelines de NLP noruego: sirve como encoder para extraer representaciones de texto en aplicaciones downstream (NER, clasificacion) con menor huella de memoria que el mT5-base original.
- Despliegue en entornos con recursos limitados: al necesitar aproximadamente 1 GB en fp32 (o menos en fp16/int8), puede ejecutarse en CPU o en GPU consumer para tareas de baja latencia en noruego.
- Experimentacion academica sobre trimming: util como referencia para estudiar el impacto de la reduccion de vocabulario en modelos multilingues, comparando rendimiento frente al mT5-base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (248,6 M de parametros), unos 500 MB en fp16, unos 250 MB en int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria principal), vLLM (soporte limitado para encoder-decoder T5), TGI, ONNX Runtime y cuantizacion mediante bitsandbytes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-nob-32768 | 248,6 M | 32.768 | no disponible (512 en mT5-base) | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | 250.112 | 512 | Apache 2.0 | Hugging Face |
| NbAiLab/nb-sbert-base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La principal ventaja frente a `google/mt5-base` es el menor tamano (57,32% menos parametros) y una huella de memoria reducida, a costa de perder cobertura multilingue. Frente a `google/mt5-small` el numero de parametros es similar, pero el vocabulario es mucho menor y esta especializado en noruego bokmal.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus mC4 original y del dataset fineweb-2 usado para la poda; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion: presente como en cualquier modelo generativo, aunque al ser un encoder-decoder pequeno el riesgo es menor en tareas de relleno y clasificacion.
- Limitaciones de contexto o idioma: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del noruego bokmal sera degradado; la longitud de contexto no esta documentada en la model card (el mT5-base original soporta 512 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset `lbourdois/fineweb-2-trimming` y del modelo base `google/mt5-base`.
- Caveats para produccion: el modelo no ha sido re-entrenado tras la poda, por lo que su rendimiento real en noruego bokmal no esta cuantificado con benchmarks publicos; se recomienda evaluar antes de desplegar. El pipeline declarado es `fill-mask`, aunque la arquitectura es text-to-text, lo que puede requerir ajustes en la configuracion de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-nob-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
