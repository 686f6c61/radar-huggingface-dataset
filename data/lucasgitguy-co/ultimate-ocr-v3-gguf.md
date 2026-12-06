# Lucasgitguy-co/Ultimate-OCR-v3-GGUF

## Resumen

Ultimate-OCR-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo Ultimate-OCR-v3, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y extraccion de texto a partir de imagenes de documentos. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo base se construye sobre la arquitectura Qwen 3.5 (segun la etiqueta `qwen3.5` de la model card) y cuenta con 752.393.024 parametros totales, lo que lo situa en la gama sub-1B, adecuada para despliegue en hardware modesto.

La relevancia de esta version GGUF radica en que permite ejecutar el modelo con llama.cpp mediante su CLI multimodal (`llama-mtmd-cli`), lo que facilita la inferencia local en CPU o GPU de consumo sin necesidad de infraestructura de servidor. El repositorio incluye los pesos en BF16 dentro de `model.gguf` y el proyector de vision en un fichero separado `mmproj.gguf`, ademas del script `mirage_ocr.py` con la preparacion original de prompt e imagen.

El modelo esta entrenado sobre el dataset FUNSD (form understanding), orientado a la comprension de formularios escaneados, y se distribuye en multiples formatos (original, GGUF, MLX y OpenVINO) para cubrir distintos entornos de ejecucion. No se dispone de informacion publica sobre benchmarks ni sobre el proceso de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen 3.5 (transformer con proyector de vision) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (pesos en BF16 en `model.gguf`; proyector de vision en `mmproj.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo image-text-to-text construida sobre Qwen 3.5, con un codificador visual y un proyector que alimenta el modelo de lenguaje. La distribucion GGUF separa el proyector de vision (`mmproj.gguf`) de los pesos principales (`model.gguf`), un patron habitual en llama.cpp para modelos multimodales. El modelo base declara 752.393.024 parametros en safetensors.

El entrenamiento se realizo sobre el dataset `nielsr/funsd`, centrado en comprension de formularios escaneados. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha del modelo principal para los detalles de metodo y puntuaciones. No se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y formularios escaneados.
- Extraccion de texto a partir de imagenes mediante prompt de instruccion (por ejemplo, "Extract the text in the image.").
- Procesamiento image-text-to-text: recibe imagen y texto y genera texto.
- Ejecucion local mediante llama.cpp con soporte multimodal (`llama-mtmd-cli`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades conversacionales (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Digitalizacion de formularios escaneados: el modelo esta entrenado sobre FUNSD, un dataset de comprension de formularios, por lo que es adecuado para extraer texto y campos de documentos administrativos escaneados en un pipeline de digitalizacion.
- Procesamiento por lotes en local: gracias al formato GGUF y a llama.cpp, se puede ejecutar en estaciones de trabajo sin GPU dedicada para procesar lotes de imagenes de documentos.
- Integracion en herramientas de escritorio: al caber en hardware de consumo, permite incorporar OCR a aplicaciones de escritorio o utilidades CLI que necesiten extraer texto de capturas o escaneos sin enviar datos a la nube.
- Extraccion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los documentos no abandonan la infraestructura del usuario, lo que encaja en flujos con datos sensibles.
- Prototipado rapido de pipelines OCR: el script `mirage_ocr.py` y la CLI multimodal permiten validar rapidamente la calidad de extraccion antes de invertir en soluciones comerciales.
- Despliegue en dispositivos con recursos limitados: con 752 millones de parametros, es viable en equipos con poca VRAM o incluso en CPU, lo que facilita su uso en entornos embebidos o de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo principal para las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 752 millones de parametros y pesos en BF16 (aproximadamente 1,5 GB), la huella es reducida. El repositorio ocupa 1,7 GB.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM deberia poder alojarlo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano sub-1B, aunque no se confirma en la informacion.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (documentado). Existen variantes MLX y OpenVINO del modelo base. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo esta especializado en OCR y comprension de formularios; no es un modelo de proposito general.
- Entrenado sobre FUNSD, lo que puede limitar su generalizacion a otros tipos de documentos o idiomas no representados en ese dataset.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Riesgo de alucinacion y de errores de transcripcion en imagenes de baja calidad, rotadas o con tipografias no vistas.
- No se dispone de benchmarks publicos que permitan estimar la calidad frente a alternativas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del dataset FUNSD y del modelo base Qwen 3.5 para uso en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la informacion habitual, lo que conviene tener en cuenta al evaluar la trazabilidad del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/nielsr/funsd
