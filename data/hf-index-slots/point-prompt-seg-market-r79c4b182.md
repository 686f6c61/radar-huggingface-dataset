# hf-index-slots/point-prompt-seg-market-r79c4b182

## Resumen

Point-prompt segmentation for market stall photos es un modelo de segmentación de imágenes por punto de clic (point-prompt segmentation) publicado en Hugging Face por el usuario hf-index-slots. Dada una fotografía de un puesto de mercado y una coordenada (x, y), el modelo devuelve la máscara binaria de los píxeles visibles del objeto seleccionado. El repositorio incluye un script `predict.py` que procesa ficheros `prompts.jsonl` y genera las máscaras correspondientes.

Técnicamente se trata de una U-Net pequeña implementada en PyTorch cuyos pesos se distribuyen en `model.pt`. El modelo opera sobre recortes de 128x128 píxeles centrados en el punto de clic, alimentados con la imagen RGB más un canal adicional con una gaussiana centrada en el clic. Está diseñado para ejecutarse en CPU con dos hilos, con un coste aproximado de 0,05 segundos por clic.

Su relevancia es limitada pero concreta: es un componente de inferencia autocontenido, sin acceso a red, pensado para segmentación interactiva en un dominio muy específico (puestos de mercado). La información pública disponible es escasa: el repositorio ocupa 0,0 GB, no declara licencia, idiomas ni pipeline, y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (PyTorch) con entrada RGB + canal gaussiano de punto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 128x128 píxeles por recorte) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, presumiblemente float32) |
| Idiomas soportados | no disponibles (modelo de visión, sin componente de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional que recibe un recorte de 128x128 píxeles centrado en la coordenada de clic. La entrada tiene dos componentes: la imagen RGB del recorte y un canal adicional con un pico gaussiano centrado en el punto de clic, que indica al modelo qué objeto debe segmentar. La salida es una máscara binaria de los píxeles visibles del objeto seleccionado en ese recorte.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de imágenes, la composición del dataset, si hubo aumentos de datos o si se aplicaron técnicas de ajuste fino. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema de prompt por gaussiana y del procesamiento por recortes.

## Capacidades

- Segmentación binaria interactiva de objetos en fotografías de puestos de mercado a partir de un único clic.
- Procesamiento por lotes mediante ficheros `prompts.jsonl` con coordenadas (x, y).
- Ejecución en CPU con dos hilos, sin necesidad de GPU ni de acceso a red.
- Inferencia rápida: aproximadamente 0,05 segundos por clic.
- Dependencias mínimas: numpy, opencv-python-headless y torch (CPU).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Etiquetado interactivo de inventario en puestos de mercado: un operador hace clic sobre cada producto visible en la foto y el modelo devuelve la máscara del artículo, lo que permite contar y catalogar productos con intervención humana mínima.
- Automatización de recuento de existencias: a partir de las máscaras generadas por clic, se pueden medir áreas y contar instancias de cada producto para estimar stock en la imagen.
- Herramienta de anotación asistida para crear datasets de segmentación: el modelo genera máscaras preliminares que después se revisan y corrigen manualmente, acelerando la construcción de ground truth en el dominio de mercados.
- Verificación de precios y etiquetas: combinado con OCR externo, las máscaras permiten aislar cada producto y su etiqueta para comprobar correspondencias.
- Análisis de ocupación de superficies: las máscaras permiten calcular qué proporción del puesto está ocupada por cada categoría de producto, útil para estudios de disposición y planogramas.
- Procesamiento por lotes en entornos sin red: al no requerir acceso a internet ni GPU, se puede desplegar en equipos modestos (portátiles, Raspberry Pi o contenedores ligeros) para procesar colecciones de fotos de forma local.
- Prototipado rápido de segmentación interactiva: el script `predict.py` con entrada y salida por ficheros facilita integrarlo en pipelines de procesamiento por lotes sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica; el autor indica ejecución en CPU con dos hilos.
- Cabe en cualquier equipo con CPU moderna: el coste es de aproximadamente 0,05 segundos por clic.
- Opciones de despliegue: ejecución directa con `python predict.py --input <dir> --output <file>` usando torch (CPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: ~0,05 s por clic en CPU con dos hilos, según la model card.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. El modelo es una U-Net pequeña de segmentación por punto sin parámetros, licencia ni benchmarks publicados; los modelos comparables habituales en segmentación interactiva (por ejemplo, SAM o variantes de segmentación por prompt) no aparecen referenciados en la información disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Point-prompt segmentation for market stall photos | no disponible | recortes de 128x128 px | no disponible | no disponible | Hugging Face (repo de 0,0 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es muy escasa: no se declara licencia, lo que impide determinar si el uso comercial está permitido. Antes de usarlo en producción habría que contactar con el autor.
- El modelo está especializado en fotografías de puestos de mercado; su comportamiento fuera de ese dominio no está documentado y probablemente degrade.
- Opera sobre recortes de 128x128 píxeles centrados en el clic, por lo que objetos más grandes que el recorte o que se extienden fuera de él pueden segmentarse de forma incompleta.
- Requiere un clic por objeto; no es un modelo de segmentación automática de toda la imagen.
- No hay datos sobre sesgos, calidad de las máscaras ni tasas de error; se recomienda validación cualitativa antes de confiar en él para recuentos automatizados.
- Riesgo de alucinación en el sentido de máscaras incorrectas o incompletas cuando el objeto es ambiguo, está ocluido o el contraste con el fondo es bajo.
- El repositorio no incluye información sobre el dataset de entrenamiento, lo que dificulta evaluar su generalización.
- No dispone de versión GPU ni de formatos alternativos de pesos; el despliegue se limita a PyTorch en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/point-prompt-seg-market-r79c4b182
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
