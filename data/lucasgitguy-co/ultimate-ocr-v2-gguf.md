# Lucasgitguy-co/Ultimate-OCR-v2-GGUF

## Resumen

Ultimate-OCR-v2-GGUF es la version cuantizada en formato GGUF de Ultimate-OCR-v2, un modelo de vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) desarrollado por Lucasgitguy-co. El modelo resuelve el problema de extraer texto de imagenes y documentos escaneados mediante una arquitectura image-text-to-text, y su publicacion en GGUF permite ejecutarlo localmente con llama.cpp en hardware de consumo, sin depender de servicios en la nube.

El modelo base cuenta con 752.393.024 parametros (aproximadamente 752 millones, es decir, 0,75 mil millones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La model card lo etiqueta con el tag "qwen3.5", lo que sugiere que la arquitectura del language model deriva de la familia Qwen, aunque no se detalla la variante exacta. El repositorio GGUF ocupa 3,4 GB e incluye tanto los pesos del language model como el proyector de vision (mmproj) necesario para el procesamiento de imagenes.

La relevancia actual del modelo radica en su enfoque practico: ofrece cuantizaciones dinamicas propias (metodo abierto inspirado en las dynamic quants de Unsloth, sin afiliacion) que mejoran la fidelidad respecto a las cuantizaciones planas del mismo tipo, con divergencia KL medida sobre texto retenido. Esto lo convierte en una opcion interesante para pipelines de digitalizacion de documentos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Image-text-to-text (vision-lenguaje), language model de la familia Qwen (tag "qwen3.5"), con proyector de vision (mmproj) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF dinamicas: Q3_K_M, Q4_K_M, Q5_K_M (con variantes dyn); tambien cuantizaciones planas del mismo tipo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language model) + mmproj GGUF (proyector de vision); repositorio original en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-lenguaje de tipo image-text-to-text: un codificador de vision conectado mediante un proyector (mmproj) a un language model basado en la familia Qwen (segun el tag "qwen3.5" de la model card). El repositorio original contiene 752 millones de parametros en safetensors, y la version GGUF separa el language model del proyector de vision, que se mantiene sin cuantizar en todas las variantes.

En cuanto al entrenamiento, la model card referencia el dataset nielsr/funsd (Form Understanding in Noisy Scanned Documents) y remite a la carpeta `training/` del repositorio para los detalles sobre como se entreno el modelo y como hacer fine-tuning. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta version GGUF son las cuantizaciones dinamicas: usan una importance matrix (imatrix.gguf) generada a partir del propio conjunto de calibracion del modelo y asignan mas bits a los embeddings, la salida, la atencion V, el FFN down y los bloques de borde. La calibracion y la medicion de divergencia KL se hicieron solo con texto, por lo que la calidad image-to-text de las cuantizaciones no se midio.

## Capacidades

- Reconocimiento optico de caracteres (OCR): extraccion de texto a partir de imagenes y documentos escaneados, segun el pipeline image-text-to-text.
- Procesamiento de documentos ruidosos: el dataset de referencia (FUNSD) esta orientado a documentos escaneados con ruido, lo que sugiere robustez ante escaneos de baja calidad.
- Generacion de texto condicionada por imagen: el modelo responde a prompts textuales sobre la imagen de entrada (por ejemplo, "Read the text.").
- Ejecucion local multimodal: compatible con la CLI multimodal de llama.cpp (`llama-mtmd-cli`) con soporte de imagenes.
- Conversacional: la model card incluye la etiqueta "conversational", lo que indica soporte de interaccion por turnos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede extraer el texto de documentos escaneados y alimentar un pipeline de contabilidad automatizada; su tamano de 752 millones de parametros permite ejecutarlo en local sin enviar documentos sensibles a terceros.
- Procesamiento de formularios escaneados: dado que se entreno con el dataset FUNSD, orientado a formularios con ruido, es adecuado para extraer campos de formularios administrativos digitalizados.
- Archivado y busqueda documental: integrado en un sistema de indexacion, puede convertir lotes de PDFs e imagenes en texto buscable ejecutandose en servidores modestos o incluso en portatiles.
- Automatizacion de entrada de datos en back office: el modelo puede leer tickets, recibos y notas manuscritas o impresas y devolver el texto para su validacion humana, reduciendo el trabajo manual de tecleo.
- OCR en el borde (edge computing): gracias a las cuantizaciones Q3_K_M y Q4_K_M (427,8 MiB y 516,5 MiB respectivamente), puede desplegarse en dispositivos con poca memoria para tareas de lectura de texto en tiempo real.
- Prototipado rapido de pipelines OCR: con llama.cpp y la CLI `llama-mtmd-cli` se puede montar un prototipo funcional en minutos, usando `mirage_ocr.py` como referencia de preparacion de prompt e imagen.
- Investigacion en cuantizacion: las cuantizaciones dinamicas con imatrix y los datos de divergencia KL publicados sirven como caso de estudio reproducible para investigar el impacto de la cuantizacion en modelos vision-lenguaje pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica publicada es la divergencia KL de las cuantizaciones dinamicas frente a BF16 sobre texto retenido, comparada con cuantizaciones planas del mismo tipo:

| Archivo | MiB | KLD | Planar MiB | Planar KLD |
|---|---:|---:|---:|---:|
| `Ultimate-OCR-v2-dyn-Q3_K_M.gguf` | 427,8 | 0,063874 | 449,9 | 0,093761 |
| `Ultimate-OCR-v2-dyn-Q4_K_M.gguf` | 516,5 | 0,017638 | 509,9 | 0,025324 |
| `Ultimate-OCR-v2-dyn-Q5_K_M.gguf` | 634,8 | 0,003778 | 553,9 | 0,008512 |

En los tres casos la cuantizacion dinamica obtiene menor divergencia KL que la plana equivalente, a costa de un tamano ligeramente mayor en Q4 y Q5. La medicion se hizo solo con texto; no se evaluo la calidad image-to-text.

## Requisitos de hardware

- VRAM estimada para inferencia: el language model cuantizado ocupa entre 427,8 MiB (Q3_K_M) y 634,8 MiB (Q5_K_M); a ello hay que sumar el proyector de vision (mmproj), cuyo tamano no se detalla en la informacion disponible, y el overhead de contexto de llama.cpp. En la practica, un presupuesto de 2-4 GB de VRAM o memoria unificada es suficiente para las variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder ejecutar las cuantizaciones Q4_K_M y Q5_K_M; para Q3_K_M basta con menos. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y se ejecutaria con holgura, pero no aporta ventajas frente a hardware consumer.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp mediante la CLI multimodal `llama-mtmd-cli` (con `-m model.gguf --mmproj mmproj.gguf --image scan.png`); tambien existe una version MLX para Apple Silicon (Ultimate-OCR-v2-MLX). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de OCR (como Donut, TrOCR o PaddleOCR) que permitan una comparacion rigurosa. Como referencia estructural, el modelo se posiciona en la categoria de vision-lenguaje pequenos (aproximadamente 752 millones de parametros) con licencia Apache 2.0 y distribucion en GGUF, pero no se dispone de cifras comparativas verificadas.

## Limitaciones y advertencias

- La calidad image-to-text de las cuantizaciones no se ha medido: la calibracion y la divergencia KL se calcularon solo con texto, por lo que el impacto real de la cuantizacion en tareas OCR es desconocido.
- El proyector de vision (mmproj) no se cuantiza; todas las variantes comparten el mismo proyector, cuyo rendimiento no se detalla.
- No se declaran idiomas soportados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del ingles, dado que el dataset de referencia (FUNSD) es en ingles.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con ruido, baja resolucion o caligrafia dificil.
- Sesgos conocidos: no disponible; no se documentan sesgos especificos.
- Longitud de contexto: no disponible, lo que impide planificar su uso con documentos de muchas paginas sin trocearlos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento (FUNSD) por si imponen restricciones adicionales.
- El autor indica que el metodo de cuantizacion dinamica es propio y no esta afiliado a Unsloth; la reproducibilidad depende del repositorio lvw-calibrate.
- Modelo de nicho con 0 likes y sin benchmarks publicados: la validacion en produccion debe hacerse con un conjunto de evaluacion propio antes de adoptarlo.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Modelo base (original): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v2
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Conjunto de calibracion y resultados: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2/tree/main/calibration
- Dataset de referencia: https://huggingface.co/datasets/nielsr/funsd
