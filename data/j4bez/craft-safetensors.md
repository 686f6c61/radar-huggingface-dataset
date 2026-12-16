# J4BEZ/craft-safetensors

## Resumen

J4BEZ/craft-safetensors es un archivo no oficial de los pesos originales del modelo CRAFT (Character Region Awareness for Text Detection), un detector de texto en imagenes basado en redes convolucionales y publicado en CVPR 2019 por investigadores de Clova AI Research (NAVER Corp.). El modelo resuelve la deteccion de regiones de texto en escenas naturales, incluyendo texto curvo, rotado o de formas arbitrarias, mediante la prediccion de mapas de region y mapas de afinidad entre caracteres.

Este repositorio no contiene un modelo nuevo ni reentrenado: es una conversion de los ficheros `.pth` originales a formato `.safetensors`, con el prefijo `module.` eliminado de los nombres de tensor. Su relevancia actual es practica: los enlaces originales de Google Drive para descargar los pesos estaban caidos (404) a fecha de diciembre de 2026, y este archivo preserva tres variantes de pesos (`craft_mlt_25k`, `craft_ic15_20k` y `craft_refiner_CTW1500`) verificadas por SHA-256 contra espejos publicos. El tamano total del repositorio es de 0,2 GB y la licencia es MIT, heredada del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone VGG16-BN y ramas de prediccion de region y afinidad (CRAFT) |
| Parametros totales | no disponible (el repo pesa 0,2 GB en safetensors, sin desglose publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (detector de texto independiente del idioma; el paper evalua texto latino y otras escrituras) |
| Licencia | MIT (Copyright 2019-present NAVER Corp.) |
| Formato de pesos | safetensors (convertido desde `.pth` original) |

## Arquitectura y entrenamiento

CRAFT utiliza un backbone VGG16 con Batch Normalization como extractor de caracteristicas, seguido de una rama de decodificacion con upsampling que predice dos mapas: un mapa de region (region score) que localiza cada caracter como una gaussiana centrada en su posicion, y un mapa de afinidad (affinity score) que modela la relacion entre caracteres adyacentes para agruparlos en palabras o lineas. Esta doble prediccion permite detectar texto curvo, rotado y de formas arbitrarias sin necesidad de anclas o propuestas de region, a diferencia de detectores basados en bounding boxes. El modelo incluye ademas un modulo LinkRefiner (`craft_refiner_CTW1500`) que refina los enlaces entre caracteres para textos largos y curvos.

El entrenamiento original se realizo en dos fases: primero con datos sinteticos (SynthText) y despues con ajuste fino sobre conjuntos reales como ICDAR2013, ICDAR2017 e ICDAR2015 segun la variante. El repositorio de J4BEZ no realiza reentrenamiento ni fine-tuning: los tensores son identicos a los originales salvo la eliminacion del prefijo `module.` (los modelos se entrenaron con `DataParallel`). Los tres ficheros incluidos corresponden a: `craft_mlt_25k` (modelo general entrenado con SynthText, IC13 e IC17), `craft_ic15_20k` (especifico de IC15) y `craft_refiner_CTW1500` (LinkRefiner para CTW1500).

## Capacidades

- Deteccion de regiones de texto en imagenes de escena natural, incluyendo texto curvo, rotado y de formas arbitrarias.
- Prediccion de mapas de region y de afinidad a nivel de caracter, lo que permite agrupar caracteres en palabras y lineas.
- Deteccion multilingue en la practica, al ser un detector visual independiente del idioma (el paper evalua varias escrituras, aunque el repo no publica lista de idiomas).
- Refinamiento de enlaces entre caracteres mediante el modulo LinkRefiner (`craft_refiner_CTW1500`).
- Integracion como etapa de deteccion en pipelines OCR (deteccion + reconocimiento).
- No soporta tool calling, agentes, generacion de texto ni razonamiento: es exclusivamente un modelo de vision para deteccion de texto.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Digitalizacion de documentos con texto deformado: el modelo detecta lineas de texto en escaneos inclinados o curvos gracias a sus mapas de region y afinidad, y la salida se pasa a un reconocedor OCR para extraer el contenido.
- Lectura de carteles y senales en imagenes de calle: CRAFT esta disenado para escenas naturales con texto en perspectiva, rotado o parcialmente ocluido, lo que lo hace adecuado para tareas de scene text detection.
- Preprocesado en pipelines de OCR multilingue: al ser un detector visual agnóstico al idioma, puede localizar texto en escrituras latinas, cirilicas o asiaticas antes de aplicar un reconocedor especifico por idioma.
- Extraccion de texto en imagenes de productos y etiquetas: deteccion de texto pequeno y en superficies curvas (botellas, envases) para inventario o control de calidad.
- Automatizacion de lectura de matricula o carteleria: con `craft_ic15_20k` o el modelo general se localizan regiones de texto en imagenes de camara para sistemas de vision en produccion.
- Archivado y preservacion de pesos: el propio repositorio sirve como caso de uso de recuperacion de artefactos cuando los enlaces originales caen, permitiendo reproducir resultados de investigacion con pesos verificados por SHA-256.
- Base para fine-tuning en dominios especificos: al estar en safetensors y con codigo PyTorch refactorizado en J4BEZ/CRAFT-pytorch, se puede cargar con `strict=True` y ajustar sobre datasets propios de deteccion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de metricas (precision, recall, F1 o H-mean) propias; el paper original de CRAFT (arXiv:1904.01941) reporta resultados en ICDAR2013, ICDAR2015 y CTW1500, pero no se reproducen aqui al no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,2 GB en safetensors, por lo que la inferencia en FP32 cabe holgadamente en GPUs consumer (el backbone VGG16-BN con las ramas de decodificacion es un modelo de tamano moderado).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision completa; GPUs como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. No se publican requisitos minimos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna; no hay datos oficiales de consumo exacto.
- Opciones de despliegue: inferencia directa con PyTorch (el codigo refactorizado esta en J4BEZ/CRAFT-pytorch, instalable con `uv pip install git+https://github.com/J4BEZ/CRAFT-pytorch.git`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRAFT (J4BEZ/craft-safetensors) | Detector de texto CNN | no disponible (repo 0,2 GB) | no aplica | MIT | Hugging Face, safetensors |
| CRAFT original (clovaai/CRAFT-pytorch) | Detector de texto CNN | no disponible | no aplica | MIT | GitHub; enlaces de pesos caidos (404) a dic. 2026 |
| EasyOCR (detector CRAFT) | Pipeline OCR con CRAFT | no disponible | no aplica | Apache 2.0 | GitHub release pre-v1.1.6 (espejo de pesos) |
| amitesh863/craft | Espejo de pesos CRAFT | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Repositorio no oficial: es un archivo de terceros (J4BEZ), no mantenido por los autores originales ni por NAVER Corp.; los derechos de autor pertenecen a los autores y a NAVER.
- Sin reentrenamiento ni fine-tuning: los pesos son identicos a los originales salvo la eliminacion del prefijo `module.`; cualquier mejora o correccion de los autores originales no esta incluida.
- Procedencia parcial: `craft_ic15_20k` solo se encontro en un espejo, mientras que `craft_mlt_25k` y `craft_refiner_CTW1500` coincidieron por SHA-256 en varios espejos independientes; la verificacion de `craft_ic15_20k` es menos robusta.
- Dependencia de codigo externo: el uso requiere cargar el modelo con el codigo de J4BEZ/CRAFT-pytorch y eliminar el prefijo `module.` antes de `load_state_dict`; no se garantiza compatibilidad con versiones futuras de PyTorch.
- Sin datos de sesgo, alucinacion o idiomas: el repo no publica analisis de sesgos ni lista de idiomas soportados; el rendimiento puede degradarse en escrituras no representadas en los datos de entrenamiento.
- Licencia MIT: permite uso comercial con atribucion a NAVER Corp. y a los autores, pero el repositorio no ofrece garantias ni soporte.
- Sin benchmarks publicados en el repo: no hay metricas verificables en la informacion disponible para validar el rendimiento en produccion.
- Modelo de vision sin capacidades de texto: no debe confundirse con un modelo de lenguaje; no genera texto ni razona, solo localiza regiones de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/J4BEZ/craft-safetensors
- Paper original (arXiv): https://arxiv.org/abs/1904.01941
- Codigo y pesos originales: https://github.com/clovaai/CRAFT-pytorch
- Instrucciones de test con modelo preentrenado (original): https://github.com/clovaai/CRAFT-pytorch#test-instruction-using-pretrained-model
- Codigo refactorizado para PyTorch y Safetensors: https://github.com/J4BEZ/CRAFT-pytorch
- Espejo de pesos en EasyOCR: https://github.com/JaidedAI/EasyOCR/releases/tag/pre-v1.1.6
- Espejo de pesos en Hugging Face: https://huggingface.co/amitesh863/craft
- Enlace original de `craft_mlt_25k.pth` (Google Drive, 404 a dic. 2026): https://drive.google.com/open?id=1Jk4eGD7crsqCCg9C9VjCLkMN3ze8kutZ
- Enlace original de `craft_ic15_20k.pth` (Google Drive, 404 a dic. 2026): https://drive.google.com/open?id=1i2R7UIUqmkUtF0jv_3MXTqmQ_9wuAnLf
- Enlace original de `craft_refiner_CTW1500.pth` (Google Drive, 404 a dic. 2026): https://drive.google.com/open?id=1XSaFwBkOaFOdtk4Ane3DFyJGPRw6v5bO
