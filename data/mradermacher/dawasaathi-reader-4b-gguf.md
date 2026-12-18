# mradermacher/dawasaathi-reader-4b-GGUF

## Resumen

Dawasaathi-reader-4b es un modelo especializado en extracción de información de documentos sanitarios y farmacéuticos de la India, desarrollado por el usuario rajdeepsingh67 y cuantizado a formato GGUF por mradermacher. El modelo está afinado mediante LoRA sobre una base de 4.000 millones de parámetros y orientado a tareas de OCR, lectura de facturas y extracción estructurada de datos en el contexto del programa Jan Aushadhi (farmacias públicas de medicamentos genéricos en India).

Su relevancia radica en la combinación de dos factores: por un lado, cubre 12 idiomas del subcontinente indio (hindi, inglés, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, panyabí, oriya y urdu), incluyendo hinglish; por otro, está optimizado para un caso de uso muy concreto y de alto impacto social como es la digitalización de facturas y recetas farmacéuticas. La versión GGUF facilita el despliegue en entornos con recursos limitados, algo crítico en el contexto sanitario rural indio.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en sistemas de gestión farmacéutica o plataformas de salud pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de 4B con adaptador LoRA) |
| Parametros totales | 4.000 millones (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | hi, en, bn, mr, te, ta, gu, kn, ml, pa, or, ur (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo original en transformers |

## Arquitectura y entrenamiento

El modelo se construye mediante un adaptador LoRA aplicado sobre un modelo base de 4.000 millones de parámetros (identificado como `rajdeepsingh67/dawasaathi-reader-4b`). La model card no detalla la arquitectura interna del modelo base, pero el tamaño y la presencia de ficheros `mmproj` (multi-modal projection) en las cuantizaciones indican que se trata de un modelo multimodal con capacidad de procesamiento de imágenes, probablemente un modelo visión-lenguaje con un codificador visual acoplado a un decoder de texto.

El entrenamiento se realizó sobre dos conjuntos de datos propios: `rajdeepsingh67/dawasaathi-reader-data` y `rajdeepsingh67/indian-pharmacy-invoices`. No se especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los tags indican que el modelo está orientado a extracción de información, OCR y procesamiento de facturas, lo que sugiere un ajuste supervisado específico para tareas de lectura documental.

## Capacidades

- Generación de texto y extracción de información estructurada a partir de documentos.
- OCR y lectura de imágenes de facturas, recetas y documentos farmacéuticos (soporte multimodal evidenciado por los ficheros `mmproj`).
- Procesamiento de texto en 12 idiomas del subcontinente indio, incluyendo hinglish (mezcla hindi-inglés).
- Extracción de campos estructurados de facturas farmacéuticas (medicamentos, precios, cantidades, datos del proveedor).
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas de farmacias Jan Aushadhi: el modelo puede recibir una imagen de factura y extraer campos estructurados (nombre del medicamento, cantidad, precio, fecha) gracias a su capacidad multimodal y su ajuste específico sobre el dataset de facturas farmacéuticas indias.
- Automatización de inventario en farmacias rurales: procesar facturas de proveedores en hindi o en idiomas regionales para actualizar el stock de forma automática, aprovechando el soporte de 12 idiomas.
- Atención al ciudadano en programas de salud pública: gestionar consultas sobre disponibilidad de medicamentos genéricos en múltiples idiomas regionales, con capacidad conversacional multi-turno.
- Extracción de datos de recetas médicas: leer recetas manuscritas o impresas en hindi, tamil o bengalí para generar registros digitales de dispensación.
- Integración en sistemas de facturación electrónica: como componente de extracción de datos en pipelines de procesamiento documental, alimentando bases de datos de contabilidad farmacéutica.
- Análisis de precios de medicamentos: extraer y comparar precios de facturas históricas para detectar anomalías o generar informes de costes en programas de salud pública.
- Procesamiento de documentación en hinglish: atender documentos mixtos hindi-inglés frecuentes en el comercio farmacéutico indio, donde la terminología técnica aparece en inglés y los datos en hindi.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF desde Q2_K (2,1 GB) hasta Q8_0 (4,6 GB), puede ejecutarse en hardware modesto como estaciones de trabajo en centros de salud rurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (2,1 GB): ~3 GB de VRAM con overhead de contexto.
  - Q4_K_M (2,8 GB, recomendado): ~4 GB de VRAM.
  - Q8_0 (4,6 GB): ~6 GB de VRAM.
  - f16 (8,5 GB): ~10 GB de VRAM.
  - Añadir 0,5-0,8 GB adicionales si se usa el fichero `mmproj` para procesamiento de imágenes.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para las cuantizaciones más pequeñas.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM usando cuantizaciones Q2_K a Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo original en transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas indios | Licencia | Formato |
|---|---|---|---|---|---|
| dawasaathi-reader-4b | 4B | no disponible | 12 | Apache 2.0 | GGUF, transformers |
| Qwen2.5-VL-3B | 3B | 32K (típico) | multilingüe amplio | Apache 2.0 | safetensors, GGUF |
| Gemma 3 4B | 4B | 128K | multilingüe | Gemma license | safetensors, GGUF |
| Llama 3.2 3B Vision | 3B | 128K | limitado en idiomas indios | Llama license | safetensors, GGUF |

Nota: los datos de los modelos comparativos son aproximados y pueden variar según la versión; no se dispone de benchmarks comparativos directos en la información proporcionada. La principal ventaja diferencial de dawasaathi-reader-4b es su ajuste específico para facturas farmacéuticas indias y su cobertura de 12 idiomas regionales, frente a modelos generalistas que no están especializados en este dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado exclusivamente con datos de facturas y documentos farmacéuticos indios, su rendimiento fuera de ese dominio probablemente sea limitado.
- Riesgo de alucinación: presente, como en cualquier modelo de 4B; especialmente relevante en extracción de campos numéricos (precios, cantidades) donde un error puede tener consecuencias contables o sanitarias. Se recomienda validación posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el soporte de 12 idiomas no garantiza calidad uniforme en todos ellos, y los idiomas con menos datos de entrenamiento (oriya, panyabí, urdu) podrían tener peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones significativas para producción.
- Caveats para producción: el modelo es una cuantización GGUF estática (no weighted/imatrix), por lo que puede haber pérdida de calidad frente al modelo original en tareas sensibles; las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precisión en extracción de datos. No hay benchmarks publicados que validen la calidad de la extracción, por lo que se recomienda evaluar con datos propios antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que es un modelo reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/dawasaathi-reader-4b-GGUF
- Modelo base: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/rajdeepsingh67/dawasaathi-reader-data
- Dataset de facturas: https://huggingface.co/datasets/rajdeepsingh67/indian-pharmacy-invoices
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
