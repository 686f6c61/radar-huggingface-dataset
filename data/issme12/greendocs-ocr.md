# Issme12/GreenDocs-OCR

## Resumen

GreenDocs-OCR v0.1 es un adaptador LoRA sobre el modelo fundacional GLM-OCR (zai-org/GLM-OCR, 1.107 millones de parámetros) especializado en la transcripción óptica de documentos financieros y empresariales de Kenia. Lo desarrolla el usuario Issme12 y se publica en Hugging Face como experimento de investigación orientado a la digitalización de facturas de proveedor, recibos minoristas impresos, facturas sintéticas de estilo eTIMS y extractos sintéticos de estilo M-Pesa.

El modelo resuelve un problema concreto: el OCR genérico de GLM-OCR comete errores significativos en documentos kenianos con interfaces mixtas inglés-kiswahili y en la captura de importes monetarios. Mediante ajuste fino con LoRA (1.572.864 parámetros entrenables sobre una base congelada en FP16), el adaptador reduce la tasa de error de palabras un 26,13 % relativa respecto al modelo original en el conjunto de evaluación sintético.

Es relevante ahora porque demuestra un flujo de trabajo de especialización de subdominio con datos sintéticos y LoRA sobre un modelo fundacional de OCR, con presupuesto de generación de 2.048 tokens y soporte para inglés y kiswahili. No obstante, es una versión experimental sin licencia declarada y sin evaluación independiente en datos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre GLM-OCR (transformer multimodal image-to-text) |
| Parámetros totales | 1.107.405.824 (modelo fundacional) + 1.572.864 entrenables (adaptador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de generación: 2.048 tokens) |
| Tipos de cuantización | no disponible (modelo fundacional en FP16, adaptador en FP32) |
| Idiomas soportados | inglés (en), kiswahili (sw), interfaces mixtas inglés-kiswahili |
| Licencia | no disponible (el adaptador no declara licencia propia; el modelo fundacional se rige por sus términos originales) |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

GreenDocs-OCR es un adaptador LoRA de rango bajo (1.572.864 parámetros entrenables, aproximadamente un 0,14 % del total del modelo fundacional) acoplado a GLM-OCR, un modelo image-to-text de 1.107.405.824 parámetros. La base se mantiene en FP16 mientras que el adaptador opera en FP32. La generación se limita a un presupuesto de 2.048 tokens por documento.

El entrenamiento se realizó sobre un corpus inicial de 81 páginas sintéticas limpias procedentes de 63 documentos fuente distribuidos en 31 familias de plantillas. Se completaron tres épocas con AdamW, gradient checkpointing, acumulación de gradientes y planificación de tasa de aprendizaje coseno. Se seleccionó la época 2 por su menor tasa de error de caracteres y de palabras en el conjunto de desarrollo. No se utilizaron documentos financieros reales de clientes. La evaluación cubrió 24 documentos fuente sintéticos, 72 representaciones y 78 páginas; la población de evaluación informó la selección del checkpoint, y las pruebas independientes en condiciones reales siguen pendientes.

## Capacidades

- Transcripción de texto (OCR) en documentos de imagen orientada a documentos empresariales y financieros.
- Reconocimiento de facturas de proveedor, facturas sintéticas de estilo eTIMS, recibos minoristas impresos y extractos sintéticos de estilo M-Pesa.
- Transcripción multilingüe en inglés y kiswahili, incluidas interfaces mixtas; las descripciones de producto permanecen predominantemente en inglés.
- Captura precisa de importes monetarios impresos (precisión de importe del 99,66 % y recall del 98,31 % en el conjunto sintético de evaluación).
- Salida image-to-text (transcripción de texto plano), sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión general, audio, modo de razonamiento explícito ni extracción estructurada de campos (marcada como hoja de ruta futura).

## Casos de uso

- Digitalización de facturas de proveedor: el adaptador transcribe facturas impresas de empresas kenianas con interfaces inglés-kiswahili, y su recall de importes del 98,31 % lo hace adecuado para captura de datos con revisión humana posterior.
- Transcripción de recibos minoristas: procesa recibos impresos de comercios locales, reduciendo la tasa de error de palabras respecto a GLM-OCR base en un 26,13 % relativo en el conjunto de evaluación sintético.
- Captura de documentos para ERP con revisión humana: integrable en flujos de entrada de documentos donde la información extraída pasa por verificación humana antes de contabilizarse, tal como recomienda el autor.
- Investigación en inteligencia documental keniana: sirve como punto de partida para estudiar el rendimiento de OCR especializado en dominios financieros de África Oriental con datos sintéticos.
- Extracción de importes en extractos de estilo M-Pesa: el modelo logra un F1 de importe del 98,98 % en el conjunto sintético, útil para pipelines de conciliación que requieran validación posterior.
- Evaluación comparativa de técnicas de adaptación: el adaptador LoRA de 1,5 M de parámetros sobre una base de 1,1 B sirve como referencia reproducible para investigar fine-tuning eficiente en OCR de dominio específico.
- Flujos de digitalización de documentos de cumplimiento en keniano: con revisión humana obligatoria, puede asistir en la preparación de documentación fiscal y contable antes de su presentación.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de evaluación sintético (24 documentos fuente, 72 representaciones, 78 páginas):

| Métrica | GLM-OCR original | GreenDocs-OCR |
|---|---:|---:|
| Tasa de error de caracteres (CER) ↓ | 21,84 % | 14,30 % |
| Tasa de error de palabras (WER) ↓ | 26,60 % | 19,65 % |
| Coincidencia exacta de líneas ↑ | 71,64 % | 88,67 % |
| Coincidencia exacta de valores numéricos ↑ | 92,47 % | 98,43 % |
| Precisión de importe ↑ | 99,64 % | 99,66 % |
| Recall de importe ↑ | 94,44 % | 98,31 % |
| F1 de importe ↑ | 96,97 % | 98,98 % |

La mejora relativa en WER es del 26,13 % frente al modelo fundacional. El intervalo bootstrap agrupado por fuente al 95 % para la mejora de WER fue de 1,19 a 11,83 puntos porcentuales. La evaluación se realizó sobre datos sintéticos y la población de evaluación informó la selección del checkpoint; falta validación independiente en datos reales. La coincidencia de importes evalúa tokens monetarios impresos, pero la asignación correcta de campos no está verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, una base de 1,1 B parámetros en FP16 requiere aproximadamente 2,2 GB solo para pesos, más memoria para el procesador de imagen y activaciones; el adaptador LoRA añade unos 6 MB en FP32.
- GPU recomendadas: no especificadas. El autor recomienda una GPU CUDA, sin modelos concretos.
- GPU de consumo: no se confirma compatibilidad, pero el tamaño de la base (1,1 B) sugiere que cabría en GPUs de consumo con VRAM suficiente; no hay datos verificados.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` con carga automática del modelo fundacional fijado y del adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenDocs-OCR v0.1 | 1,1 B (base) + 1,57 M (LoRA) | no disponible (generación 2.048 tokens) | CER 14,30 %, WER 19,65 % en eval sintética | no disponible | Hugging Face (25 descargas, 0 likes) |
| GLM-OCR (zai-org) | 1.107.405.824 | no disponible | CER 21,84 %, WER 26,60 % en la misma eval | términos originales de GLM-OCR | Hugging Face |
| Otros modelos OCR de dominio específico | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más fiable es contra el propio modelo fundacional, ya que no se dispone de datos de otros modelos OCR de dominio keniano en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental entrenado sobre un conjunto sintético limitado (81 páginas de 63 documentos, 31 familias de plantillas); no se usaron documentos financieros reales de clientes.
- La evaluación se realizó sobre datos sintéticos y la población de evaluación informó la selección del checkpoint; falta prueba independiente en condiciones reales.
- La escritura a mano, los diseños desconocidos, los documentos auténticos de proveedores y las condiciones de captura del mundo real requieren evaluación adicional.
- El modelo puede omitir texto, introducir texto no respaldado, reproducir marcas sintéticas o leer mal importes financieros.
- La asignación correcta de campos en la coincidencia de importes no está verificada; el F1 de importe mide tokens monetarios impresos, no su ubicación semántica.
- Se requiere verificación humana antes de utilizar la información financiera extraída.
- No debe usarse para contabilización financiera autónoma, verificación de identidad ni decisiones de cumplimiento fiscal.
- El adaptador no declara licencia propia; el modelo fundacional se rige por sus términos originales, lo que condiciona el uso comercial.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento sintético con 31 familias de plantillas limita la generalización a diseños fuera de esas plantillas.
- Limitaciones de idioma: inglés y kiswahili, con descripciones de producto predominantemente en inglés; no se documenta soporte de otros idiomas.
- Solo 25 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción ni comunidad de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Issme12/GreenDocs-OCR
- Modelo fundacional GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
- Demo interactiva (Studio): https://huggingface.co/spaces/Issme12/GreenDocs-Studio
- Resultados de evaluación: https://huggingface.co/Issme12/GreenDocs-OCR/blob/main/evaluation_results.json
- Código de inferencia: https://huggingface.co/Issme12/GreenDocs-OCR/blob/main/inference.py
