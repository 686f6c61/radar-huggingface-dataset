# medalion-tech/pl-med-asr-postprocessor

## Resumen

`pl-med-asr-postprocessor` (v4) es un modelo de generación de texto en polaco desarrollado por medalion-tech, especializado en el postprocesado de transcripciones médicas generadas por motores ASR (Whisper, VoxMedic, wav2vec2/CTC). Su función es corregir terminología clínica distorsionada fonéticamente, unir palabras compuestas médicas polacas fragmentadas, normalizar cifras y unidades (ITN, por ejemplo "pięćdziesiąt mikrogramów" → `50 mcg`), restaurar puntuación y mayúsculas en salidas CTC crudas, resolver autocorrecciones dictadas por el médico y eliminar bucles de repetición de Whisper.

El modelo está construido sobre `Qwen/Qwen3.5-0.8B` (752.393.024 parámetros según los metadatos del Hub), con una ventana de contexto no especificada en la información disponible, y se distribuye bajo licencia Apache 2.0 en formatos safetensors y GGUF. Su relevancia actual radica en que añade una capa determinista de verificación clínica (`ClinicalDiffGuard` v4, con un diccionario de 245.868 formas polacas y médicas verificadas) y un filtrado por confianza a nivel de token, lo que reduce la sobrecorrección sobre texto limpio y protege frente a errores clínicos silenciosos como negaciones o confusiones de fármacos LASA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB), GGUF Q4_K_M (535 MB); BF16 en PyTorch |
| Idiomas soportados | pl (polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y se ajusta específicamente para la tarea de postprocesado de ASR médico en polaco. La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5_text`, por lo que no se puede confirmar si emplea mecanismos adicionales como atención lineal o decodificación especulativa.

El entrenamiento de la versión v4 se realizó sobre 51.568 pares de real speech procedentes de cuatro motores ASR: `whisper-large-v3-turbo`, `whisper-medium`, `openai/whisper-small` (29.924 grabaciones de entrenamiento) y `jonatasgrosman/wav2vec2-large-xlsr-53-polish`. Se añadieron 2.021 ejemplos dirigidos de palabras compuestas fragmentadas, autocorrecciones sin puntuación y modo `conservative_verbatim`. El motor `VoxMedic` quedó completamente excluido del entrenamiento para servir como conjunto de evaluación no visto. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacada es la capa determinista `ClinicalDiffGuard` v4, con un diccionario de 245.868 formas polacas y médicas verificadas (`pl_verified_words.txt.gz`), que permite fusiones seguras de compuestos con preposiciones de una letra (`w turnie → wtórnie`, `o późnień → opóźnień`, `to rakochirurgicznie → torakochirurgicznie`) manteniendo bloqueos en fusiones erróneas (`w stanie`, `i amiodaron`). Además, el modelo incorpora un campo `loop_detected: bool` en la respuesta de API para señalar la detección y recorte de bucles de repetición de Whisper.

## Capacidades

- Generación de texto y corrección de transcripciones ASR en polaco.
- Corrección de terminología médica y nombres de fármacos con errores fonéticos, compuestos fragmentados y diacríticos polacos ausentes.
- Normalización de cifras, dosis y unidades (ITN): `mg`, `mcg`/`µg`, `ml`, `mmHg`, `%`.
- Reconstrucción de puntuación y mayúsculas en transcripciones CTC crudas (`wav2vec2`).
- Resolución de autocorrecciones dictadas ("przepraszam", "poprawka", "to znaczy") preservando negaciones clínicas ("stosuje Metformax, nie Glucophage").
- Eliminación de bucles de repetición de Whisper, con señalización mediante `loop_detected`.
- Soporte de lista opcional de términos de referencia (`terms`), por ejemplo fármacos del paciente o diccionario de la consulta.
- Protección frente a errores clínicos silenciosos mediante `ClinicalDiffGuard` (bloqueo de sustituciones de fármacos LASA, negaciones y alucinaciones de cifras/unidades).
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión, audio ni etiquetas think en la información disponible.

## Casos de uso

- AI Scribe para consultas médicas: el modelo actúa como capa de postprocesado local tras Whisper o wav2vec2 para convertir dictados crudos en notas clínicas con terminología correcta, dosis normalizadas y puntuación, reduciendo el cWER de 12,33% a 9,40% en `whisper-large-v3-turbo`.
- Dictado de informes radiológicos y cardiológicos: corrige distorsiones fonéticas como "Osuchowo szmerpę chężykowy" → "Osłuchowo szmer pęcherzykowy" y unifica compuestos médicos polacos, manteniendo la fidelidad del contenido clínico.
- Sistemas EDM/HIS de consulta: integrado como servicio de normalización de texto antes de almacenar la nota en la historia clínica, con el campo `loop_detected` para marcar transcripciones problemáticas y revisarlas manualmente.
- Corrección de transcripciones CTC sin puntuación: para pipelines basados en `wav2vec2`, el modelo reduce el cWER de 39,55% a 29,56% y el formatted WER en 17,24 puntos porcentuales, añadiendo puntuación y mayúsculas ausentes.
- Protección de seguridad clínica en producción: `ClinicalDiffGuard` bloquea sustituciones de fármacos LASA (por ejemplo, `Imigran` frente a `Imuran`) y preserva negaciones, con 0 errores de negación y 0 sustituciones LASA en el paquete de 130 pruebas de seguridad.
- Resolución de autocorrecciones dictadas: convierte "pięćdziesiąt, przepraszam, sto miligramów" en `100 mg`, evitando que el médico tenga que editar manualmente la nota.
- Despliegue en CPU para entornos con recursos limitados: la versión GGUF Q8_0 (812 MB) ofrece 100,0% de coincidencia textual con PyTorch BF16 y una mediana de 556 ms en CPU de 8 hilos; Q4_K_M (535 MB) reduce la latencia a 448 ms con 95,0% de coincidencia.
- Limpieza de transcripciones generales con lista de términos: el soporte de `terms` permite sesgar la corrección hacia el vocabulario de una especialidad o de un paciente concreto sin degradar texto no médico (`bigos` non-med con +0,03 pp en turbo/VoxMedic).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba no visto `final2281` (1.681 grabaciones médicas + 600 generales `bigos`):

| Motor ASR | cWER v3 | cWER v4 | Variación | Términos médicos (reparaciones/daños) |
|---|---|---|---|---|
| whisper-large-v3-turbo | 12,33% | 9,40% | −2,93 pp | +349 / −13 (26,8×) |
| whisper-medium | 14,27% | 11,45% | −2,82 pp | +554 / −11 (50,4×) |
| VoxMedic (no visto) | 7,36% | 6,22% | −1,13 pp | +78 / −7 (11,1×) |
| wav2vec2 (CTC crudo) | 39,55% | 29,56% | −10,00 pp | no disponible |

Otros resultados reportados:

| Prueba | Resultado v4 |
|---|---|
| Safety Suite (130 pruebas deterministas) | 128/130 (98,46%) |
| Clean500 (500 enunciados limpios) | 99,2% sin tocar |
| GGUF Q8_0 vs PyTorch BF16 | 100,0% coincidencia textual (100/100) |
| GGUF Q8_0 latencia CPU 8 hilos | mediana 556 ms |
| GGUF Q4_K_M latencia CPU 8 hilos | mediana 448 ms (95,0% coincidencia) |
| Errores de negación / sustituciones LASA / alucinaciones cifras | 0 / 0 / 0 |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Con 752 M de parámetros, en BF16 el peso ronda 1,5 GB; las cuantizaciones GGUF ocupan 812 MB (Q8_0) y 535 MB (Q4_K_M).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM en BF16 y en torno a 1 GB en GGUF.
- Cabe en GPU consumer: sí, dado el tamaño de 0,75 B de parámetros y las cuantizaciones de 535-812 MB.
- Opciones de despliegue: GGUF (compatible con llama.cpp y Ollama), safetensors para PyTorch, endpoints compatibles según el tag `endpoints_compatible`. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: en CPU de 8 hilos, mediana de 556 ms con Q8_0 y 448 ms con Q4_K_M. No se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-med-asr-postprocessor v4 | 752 M | no disponible | Safety Suite 128/130 (98,46%); cWER 9,40% en turbo | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-9B zero-shot | ~9 B (más de 10× mayor) | no disponible | Safety Suite 105/130 | no disponible | no disponible |
| pl-med-asr-postprocessor v3 | no disponible | no disponible | Safety Suite 124/130; cWER 12,33% en turbo | Apache 2.0 | versión anterior del mismo modelo |

La comparativa con otros modelos de postprocesado ASR médico en polaco no está disponible en la información proporcionada. El dato más relevante es que la versión v4 supera a `Qwen3.5-9B` zero-shot en el paquete de seguridad clínica (128/130 frente a 105/130) pese a ser más de diez veces menor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para minimizar alucinaciones de cifras y unidades (0 casos en el Safety Suite), pero no se reportan tasas de alucinación en texto libre fuera de ese conjunto.
- Limitaciones de contexto o idioma: el modelo solo soporta polaco (`pl`); no se especifica la longitud de contexto, lo que impide garantizar el comportamiento en dictados muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base `Qwen/Qwen3.5-0.8B`.
- Caveats para producción: el modelo depende de la capa determinista `ClinicalDiffGuard` y del diccionario de 245.868 formas; su comportamiento fuera de ese vocabulario no está garantizado. La cuantización Q4_K_M reduce la coincidencia textual al 95,0%, por lo que en entornos clínicos conviene usar Q8_0 o BF16. El modelo está orientado a postprocesado de ASR médico y no debe usarse como generador clínico autónomo ni como sustituto de revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/medalion-tech/pl-med-asr-postprocessor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de evaluación asociado (referenciado en la model card): `guard.py` y `pl_verified_words.txt.gz` dentro del repositorio del modelo.
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
