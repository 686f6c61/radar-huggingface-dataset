# mradermacher/Bassarki-X2.6-4B-GGUF

## Resumen

Bassarki-X2.6-4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Bassarki-X2.6-4B, publicado originalmente por el usuario nassimjp en Hugging Face. La ficha corresponde al repositorio de cuantizaciones generado por mradermacher, un autor habitual en la comunidad de publicacion de pesos cuantizados para llama.cpp y Ollama. El modelo subyacente tiene 4 mil millones de parametros y esta pensado para inferencia local en hardware de consumo.

El repositorio no incluye model card descriptiva: la unica informacion tecnica disponible son los metadatos del proceso de cuantizacion (version 2 del script de cuantizacion, conversion desde formato Hugging Face y lista de cuantizaciones generadas). No se dispone de datos sobre arquitectura, datos de entrenamiento, licencia o idiomas soportados mas alla de lo que se puede inferir del nombre y del tamano del modelo.

La relevancia de este repositorio es practica: permite ejecutar un modelo de 4B en CPU o GPU de gama media mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, con opciones de cuantizacion que van desde Q2_K (maxima compresion) hasta F16 (precision completa). Al no haber descargas ni likes registrados, se trata de una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (aproximado, segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas desde safetensors en formato Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Bassarki-X2.6-4B. El nombre sugiere un modelo de 4B parametros, pero no se confirma si es un transformer denso, un modelo con mezcla de expertos o una arquitectura hibrida. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las cuantizaciones se generaron con la version 2 del script de cuantizacion de llama.cpp a partir de pesos en formato Hugging Face. El repositorio incluye tanto cuantizaciones K-quant (Q2_K a Q6_K) como una cuantizacion IQ4_XS (importancia-based, 4 bits) y una version F16 sin cuantizar.

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de lenguaje de 4B, aunque no hay documentacion que lo confirme.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible (no se menciona componente multimodal ni se incluye fichero mmproj en la lista de cuantizaciones).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en CPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 4B en equipos sin GPU dedicada mediante llama.cpp, con un consumo de RAM estimado de 2,5 a 3 GB.
- Despliegue en GPU de consumo: la version Q4_K_S o IQ4_XS cabe en GPUs con 4-6 GB de VRAM, lo que permite prototipado rapido en tarjetas de gama media.
- Pruebas de integracion con Ollama: el formato GGUF es directamente compatible con Ollama, lo que facilita levantar un endpoint local para experimentar con la API antes de migrar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes, el repositorio sirve para medir la degradacion de calidad entre Q2_K y F16 en tareas concretas.
- Fine-tuning ligero sobre pesos cuantizados: la version F16 permite servir como base para tecnicas de adaptacion de bajo rango (LoRA) en entornos con recursos limitados.
- Educacion e investigacion: modelo de tamano manejable para estudiar el comportamiento de un LLM de 4B en tareas de generacion y analisis de sesgos, siempre que se valide su calidad previamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, segun tamano de 4B y cuantizacion):
  - Q2_K: ~1,5-2 GB
  - Q3_K_M: ~2-2,5 GB
  - Q4_K_M: ~2,5-3 GB
  - Q5_K_M: ~3-3,5 GB
  - Q6_K: ~3,5-4 GB
  - Q8_0: ~4,5-5 GB
  - F16: ~8-9 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para las variantes de mayor precision; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q4_K_M) hasta una RTX 4090 (F16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables de la misma categoria para establecer una comparacion fiable.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, licencia ni limitaciones declaradas por el autor original.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor original (nassimjp) antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a cualquier LLM de 4B, agravado por la falta de documentacion sobre alineacion.
- Idiomas no confirmados: no se puede garantizar un rendimiento aceptable en castellano ni en ningun otro idioma.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que impide contrastar la calidad del modelo.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Fecha de publicacion futura en los metadatos (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de descargarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bassarki-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
