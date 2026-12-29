# ggufvault/LightOnOCR-3-4B-i1-GGUF

## Resumen

LightOnOCR-3-4B i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal lightonai/LightOnOCR-3-4B, publicada por ggufvault. El modelo base es un vision-language de 4,54 mil millones de parametros orientado a OCR, comprension de documentos y grounding visual, construido sobre la arquitectura Qwen3_5ForConditionalGeneration. Esta version cuantizada emplea el metodo iMatrix de llama.cpp con perfil IQ4_XS y un proyector multimodal (mmproj) separado, lo que permite ejecutar tareas de lectura de imagenes en hardware local.

La relevancia de esta ficha radica en que traslada un modelo de documento y OCR de calidad a entornos de consumo mediante cuantizacion agresiva (4 bits), manteniendo soporte de plantilla ChatML con etiquetas think y function calling. El repositorio ocupa 2,7 GB en el Hub y ofrece pesos compatibles con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base no documenta en esta informacion el numero de tokens de entrenamiento, idiomas ni benchmarks propios; la model card de la cuantizacion aporta unicamente datos de calibracion (corpus vlm_multimodal) y detalles del formato de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-language multimodal) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; 4,54B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix) en este repo; Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj) |
| Modelo base | lightonai/LightOnOCR-3-4B |
| Tamano del repo | 2,7 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (tags), runtime llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration adaptada a entrada imagen-texto, con un proyector multimodal (mmproj) que acompaña a los pesos principales en formato GGUF. La cuantizacion se realizo con llama.cpp usando cuantizacion ponderada iMatrix y un perfil tensor-protected (kaggle_27b_q8) sobre el corpus de referencia vlm_multimodal, compuesto por sondas OCR/GUI/charts, Bartowski v5 y teknium/OpenHermes-2.5. Esta mezcla busca preservar la precision en capas sensibles al analisis de layout, coordenadas y dialogos multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada del dataset original, ni si se aplico RLHF o DPO. La plantilla de chat embebida en el GGUF corresponde a ChatML estilo Qwen, con soporte para las etiquetas think y para mensajes con contenido de imagen y video (marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`).

## Capacidades

- Generacion de texto y dialogos multimodales (image-text-to-text) con plantilla ChatML.
- OCR de documentos, facturas, formularios y tablas, segun las etiquetas del repositorio.
- Comprension de layout y grounding visual (coordenadas, regiones de imagen).
- Analisis de charts y graficos (calibracion especifica en sondas de charts).
- Soporte de tool calling / function calling mediante el bloque `<tools>` y `<tool_call>` de la plantilla ChatML.
- Soporte de conversacion multi-turno con contexto de imagenes.
- Modo de razonamiento con etiquetas think (heredado de Qwen / Thinking-Ready).
- Capacidad de entrada de video dentro de la plantilla (marcador de video en el template Jinja).

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo recibe la imagen y devuelve texto estructurado y coordenadas de campos, aprovechando su grounding visual para reconstruir datos tabulares.
- Extraccion de tablas de informes financieros: la cuantizacion IQ4_XS reduce el coste de inferencia local manteniendo soporte de tablas y estructura de documentos.
- Automatizacion de gestion documental en intranet: despliegue con Ollama o LM Studio en una estacion de trabajo para alimentar pipelines de indexacion de PDFs escaneados sin enviar datos a la nube.
- Agentes de GUI con function calling: el modelo puede procesar capturas de pantalla y emitir llamadas a funciones usando el formato `<tool_call>` de la plantilla ChatML, adecuado para RPA asistido.
- Analisis de charts e informes: las sondas de chart de la calibracion apuntan a escenarios de lectura de graficos para resumenes automaticos de business intelligence.
- Asistencia en atencion al cliente con adjuntos: conversacion multi-turno en la que el usuario envia imagenes (tickets, comprobantes) y el modelo extrae informacion para el sistema.
- Investigacion y prototipado local: permite probar modelos VLM de 4,5B en portatiles con GPU consumer sin depender de APIs remotas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia la calibracion del cuantizador (corpus vlm_multimodal) y su proposito (prompts de layout OCR, analisis de charts, grounding de coordenadas y dialogo multimodal), sin cifras de MMLU, HumanEval, OCR-Bench ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: con IQ4_XS sobre 4,54B parametros, los pesos ocupan aproximadamente 2,4-2,9 GB, mas el proyector visual y la cache KV; en torno a 4-6 GB de VRAM para secuencias cortas y 6-8 GB con imagenes grandes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas (verificar sobrecarga de mmproj y contexto). Tambien puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Despliegue: llama.cpp (con soporte de mmproj), Ollama, LM Studio, Jan, Open WebUI; el repositorio es endpoints_compatible.
- Latencia y throughput: no disponibles; dependen de la GPU, del tamano de imagen y del numero de tokens de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/LightOnOCR-3-4B-i1-GGUF (este) | ~4,2-4,5B | no disponible | apache-2.0 | GGUF IQ4_XS + mmproj | Cuantizacion iMatrix, orientado a OCR/docs |
| lightonai/LightOnOCR-3-4B | ~4,54B | no disponible | apache-2.0 | pesos originales (transformers) | Modelo base sin cuantizar |
| ggufvault/LightOnOCR-3-4B-GGUF | ~4,54B | no disponible | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | K-quants estaticos del mismo modelo |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base; deben evaluarse en el caso de uso concreto.
- Riesgo de alucinacion en campos de documentos poco legibles o en tablas densas, comun en modelos VLM de este tamano.
- Los idiomas soportados no estan documentados; la model card no confirma multilingue, por lo que conviene validar los idiomas de documentos objetivo.
- La cuantizacion a 4 bits puede reducir la precision en frontends y tablas respecto al modelo original; para entornos criticos se recomienda usar Q5_K_M o Q6_K del repo GGUF estandar.
- No hay datos de longitud de contexto; imagenes grandes o documentos de varias paginas pueden exceder el contexto efectivo.
- Requiere descargar tambien el archivo mmproj para el proyector visual; un despliegue solo con pesos no procesara imagenes.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar si el modelo base impone condiciones adicionales (no documentadas aqui).
- El numero de parametros difiere entre metadatos del Hub (4.205.751.296) y la model card (4,54B); tomarlo como aproximado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LightOnOCR-3-4B-i1-GGUF
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Repositorio GGUF con K-quants estaticos: https://huggingface.co/ggufvault/LightOnOCR-3-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
