# mradermacher/PrismCode-27B-v2-GGUF

## Resumen

PrismCode-27B-v2-GGUF es la version cuantizada en formato GGUF del modelo PrismCode-27B-v2, publicado por el usuario mradermacher a partir de los pesos originales de flintglass. Se trata de una conversion estatica de pesos orientada a inferencia local con llama.cpp y derivados (Ollama, LM Studio, entre otros), no de un modelo entrenado desde cero por el autor del repositorio GGUF.

El repositorio incluye un conjunto de cuantizaciones que abarca desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS. El nombre comercial sugiere 27B parametros, pero el dato real de safetensors del repositorio indica 460.730.096 parametros totales, una discrepancia notable que conviene verificar antes de cualquier uso en produccion. El tamano del repo es de 1,6 GB.

La relevancia de esta ficha radica en que permite evaluar rapidamente la disponibilidad, el formato y las opciones de cuantizacion de un modelo de codigo publicado en Hugging Face, aunque la informacion tecnica disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 460.730.096 (segun safetensors); el nombre indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original PrismCode-27B-v2 en la documentacion proporcionada. La model card del repositorio GGUF unicamente documenta metadatos del proceso de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas, sin detallar si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto: no confirmada en la informacion disponible.
- Generacion de codigo: el nombre del modelo (PrismCode) sugiere especializacion en codigo, pero no hay confirmacion documental.
- Razonamiento y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: al distribuirse en GGUF con cuantizaciones desde Q2_K hasta Q8_0, puede cargarse con llama.cpp u Ollama en equipos sin GPU dedicada, aunque el rendimiento real depende del tamano efectivo del modelo.
- Prototipado de asistentes de codigo: si el modelo confirma su especializacion en codigo, podria integrarse en editores o CLIs para autocompletado y generacion de fragmentos, previa validacion de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio permite probar distintas precisiones (Q2_K, Q4_K_M, Q8_0) para medir la perdida de calidad frente al modelo original en tareas de generacion.
- Despliegue en entornos con memoria limitada: las variantes Q2_K y Q3_K_S reducen el espacio en disco y RAM, utiles para pruebas en portatiles o contenedores pequenos.
- Integracion en pipelines de CI/CD para revision de codigo: solo si se valida previamente la calidad y la licencia permite uso comercial.
- Experimentacion academica: como base para estudiar el efecto de la cuantizacion en modelos orientados a codigo, comparando salidas entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; depende del tamano real del modelo. Con 460 millones de parametros, una cuantizacion Q4_K_M ocuparia del orden de 0,3 GB, mientras que si el modelo real es de 27B, Q4_K_M rondaria los 16-17 GB.
- GPU recomendadas: no disponible; para un modelo de 27B en Q4_K_M se requeriria al menos una RTX 4090 (24 GB) o A100/H100 para precisiones mayores.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas si el modelo es pequeno; incierta si el modelo real es de 27B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre (27B) y el recuento real de parametros en safetensors (460.730.096); debe verificarse antes de cualquier uso.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion.
- Idiomas no documentados: riesgo de comportamiento deficiente fuera del idioma de entrenamiento.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad en codigo, razonamiento o matematicas.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por la falta de documentacion sobre entrenamiento y alineamiento.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Fecha de creacion futura (2026-12-06) en los metadatos: posible inconsistencia que conviene contrastar con el repositorio original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-27B-v2-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismCode-27B-v2
