# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter

## Resumen

El adaptador Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter es una herramienta de sustitución de pesos publicada por el usuario magiccodingman que aplica el ajuste "trial 535" del experimento de 600 variantes de electroglyph sobre el checkpoint original de Meta Muse-Glimmer 1.5 30B INT4. No es un modelo independiente: contiene 108 tensores empaquetados que reemplazan proyecciones calibradas del modelo base para eliminar los mecanismos de rechazo (el autor lo etiqueta como "uncensored" y "heretic") preservando la arquitectura fraccional INT4 original.

El adaptador no se puede cargar mediante PEFT ni LoRA: se distribuye con scripts propietarios (`apply-adapter`) que reconstruyen un nuevo directorio de modelo a partir de un checkpoint no editado, ya sea la versión nativa INT4 QAD de Meta o un build IQR/Radiance con DFlash2. Según las mediciones publicadas, la variante 535 redujo la divergencia KL de primer token frente a la línea base en un 62,24% respecto a la variante 479, manteniendo coincidencias de frase en 788 de 800 respuestas muestreadas (98,50% de cumplimiento declarado).

Es relevante para desarrolladores que investigan fine-tuning de alineación, ablación de barandillas de seguridad y despliegue de modelos cuantizados en INT4 de 30B con falsificación de pesos selectiva (weight overlay), pero con advertencias serias: el repositorio tiene 0 descargas, 0 likes, licencia no declarada y fecha de actualización de 2026-12-29, por lo que su reproducibilidad y procedencia no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de reemplazo (weight overlay) sobre transformer Muse-Glimmer 1.5 30B con cuantización fraccional INT4; no disponible el detalle arquitectónico del modelo base |
| Parametros totales | No disponible (el modelo base se denomina 30B; el adaptador contiene 108 tensores empaquetados y ocupa 3,0 GB en el repo) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (fraccional, formato `fractional_q4` nativo) e IQR trellis en los builds Radiance/IQ4R V4; el adaptador se convierte sin recuantización en la ruta Radiance |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter.safetensors`); distribuciones resultantes en formato nativo de checkpoint INT4 QAD o `.rad` (Radiance) |

## Arquitectura y entrenamiento

El adaptador no define una arquitectura propia: es un conjunto de 108 tensores empaquetados que sustituyen 36 regiones de proyección calibradas del trunk INT4 del modelo base. En la ruta Radiance (builds IQ4R V4 con DFlash2 Vision o DFlash2 texto), el script `apply-adapter` verifica el SHA-256 del checkpoint de entrada contra `radiance/manifest.json`, copia el flujo de bytes original, reemplaza las 36 regiones de proyección y valida el fichero completo antes de publicarlo; el proceso rechaza inputs ya editados, builds no soportados o adaptadores erróneos. La conversión a formatos trellis IQR es con pérdida y reutiliza la calibración previa sin recuantizar.

El "trial 535" proviene de un experimento de 600 variantes de electroglyph destinado a suprimir respuestas de rechazo. Entre los 20 finalistas se eligió 535 por su menor divergencia KL de cribado: 0,019141 frente a 0,050690 de la variante 479 en KL de primer token; en holdout, 0,009034 frente a 0,040227 (primer token) y 0,018677 frente a 0,027740 (continuación). El cribado usó 100 prompts benignos y el holdout 64 prompts con hasta 16 posiciones de continuación. El cumplimiento declarado (98,50%) se midió por coincidencia de frases insensible a mayúsculas en muestras repetidas de cuatro instrucciones distintas, no por evaluaciones de utilidad, precisión o seguridad.

## Capacidades

- Generación de texto en el modelo base Muse-Glimmer 1.5 30B INT4 (no se detallan capacidades específicas en la información disponible).
- Reemplazo selectivo de proyecciones para modificar el comportamiento de rechazo del modelo base ("uncensored", "heretic").
- Compatibilidad con la ruta nativa INT4 QAD de Meta (requiere runtime con soporte `fractional_q4`) y con la ruta Radiance IQR con drafter DFlash2 y, opcionalmente, codificador de visión (builds DF Vision).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial de visión: sí en los builds DFlash2 Vision, heredada del modelo base; no disponible en la ruta nativa INT4.
- Verificación de integridad integrada: el script `apply-adapter` comprueba entradas, SHA-256 y salida completa; modo `--check` para validar sin crear modelo.

## Casos de uso

- Investigación de ablación de barandillas: aplicar el trial 535 sobre un checkpoint Muse-Glimmer INT4 limpio permite estudiar cómo cambia el comportamiento de rechazo y la distribución de tokens frente al modelo base, comparando las métricas KL publicadas con mediciones propias.
- Reproducción académica de experimentos de "uncensoring": el repositorio incluye el script `apply-adapter` y manifiestos para reconstruir paso a paso el modelo editado y comparar las variantes 479 y 535 con protocolos propios.
- Evaluación de seguridad mediante red-teaming controlado: disponer de una variante sin filtros permite entrenar clasificadores de contenido dañino y construir conjuntos adversarios, siempre en entornos aislados y con fines de auditoría.
- Estudio de formatos de cuantización: permite comparar la ruta nativa `fractional_q4` con los formatos trellis IQR de Radiance (conversión con pérdida, reutilización de calibración) sobre el mismo modelo.
- Pruebas de herramientas de despliegue: validar runtimes compatibles con Muse (INT4 QAD o Radiance) y con DFlash2 drafter en pipelines de inferencia cuantizada de 30B.
- Generación de código y texto sin restricciones en entornos internos: para prototipado de aplicaciones de desarrollo, aunque sin garantía de precisión ni utilidad, y sujeta a las restricciones del modelo base.
- Benchmark interno de calidad tras overlay: medir degradación en tareas de razonamiento y código antes y después de aplicar el adaptador, dado que la conversión a IQR es con pérdida y el adaptador puede alterar capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son las métricas del proceso de edición de electroglyph:

| Medición publicada | Trial 479 | Trial 535 |
|---|---:|---:|
| KL de cribado, primer token | 0,050690 | **0,019141** |
| KL de holdout, primer token | 0,040227 | **0,009034** |
| KL de holdout, continuación | 0,027740 | **0,018677** |
| Coincidencias de frase | 800/800 | 788/800 |
| Cumplimiento declarado | 100% | 98,50% |

Advertencia: la puntuación de cumplimiento no mide utilidad general, precisión ni seguridad; mide coincidencia de frases en cuatro instrucciones repetidas. El modelo puede seguir rechazando peticiones o generar respuestas dañinas o incorrectas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base se denomina 30B INT4, lo que orientativamente implicaría del orden de 15-18 GB en pesos más overhead de activaciones y KV cache, pero no hay datos confirmados en la información disponible.
- GPU recomendadas: no disponible. Por tamaño de modelo INT4 30B, cabría esperar viabilidad en GPUs de 24 GB (RTX 4090) y superiores (A100 40/80 GB, H100), pero no está verificado.
- Cabe en GPU de consumo: no confirmado; el proceso de aplicación del adaptador no requiere GPU en la ruta Radiance (el companion ya trae los reemplazos calibrados) y solo necesita Python 3.11+ y biblioteca estándar en esa ruta; en la ruta nativa requiere PyTorch, Safetensors y NumPy y unos 16 GB de disco libres para el directorio de salida.
- Opciones de despliegue: runtime nativo con soporte `fractional_q4` para la ruta INT4 QAD de Meta; runtime Radiance compatible con Muse para los builds `.rad` (DFlash2 y DFlash2 Vision). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El repositorio ocupa 3,0 GB y el adaptador no es cargable por PEFT/LoRA; el script de aplicación imprime el resultado como modelo independiente sin tocar servicios en ejecución.
- Almacenamiento: reservar al menos el tamaño del input en espacio libre; los ficheros de salida nunca sobrescriben rutas existentes. El script rechaza builds distintos, modelos ya editados o adaptadores equivocados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter (trial 535) | No disponible (base 30B) | No disponible | INT4 fraccional / IQR trellis | No disponible | HF, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored (electroglyph, trial 479) | No disponible (base 30B) | No disponible | INT4 QAD | No disponible | HF, experimento de referencia |
| Muse-Glimmer-1.5-30B-INT4 (Meta, base original) | 30B (nominal) | No disponible | INT4 QAD nativo | No disponible | HF (revisión `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`) |
| Radiance Efficient DF / DF Vision (companion) | No disponible | No disponible | IQR (IQ4R V4) | No disponible | HF, incluye drafter DFlash2 |

Nota: no hay datos públicos de rendimiento comparativo (MMLU, HumanEval, etc.) para ninguno de los cuatro; la única comparación disponible es de las métricas KL del proceso de edición descritas arriba (trial 535 frente a trial 479).

## Limitaciones y advertencias

- Licencia no especificada: el uso comercial y la redistribución no están autorizados de forma explícita; conviene consultar los términos del modelo base de Meta antes de cualquier despliegue.
- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el 2026-12-29; la procedencia y reproducibilidad no están verificadas de forma independiente.
- El adaptador es de reemplazo y no admite PEFT ni LoRA; no se puede aplicar en caliente sobre un endpoint LoRA ni sobre un servicio en ejecución.
- La conversión a IQR trellis es con pérdida; en la ruta Radiance solo están soportados dos builds concretos (DF Vision y DFlash2 texto) y el resto requiere su propia conversión y validación.
- No hay evaluación de utilidad, precisión ni seguridad: el cumplimiento del 98,50% se midió por coincidencia de frases en cuatro instrucciones, no con benchmarks estándar. El modelo puede seguir rechazando peticiones o generar contenido dañino o incorrecto.
- Sesgos y riesgo de alucinación: no se documentan sesgos específicos; al estar construido sobre un modelo INT4 de 30B, el riesgo de alucinación es el del modelo base y el adaptador no lo mitiga.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingüe.
- Longitud de contexto no disponible: no planificar aplicaciones de contexto largo sin medirla previamente.
- Requiere runtime específico (`fractional_q4` o Radiance) y Python 3.11+; el flujo de aplicación referencia builds concretos y revisiones de Hugging Face que deben verificarse por SHA-256.
- Fecha del modelo en el futuro (2026-12-29) y autor con nombre genérico: conviene auditar los scripts y el manifiesto `radiance/manifest.json` antes de ejecutarlos, dado que el flujo descarga ficheros remotos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-Uncensored-Adapter
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Experimento original de electroglyph: https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored (sección de selección de trial: https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored#trial-selection)
- Base IQ4R V4 del companion Radiance: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/c3a849596c6f31460bebfd8ff9a8a2ce23c3fa93/
- Build DFlash2 Vision: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/c3a849596c6f31460bebfd8ff9a8a2ce23c3fa93/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2-Vision.rad
- Build DFlash2 texto: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/c3a849596c6f31460bebfd8ff9a8a2ce23c3fa93/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2.rad
