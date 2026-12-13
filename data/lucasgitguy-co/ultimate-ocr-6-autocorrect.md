# Lucasgitguy-co/Ultimate-OCR-6-Autocorrect

## Resumen

Ultimate-OCR-6-Autocorrect es un adaptador experimental de corrección ortográfica para OCR desarrollado por Lucasgitguy-co. Se construye sobre el modelo Xiaomi-OCR-0 de Xiaomi Research y propone correcciones de texto en neerlandés e inglés a partir de imágenes de documentos. No es un modelo de OCR autónomo: su función es refinar las lecturas producidas por un modelo literal complementario (Ultimate-OCR-6), aplicando un guard de línea que preserva identificadores y evita reescrituras no deseadas.

El modelo parte de una base de aproximadamente 873 millones de parámetros y se distribuye con pesos en safetensors y GGUF, lo que permite su ejecución local mediante llama.cpp con decodificación multimodal. La arquitectura heredada es del tipo image-text-to-text, con un adaptador LoRA de rango 16 que modifica 14 proyecciones lingüísticas del modelo base.

Su relevancia es acotada: se trata de un lanzamiento experimental con cero descargas y un conjunto de validación reducido (192 páginas sintéticas), orientado a flujos de digitalización donde la corrección ortográfica controlada importa más que la cobertura general. La licencia Apache 2.0 facilita su integración, pero los propios autores advierten de que el modelo aislado puede alterar identificadores y reescribir texto fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5, derivada de Xiaomi-OCR-0) con adaptador LoRA |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de inferencia con `-c 8192`) |
| Tipos de cuantizacion | BF16 y GGUF Q8_0 (Q8 recomendado por el autor) |
| Idiomas soportados | neerlandés (nl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (decoder + projector `mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado directamente sobre 14 proyecciones lingüísticas de Xiaomi-OCR-0, con 901.120 parámetros entrenables. La base es un transformer multimodal que procesa pares imagen-texto y genera texto; el adaptador no altera el codificador visual ni la estructura general, solo las capas de proyección del lenguaje. El pipeline declarado es image-text-to-text y la arquitectura subyacente se etiqueta como `qwen3_5`.

El entrenamiento utilizó 192 páginas sintéticas renderizadas localmente, sin documentos personales, páginas de test públicas ni checkpoints previos de Ultimate-OCR. La pérdida de validación descendió de 2,0421 a 0,6244. No se documenta el uso de RLHF ni DPO. En la evaluación con el lector literal y el guard, el par GGUF corrigió 6 de 12 errores ortográficos intencionados en un desafío sintético de cuatro páginas, y el guard preservó los identificadores del lector literal en las cuatro páginas; la propuesta cruda llegó a modificar una dirección de correo. En 18 páginas manuscritas completas, el par Q8 con guard produjo 1.012 errores de carácter sobre 7.913 caracteres, frente a 964 del baseline v5 Q5.

## Capacidades

- Corrección ortográfica de texto OCR en neerlandés e inglés, limitada a una lista de errores revisada.
- Procesamiento de imágenes de documentos y páginas manuscritas como entrada multimodal.
- Generación de propuestas de corrección condicionadas por el texto del lector literal.
- Integración con un guard de línea que preserva identificadores, correos y cadenas sensibles.
- Ejecución local mediante llama.cpp con decodificación multimodal (`llama-mtmd-cli`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalización de archivos históricos neerlandeses: el modelo corrige erratas de OCR en escaneos históricos, siempre que se valide manualmente contra la página original, dado que el autor reporta 1.012 errores de carácter en 18 páginas manuscritas.
- Post-procesado de pipelines OCR en producción: se encadena tras un lector literal y un guard de línea para corregir ortografía sin alterar identificadores, direcciones de correo ni nombres propios.
- Revisión de notas manuscritas modernas: aunque el autor indica que las fotografías de notas neerlandesas modernas aún requieren pruebas independientes, el modelo puede emplearse en entornos controlados con verificación humana.
- Corrección asistida en inglés: para documentos en inglés escaneados, el adaptador propone correcciones sobre la salida del lector literal, con revisión de saltos de línea, fechas y números.
- Integración en herramientas de escritorio tipo Studio: el repositorio GitHub del proyecto ofrece una aplicación de escritorio donde el modelo opera junto al lector literal y el guard.
- Evaluación comparativa de adaptadores OCR: sirve como referencia para medir el impacto de un LoRA de rango 16 sobre un modelo base de OCR, con métricas de pérdida de validación y errores de carácter.
- Prototipado local sin GPU dedicada: los pesos GGUF Q8_0 permiten ejecutar el modelo en hardware de consumo mediante llama.cpp.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion (inicio → fin) | 2,0421 → 0,6244 |
| Errores ortograficos corregidos (desafio sintetico de 4 paginas) | 6 de 12 |
| Preservacion de identificadores con guard | 4 de 4 paginas |
| Errores de caracter en 18 paginas manuscritas (Q8 + guard) | 1.012 sobre 7.913 caracteres |
| Baseline v5 Q5 en el mismo conjunto | 964 errores de caracter |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en BF16 para los 873 millones de parámetros, más el codificador visual y el projector; el repositorio completo ocupa 3,4 GB.
- En GGUF Q8_0, el consumo de memoria ronda los 1 GB para el decoder más el `mmproj.gguf`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`), Transformers con el checkpoint BF16, y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-6-Autocorrect | 873 M | 8.192 | Corrección ortográfica sobre OCR | Apache 2.0 | Hugging Face, GGUF |
| Xiaomi-OCR-0 (base) | no disponible | no disponible | OCR literal image-text-to-text | no disponible | Hugging Face |
| Ultimate-OCR-6 (compañero literal) | no disponible | no disponible | Lectura literal de documentos | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental release" y recomienda usarlo junto al lector literal y el guard de línea.
- El modelo aislado puede cambiar identificadores, introducir símbolos y reescribir el texto fuente; en la evaluación cruda modificó una dirección de correo.
- Los resultados cubren una lista de ortografía revisada pequeña y un conjunto sintético de 192 páginas; la generalización es limitada.
- En páginas manuscritas completas, el par Q8 con guard fue peor que el baseline v5 Q5 (1.012 frente a 964 errores de carácter).
- Las páginas neerlandesas evaluadas son escaneos históricos; las fotografías de notas neerlandesas modernas necesitan pruebas independientes.
- Requiere verificación humana de saltos de línea, nombres, fechas, números y palabras tachadas; una puntuación de confianza o una sugerencia ortográfica no basta.
- Idiomas limitados a neerlandés e inglés.
- Riesgo de alucinación en la propuesta de correcciones: el guard mitiga la reescritura de identificadores, pero no garantiza la fidelidad total al original.
- No se documentan sesgos específicos, pero al entrenarse solo con páginas sintéticas puede no reflejar la variabilidad de documentos reales.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y los errores reportados desaconsejan su uso en producción sin validación extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-6-Autocorrect
- Modelo base Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Repositorio y Studio: https://github.com/Gitguy268/Ultimate-OCR-6
- Modelo compañero literal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-6
- Evaluación completa: https://github.com/Gitguy268/Ultimate-OCR-6/blob/main/benchmarks/notes/README.md
- Ejemplos sintéticos: https://huggingface.co/datasets/Lucasgitguy-co/Ultimate-OCR-6-Synthetic
