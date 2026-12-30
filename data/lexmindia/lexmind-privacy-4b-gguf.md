# LexMindIA/LexMind-Privacy-4B-GGUF

## Resumen
LexMind Privacy 4B es un modelo derivado de Qwen3.5-4B (vía Unsloth) especializado en revisión de privacidad y desidentificación de textos en portugués de Brasil. Lo desarrolla LexMind Cursos e Treinamentos Ltda. (Brasil), y la versión publicada es un GGUF cuantizado en Q5_K_M de 3,18 GB, con el ajuste BR-02 ya incorporado en los pesos, tokenizador y plantilla de conversación de Qwen3.5, sin proyector de imágenes.

El modelo combina dos tareas: enmascaramiento directo de identificadores (nombres, CPF, RG, PIS/PASEP, matrícula, correo, teléfono) y revisión contextual, en la que estima el riesgo de reidentificación indirecta según destinatario, finalidad y registros auxiliares, devolviendo estructura JSON con nivel de riesgo, detecciones, pistas y retención de hechos. Es relevante ahora porque permite ejecutar esta revisión de forma local con latencia media de 4,85 s por documento en hardware de consumo, sin enviar documentos con datos personales a servicios externos.

En el protocolo sintético del autor, combina 118/120 (98,33%) de aciertos integrales en el test principal y 67/74 (90,54%) en el de regresión. Se publica bajo licencia Apache 2.0 y no incluye evaluación de generalización a documentos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, fine-tuning del base unsloth/Qwen3.5-4B) |
| Parámetros totales | 4B (denominación nominal; no se publica desglose numérico) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2.048 tokens recomendados en el protocolo de evaluación (hasta 1.024 de salida) |
| Tipos de cuantización | GGUF Q5_K_M (publicada); Q4_K_M, Q6_K, Q6_K calibrada y BF16 evaluadas internamente |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño (pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `LexMind-Privacy-4B-Q5_K_M.gguf`, 3,18 GB) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen3.5-4B` y se ajusta mediante QLoRA supervisado con rangos puestos a 8, alfa 16, dropout 0 y lote efectivo de un ejemplo. La version BR-01 usó 200 ejemplos procedentes de siete categorías del Privacy Filter BR Dataset v8.1 (Lucian Fialho) y otros 700 ejemplos contextuales; 395 de estos últimos incorporaron frases generadas localmente con Qwen4-35B-A3B, mientras que los gabaritos se definieron mediante reglas. La BR-02 retomó el adaptador BR-01 y añadió 600 ejemplos reutilizados y 1.200 nuevos. Cada ronda se entrenó durante una época, con tasas de aprendizaje de 0,0001 y 0,00005.

El entrenamiento se ejecutó en Unsloth Studio sobre un GMKtec EVO-X1 Pro con GPU integrada Radeon 890M y 64 GB de RAM. En la segunda ronda, la pérdida de validación sobre 240 ejemplos distintos bajó de 0,00832727 en el paso 180 a 0,00320314 en el paso 1.800. Después del ajuste se compararon adaptadores y se seleccionó la cuantización Q5_K_M; el autor indica que también cambiaron la fusión de pesos y el ejecutor entre BR-01 y BR-02, por lo que las diferencias de precisión y tiempo no son atribuibles solo a la cuantización.

## Capacidades
- Enmascaramiento directo de identificadores de personas: nombres, CPF, RG, PIS/PASEP, matrícula, correo electrónico y teléfono, sustituidos por marcadores.
- Revisión contextual de privacidad: estima riesgo de reidentificación considerando destinatario, finalidad y registros auxiliares consultables por terceros.
- Clasificación de riesgo en cuatro niveles (alto, medio, bajo e indeterminado), con el campo `indireta` indicando si la identificación indirecta se confirma.
- Campo `sensivel` independiente del nivel de riesgo.
- Generación de propuesta de `texto_protegido` y de campo `pistas`.
- Retención de hechos, valores y autoría de cada acción durante la redacción.
- Salida estructurada en JSON (verificada en el protocolo de evaluación: estructura, riesgo, detección, pistas y retención de hechos).
- Modo de razonamiento desactivable (la evaluación se realizó con razonamiento desactivado).
- No incluye capacidades de visión ni de audio: el GGUF contiene modelo, tokenizador y plantilla de conversación del Qwen3.5, sin proyector de imágenes.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Protección de expedientes en hospitales y clínicas: el modelo permite revisar localmente registros con nombres, matrículas y datos de contacto, de modo que el documento nunca sale del equipo; se apoya en la evaluación de documentos de sector hospitalario incluida en el protocolo del autor.
- Redacción de expedientes académicos: universidades que deben compartir historiales o informes con terceros pueden aplicar la revisión contextual para detectar combinaciones de pistas (por ejemplo, cargo y comisión) que identifiquen a un estudiante o docente.
- Revisión previa a la publicación de contratos y actas de empresa: el modelo enmascara CPF, RG y correo y marca riesgo indirecto; el resultado se presenta como propuesta para revisión humana antes de cualquier divulgación.
- Evaluación de cumplimiento de LGPD: la salida JSON con nivel de riesgo, detecciones, pistas y retención de hechos puede servir de evidencia documental en una revisión de conformidad, siempre acompañada de revisión humana.
- Canalización en local de bajo coste: el archivo GGUF de 3,18 GB admite ejecución en CPU con soporte `qwen35` y en GPU integrada (el autor usó llama.cpp build 13729 con Vulkan en Radeon 890M, ocho hilos, un petición a la vez, lotes de 256 y microlotes de 128), con media de 4,85 s por documento en el conjunto de 120.
- Procesado puntual con requisitos de reproducibilidad: configuración documentada (2.048 tokens de contexto total, hasta 1.024 de salida, temperatura 0,01, top-k 1, top-p 1, semilla 57, razonamiento desactivado, caché de prompt desactivado) facilita repetir ensayos sobre conjuntos sintéticos sencillos.
- Evaluación de riesgo de reidentificación en informes técnicos: el modelo detecta combinaciones como tiempo de espera de un reparo junto con funciones de inspección y pertenencia a comisiones, que pueden revelar identidades sin datos explícitos.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre conjuntos sintéticos, con criterios automáticos (estructura JSON, riesgo, detección, pistas y retención de hechos en revisión contextual; coincidencia con texto de referencia y conteo correcto de marcadores en enmascaramiento):

| Versión | Test principal | Test de regresión | Tiempo medio en el principal |
|---|---:|---:|---:|
| BR-01 LoRA | 41/120 | 59/74 | 36,02 s |
| BR-02 LoRA | 120/120 | 70/74 | 34,25 s |
| BR-02 Q4_K_M | 116/120 | Sin evaluación completa | 4,22 s |
| BR-02 Q5_K_M | 118/120 (98,33%) | 67/74 (90,54%) | 4,85 s |

Composición de los tests: el principal reúne 90 documentos contextuales y 30 de enmascaramiento directo, con 40 documentos por sector (empresas, hospitales y universidades); el de regresión reúne 24 contextuales y 50 directos.

En los mismos 90 casos contextuales, el tiempo acumulado pasó de 64 min 28 s con BR-01 a 8 min 37 s con Q5, y los aciertos de 19 a 89. Frente a Q4_K_M, la Q5 recuperó tres errores, añadió un falso positivo de identificación indirecta (B0074) y dejó visible parte de un PIS sintético (B0091), con un incremento de tamaño del 12,86%. En regresión, Q5_K_M presentó pérdidas de contenido, pistas residuales, errores de clasificación y una diferencia de formato. Q6_K, Q6_K calibrada y GGUF BF16 acertaron, cada una, 6 de 12 casos seleccionados (información parcial en la model card).

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware
- Tamaño del archivo publicado: 3,18 GB (Q5_K_M), por lo que la inferencia requiere margen adicional para caché de prompt y contexto (2.048 tokens en el protocolo recomendado).
- Ejecución verificada por el autor: GMKtec EVO-X1 Pro con GPU integrada Radeon 890M y 64 GB de RAM, llama.cpp build 13729 compilado con Vulkan, ocho hilos, un petición por vez, lotes de 256 tokens y microlotes de 128.
- VRAM estimada para inferencia: no disponible de forma explícita; se deduce a partir del tamaño del archivo cuantizado, no de una medición publicada.
- GPU recomendadas: no disponibles; el autor solo documenta la Radeon 890M integrada y no publica pruebas en A100, H100, RTX 4090 ni similares.
- Compatibilidad con GPU de consumo: razonablemente viable en GPUs de consumo con 6-8 GB de memoria por el tamaño del archivo. No obstante, el autor usa una iGPU con 64 GB de RAM del sistema y no publica estimaciones de VRAM ni resultados con tarjetas discretas.
- Opciones de despliegue: llama.cpp con soporte `qwen35` (versión verificada: build 13729); el archivo incluye tokenizador y plantilla de conversación del Qwen3.5. No se documentan pruebas con vLLM, Ollama o TGI.
- Latencia y throughput: 4,85 s de media por documento en el test principal de 120 casos, sin contar carga del modelo ni revisión humana. El tiempo acumulado de 90 casos contextuales fue de 8 min 37 s con Q5.
- Precisión de la instrucción: cargar solo el archivo GGUF (el ajuste ya está incorporado) y ejecutar en un runner compatible con `qwen35`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LexMind Privacy 4B Q5_K_M | 4B nominales | 2.048 tokens recomendados | 118/120 principal y 67/74 regresión (sintéticos) | Apache 2.0 | Hugging Face, GGUF |
| Base unsloth/Qwen3.5-4B | 4B | No disponible | Sin ajuste de privacidad documentado | No disponible en la información | Hugging Face |
| LexMind Privacy 4B BR-02 LoRA | 4B | No disponible | 120/120 principal y 70/74 regresión | Apache 2.0 (según la model card) | Adaptador no publicado como archivo independiente en la información |
| LexMind Privacy 4B Q4_K_M | 4B nominales | 2.048 tokens | 116/120 principal; sin evaluación completa en regresión | Apache 2.0 | Evaluada internamente |
| Qwen4-35B-A3B | 35B (A3B) | No disponible | Usado para generar frases de entrenamiento | No disponible | Referenciado en el entrenamiento |

El autor no publica otros modelos comparables ni resultados frente a herramientas especializadas de privacidad; la comparativa disponible se limita a las variantes internas del propio ajuste.

## Limitaciones y advertencias
- Los resultados miden un protocolo sintético; la generalización a documentos reales, textos largos, imágenes, OCR e instrucciones adversarias requiere una evaluación propia.
- Los tests literales pueden dejar pasar cambios de contenido o de sentido no detectados por los criterios automáticos.
- El campo `pistas` puede repetir datos personales de forma literal: la respuesta completa y los registros de ejecución deben protegerse igual que el documento original.
- Riesgo de falsos positivos de identificación indirecta (documentado en el caso B0074) y de filtración parcial de identificadores, como un PIS sintético visible (caso B0091).
- En regresión se observaron pistas residuales, errores de clasificación, pérdidas de contenido y diferencias de formato.
- Solo se soporta portugués (con foco en portugués brasileño); no se documenta cobertura multilingüe.
- La ventana de contexto recomendada es de 2.048 tokens totales, con hasta 1.024 de salida: los documentos largos quedan fuera del protocolo validado.
- La decisión de compartir un documento y la evaluación de conformidad con la LGPD dependen del contexto y de revisión humana; el modelo es una herramienta de revisión asistida, no un dictamen.
- No incluye visión, OCR ni proyector de imágenes: el GGUF solo contiene modelo, tokenizador y plantilla de conversación.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de responsabilidad del autor y la evaluación de cumplimiento normativo no están cubiertas por el modelo.
- El repositorio y el modelo se publicaron el 2026-12-30 con licencia Apache 2.0; no consta metadatos de evaluación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LexMindIA/LexMind-Privacy-4B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/lucianfialho/privacy-filter-br-dataset
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de llama.cpp (ejecutor recomendado): https://github.com/ggerganov/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
