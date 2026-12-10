# Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO

## Resumen

Ultimate-OCR-v3-OpenVINO es la versión compilada y cuantizada del modelo Ultimate-OCR-v3, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) desarrollado por Lucasgitguy-co. Esta variante concreta no es un modelo nuevo, sino un artefacto de despliegue: el checkpoint original exportado al formato OpenVINO IR mediante optimum-intel y comprimido con NNCF, pensado para ejecutarse en CPU, GPU e NPU de Intel, así como en CPUs de Apple silicon.

El modelo base se apoya en una arquitectura tipo Qwen3.5 (según las etiquetas del repositorio) con pipeline image-text-to-text, y está afinado específicamente para extraer texto de documentos escaneados, incluidos formularios y manuscritos. La relevancia de esta versión OpenVINO radica en que permite ejecutar OCR de calidad en hardware sin GPU dedicada, con un tamaño de repositorio de 1,7 GB y variantes int4 (867 MiB) e int8 (1096 MiB) que mantienen una tasa de error de caracteres (CER) muy baja.

El autor publica además una evolución posterior, Ultimate-OCR-4, y una variante con autocorrección ortográfica, lo que sitúa a esta ficha como referencia de una familia de modelos en iteración activa. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (pipeline image-text-to-text); exportada a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos, data-free) e int8 (pesos); BF16 original como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (subcarpetas `int4/` e `int8/`); existen variantes GGUF y MLX del modelo base |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje que combina un codificador de imagen con un decodificador de lenguaje de la familia Qwen3.5, entrenado para la tarea image-text-to-text. El autor indica que el checkpoint incluye en su configuración una capa de predicción multi-token (MTP), pero los pesos entrenados no la contienen; para el export con optimum-intel se usó una copia de la configuración con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantienen sin cambios.

En cuanto al entrenamiento, la model card del repositorio OpenVINO remite a la del modelo principal y al repositorio de GitHub para scripts y detalles. Se documenta el uso del dataset nielsr/funsd y se reportan métricas sobre campos FUNSD, pero no se especifica el número de tokens de entrenamiento ni la composición completa del dataset. La compresión NNCF se realizó en modo data-free para int4, ya que la calibración AWQ y la estimación de escala de NNCF fallaron en este modelo; la carpeta `calibration/` del repositorio de GitHub contiene el conjunto de calibración, el conjunto held-out y los comandos para los cuantizados dinámicos GGUF.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de documentos escaneados, con salida de texto plano.
- Extracción de campos en formularios (evaluado sobre FUNSD).
- Lectura de texto manuscrito (la versión posterior Ultimate-OCR-4 mejora el CER en IAM y GNHK).
- Procesamiento image-text-to-text con prompts estructurados mediante el módulo `mirage_ocr` incluido en el repositorio.
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al backend OpenVINO.
- Decodificación greedy determinista adecuada para pipelines de extracción reproducibles.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos en papel: el modelo procesa escaneos y devuelve el texto reconocido, adecuado para lotes masivos ejecutados en CPU sin GPU dedicada gracias a la variante int4 de 867 MiB.
- Extracción de datos de formularios: evaluado sobre campos FUNSD, puede alimentar pipelines de captura de datos en banca, seguros o administración pública donde los formularios llegan en PDF escaneado.
- Despliegue en equipos de sobremesa y portátiles Intel: al ejecutarse sobre OpenVINO en CPU, GPU integrada o NPU, permite OCR local sin enviar documentos a la nube, útil por privacidad.
- Procesamiento en el borde (edge): el tamaño reducido de la variante int4 y el soporte de NPU Intel lo hacen viable en dispositivos con recursos limitados para digitalizar tickets, albaranes o notas manuscritas.
- Integración en aplicaciones macOS: la model card indica soporte en CPUs de Apple silicon, lo que permite incorporar OCR a herramientas nativas de escritorio.
- Automatización de ingesta documental en pipelines Python: el ejemplo de código con `OVModelForVisualCausalLM` y `AutoProcessor` facilita integrarlo en servicios de extracción con decodificación greedy y salida determinista.
- Migración desde el checkpoint original: al mantener pesos y ajustes salvo la cabeza MTP, sirve como sustituto directo del modelo base en entornos donde no hay GPU compatible con PyTorch.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 200 campos FUNSD held-out, en CPU con decodificación greedy:

| Variante | Tamano | CER | Exact match | Errores de caracter |
|---|---:|---:|---:|---:|
| int4 (data-free) | 867 MiB | 3,93% | 72,0% | 107 |
| int8 | 1096 MiB | 4,01% | 72,0% | 109 |
| BF16 original (referencia) | no disponible | 3,71% | 74,0% | 101 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: la variante int4 ocupa 867 MiB en disco y la int8 1096 MiB; el consumo en ejecución es del orden de esos pesos más el estado de activaciones, no cuantificado en la información disponible.
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU, GPU integrada y NPU de Intel. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en hardware de consumo: sí, en cualquier equipo con CPU Intel moderna, GPU integrada Intel o NPU Intel; también en CPUs de Apple silicon.
- Opciones de despliegue: OpenVINO mediante optimum-intel (`OVModelForVisualCausalLM`); el modelo base dispone además de variantes GGUF (llama.cpp/Ollama) y MLX.
- Latencia y throughput: no disponibles en la información proporcionada; las métricas publicadas son de calidad (CER, exact match), no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FUNSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-OpenVINO (int4) | no disponible | no disponible | 3,93% | Apache 2.0 | Hugging Face, OpenVINO |
| Ultimate-OCR-v3 (BF16) | no disponible | no disponible | 3,71% | Apache 2.0 | Hugging Face, GGUF, MLX |
| Ultimate-OCR-4 | no disponible | no disponible | 3,49% | no disponible | Hugging Face |
| Ultimate-OCR-4-Autocorrect | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia del autor porque la información disponible no incluye otros modelos OCR comparables con datos verificables.

## Limitaciones y advertencias

- La cuantización introduce una pérdida pequeña pero medible: 3,93% (int4) y 4,01% (int8) frente al 3,71% del BF16 original en CER, y 72% frente a 74% en exact match.
- La calibración AWQ y la estimación de escala de NNCF fallaron en este modelo, por lo que la variante int4 es data-free y podría no ser óptima frente a una calibrada.
- La configuración original lista una capa MTP que no existe en los pesos; el export usó una configuración modificada y conviene verificar la coherencia al reexportar.
- No se documentan idiomas soportados; no debe asumirse cobertura multilingüe sin evaluación previa.
- No se dispone de datos sobre sesgos, tasas de alucinación ni robustez ante documentos degradados más allá de FUNSD.
- El modelo está especializado en OCR; no es adecuado para tareas generales de razonamiento, código o matemáticas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; verificar la procedencia y licencia de los datos de entrenamiento antes de un despliegue en producción.
- Existe una versión posterior (Ultimate-OCR-4) con mejores métricas en manuscrito; evaluar si conviene adoptar esa en lugar de esta.

## Enlaces

- Repositorio OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Versión posterior: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Versión con autocorrección: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Código y scripts de entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset de evaluación: https://huggingface.co/datasets/nielsr/funsd
