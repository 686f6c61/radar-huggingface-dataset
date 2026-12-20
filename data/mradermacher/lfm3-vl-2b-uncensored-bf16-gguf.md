# mradermacher/LFM3-VL-2B-Uncensored-BF16-GGUF

## Resumen

LFM3-VL-2B-Uncensored-BF16-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal LFM3-VL-2B-Uncensored-BF16, publicado por el usuario mradermacher a partir del modelo base GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16. Se trata de un modelo de vision-lenguaje (VL) de aproximadamente 1.728 millones de parametros (2B), disenado para entornos edge y con la particularidad de haber sido sometido a un proceso de "abliteration" (eliminacion de rechazos) que da lugar a la variante Uncensored.

El modelo esta pensado para inferencia local en hardware modesto: las cuantizaciones van desde Q2_K (0,9 GB) hasta f16 (3,6 GB), mas un modulo multimodal (mmproj) que anade entre 0,3 y 0,5 GB. Su relevancia actual radica en que permite desplegar un modelo con capacidad de vision y conversacion en GPUs de consumo o incluso en CPU, con licencia lfm1.0 y soporte para ingles y chino.

La ficha describe tanto el modelo base como los ficheros GGUF derivados, ya que la model card proporcionada corresponde a la cuantizacion y no incluye detalles tecnicos del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta lfm3_vl; modelo multimodal vision-lenguaje) |
| Parametros totales | 1.728.801.600 (aprox. 1,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (other, con license_link a LICENSE) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original. Las etiquetas indican que pertenece a la familia LFM3-VL (vision-lenguaje) y que el modelo base se distribuye en BF16. El proceso de cuantizacion realizado por mradermacher es de tipo estatico (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) y genera ficheros GGUF compatibles con llama.cpp.

El sufijo "Uncensored" y la etiqueta "abliteration" indican que el modelo ha sido modificado para reducir los mecanismos de rechazo del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica (como decodificacion especulativa o atencion lineal) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes y texto (capacidad multimodal, requiere el fichero mmproj correspondiente).
- Modo conversacional (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Orientado a despliegue edge por su tamano reducido.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la denominacion del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento en la informacion disponible.

## Casos de uso

- Asistente multimodal en dispositivo local: el modelo puede procesar imagenes junto con texto en equipos con GPU de consumo (a partir de 2-4 GB de VRAM con Q4_K_M), lo que permite construir asistentes de escritorio sin conexion a la nube.
- Descripcion y etiquetado de imagenes en pipelines de datos: al ser un modelo VL pequeno, puede usarse para generar captions o metadatos de imagenes en lotes sobre CPU o GPU modesta.
- Chat conversacional en ingles o chino: su tamano de 2B y su formato GGUF permiten integrarlo en aplicaciones de mensajeria o interfaces web con latencia baja en hardware local.
- Prototipado de aplicaciones de vision en entornos edge: util para validar ideas de OCR ligero, clasificacion visual o respuesta a preguntas sobre imagenes antes de escalar a modelos mayores.
- Investigacion sobre alineacion y seguridad: la variante Uncensored resulta util para estudiar el efecto de la abliteration en el comportamiento del modelo y comparar respuestas frente a la version original.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos de imagen y texto no salen del dispositivo, adecuado para entornos sanitarios o industriales.
- Educacion y demos interactivas: su huella de memoria reducida (menos de 2 GB en Q4) facilita su uso en aulas o talleres con portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 y 2 GB con cuantizaciones Q2_K a Q4_K_M (mas 0,3-0,5 GB del mmproj si se usa vision); hasta 3,6 GB en f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 4 GB o superior; en Q4_K_M ocupa aproximadamente 1,2 GB de pesos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base en BF16 usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored (este) | 1,73B | no disponible | si | lfm1.0 | GGUF / BF16 |
| Modelos VL de ~2B de la familia Qwen2-VL | ~2B | no disponible | si | no disponible | safetensors / GGUF |
| Modelos VL de ~2B tipo SmolVLM | ~2B | no disponible | si | no disponible | safetensors / GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y formato.

## Limitaciones y advertencias

- El proceso de abliteration ("Uncensored") reduce los rechazos, lo que incrementa el riesgo de generar contenido inapropiado o danino; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de modelos de 2B parametros, especialmente en tareas de razonamiento complejo o vision detallada.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia lfm1.0 (other) puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo.
- El modelo base es una modificacion no oficial de un modelo de terceros; no hay garantia de soporte ni de actualizaciones.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Los ficheros GGUF son cuantizaciones estaticas; las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#LFM3-VL-2B-Uncensored-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
