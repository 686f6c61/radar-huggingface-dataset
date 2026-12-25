# mradermacher/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-GGUF

## Resumen

NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-GGUF es la version cuantizada en formato GGUF del modelo BoltMonkey/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated, un merge de modelos de la familia Llama 3.1 realizado con mergekit y lazymergekit. El modelo resultante combina mlabonne/NeuralDaredevil-8B-abliterated y grimjim/Llama-3.1-SuperNova-Lite-lorabilterated-8B, ambos derivados de Llama 3.1 de 8B parametros.

El autor de esta version GGUF es mradermacher, que publica cuantizaciones estaticas listas para usar en llama.cpp, Ollama y otros motores compatibles con GGUF. La relevancia de esta ficha radica en que ofrece un modelo conversacional de ~8.000 millones de parametros en multiples niveles de cuantizacion (desde 3,3 GB en Q2_K hasta 16,2 GB en f16), lo que permite desplegarlo en hardware consumer.

El modelo esta orientado a conversacion en ingles, con licencia Llama 3.1, y su variante "abliterated" implica que se ha aplicado una tecnica de abliteracion para reducir los rechazos del modelo en peticiones que el modelo original declinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos de la familia Llama 3.1 8B: mlabonne/NeuralDaredevil-8B-abliterated y grimjim/Llama-3.1-SuperNova-Lite-lorabilterated-8B. La fusion se realizo con mergekit y lazymergekit, una combinacion de tecnicas que permite combinar los pesos de ambos modelos de forma selectiva. Ambos modelos contribuyentes son variantes "abliterated", es decir, se ha aplicado abliteracion, una tecnica de edicion de pesos que reduce la direccion de rechazo del modelo para que acepte peticiones que el modelo original rechazaria.

Esta version concreta es la cuantizacion GGUF publicada por mradermacher, que aplica cuantizacion de tensores estaticos (quantize_version 2, output_tensor_quantised 1) con convert_type hf. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original; esa informacion no aparece en la ficha proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a preguntas dentro de la ventana de contexto (longitud no especificada).
- Capacidad mejorada de aceptar peticiones que el modelo original rechazaria, gracias a la abliteracion.
- Compatible con endpoints conversacionales (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Chat conversacional en ingles: el modelo puede gestionar conversaciones multi-turno en ingles como asistente general, integrado via llama.cpp u Ollama gracias a los distintos niveles de cuantizacion.
- Despliegue en hardware consumer: las cuantizaciones Q4_K_S y Q4_K_M (4,8-5,0 GB) permiten ejecutar el modelo en GPUs de gama media con 8 GB de VRAM, ideal para prototipos y demos locales.
- Investigacion sobre abliteracion: util como objeto de estudio para comparar el comportamiento de un modelo fusionado abliterated frente al Llama 3.1 base.
- Generacion de texto creativo en ingles: tareas de escritura y redaccion donde se requiere una menor tasa de rechazos en la generacion.
- Pruebas de seguridad y red teaming: el modelo puede servir como caso de estudio para evaluar como la abliteracion afecta a los filtros de seguridad de un asistente conversacional.
- Evaluacion comparativa de merge de modelos: si se dispone de la base sin cuantizar, las cuantizaciones permiten medir el impacto de la perdida de precision en las distintas niveles de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; IQ4_XS ~4,6 GB; Q4_K_M ~5,0 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- cabe en GPU consumer: si, las cuantizaciones hasta Q8_0 caben en GPUs de 8-12 GB como RTX 3060, RTX 4060 o RTX 4070; f16 requiere alrededor de 16 GB de VRAM.
- GPUs profesionales recomendadas: A100, H100 y similares para despliegues con mayor concurrencia; en inferencia individual, cualquier GPU con VRAM suficiente para la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, entre otros motores compatibles con GGUF; tambien transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-GGUF | 8.030.261.312 | no disponible | llama3.1 | GGUF |
| BoltMonkey/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated (base) | 8.030.261.312 | no disponible | llama3.1 | safetensors (base) |
| mlabonne/NeuralDaredevil-8B-abliterated | no disponible | no disponible | no disponible | safetensors |
| grimjim/Llama-3.1-SuperNova-Lite-lorabilterated-8B | no disponible | no disponible | no disponible | safetensors |

Nota: los datos de los modelos comparables son los que aparecen referenciados como base en la model card; no se dispone de mas informacion sobre ellos en la fuente.

## Limitaciones y advertencias

- Modelo solo en ingles: no dispone de soporte multilingue documentado.
- Licencia Llama 3.1: restricciones de uso comercial definidas en la licencia de Llama 3.1; revisar sus terminos antes de usarlo en produccion.
- La abliteracion reduce los rechazos del modelo, lo que implica una menor seguridad frente a peticiones dañinas o sensibles; no es recomendable su despliegue sin filtros adicionales en entornos publicos.
- Riesgo de alucinacion propio de un modelo de 8B sin datos de evaluacion publicados.
- No dispone de datos de benchmarks publicados, por lo que su calidad real no esta verificada en la informacion disponible.
- Longitud de contexto no documentada en la ficha; no asumir la de Llama 3.1 sin verificar el tokenizer y los metadatos del modelo base.
- Fecha de creacion original antigua (octubre de 2024) y no se documenta validacion posterior frente a versiones mas recientes.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-GGUF
- Modelo base: https://huggingface.co/BoltMonkey/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-i1-GGUF
- Pagina de resumen del modelo GGUF: https://hf.tst.eu/model#NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-GGUF
- Modelo contribuyente: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Modelo contribuyente: https://huggingface.co/grimjim/Llama-3.1-SuperNova-Lite-lorabilterated-8B
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
