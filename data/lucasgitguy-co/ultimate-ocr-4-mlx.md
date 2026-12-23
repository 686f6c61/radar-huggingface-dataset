# Lucasgitguy-co/Ultimate-OCR-4-MLX

## Resumen

Ultimate-OCR-4-MLX es la conversión a formato MLX de Ultimate-OCR-4, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y lectura de escritura manuscrita. Lo desarrolla el usuario Lucasgitguy-co y está construido sobre una base Qwen3.5, por lo que hereda su arquitectura transformer multimodal y su pipeline `image-text-to-text`. El modelo resuelve el problema de extraer texto fiable de imágenes de documentos, formularios impresos y líneas manuscritas, devolviendo el contenido como texto estructurado.

La relevancia de esta versión concreta radica en su empaquetado para MLX, el framework de Apple Silicon, lo que permite ejecutar inferencia local en Macs con memoria unificada sin depender de CUDA. Con 852.985.920 parámetros en pesos (unos 853 millones) y un repositorio de 1,7 GB en safetensors BF16, está pensado para despliegue en hardware de consumo y flujos de trabajo de OCR en local, no para servidores de altas prestaciones.

El modelo se entrenó con datasets específicos de OCR (IAM-line para manuscrito, gnhk-pagelevel y FUNSD para formularios) y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial. La model card reporta métricas de character error rate (CER) en torno al 3 % tanto en líneas manuscritas como en campos de formulario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parámetros totales | 852.985.920 (≈853 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (MLX); el modelo base dispone de GGUF dinámico y OpenVINO |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una adaptación multimodal de Qwen3.5 con un codificador de imagen y un decodificador de lenguaje, orientada a la tarea de image-text-to-text. La versión publicada aquí es una conversión a MLX en BF16 realizada con `mlx-vlm` a partir del modelo original Ultimate-OCR-4, por lo que no introduce cambios de arquitectura respecto al original, sino un cambio de runtime y formato de pesos para Apple Silicon.

El entrenamiento se realizó sobre tres datasets de OCR: Teklia/IAM-line (líneas de escritura manuscrita), radhakrishnadeshpande/gnhk-pagelevel (páginas manuscritas) y nielsr/funsd (formularios escaneados). La model card remite al repositorio de GitHub `ultimate-ocr-v4` para los detalles del método de entrenamiento y los scripts de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye además un conjunto de calibración y un conjunto held-out para las cuantizaciones GGUF dinámicas del modelo base.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Lectura de escritura manuscrita en líneas y páginas.
- Extracción de texto de formularios impresos y escaneados (FUNSD).
- Generación de texto condicionada a imagen (image-text-to-text).
- Modo conversacional (tag `conversational` en el Hub).
- Ejecución local en Apple Silicon mediante MLX.
- Soporte de tareas de OCR mediante script (`mirage_ocr.py` con `--task text`).
- No se documentan capacidades de tool calling, agentes, visión general fuera de OCR, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos manuscritos: el modelo puede procesar líneas de escritura a mano y devolver texto plano, adecuado para archivos históricos o notas personales escaneadas, con un CER del 3,04 % en el conjunto IAM de 200 líneas.
- Extracción de campos de formularios: sobre formularios impresos (tipo FUNSD) extrae el texto de cada campo con un CER del 3,45 % y un 76,5 % de coincidencia exacta, útil para pipelines de ingesta documental.
- Automatización de archivo en macOS: al ejecutarse con MLX en un Apple M4 de 16 GB, permite integrar OCR local en aplicaciones de escritorio sin enviar documentos a la nube.
- Procesamiento por lotes en local: con 41 segundos para 200 campos FUNSD en un M4, es viable procesar cientos de páginas en una máquina de consumo para tareas de digitalización puntuales.
- Preprocesado para RAG documental: el texto extraído puede alimentar índices de búsqueda o bases vectoriales en flujos internos donde la confidencialidad impide usar servicios externos.
- Corrección posterior con el modelo hermano: el ecosistema incluye Ultimate-OCR-4-Autocorrect, que puede aplicarse tras la extracción para reducir errores residuales en textos manuscritos.
- Evaluación comparativa de motores OCR: sirve como referencia local para comparar CER frente a otros motores en conjuntos propios de líneas manuscritas y formularios.

## Benchmarks y rendimiento

Evaluación realizada el 2026-12-08 con `mlx-vlm` en un Apple M4 (16 GB), decodificación greedy, sobre 200 líneas de test de IAM (manuscrito) y 200 campos de test de FUNSD (formularios impresos). CER más bajo es mejor. La columna PyTorch corresponde al modelo BF16 original sobre las mismas filas.

| Conjunto de test | Este repo (MLX) | PyTorch BF16 | Coincidencia exacta (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 líneas | 3,04 % | 2,98 % | 59,0 % | 77 |
| FUNSD, 200 campos | 3,45 % | 3,49 % | 76,5 % | 41 |

El rendimiento de la versión MLX es prácticamente equivalente al del modelo BF16 original en PyTorch, con una diferencia de 0,06 puntos porcentuales en IAM y una mejora de 0,04 puntos en FUNSD.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 1,7 GB en BF16, por lo que la inferencia requiere del orden de 2 GB de memoria unificada o VRAM, más el overhead del runtime y de la imagen de entrada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada; la evaluación oficial se hizo en un Apple M4 de 16 GB.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple Silicon; en GPUs NVIDIA no se usa MLX, sino las variantes GGUF u OpenVINO del modelo base.
- Opciones de despliegue: `mlx-vlm` (runtime oficial de esta versión), `mirage_ocr.py` incluido en el repo; para el modelo base existen GGUF (llama.cpp/Ollama) y OpenVINO.
- Latencia y throughput: 77 segundos para 200 líneas IAM y 41 segundos para 200 campos FUNSD en un M4, es decir, aproximadamente 0,39 s por línea manuscrita y 0,21 s por campo de formulario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-MLX | ≈853 M | no disponible | OCR manuscrito y formularios, MLX | Apache 2.0 | Hugging Face (MLX) |
| Ultimate-OCR-4 (base) | ≈853 M | no disponible | OCR manuscrito y formularios, BF16 PyTorch | Apache 2.0 | Hugging Face |
| Ultimate-OCR-4-GGUF | ≈853 M | no disponible | OCR, cuantización GGUF dinámica | Apache 2.0 | Hugging Face |
| Ultimate-OCR-4-OpenVINO | ≈853 M | no disponible | OCR, runtime OpenVINO | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos OCR de terceros (por ejemplo, TrOCR o Donut) con métricas equivalentes; los datos disponibles solo permiten comparar entre las variantes del propio Ultimate-OCR-4.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente como inglés (`en`); el rendimiento en otros idiomas no está documentado y previsiblemente será inferior.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con IAM, GNHK y FUNSD, el dominio se limita a manuscrito y formularios en inglés, con posibles sesgos hacia estilos de escritura y formatos presentes en esos datasets.
- Alucinación: como modelo generativo multimodal, puede producir texto plausible que no aparezca en la imagen; la coincidencia exacta del 59,0 % en IAM indica que en torno al 41 % de las líneas tienen al menos un error de carácter.
- Contexto: la longitud de contexto no está publicada, lo que dificulta planificar documentos de página completa o de gran resolución.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (IAM, GNHK, FUNSD) si se redistribuyen datos derivados.
- Runtime: esta versión MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar las variantes GGUF, OpenVINO o el modelo BF16 original.
- Madurez: el repositorio tiene 64 descargas y 0 likes en el momento de la consulta, y la evaluación se limita a 200 muestras por conjunto, por lo que la evidencia de robustez en producción es limitada.
- Dependencia del script: el flujo de uso documentado requiere `mirage_ocr.py` y el parámetro `--no-mirage`; no se detalla el comportamiento del modo "mirage".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Versión Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluación MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset IAM-line: https://huggingface.co/datasets/Teklia/IAM-line
- Dataset GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
