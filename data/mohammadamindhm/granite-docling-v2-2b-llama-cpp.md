# MohammadAminDHM/granite-docling-v2-2b-llama.cpp

## Resumen

Granite Docling V2 2B es un modelo vision-language especializado en comprensión de documentos, desarrollado originalmente por IBM Research dentro de la familia Granite. Su tarea principal es convertir la imagen de una página de documento en DocLang, un formato estructurado que captura texto, maquetación, tablas, fórmulas y orden de lectura. Con 1.733.740.544 parámetros reales según los pesos safetensors, se sitúa en el rango de 2B y está pensado para sustituir pipelines de OCR tradicionales por un único modelo generativo que preserva la estructura semántica del documento.

La ficha que nos ocupa no es el modelo original, sino una conversión a GGUF realizada por el usuario MohammadAminDHM para su uso con llama.cpp y Ollama. Esta conversión es relevante porque permite ejecutar un modelo de comprensión documental multimodal en hardware de consumo, algo que hasta hace poco requería GPUs de centro de datos. La licencia Apache-2.0 del modelo base facilita su adopción comercial sin restricciones adicionales.

El repositorio incluye seis variantes de cuantización del modelo de texto (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M) junto con un proyector visual compartido en F16. Es importante señalar que esta conversión depende de un PR de llama.cpp no fusionado en upstream a fecha de diciembre de 2026, lo que limita su uso a builds personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text), basada en IBM Granite |
| Parametros totales | 1.733.740.544 (1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (solo el modelo de texto; el proyector visual es siempre F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto) + GGUF mmproj (proyector visual) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza vision-language. Se sabe que procesa una imagen de página completa y genera una secuencia en DocLang que incluye texto, disposición, tablas, fórmulas y orden de lectura. El modelo base es ibm-granite/granite-docling-v2-2b, y la conversión aquí descrita únicamente cambia el formato de pesos, no la arquitectura ni los pesos entrenados.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La conversión a GGUF aplica cuantización únicamente al modelo de texto, manteniendo el proyector visual en F16 para preservar la calidad de la representación visual.

## Capacidades

- Comprensión de documentos: convierte una imagen de página en DocLang estructurado, incluyendo texto, maquetación, tablas, fórmulas y orden de lectura.
- OCR generativo: extrae texto de imágenes de documentos preservando la estructura semántica, no solo los caracteres.
- Procesamiento multimodal imagen-texto: acepta imágenes como entrada y genera texto estructurado como salida.
- Manejo de tablas y fórmulas: el formato DocLang permite representar tablas y expresiones matemáticas de forma estructurada.
- Orden de lectura: reconstruye el flujo de lectura correcto en documentos con maquetación compleja (columnas, cuadros, notas al margen).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües explícitas.

## Casos de uso

- Digitalización de archivos históricos: el modelo convierte imágenes de páginas escaneadas en DocLang estructurado, permitiendo indexar y buscar contenido preservando la maquetación original. Adecuado por su capacidad de capturar orden de lectura y tablas.
- Extracción de datos de facturas y formularios: se puede usar para transformar documentos administrativos en representaciones estructuradas que alimenten pipelines de contabilidad o ERP, gracias a su soporte de tablas y layout.
- Procesamiento de literatura científica: convierte páginas de papers con fórmulas y tablas en DocLang, facilitando la extracción de expresiones matemáticas y resultados tabulados para bases de conocimiento.
- Pipeline de accesibilidad documental: genera representaciones estructuradas de documentos PDF para su posterior conversión a formatos accesibles (EPUB, HTML semántico), aprovechando el orden de lectura reconstruido.
- Preprocesamiento para RAG sobre documentos: convierte páginas escaneadas en DocLang que luego se trocea y vectoriza, mejorando la calidad de recuperación frente a OCR plano al preservar estructura y jerarquía.
- Archivado y cumplimiento normativo: procesa lotes de documentos en hardware de consumo (con las cuantizaciones Q4_K_M o Q5_K_M) para generar representaciones auditables y estructuradas, reduciendo el coste frente a soluciones cloud.
- Extracción de tablas financieras: el modelo puede aislar tablas de balances y cuentas de resultados en DocLang para su posterior parseo y carga en hojas de cálculo o bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión indica explícitamente que no se ha completado ninguna evaluación independiente de CER/WER, estructura DocLang, latencia o memoria. Las únicas pruebas realizadas fueron smoke tests de una página en CPU: Q3_K_M y Q5_K_M devolvieron el mismo texto que F16, mientras que Q6_K difirió en un carácter de un nombre propio (`Lokesh` → `Lohesh`). Estos resultados no constituyen una evaluación de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de texto + proyector F16):
  - F16: ~4,43 GB de descarga total (3,47 GB texto + 0,96 GB proyector).
  - Q8_0: ~2,81 GB totales.
  - Q6_K: ~2,39 GB totales.
  - Q5_K_M: ~2,22 GB totales.
  - Q4_K_M: ~2,06 GB totales.
  - Q3_K_M: ~1,89 GB totales.
- GPU recomendadas: no disponible en la información. Las pruebas documentadas se hicieron en CPU con un build personalizado de Ollama/llama.cpp.
- Cabe en GPU de consumo: sí, por tamaño (todas las variantes caben en GPUs con 4-8 GB de VRAM), aunque el soporte CUDA no ha sido verificado según la model card.
- Opciones de despliegue: llama.cpp (requiere el PR #33607) y Ollama (requiere build personalizado con los cambios del PR). vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B (esta conversión) | 1,73 B | no disponible | Apache-2.0 | GGUF + mmproj | Requiere PR no fusionado de llama.cpp |
| ibm-granite/granite-docling-v2-2b (original) | 1,73 B | no disponible | Apache-2.0 | safetensors | Modelo base, pesos originales |
| Alternativas de OCR/document understanding | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (comprensión documental multimodal de ~2B) en la documentación facilitada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Dependencia de un PR no fusionado: el modelo requiere los cambios de llama.cpp PR #33607, que no está en upstream a fecha de 2026-12-08. La versión estándar de Ollama no es suficiente.
- Soporte CUDA no verificado: las pruebas documentadas se realizaron en CPU; el rendimiento y la corrección en GPU no están confirmados.
- Sin evaluación de calidad: no se han publicado métricas de CER/WER, estructura DocLang, latencia ni memoria. Los smoke tests de una sola página no son representativos.
- Pérdida de tokens especiales: en la ruta de respuesta HTTP de Ollama probada, los tokens especiales de DocLang se omitieron tanto en F16 como en las cuantizaciones, por lo que esas respuestas no deben tratarse como validación estructural de DocLang.
- El proyector visual no se cuantiza: siempre se usa en F16 (0,96 GB), lo que fija un suelo de memoria y descarga independientemente de la cuantización del texto.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la model card del modelo base de IBM para condiciones adicionales.
- Ruta de descarga Hub-a-Ollama por tag no verificada para todas las variantes.

## Enlaces

- Repositorio de la conversión GGUF: https://huggingface.co/MohammadAminDHM/granite-docling-v2-2b-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- PR de llama.cpp con soporte para Granite Docling V2: https://github.com/ggml-org/llama.cpp/pull/33607
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
