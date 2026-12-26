# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen

WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all es un espejo de preservación de la conversión a formato NInfer v3 del modelo Qwen4-35B-A3B en cuantización Unsloth Dynamic IQ4_XS. El modelo original fue desarrollado por el equipo de Qwen (Alibaba); WaveCut realizó la conversión desde GGUF a NInfer v3, y LOPATA-AI-Hub publica esta copia como respaldo para el proyecto LOPATA, un conjunto de herramientas de generación de guiones para el flujo «canción → videoclip». El modelo se usa como guionista principal dentro de ese proyecto.

Se trata de un modelo Qwen4 de 35B de parámetros totales y 3B activos (arquitectura MoE), servido mediante la librería NInfer y empaquetado como un único archivo `.ninfer` de 21,6 GB con cuantización IQ4_XS. La licencia es Apache 2.0, lo que permite uso comercial y modificación con atribución. No obstante, la documentación disponible se centra en la procedencia y el uso dentro de LOPATA: no se publican especificaciones detalladas de entrenamiento, contexto ni benchmarks en la información proporcionada.

El interés de este espejo reside en su trazabilidad: incluye hashes SHA-256, informe de conversión y aviso de atribución, y sirve como referencia reproducible para quien quiera cargar el modelo con NInfer-all (disponible para Windows) o comparar el par de cuantizaciones IQ4_XS e IQ4_NL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B); detalles de capas y atención no disponibles |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (Unsloth Dynamic); par complementario IQ4_NL en otro repositorio |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`); conversión desde GGUF de Unsloth |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B de parámetros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. WaveCut convirtió los pesos GGUF en cuantización Unsloth Dynamic IQ4_XS al formato NInfer v3; el binario resultante ocupa 21 638 727 424 bytes y tiene SHA-256 `27d44f12ff04f6609391fed9882408aea60644f7623cf0198d451cba17420e48`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas internas del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto en el contexto del proyecto LOPATA: redacción de guiones, escenas y continuidad narrativa para el flujo «canción → videoclip».
- Análisis preliminar de referencias e imágenes en los estudios de LOPATA (MiniMax H3 × Qwen4), como componente de análisis previo.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles (las notas del repositorio están en ruso e inglés).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Generación de guiones para videoclips: el proyecto LOPATA lo emplea como guionista principal en el flujo «canción → clip», produciendo instrucciones de escena y control de continuidad entre planos.
- Análisis de referencias visuales: en el estudio MiniMax H3 × Qwen4 se usó este paquete para el análisis preliminar de imágenes antes de la generación.
- Experimentos de continuidad narrativa: el repositorio documenta ensayos de verificación de anclajes de imagen, límites de plano y transferencia de acciones entre escenas.
- Descarga reproducible con NInfer-all: al ser un único archivo con hash verificado, es adecuado para despliegues con vértebra de integridad en Windows mediante NInfer-all.
- Referencia para comparación de cuantizaciones: el par IQ4_XS / IQ4_NL permite evaluar el compromiso entre tamaño y calidad en la misma conversión.
- Investigación reproducible: la inclusión de informe de conversión, SHA256SUMS y NOTICE lo hace útil como artefacto auditable en estudios de conversión GGUF → NInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo cuantizado pesa 21,6 GB; con overhead de contexto y KV cache, orientativamente se requiere más de 24 GB de VRAM.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con 24 GB o más de VRAM (RTX 4090, A6000, L40, A100, H100) es candidata según el caso de uso.
- GPU de consumo: podría caber en RTX 3090/4090 (24 GB) si el overhead de contexto se mantiene bajo; no hay mediciones publicadas.
- Opciones de despliegue: NInfer-all (librería `ninfer`, releases para Windows, versión 2026-12-19.9). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; el formato `.ninfer` es específico de NInfer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | NInfer (formato `.ninfer`), espejo en HF |
| Qwen4-35B-A3B-UD-IQ4_XS (GGUF de Unsloth, origen de la conversión) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-ngram-table-NInfer-all (par IQ4_NL) | 35B / 3B activos | no disponible | Apache 2.0 | NInfer, mismo hub |

No hay resultados de rendimiento ni especificaciones de contexto publicadas para comparar numéricamente las variantes.

## Limitaciones y advertencias

- Es un espejo de preservación: no aporta mejoras ni ajustes sobre la conversión original de WaveCut; los pesos son idénticos al upstream.
- La documentación del modelo se centra en el proyecto LOPATA; no se publican datos de sesgos, alucinación ni restricciones de idioma.
- Formato propietario: el archivo `.ninfer` no es compatible con los runners habituales (llama.cpp, vLLM, Ollama); requiere NInfer-all.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener avisos de atribución (NOTICE) y la licencia.
- La model card se reemplazó el 20 de diciembre de 2026 por LOPATA-AI-Hub; el binario, el informe de conversión, la licencia y el aviso de atribución permanecen sin cambios.
- Algunos enlaces del repositorio están en ruso; conviene comprobar los informes en inglés antes de reutilizarlos.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all)
- [Pesos NInfer v3 directos](https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all/resolve/main/Qwen4-35B-A3B-UD-IQ4_XS-ninfer-v3.ninfer)
- [Par IQ4_NL (tabla ngram)](https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all)
- [NInfer-all para Windows (release)](https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9)
- [Proyecto LOPATA](https://github.com/PiTrolKun/LOPATA)
- [Repositorio origen de WaveCut](https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all/tree/8b9b81171545662df45815b77aed3d28c6fd16ab)
- [Estudio MiniMax H3 × Qwen4 (ES/EN)](https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.en.md)
- [Estudio MiniMax H3 × Qwen4 (RU)](https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.ru.md)
- [Estudio de guiones y continuidad (EN)](https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-screenwriting-study/blob/main/report.en.md)
- [Estudio de guiones y continuidad (RU)](https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-screenwriting-study/blob/main/report.ru.md)
