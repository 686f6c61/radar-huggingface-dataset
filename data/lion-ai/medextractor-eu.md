# lion-ai/medextractor-eu

## Resumen

MedExtractorEuroFat (ID `lion-ai/medextractor-eu`) es un modelo de extracción de información estructurada sobre texto clínico y biomédico, desarrollado por lion-ai a partir de `google/gemma-4-E2B-it`. Su particularidad es que no funciona como un NER cerrado: recibe un texto y una lista de campos definidos por el usuario (nombre, tipo y descripción en lenguaje natural) y devuelve, en una sola pasada, el span exacto del texto que corresponde a cada campo o `null` si el campo no aparece. Los campos de tipo lista devuelven todas las menciones coincidentes.

Técnicamente es un encoder bidireccional derivado de Gemma 4 E2B al que se ha añadido una cabeza de enrutamiento de 5,2 millones de parámetros. Almacena 4,6B de parámetros (2,8B corresponden a tablas de embeddings) y activa 1,9B por token. Admite hasta 8.192 tokens de contexto y 32 campos por pasada, y cubre 15 idiomas europeos, con especial énfasis en polaco y en el resto de lenguas de la UE.

Su relevancia actual radica en que resuelve la extracción zero-shot de esquemas abiertos en dominios clínicos sin necesidad de reentrenar: el autor reporta 64,8 F1 de media en 15 corpus biomédicos no vistos en entrenamiento y 67,6 F1 en 20 benchmarks clínicos y de NER europeos retenidos, con un throughput de 88 notas clínicas por segundo en una GPU. La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional derivado de Gemma 4 E2B con máscara de atención bidireccional y cabeza de extracción (routing head de 5,2M de parámetros) |
| Parámetros totales | 4,6B almacenados (2,8B en tablas de embeddings) |
| Parámetros activos | 1,9B por token (más 5,2M de la cabeza de enrutamiento) |
| Longitud de contexto | 8.192 tokens de entrada; máximo 32 campos por pasada (los textos más largos se truncan) |
| Tipos de cuantización | No disponible (la model card solo documenta `bfloat16` en CUDA/MPS y `float32` en CPU) |
| Idiomas soportados | pl, en, de, fr, it, es, pt, ca, nl, cs, sv, ro, uk, ru, tr |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, pero lo convierte en un encoder bidireccional: en lugar de generar texto token a token, aplica una máscara de atención bidireccional sobre la secuencia de entrada y añade una cabeza de enrutamiento de 5,2M de parámetros que, para cada campo consultado, selecciona los tokens de inicio y fin del span correspondiente. El resultado es una extracción extractiva pura: el modelo no puede inventar texto, solo devolver subcadenas literales del documento o `null`. Los campos se declaran con nombre, tipo (`text`, `number`, `date`, `duration`, `list[...]`) y una descripción en lenguaje natural que puede redactarse en cualquier idioma europeo e incluso fijar convenciones de span (por ejemplo, la mención más externa o el registro completo frente al valor aislado).

El entrenamiento se realizó exclusivamente sobre datasets públicos y notas sintéticas, nunca sobre historiales reales de pacientes, según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta un mecanismo de decisión por umbrales (`null_threshold` por defecto 0,3 y `list_threshold` por defecto 0,7) que controla cuándo un campo se devuelve vacío, lo que permite ajustar el equilibrio entre falsos positivos y cobertura sin reentrenar. La evaluación se realizó sobre splits de test bloqueados, puntuados una sola vez tras fijar todas las decisiones en datos de desarrollo.

## Capacidades

- Extracción zero-shot de campos definidos por el usuario sobre texto clínico y biomédico, sin entrenamiento específico por esquema.
- Tipos de campo soportados: `text`, `number`, `date`, `duration` y `list[...]` (que devuelve todas las menciones coincidentes).
- NER biomédico zero-shot con etiquetas de entidad desnudas (recomendado `list_threshold=0.3` en ese caso).
- Extracción de spans exactos con opción de devolver offsets de caracteres, score y probabilidad de `null` (`with_spans=True`).
- Multilingüismo cruzado: las descripciones de los campos pueden escribirse en un idioma distinto al del documento (el autor reporta 78,0 F1 con nombres de campo en polaco sobre notas en inglés).
- Procesamiento de documentos largos: hasta 8.192 tokens y 32 campos por pasada, con sub-batching automático por presupuesto de tokens (`max_batch_tokens=16384`) al pasar una lista de documentos.
- Capacidad de abstención: devuelve `null` o lista vacía cuando el campo no está presente en el texto (el autor reporta 0,0% de falsos rellenos en notas clínicas fuera de distribución).
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente extractivo.

## Casos de uso

- Estructuración de notas clínicas en historia electrónica: se pasa la nota completa (hasta 8.192 tokens) con un esquema de campos como edad, fecha de ingreso, medicación actual, medicación suspendida, alergias o diagnóstico, y el modelo devuelve los spans exactos listos para volcar a campos estructurados sin revisión manual de cada mención.
- Codificación de variables para estudios observacionales: sobre corpus de notas en varios idiomas europeos, se define un esquema común de variables (por ejemplo, presión arterial, frecuencia cardíaca, temperatura, hallazgos de exploración) y se extraen de forma homogénea, lo que evita mantener un NER distinto por idioma.
- Extracción de entidades biomédicas en literatura científica: con etiquetas de entidad desnudas (fármaco, enfermedad, gen, proteína) y `list_threshold=0.3`, el modelo actúa como NER zero-shot sobre corpus no vistos, sin anotación previa.
- Normalización de fármacos y dosis en farmacia hospitalaria: campos de tipo `text` y `list[text]` con descripciones que fijan la convención de span (nombre del fármaco frente a dosis) permiten separar principio activo y posología en una sola pasada.
- Enrutamiento y triaje de documentación clínica multilingüe: al admitir descripciones en cualquier idioma europeo, se puede consultar un mismo esquema en polaco sobre notas en inglés o alemán, útil en entornos hospitalarios con plantillas y documentación en lenguas distintas.
- Anonimización y revisión de datos sensibles: la extracción de identificadores (fechas, edades, nombres de familiares, localizaciones) con offsets de caracteres (`with_spans=True`) facilita localizar y enmascarar fragmentos antes de compartir un dataset.
- Preprocesado para pipelines de IA clínica: como paso previo a un LLM generativo, el modelo convierte texto libre en un diccionario de campos verificables, reduciendo el riesgo de alucinación en la etapa posterior.
- Procesamiento por lotes de alto volumen: con 88 notas clínicas por segundo en una GPU y sub-batching automático, es viable reprocesar archivos históricos completos de un hospital en horas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se evaluaron sobre splits de test bloqueados.

| Evaluación | MedExtractorEuroFat | Referencia comparada |
|---|---|---|
| NER biomédico zero-shot, media en 15 corpus no vistos en entrenamiento | 64,8 F1 | Gemma 4 31B con prompt: 64,0; MedExtractor Liquid: 63,8; modelos GLiNER: más de 11 puntos por debajo |
| Media en 20 benchmarks clínicos y de NER europeos retenidos | 67,6 F1 | MedExtractor Liquid: 38,9 |
| Alemán (DE) | 73,3 F1 | No disponible |
| Francés (FR) | 71,4 F1 | No disponible |
| Portugués (PT) | 69,0 F1 | No disponible |
| Catalán (CA) | 68,8 F1 | No disponible |
| Italiano (IT) | 65,8 F1 | No disponible |
| Polaco (PL) | 65,3 F1 | No disponible |
| Español (ES) | 55,9 F1 | No disponible |
| Notas clínicas polacas de esquema abierto | 81,8 F1 | MedExtractor Liquid: 40,7 |
| Nombres de campo en polaco sobre notas en inglés | 78,0 F1 | MedExtractor Liquid: 20,0 |
| Precisión de span exacto | 94,9% | No disponible |
| Falsos rellenos en notas clínicas fuera de distribución | 0,0% | No disponible |
| Throughput | 88 notas clínicas/s en una GPU | 2,2× GLiNER2-large; 9,5× Gemma 4 31B servido con vLLM en la misma tarjeta |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es extractivo y no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Tamaño del repositorio: 9,3 GB.
- Precisión recomendada: `torch.bfloat16` en CUDA y Apple Silicon (MPS); `torch.float32` en CPU.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El autor reporta 88 notas clínicas por segundo en una única GPU sin identificar el modelo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta uso con la librería `transformers` (versión 5.0 o superior, con soporte de Gemma 4) y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo; la comparación con Gemma 4 31B servido con vLLM se refiere al modelo competidor, no a MedExtractorEuroFat.
- Latencia y throughput: 88 notas clínicas por segundo en una GPU, 2,2 veces el throughput de GLiNER2-large y 9,5 veces el de Gemma 4 31B con vLLM en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedExtractorEuroFat | 4,6B almacenados, 1,9B activos por token | 8.192 tokens, 32 campos | 64,8 F1 en 15 corpus biomédicos; 67,6 F1 en 20 benchmarks europeos; 88 notas/s | CC-BY-NC-4.0 | Hugging Face (`lion-ai/medextractor-eu`) |
| MedExtractor Liquid | No disponible | No disponible | 63,8 F1 en 15 corpus biomédicos; 38,9 F1 en 20 benchmarks europeos; 40,7 F1 en notas polacas | No disponible | No disponible |
| Gemma 4 31B (con prompt) | 31B | No disponible | 64,0 F1 en 15 corpus biomédicos; 9,5× más lento que MedExtractorEuroFat con vLLM | No disponible | Hugging Face (`google/gemma-4-E2B-it` es el base; el 31B no se detalla) |
| GLiNER2-large | No disponible | No disponible | Más de 11 puntos F1 por debajo en NER biomédico zero-shot; 2,2× más lento | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier despliegue en producto, servicio de pago o entorno hospitalario con ánimo de lucro requiere una licencia distinta.
- No es un dispositivo médico. El autor advierte explícitamente de que se entrenó y evaluó solo con datasets públicos y notas sintéticas, nunca con historiales reales de pacientes, y de que toda salida debe verificarse antes de usarse en atención clínica.
- Riesgo de alucinación estructural: al ser extractivo no puede inventar texto, pero sí puede seleccionar un span incorrecto o devolver `null` cuando el campo existe. Los umbrales `null_threshold` y `list_threshold` condicionan ese equilibrio y deben calibrarse por dominio.
- Límite de contexto: los textos de más de 8.192 tokens se truncan, y solo se admiten 32 campos por pasada; los esquemas más amplios requieren varias pasadas.
- Cobertura lingüística desigual: el español obtiene 55,9 F1 frente a 73,3 en alemán o 71,4 en francés, por lo que el rendimiento en castellano es notablemente inferior al de otras lenguas europeas del mismo modelo.
- Dependencia de código remoto: requiere `trust_remote_code=True` y `transformers >= 5.0` con soporte de Gemma 4, lo que introduce riesgo de ejecución de código del autor y restringe la portabilidad a otros runtimes.
- Repositorio de 9,3 GB y recuento de parámetros sin verificar: conviene medir el consumo real de memoria antes de planificar el despliegue.
- Sin benchmarks generales publicados: no hay datos de MMLU, HumanEval ni GSM8K, y el modelo no está diseñado para generación, razonamiento ni código.
- Adopción muy baja en el momento de la ficha (45 descargas, 1 like): no hay evidencia comunitaria independiente que respalde las cifras del autor.

## Enlaces

- Hugging Face: https://huggingface.co/lion-ai/medextractor-eu
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Recursos de ejemplo citados en la model card: https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_dark.png y https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_light.png
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
