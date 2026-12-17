# hmaniak/WhiteStyle-DentalGemma-4B-VL

## Resumen

WhiteStyle-DentalGemma-4B-VL es un adaptador LoRA de tipo PEFT (formato safetensors, 131,25 MB) que se aplica sobre el modelo base google/gemma-3-4b-it para convertir un VLM multimodal generalista en un asistente especializado en radiografías panorámicas dentales longitudinales. Lo desarrolla hmaniak a partir de datos desidentificados de la clínica WhiteStyle Dental Clinic (Seúl, Corea del Sur), con 20 años de seguimiento (2006-2026) y pares de radiografías de 3 a 20,37 años de evolución.

El adaptador resuelve una tarea muy concreta: comparar dos radiografías panorámicas apiladas en una imagen de 896×896 (línea base T0 arriba, seguimiento T_last abajo) y emitir un JSON estructurado con recuentos de implantes, supervivencia, explantaciones y pérdida de hueso marginal. Se entrenó con QLoRA 4-bit NF4 sobre 2.639 pares de entrenamiento con partición estricta por paciente, y se validó sobre 289 pares no vistos. Su relevancia radica en que demuestra un flujo de ajuste fino 100 % local y de bajo coste (una RTX 3080 Ti Laptop de 16 GB) para un dominio clínico sensible, sin subir imágenes de pacientes a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre VLM multimodal google/gemma-3-4b-it (r=16, alpha=32) |
| Parametros totales | 32,79M parámetros entrenables en el adaptador (0,76 % del base); totales del modelo base no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion, computo en bf16 |
| Idiomas soportados | en, ko, ja |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre google/gemma-3-4b-it, un modelo de visión-lenguaje entrenado por Google, y añade módulos LoRA de rango 16 y alpha 32. La entrada es una imagen compuesta de 896×896 píxeles que apila la radiografía panorámica basal (T0) y la de seguimiento (T_last), lo que permite al modelo razonar sobre la evolución longitudinal en una sola pasada. El entrenamiento se realizó con QLoRA en 4-bit NF4 con doble cuantizacion y cómputo bf16, durante 1 época con LR coseno de 2e-4, sobre 2.639 pares de entrenamiento y 289 pares de validación con cero solapamiento de pacientes.

El proceso se ejecutó íntegramente en local sobre una NVIDIA GeForce RTX 3080 Ti Laptop (16 GB VRAM), con un pico de 11,29 GB y 718,84 minutos de tiempo total, sin coste de nube y sin subir ninguna imagen de paciente a infraestructura externa. La pérdida final fue de 0,1797 en entrenamiento y 0,1343 en evaluación retenida, con generalización monótona entre los pasos 55, 110 y 165. Como control de privacidad se aplicó enmascarado de las esquinas con OCR local (0 verificados) y pseudonimización de identificadores solo en RAM; el repositorio no distribuye imágenes ni PHI de pacientes.

## Capacidades

- Generación de texto estructurado en JSON a partir de imágenes médicas, con tasa de validez de esquema del 99,65 % en el conjunto retenido.
- Análisis de radiografías panorámicas dentales en pares longitudinales (basal frente a seguimiento).
- Recuento de implantes en T0 y T_last, con coherencia aritmética interna del 100 % (supervivientes + explantados = total en T0).
- Detección de presencia de implantes en el seguimiento (T_last > 0) con F1 de 0,9829.
- Estimación de pérdida de hueso marginal (MBL ≥ 2,0 mm) y detección de explantaciones, aunque con recall nulo en la versión v1 (ver limitaciones).
- Capacidad multimodal de entrada imagen-texto a texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés, coreano y japonés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Auditoría retrospectiva de cohortes de implantes: el modelo procesa pares de radiografías de seguimiento y emite JSON con recuentos y supervivencia, lo que permite reconstruir series longitudinales de forma automatizada y offline.
- Triaje de presencia de implantes en consulta: con una F1 de 0,9829 en detección de implantes en T_last, sirve como cribado previo que el odontólogo revisa antes de la lectura detallada.
- Resumen estructurado basal-seguimiento para historia clínica: genera un registro JSON homogéneo (recuentos, explantaciones, MBL) que se integra en sistemas de información clínica sin postprocesado complejo.
- Investigación clínica con datos sensibles: al ejecutarse 100 % en local sobre una GPU de 16 GB, permite analizar radiografías sin enviar PHI a servicios en la nube.
- Control de calidad de bases de datos radiográficas: la coherencia aritmética del 100 % y la validez de esquema del 99,65 % lo hacen útil para detectar pares mal etiquetados o inconsistentes.
- Docencia y formación odontológica: permite ilustrar la evolución de implantes y la pérdida de hueso marginal con casos reales anonimizados y salidas estructuradas verificables.
- Seguimiento de cohortes de larga duración (3-20 años): el formato de entrada apilado T0/T_last está diseñado específicamente para comparar radiografías separadas por décadas.

## Benchmarks y rendimiento

Evaluación sobre WhiteStyle-DentalBench-289 (289 pares de pacientes no vistos, 896×896, decodificación greedy con do_sample=False):

| Metrica | Resultado |
|---|---|
| Validez estricta de esquema JSON | 99,65 % (288/289) |
| Consistencia aritmética interna (survived + explanted == t0_total) | 100,0 % |
| Recuento de implantes en T0: exact match / MAE | 72,22 % / 0,441 |
| Recuento de implantes en T_last: exact match / MAE | 45,83 % / 0,8854 |
| MAE de implantes con supervivencia intacta | 0,4306 |
| MAE de implantes nuevos colocados | 0,8299 |
| Presencia de implante (T_last > 0): accuracy / F1 | 97,22 % / 0,9829 (P=0,9787, R=0,9871) |
| Detección de explantación radiográfica: accuracy / F1 | 97,92 % / 0,0 (TP=0, FP=0, FN=6, TN=282) |
| Pérdida de hueso marginal (MBL ≥ 2,0 mm): accuracy / F1 | 99,65 % / 0,0 (TP=0, FP=0, FN=1, TN=287) |

No se han publicado comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumió un pico de 11,29 GB con QLoRA 4-bit NF4 sobre el modelo base de 4B; la inferencia en 4-bit debería situarse por debajo de esa cifra, aunque no se publica una medición específica de inferencia.
- GPU recomendadas: el propio autor entrenó en una NVIDIA GeForce RTX 3080 Ti Laptop (16 GB VRAM); tarjetas de 16 GB o más son el entorno de referencia. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM con cuantizacion 4-bit NF4.
- Opciones de despliegue: el ejemplo oficial usa transformers (AutoModelForImageTextToText, AutoProcessor) con BitsAndBytesConfig y peft (PeftModel). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tiempo de entrenamiento de referencia: 718,84 minutos para 1 época sobre 2.639 pares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea dental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhiteStyle-DentalGemma-4B-VL | LoRA de 32,79M sobre base de 4B | no disponible | F1 0,9829 en presencia de implante; 99,65 % validez JSON | gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it (base) | 4B | no disponible | no disponible (sin ajuste dental) | gemma | Hugging Face |
| Alternativas VLM médicas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Recall nulo en eventos raros: en la versión v1, la detección de explantaciones y de MBL ≥ 2,0 mm obtiene TP=0 (F1=0,0) por el fuerte desbalance de clases (6/288 explantaciones, 1/288 eventos de MBL). El autor indica que se requiere sobremuestreo balanceado (v2) y revisión radiográfica obligatoria por un odontólogo.
- No es un dispositivo médico autónomo: está destinado a investigación clínica, auditoría radiográfica longitudinal y apoyo a la decisión; nunca sustituye el examen clínico, la CBCT 3D ni el diagnóstico de un dentista colegiado.
- Idiomas limitados a inglés, coreano y japonés; no se documenta soporte de español.
- Licencia gemma: sujeta a los términos de la licencia Gemma de Google, con obligaciones de atribución y restricciones de uso comercial que deben revisarse antes de producción.
- Riesgo de alucinación en recuentos: el exact match en T_last es del 45,83 % (MAE 0,8854), por lo que los recuentos de seguimiento no deben tomarse como exactos sin verificación.
- Longitud de contexto no documentada, lo que impide evaluar su comportamiento en conversaciones largas.
- El repositorio no incluye imágenes ni PHI de pacientes; cualquier uso requiere obtener las radiografías por canales clínicos autorizados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/hmaniak/WhiteStyle-DentalGemma-4B-VL
- Whitepaper oficial de la clínica (coreano): https://whitestyle.com/whitebook/implant-survival-20yr
- Whitepaper oficial de la clínica (japonés): https://whitestyle.com/whitebook/ja/implant-survival-20yr
- Atlas de mortalidad dental estratificado por edad, n=20.034 (coreano): https://whitestyle.com/whitebook/tooth-mortality-atlas
- Atlas de mortalidad dental estratificado por edad, n=20.034 (japonés): https://whitestyle.com/whitebook/ja/tooth-mortality-atlas
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
