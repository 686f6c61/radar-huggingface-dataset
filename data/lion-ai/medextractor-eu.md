# lion-ai/medextractor-eu

## Resumen

MedExtractor EU es un modelo de extracción de información clínica y biomédica desarrollado por lion-ai, construido a partir de un encoder bidireccional derivado de Gemma 4 E2B al que se le añade una cabeza de extracción (routing head). El modelo recibe un texto clínico y una lista de campos definidos por el usuario (nombre, tipo y descripción) y devuelve, en una sola pasada, el span exacto del texto para cada campo o `null` si el campo no aparece. Los campos de tipo lista devuelven todos los spans coincidentes.

Su relevancia radica en que resuelve la extracción estructurada zero-shot sobre notas clínicas en múltiples idiomas europeos sin necesidad de reentrenamiento por esquema. Con 1.9B de parámetros activos por token (4.6B almacenados, incluyendo 2.8B en tablas de embeddings) y una ventana de 8.192 tokens, el modelo promedia 64.8 F1 en 15 corpus biomédicos no vistos en entrenamiento, por delante de un Gemma 4 31B con prompting (64.0) con una dieciseisava parte de su tamaño activo. Está publicado bajo licencia Apache 2.0 y entrenado exclusivamente con datos abiertos de uso comercial seguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional basado en Gemma 4 E2B con cabeza de extracción (routing head) |
| Parametros totales | 4.6B almacenados (2.8B en tablas de embeddings) |
| Parametros activos | 1.9B por token + 5.2M en la cabeza de routing |
| Longitud de contexto | 8.192 tokens (textos más largos se truncan); hasta 32 campos por pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, en, de, fr, it, es, pt, ca, nl, cs, sv, ro, uk, ru, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, utilizado como encoder de texto con máscara de atención bidireccional, y le añade una cabeza de extracción que enruta cada campo solicitado hacia un span del documento de entrada. El pipeline declarado es `token-classification`, con soporte para extracción de spans, NER zero-shot y QA extractiva. Los tipos de campo admitidos son `text`, `number`, `date`, `duration` y `list[...]`. Las descripciones de los campos pueden redactarse en cualquier idioma europeo e incluso especificar convenciones de span (por ejemplo, mención más externa o valor únicamente).

El modelo fue entrenado exclusivamente con datasets públicos y notas sintéticas, nunca con registros reales de pacientes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que todas las métricas se evaluaron en splits de test bloqueados y puntuados una sola vez tras fijar todas las decisiones de diseño. El modelo base es `google/gemma-4-E2B-it` y la inferencia requiere `transformers >= 5.0` con soporte para Gemma 4.

## Capacidades

- Extracción de campos definidos por el usuario en una sola pasada: devuelve el span exacto o `null` para cada campo.
- NER biomédico zero-shot sobre esquemas abiertos, sin reentrenamiento por conjunto de etiquetas.
- Soporte de campos de tipo lista que devuelven todos los spans coincidentes.
- Manejo de documentos largos: hasta 8.192 tokens y 32 campos por pasada, con sub-batching automático por presupuesto de tokens (`max_batch_tokens=16384`).
- Multilingüe: entrenado y evaluado en 15 idiomas europeos; el idioma de las descripciones de campo no tiene que coincidir con el del documento (por ejemplo, campos en polaco sobre notas en inglés).
- Control de umbrales configurable: `null_threshold` (0.3 por defecto) y `list_threshold` (0.7 por defecto; 0.3 recomendado para NER con etiquetas desnudas).
- Salida con offsets de caracteres, score y probabilidad de nulo mediante `with_spans=True`.
- No se mencionan capacidades de generación de texto libre, visión, audio, tool calling ni razonamiento multi-paso; el modelo es específicamente extractivo.

## Casos de uso

- **Estructuración de notas clínicas en hospitales**: pasar una nota en texto libre junto con un esquema de campos (edad, fecha de ingreso, medicación activa, medicación suspendida, alergias) y obtener valores estructurados en una sola llamada. Es adecuado porque devuelve spans exactos verificables y marca como `null` los campos ausentes.
- **NER biomédico sin anotación**: aplicar el modelo sobre corpus de literatura biomédica con etiquetas desnudas (fármacos, enfermedades, genes) usando `list_threshold=0.3`, sin necesidad de entrenar un modelo específico por dominio.
- **Extracción multilingüe en redes sanitarias europeas**: procesar notas en alemán, francés, portugués, catalán, italiano, polaco o español con un único modelo y un mismo esquema de campos, lo que simplifica el mantenimiento frente a pipelines por idioma.
- **Esquemas multilingües cruzados**: consultar notas en inglés con descripciones de campo en polaco (el modelo obtiene 78.0 F1 en ese escenario), útil en equipos con personal mixto o en migraciones de sistemas.
- **Procesamiento por lotes de historiales largos**: con 88 notas clínicas por segundo en una GPU y sub-batching automático, es viable procesar volúmenes de notas de hasta 8.192 tokens en pipelines de ingesta nocturna.
- **Prellenado de formularios clínicos y de investigación**: extraer variables de estudios observacionales (dosis, duración de tratamiento, antecedentes familiares) desde informes en texto libre, con offsets de caracteres para trazabilidad y revisión humana.
- **Anonimización y revisión previa**: usar la extracción de spans con offsets para localizar identificadores o entidades sensibles antes de otros procesos, aprovechando la precisión de span exacto (94.9%) y la tasa nula de falsos llenados en notas fuera de distribución (0.0%).

## Benchmarks y rendimiento

| Evaluacion | MedExtractor EU | Referencia |
|---|---|---|
| NER biomédico zero-shot (media en 15 corpus no vistos) | 64.8 F1 | Gemma 4 31B con prompting: 64.0; MedExtractor Liquid: 63.8; GLiNER: >11 puntos por debajo |
| Media en 20 splits clínicos y NER europeos retenidos | 67.6 F1 | MedExtractor Liquid: 38.9 |
| Alemán (split clínico/NER europeo) | 73.3 F1 | no disponible |
| Francés | 71.4 F1 | no disponible |
| Portugués | 69.0 F1 | no disponible |
| Catalán | 68.8 F1 | no disponible |
| Italiano | 65.8 F1 | no disponible |
| Polaco | 65.3 F1 | no disponible |
| Español | 55.9 F1 | no disponible |
| Notas clínicas polacas con esquema abierto | 81.8 F1 | MedExtractor Liquid: 40.7 |
| Campos en polaco sobre notas en inglés | 78.0 F1 | MedExtractor Liquid: 20.0 |
| Precisión de span exacto en notas fuera de distribución | 94.9% | no disponible |
| Tasa de falsos llenados en notas fuera de distribución | 0.0% | no disponible |
| Throughput en una GPU | 88 notas clínicas/s | 2.2× GLiNER2-large; 9.5× Gemma 4 31B con vLLM en la misma tarjeta |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita en la model card. Con 4.6B parámetros almacenados, en `bfloat16` se requiere aproximadamente 9.2 GB de pesos más overhead de activaciones; en `float32` (CPU) el doble.
- **GPU recomendadas**: no se especifican modelos concretos; la model card indica ejecución en CUDA con `bfloat16` y en Apple Silicon (MPS) con `bfloat16`, y en CPU con `float32`.
- **Consumer GPU**: no confirmado por el autor; por tamaño de pesos en `bfloat16` (≈9.2 GB) encajaría en tarjetas con 12 GB o más, aunque no hay dato oficial.
- **Opciones de despliegue**: la model card muestra uso directo con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`), requiere `transformers >= 5.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 88 notas clínicas por segundo en una GPU; 2.2× más rápido que GLiNER2-large y 9.5× más rápido que Gemma 4 31B servido con vLLM en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER zero-shot | Licencia | Notas |
|---|---|---|---|---|---|
| MedExtractor EU | 4.6B almacenados / 1.9B activos | 8.192 tokens | 64.8 F1 (15 corpus); 67.6 F1 (20 splits europeos) | Apache 2.0 | Multilingüe europeo, 88 notas/s en GPU |
| Gemma 4 31B (con prompting) | 31B | no disponible | 64.0 F1 | no disponible | 9.5× más lento que MedExtractor EU en la misma GPU |
| MedExtractor Liquid | no disponible | no disponible | 63.8 F1 (15 corpus); 38.9 F1 (20 splits europeos) | no disponible | Muy inferior en idiomas europeos y esquemas polacos |
| GLiNER (familia) | no disponible | no disponible | >11 puntos por debajo de MedExtractor EU | no disponible | Referencia en NER zero-shot |

## Limitaciones y advertencias

- **No es un dispositivo médico**: la model card advierte explícitamente que se debe verificar cada salida antes de usarla en atención clínica.
- **Entrenamiento solo con datos públicos y sintéticos**: nunca se entrenó con registros reales de pacientes, por lo que el rendimiento en distribuciones clínicas reales puede diferir.
- **Truncamiento**: los textos de más de 8.192 tokens se truncan; los documentos más largos requieren segmentación previa.
- **Límite de campos**: máximo 32 campos por pasada.
- **Rendimiento desigual por idioma**: el español obtiene 55.9 F1 en los splits europeos, notablemente por debajo de alemán (73.3) o francés (71.4).
- **Riesgo de alucinación de spans**: aunque la tasa de falsos llenados en notas fuera de distribución es 0.0%, el modelo puede devolver spans incorrectos o parciales; conviene usar `with_spans=True` para revisar offsets y scores.
- **Dependencia de versión**: requiere `transformers >= 5.0` con soporte para Gemma 4 y `trust_remote_code=True`, lo que implica ejecutar código remoto.
- **Sin datos de cuantización**: no se documentan formatos GGUF ni cuantizaciones oficiales, lo que limita el despliegue en entornos con poca VRAM.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Gemma 4 tiene sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/medextractor-eu
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
