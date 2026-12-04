# nativ-community/granite-docling-v2-500m-4bit

## Resumen

Granite Docling V2 500M 4-bit es una cuantizacion en formato MLX del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community para su ejecucion en Apple Silicon. Se trata de un modelo vision-lenguaje especializado en conversion de documentos: recibe imagenes de paginas (tipicamente paginas de PDF renderizadas) y las transforma en DocLang, un formato de marcado que preserva el texto, la maquetacion, las tablas y las formulas matematicas de la pagina original.

El modelo base, desarrollado por IBM dentro de la familia Granite, emplea una arquitectura transformer multimodal con unos 543,5 millones de parametros totales y una ventana de contexto de 32.768 tokens. Esta version concreta aplica cuantizacion afina de 4 bits con tamano de grupo 64 sobre los pesos del transformer, manteniendo el stack de vision en BF16, lo que reduce el peso a aproximadamente 0,53 GB.

Su relevancia practica es alta para desarrolladores que trabajan con pipelines de digitalizacion documental en Mac: permite ejecutar localmente un modelo de OCR estructurado y analisis de maquetacion sin depender de servicios en la nube, con licencia Apache 2.0 y soporte para doce idiomas. No es un modelo conversacional general, sino una herramienta de tarea especifica que debe invocarse con sus prompts documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Granite Docling) |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4-bit afina, group size 64 (stack de vision en BF16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |
| Tamano del repositorio | 0,5 GB |
| Libreria | MLX (MLX-VLM) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Granite Docling de IBM, disenado especificamente para conversion de documentos. Combina un codificador de vision con un decodificador de lenguaje que genera DocLang, un formato estructurado que representa el contenido de una pagina (texto, jerarquia de bloques, tablas y formulas) de forma legible por maquina. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de IBM, no incluida en la informacion disponible.

La innovacion principal de esta publicacion es la propia cuantizacion: pesos en 4 bits con cuantizacion afina y grupo de 64, mientras el stack de vision permanece en BF16 para preservar la calidad de percepcion visual. Segun la model card, se trata de checkpoints de generacion estandar y no incluyen los pesos separados del drafter MTP (multi-token prediction) que podrian acompanar al modelo original. La model card indica que cada exportacion se recargo y verifico con pruebas funcionales de conversion de pagina completa y de solo tablas, aunque no se realizo una evaluacion de benchmarks.

## Capacidades

- Conversion de imagenes de pagina a DocLang, preservando texto, maquetacion, tablas y formulas.
- Reconocimiento de tablas: el prompt `<doclang> [<table>]` restringe la salida a la extraccion de tablas.
- Analisis de maquetacion de pagina completa mediante el prompt `<doclang>`.
- Reconocimiento de formulas matematicas integrado en la salida DocLang.
- OCR multilingue en doce idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Entrada image-text-to-text: acepta imagenes y una instruccion textual de tarea.
- No soporta tool calling, function calling ni razonamiento multi-paso conversacional de proposito general; es un modelo de tarea especifica.

## Casos de uso

- Digitalizacion de PDF escaneados en local: renderizar cada pagina a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener un documento estructurado sin enviar datos a terceros, algo critico en entornos con requisitos de privacidad.
- Extraccion de tablas financieras o tecnicas: usar el prompt `<doclang> [<table>]` para aislar tablas de informes y convertirlas en DocLang parseable, evitando el ruido del resto de la pagina.
- Conversion de articulos cientificos: el modelo reconoce formulas y estructura de secciones, lo que permite transformar papers en formato legible por maquina conservando ecuaciones y jerarquia.
- Pipelines de ingestion documental en macOS: integrar el modelo con MLX-VLM en flujos de procesamiento por lotes en equipos Apple Silicon, aprovechando el bajo peso (0,53 GB) para ejecutar junto a otros procesos.
- Archivado y busqueda documental: convertir lotes de documentos historicos multilingues (incluido espanol) a DocLang para indexar su contenido estructurado.
- Prototipado rapido de herramientas OCR: al ser un modelo pequeno y con licencia Apache 2.0, sirve para validar pipelines de conversion antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son funcionales (conversion de pagina completa y de solo tablas) y no una evaluacion de benchmarks.

## Requisitos de hardware

- VRAM/peso en disco: aproximadamente 0,53 GB en 4-bit, segun la model card.
- Plataforma: disenado para Apple Silicon mediante MLX y MLX-VLM; no esta pensado para CUDA.
- GPU recomendadas: chips Apple con memoria unificada (series M1, M2, M3, M4 y superiores); el modelo cabe holgadamente en cualquier configuracion con 8 GB o mas.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no se distribuye en formato GGUF ni para GPU NVIDIA.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`); no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-4bit | 543,5 M | 32.768 | MLX 4-bit | Apache 2.0 | Apple Silicon |
| ibm-granite/granite-docling-v2-500m (base) | 543,5 M | 32.768 (segun cuantizacion) | safetensors BF16 (original) | Apache 2.0 | Multiples |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion disponible no incluye datos de benchmarks ni de otros modelos de conversion documental comparables.

## Limitaciones y advertencias

- No es un modelo conversacional: la model card advierte que debe usarse con sus prompts de tarea documentados (`<doclang>`, `<doclang> [<table>]`) y no con preguntas abiertas.
- Requiere preprocesar las entradas: las paginas de PDF deben renderizarse a imagenes antes de la inferencia.
- No incluye los pesos del drafter MTP, por lo que no se puede aprovechar la decodificacion especulativa multi-token del modelo original.
- La cuantizacion a 4 bits puede introducir perdida de calidad frente al modelo base en BF16; no se han publicado metricas que cuantifiquen esa degradacion.
- Riesgo de alucinacion en la transcripcion de texto, tablas y formulas, especialmente en documentos con baja calidad de escaneo o maquetaciones complejas.
- Limitado a los doce idiomas listados; otros idiomas pueden producir resultados degradados.
- Exclusivo de Apple Silicon via MLX; no es desplegable en CUDA sin conversion a otro formato.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base de IBM.
- Modelo de comunidad con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-4bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Plataforma Nativ: https://runnativ.ai/
