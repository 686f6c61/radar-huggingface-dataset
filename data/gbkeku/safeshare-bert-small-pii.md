# gbkeku/safeshare-bert-small-pii

## Resumen

SafeShare BERT-small PII es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto en inglés. Lo desarrolla el autor gbkeku como parte de SafeShare, un proyecto de fin de carrera que sugiere redacciones en capturas de pantalla y mensajes para que una persona las revise antes de compartirlas. El modelo parte de `gravitee-io/bert-small-pii-detection` y se afina completamente sobre el conjunto de datos sintético Nemotron-PII de NVIDIA.

Con 28,5 millones de parámetros, es un modelo compacto pensado para ejecutarse en el navegador mediante ONNX (la demo descarga unos 115 MB en la primera visita). Etiqueta palabras en siete categorías en formato BIO: PERSON, EMAIL, PHONE, ACCOUNT_NUMBER, PAYMENT_CARD, SSN y PASSWORD (esta última cubre también PINs y claves de API).

Su relevancia radica en el enfoque de despliegue: combina el modelo con reglas y una banda de revisión humana, y reporta métricas de fuga de datos sobre un conjunto de test congelado de 10.000 documentos, con una tasa de fuga del 0,64% de las palabras sensibles en el sistema desplegado. No es una garantía de privacidad para producción, sino una herramienta de asistencia a la redacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-small (transformer encoder), cabeza de token classification de 15 etiquetas |
| Parametros totales | 28.508.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 256 tokens con 64 de solapamiento durante el entrenamiento |
| Tipos de cuantizacion | no disponible (se distribuye copia ONNX para el navegador) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-small con una cabeza nueva de 15 etiquetas (7 categorías en formato BIO más la etiqueta exterior), inicializada a partir de las filas de etiquetas correspondientes del modelo base `gravitee-io/bert-small-pii-detection` (commit `f8c27a85c51c0168f07b9dcf00265bf0a4097939`). Se realizó un fine-tuning completo (todos los pesos actualizados), lo que a 28,5M de parámetros requiere menos de una hora en una única T4, por lo que no se recurrió a métodos más ligeros como cuerpo congelado o LoRA.

Los datos provienen de Nemotron-PII de NVIDIA (licencia CC BY 4.0), ejecución de datos `20261111T013302Z-e38b2785`, con 79.598 documentos de entrenamiento. Las etiquetas de origen se mapearon a las siete categorías y el resto quedó como texto ordinario. Los hiperparámetros fueron: 2 épocas, tasa de aprendizaje 5e-05, batch 32, ventanas de 256 tokens con 64 de solapamiento y semilla 42, totalizando 7.654 pasos en una Tesla T4 (0,50 horas GPU). El mejor checkpoint se eligió por F2 medio por categoría a nivel de palabra (checkpoint-6000, 0,9786). El código de entrenamiento corresponde al commit `b4a1064d1cb539df45eea3c3ad537355d89c8605` del repositorio github.com/gbkeku/safeshare, ejecución `maxlen256-20261112T041953Z`.

## Capacidades

- Detección de PII en texto inglés con siete categorías: PERSON, EMAIL, PHONE, ACCOUNT_NUMBER, PAYMENT_CARD, SSN y PASSWORD.
- La categoría PASSWORD cubre contraseñas, PINs y claves de API.
- La categoría PAYMENT_CARD cubre números de tarjeta y códigos de seguridad.
- Etiquetado en formato BIO a nivel de token, apto para extracción de spans.
- Umbrales por categoría en `thresholds.json`, elegidos en validación por mejor F2 (recall ponderado el doble que la precisión).
- Banda de revisión: los spans entre el umbral y el suelo de revisión de cada categoría se marcan para revisión humana en lugar de ignorarse.
- Integración con OCR (Tesseract 5.3.4) para procesar capturas de pantalla de extremo a extremo.
- Ejecución en el navegador mediante copia ONNX (etiqueta `v1-web`), sin subir datos a servidores.
- No soporta tool calling, agentes, visión nativa ni audio; la visión se aborda externamente vía OCR.

## Casos de uso

- Redacción de capturas de pantalla antes de compartirlas: el modelo etiqueta los tokens sensibles del texto extraído por OCR y SafeShare enmascara las regiones de imagen correspondientes, pidiendo revisión humana antes de exportar el PNG.
- Redacción de mensajes y texto pegado: el usuario pega un mensaje y el modelo sugiere qué palabras cubrir, con la banda de revisión marcando los spans dudosos para que la persona decida.
- Saneamiento de logs y tickets de soporte: antes de adjuntar capturas o texto a un informe, el modelo detecta correos, teléfonos, números de cuenta y claves de API que deberían ocultarse.
- Cumplimiento interno de privacidad en flujos de revisión: como paso previo a la revisión humana, el modelo reduce la exposición de datos personales en documentos que circulan por correo o chat.
- Procesamiento local en el navegador para datos sensibles: al ejecutarse con ONNX y Tesseract en la pestaña, permite redactar capturas sin que salgan del dispositivo, útil en entornos con restricciones de subida de datos.
- Preprocesado en pipelines de publicación de contenido: integrado como filtro previo a la publicación de capturas en documentación o soporte, con revisión de la banda para minimizar fugas.
- Anonimización asistida de corpus de texto en inglés: el modelo marca spans de PII para que un revisor los sustituya, aprovechando su recall estricto del 0,991 en el sistema desplegado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test congelado (10.000 documentos, intervalos bootstrap del 95% por grupo de origen), puntuado una sola vez desde la etiqueta `v1-frozen` (commit `3d4b96059144eaeb9705ee7b5e96053f4484d2bf`):

| Sistema | Recall estricto | Precisión estricta | Tasa de fuga de palabras | Tasa de sobremascarado |
|---|---|---|---|---|
| Solo modelo | 0,9880 [0,9821; 0,9916] | 0,9762 [0,9732; 0,9789] | 0,94% [0,65; 1,34] | 0,05% [0,04; 0,05] |
| Modelo + reglas | 0,9893 [0,9833; 0,9928] | 0,8832 [0,8780; 0,8881] | 0,86% [0,57; 1,26] | 0,19% [0,18; 0,20] |
| Modelo + reglas + banda de revisión (desplegado) | 0,9914 [0,9855; 0,9948] | 0,8676 [0,8619; 0,8730] | 0,64% [0,39; 1,04] | 0,24% [0,22; 0,25] |

Recall por categoría:

| Categoría | Solo modelo | Desplegado |
|---|---|---|
| PERSON | 0,985 | 0,987 |
| EMAIL | 0,995 | 0,996 |
| PHONE | 0,994 | 1,000 |
| ACCOUNT_NUMBER | 0,986 | 0,990 |
| PAYMENT_CARD | 0,993 | 0,994 |
| SSN | 0,993 | 0,998 |
| PASSWORD | 0,971 | 0,986 |

Capturas de pantalla de extremo a extremo (390 capturas de test renderizadas, Tesseract 5.3.4 y sistema desplegado; un elemento cuenta como fugado si se cubre menos del 90%):

| Formato | Elementos fugados | Capturas con fuga | Sobremascarado | Abstención |
|---|---|---|---|---|
| PNG | 1,68% [0,23; 4,32] | 2,82% [1,00; 5,21] | 0,37% | 0,51% |
| JPEG | 3,64% [0,32; 9,78] | 3,08% [1,05; 5,42] | 0,38% | 0,26% |

## Requisitos de hardware

- Inferencia en CPU viable: con 28,5M de parámetros, el modelo ocupa aproximadamente 110 MB en fp32 y menos de 60 MB en fp16; la demo web descarga unos 115 MB en la primera visita.
- GPU no imprescindible: el entrenamiento completo se realizó en una única Tesla T4 en 0,50 horas GPU; para inferencia basta CPU o GPU consumer de gama baja.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU dedicada; la VRAM necesaria es mínima (del orden de cientos de MB).
- Despliegue: transformers con safetensors, ONNX Runtime para navegador o servidor, y exportación a otros runtimes compatibles; no se documentan opciones específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el modelo está pensado para procesar ventanas de 256 tokens con solapamiento de 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SafeShare BERT-small PII | 28,5M | ventanas de 256 tokens | Apache 2.0 | Detección de 7 categorías de PII en inglés, con umbrales y banda de revisión |
| gravitee-io/bert-small-pii-detection (base) | 28,5M (aprox.) | no disponible | Apache 2.0 | Detección de PII; base del fine-tuning |
| Nemotron-PII (dataset de NVIDIA) | no aplica (dataset) | no aplica | CC BY 4.0 | Conjunto de datos sintético de PII usado para el entrenamiento |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento numérica.

## Limitaciones y advertencias

- Solo detecta siete categorías; no detecta direcciones, fechas de nacimiento, identificadores nacionales, datos de salud ni otras categorías especiales.
- No está pensado para redacción desatendida ni para ofrecer garantías legales o de cumplimiento.
- Entrenado con datos sintéticos, lo que infla las métricas respecto al uso real; la propia model card lo advierte.
- Los números de tarjeta del entrenamiento no pasan el checksum de Luhn que sí pasan las tarjetas reales, por lo que el modelo aprendió la forma y el contexto de la tarjeta, no su validez.
- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación y de falsos positivos/negativos: la tasa de fuga desplegada es del 0,64% de palabras y el sobremascarado del 0,24% en test; en capturas reales con OCR la fuga sube al 1,68% (PNG) y 3,64% (JPEG).
- La banda de revisión y los suelos no están en este repositorio sino en `configs/serving.json` de SafeShare; usar argmax en lugar de los umbrales da resultados distintos a los reportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece ninguna garantía de privacidad; para producción conviene validar con datos propios y mantener revisión humana.
- Modelo con 0 descargas y 1 like en el momento de la ficha; ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbkeku/safeshare-bert-small-pii
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/gbkeku/Safeshare
- Repositorio del proyecto: https://github.com/gbkeku/safeshare
- Modelo base: https://huggingface.co/gravitee-io/bert-small-pii-detection
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
