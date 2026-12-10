# Lucasgitguy-co/OCR-KEV-MLX

## Resumen

OCR-KEV-MLX es una conversión al formato MLX del modelo OCR-KEV, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de clasificación de documentos orientado a tareas de OCR (reconocimiento óptico de caracteres) en el contexto de vulnerabilidades conocidas (KEV, *Known Exploited Vulnerabilities*), según las etiquetas del repositorio. El modelo emplea una arquitectura personalizada, no estándar, lo que condiciona fuertemente su integración en herramientas convencionales.

Este repositorio no contiene un modelo nuevo entrenado desde cero, sino contenedores sin pérdida (*lossless*) de los tensores ya entrenados del modelo original OCR-KEV, preservando nombres, formas y tipos de datos. La verificación de integridad se realiza mediante hashes SHA-256 registrados en `parameters.json`. La relevancia de esta versión radica en ofrecer los mismos pesos en formato MLX para su uso en hardware Apple Silicon, manteniendo equivalencia bit a bit con el checkpoint original.

El modelo es de autoría individual, con licencia Apache 2.0, y cuenta con un volumen de descargas muy bajo (41 en el momento de la consulta) y ningún *like*. No se dispone de información pública sobre tamaño de parámetros, longitud de contexto ni idiomas soportados en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Personalizada (custom), no compatible con llama.cpp, Ollama ni mlx-lm |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (contenedores sin pérdida de los tensores originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (contenedores de tensores; exportables a PyTorch vía `tensor_export.py`) |

## Arquitectura y entrenamiento

La arquitectura es explícitamente descrita como personalizada por el autor, lo que implica que no sigue las convenciones de los transformers estándar ni es ejecutable directamente por runners genéricos como llama.cpp, Ollama o mlx-lm. El repositorio MLX no aporta detalles sobre el diseño interno de la red (número de capas, dimensiones, mecanismos de atención), y la información disponible no permite reconstruirla.

En cuanto al entrenamiento, este repositorio no entrena el modelo: replica los pesos del checkpoint original OCR-KEV (commit `ed09625`), verificados tensor a tensor (376 tensores en 2 ficheros) como idénticos valor a valor. La documentación remite a la carpeta `training/` del proyecto para detalles sobre el proceso de entrenamiento y el *fine-tuning*, y a `calibration/README.md` para la calibración aplicable. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de documentos, según la etiqueta `document-classification` del repositorio.
- Procesamiento OCR en el contexto de vulnerabilidades conocidas (KEV), según las etiquetas `ocr` y `kev`.
- Exportación de pesos a arrays MLX y a state dict de PyTorch mediante `tensor_export.py` (`load_weights` y `torch_state`).
- Verificación de integridad de pesos mediante SHA-256.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo *thinking* ni otras capacidades especiales.

## Casos de uso

- Clasificación de documentos técnicos de seguridad: el modelo puede emplearse para etiquetar documentos relacionados con vulnerabilidades explotadas (KEV), aprovechando su especialización declarada en esa taxonomía.
- Extracción OCR en pipelines de seguridad: integrado en flujos que digitalizan boletines, avisos o informes y requieren clasificación posterior, siempre que se use el código del proyecto para cargar los pesos.
- Ejecución en hardware Apple Silicon: al estar en formato MLX, permite desplegar la inferencia en equipos Mac con GPU unificada, útil para entornos de desarrollo locales sin GPU dedicada.
- Investigación y reproducibilidad: los contenedores sin pérdida y los hashes SHA-256 permiten auditar que los pesos coinciden con el checkpoint original, adecuado para trabajos académicos que exigen trazabilidad.
- Conversión a otros formatos: la exportación a state dict de PyTorch facilita integrar el modelo en frameworks de investigación propios.
- Fine-tuning sobre dominios específicos: la documentación de `training/` permite adaptar el modelo a nuevos corpus de documentos, partiendo de pesos verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que, al ser los pesos idénticos al checkpoint original, los resultados de la tarjeta de OCR-KEV aplican sin cambios a esta copia MLX, pero no se transcriben cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el número de parámetros).
- GPU recomendadas: no disponible para CUDA; el formato MLX está orientado a Apple Silicon (chips M-series).
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real del modelo, no especificado.
- Opciones de despliegue: no es compatible con llama.cpp, Ollama ni mlx-lm; requiere el código del proyecto y `tensor_export.py` para cargar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de documentos con OCR en contexto KEV) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Arquitectura personalizada: no puede ejecutarse con herramientas estándar (llama.cpp, Ollama, mlx-lm), lo que limita su adopción en producción sin integración de código a medida.
- Ausencia de datos técnicos: se desconocen parámetros, contexto e idiomas, lo que impide dimensionar recursos o evaluar idoneidad.
- Riesgo de alucinación y sesgos: no documentados; al ser un modelo de clasificación, el riesgo principal sería la clasificación errónea, pero no hay evaluación pública disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de aviso de licencia y cambios.
- Madurez y soporte: repositorio con muy pocas descargas y sin comunidad, lo que reduce la probabilidad de mantenimiento o resolución de incidencias.
- Verificación de integridad: aunque los hashes garantizan equivalencia con el checkpoint, la calidad del modelo subyacente no está avalada por benchmarks públicos en esta ficha.

## Enlaces

- [Hugging Face: OCR-KEV-MLX](https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX)
- [Hugging Face: OCR-KEV (original)](https://huggingface.co/Lucasgitguy-co/OCR-KEV)
- [Hugging Face: OCR-KEV-GGUF](https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF)
- [Repositorio GitHub del proyecto](https://github.com/Gitguy268/ocr-kev)
- [Scripts de verificación (verify_container.py / verify_pair.py)](https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep)
- [Herramienta lvw-calibrate](https://github.com/Gitguy268/lvw-calibrate)
