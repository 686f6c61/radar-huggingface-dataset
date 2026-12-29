# Lucasgitguy-co/OCR-KEV-MLX

## Resumen

OCR-KEV-MLX es la versión en formato MLX de OCR-KEV, un modelo de clasificación de documentos desarrollado por Lucasgitguy-co. Se presenta como una envoltura sin pérdida (lossless) de los tensores entrenados del modelo original, orientada al ecosistema MLX de Apple, y está asociada al modelo base Lucasgitguy-co/OCR-KEV.

El modelo está etiquetado como `document-classification`, `ocr`, `kev` y `text-classification`, y se entrenó con el dataset `nielsr/rvl_cdip_10_examples_per_class`. Su arquitectura es personalizada, lo que implica que las herramientas convencionales como llama.cpp, Ollama o mlx-lm no pueden ejecutarlo directamente y es necesario cargarlo con el script incluido `tensor_export.py` y el código del proyecto.

Su relevancia principal es de verificación y portabilidad: según la model card, los 376 tensores del repositorio (2 archivos) son idénticos valor por valor al checkpoint original de OCR-KEV en el commit `ed09625`, por lo que los resultados del modelo original aplican sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no compatible con llama.cpp, Ollama ni mlx-lm) |
| Parametros totales | No disponible (el repositorio contiene 376 tensores en 2 archivos) |
| Parametros activos | No aplica (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores conservan nombres, formas y dtypes originales; la model card indica que la carga es "lossless") |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor MLX (cargable con `tensor_export.py`; existe version GGUF en otro repositorio) |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer personalizada, no estandar, por lo que la model card advierte explícitamente que no puede ejecutarse con llama.cpp, Ollama ni mlx-lm. Los pesos son tensores con nombres, formas y dtypes originales, y cada tensor incluye su hash SHA-256 en `parameters.json`, verificado tras la escritura. El repositorio se describe como una copia MLX sin pérdida del checkpoint original.

Respecto al entrenamiento, la model card remite a las carpetas `calibration/README.md` y `training/` del proyecto para conocer el procedimiento de entrenamiento y fine-tuning. No se detalla en esta model card el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del entrenamiento. El dataset de trabajo es `nielsr/rvl_cdip_10_examples_per_class`.

Existe una verificación mecánica publicada: el 2026-12-08 se comprobó que los 376 tensores de este repositorio son idénticos valor por valor al checkpoint original de OCR-KEV en el commit `ed09625`, mediante los scripts `verify_container.py / verify_pair.py`.

## Capacidades

- Clasificación de documentos de tipo RVL-CDIP (tipo de documento a partir de texto/OCR).
- Clasificación de texto en el pipeline `text-classification`.
- Procesamiento asociado a OCR (etiqueta `ocr`) aunque la model card no detalla la arquitectura de extracción de texto.
- Soporte de idioma inglés.
- Carga en entornos MLX de Apple mediante `tensor_export.py`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta capacidades multilingües más allá del inglés.

## Casos de uso

- Clasificación de documentos escaneados en archivos empresariales: el modelo predice el tipo de documento a partir del texto extraído por OCR, útil para organizar expedientes en repositorios documentales.
- Enrutamiento de correo y formularios en flujos internos: clasificar documentos entrantes (facturas, contratos, formularios) antes de asignarlos a un departamento.
- Preprocesado para pipelines RAG: etiquetar documentos por tipo antes de trocearlos e indexarlos, mejorando los filtros de recuperación.
- Automatización de digitalización en Mac: desplegar el formato MLX en equipos Apple para clasificar lotes de documentos sin salir del entorno local.
- Validación de calidad de OCR: usar la clasificación como paso de comprobación para detectar documentos mal extraídos o mal etiquetados en un pipeline existente.
- Análisis de corpus académico: clasificar y limpiar conjuntos de documentos de RVL-CDIP para experimentos de investigación, aprovechando que los pesos coinciden exactamente con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que, al ser los tensores idénticos al checkpoint original de OCR-KEV en el commit `ed09625`, los resultados publicados en la tarjeta del modelo original aplican sin cambios a esta copia MLX. El repositorio consultado no presenta tablas con valores de MMLU, HumanEval, GSM8K ni métricas de RVL-CDIP.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo se indica como 0.0 GB (2 archivos, 376 tensores) y no se publican recuentos de parámetros.
- GPU recomendadas: no disponibles. El formato MLX está orientado a Apple Silicon (memoria unificada), pero la model card no especifica requisitos.
- Ejecución en GPU consumer: no confirmada; el formato MLX sugiere Apple Silicon, aunque no se detalla compatibilidad con RTX 4090 u otras GPU.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no pueden ejecutarlo directamente según la model card; se requiere `tensor_export.py` con el código del proyecto. Existe una versión GGUF en `Lucasgitguy-co/OCR-KEV-GGUF`, cuyo uso concreto con llama.cpp no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OCR-KEV-MLX | No disponible | No disponible | Apache 2.0 | MLX |
| OCR-KEV | No disponible | No disponible | Apache 2.0 | Original (no especificado) |
| OCR-KEV-GGUF | No disponible | No disponible | Apache 2.0 | GGUF |

Los tres son el mismo modelo en distintos contenedores. No se dispone de información sobre alternativas de terceros en la documentación consultada.

## Limitaciones y advertencias

- Arquitectura personalizada: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm de forma directa; obliga a usar el script y el código del proyecto.
- Idioma: soporte limitado al inglés; no se indican idiomas addicionales.
- Sin datos de contexto: no se conoce la longitud máxima de entrada.
- Riesgo de alucinación: no evaluado; al ser un clasificador de documentos, el riesgo depende del uso concreto.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento con `nielsr/rvl_cdip_10_examples_per_class` (10 ejemplos por clase) sugiere un conjunto de evaluación limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe cumplir con atribución y avisos de licencia.
- Estado de producción: el modelo tiene 56 descargas y 0 likes, con última actualización el 2026-12-22, por lo que su madurez no está contrastada.
- La model card remite a documentación externa (`calibration/README.md`, `training/`) para detalles que no aparecen en la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Repositorio de código: https://github.com/Gitguy268/ocr-kev
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset: https://huggingface.co/datasets/nielsr/rvl_cdip_10_examples_per_class
