# Meosama/qwen3-vl-2b-ocr-svd-att

## Resumen

Meosama/qwen3-vl-2b-ocr-svd-att es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje (VLM) de 2 mil millones de parametros desarrollado por Alibaba Qwen. El adaptador esta especializado en extraccion de documentos vietnamitas en formato JSON, es decir, convertir imagenes de documentos en texto estructurado y legible por maquina. El autor del adaptador es el usuario Meosama, que lo publica en Hugging Face bajo la libreria PEFT.

El adaptador no modifica el modelo base completo: se trata de un conjunto de pesos LoRA de rango 32 con alpha 64, aplicados unicamente a las capas del modelo de lenguaje (LLM-only), sin tocar el codificador visual. Incorpora dos tecnicas de regularizacion: una atenuacion temprana de las capas visuales (capas 0 a 7 con un factor escalado de 0,55 a 1,0) y una denoising espectral SVD de la cola del adaptador (keep_rank=22, tail_scale=0,20), ademas de un global_scale de 0,90.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Su interes radica en ser un ejemplo de personalizacion de un VLM pequeno (2B) para una tarea concreta de OCR estructurado en un idioma de bajos recursos como el vietnamita, y en la combinacion de tecnicas de fusión de adaptadores (SVD + atenuacion de capas tempranas) que puede resultar instructiva para quien investigue metodos de merging de LoRAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer VLM Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (tarea de OCR); el modelo base soporta multiples idiomas, no detallados |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje que combina un codificador visual con un transformer de lenguaje. El LoRA tiene rango r=32 y lora_alpha=64, y se aplica exclusivamente a las capas del LLM, dejando el codificador visual congelado. Segun la model card, el adaptador deriva de un checkpoint previo denominado "knots_30_70" y se escala globalmente con un factor de 0,90.

La innovacion tecnica declarada consiste en dos mecanismos de regularizacion aplicados durante la construccion del adaptador. Primero, una atenuacion temprana de las capas visuales: las capas 0 a 7 reciben un factor escalado de forma gradual de 0,55 a 1,0, lo que reduce la influencia de las representaciones visuales de baja capa. Segundo, una denoising espectral mediante SVD de la cola del adaptador, con keep_rank=22 y tail_scale=0,20, que recorta componentes de baja energia de la matriz LoRA. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de documentos vietnamitas a JSON estructurado a partir de imagenes.
- Reconocimiento optico de caracteres (OCR) sobre documentos escaneados o fotografias.
- Comprension de vision-lenguaje heredada del modelo base Qwen3-VL-2B-Instruct.
- Generacion de texto y razonamiento basicos, limitados por el tamano de 2B del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el adaptador esta orientado al vietnamita; el modelo base soporta varios idiomas, no detallados.
- Modo thinking, vision o audio especial: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el adaptador convierte la imagen del documento en un JSON con campos estructurados (importes, fechas, conceptos), lo que permite alimentar sistemas de contabilidad sin transcripcion manual.
- Extraccion de datos de formularios administrativos: para tramites con documentos en vietnamita, el modelo puede poblar bases de datos a partir de escaneos, reduciendo errores de tecleo.
- Procesamiento de documentos de identidad y pasaportes: el adaptador puede extraer campos como nombre, fecha de nacimiento y numero de documento en formato JSON para procesos de onboarding (KYC).
- Automatizacion de archivo documental: en bibliotecas o archivos historicos con fondos en vietnamita, el modelo permite generar metadatos estructurados a partir de imagenes de documentos.
- Pipeline de OCR en logistica: para albaranes y hojas de ruta en vietnamita, el adaptador extrae lineas de pedido y direcciones en JSON, integrándose en sistemas de gestion de almacenes.
- Investigacion en merging de LoRAs: el adaptador sirve como caso de estudio reproducible de las tecnicas SVD y atenuacion de capas tempranas, util para quienes experimenten con fusion de adaptadores sobre VLMs pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base de 2B en precision FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 2-3 GB (estimacion, no confirmada en la informacion).
- GPU recomendadas: el modelo base de 2B es ligero; una RTX 3060 de 12 GB o superior es suficiente para FP16, y una RTX 4090 o A100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas para FP16, y en 4 GB o menos con cuantizacion.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM y TGI para servir el modelo base con el adaptador fusionado; llama.cpp u Ollama solo si se convierte a GGUF, no documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meosama/qwen3-vl-2b-ocr-svd-att | Adaptador sobre 2B | No disponible | OCR vietnamita a JSON | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible en la informacion | VLM generalista | No disponible en la informacion | Hugging Face, modelo base |
| Otros adaptadores OCR sobre Qwen3-VL | No disponible | No disponible | OCR generico | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en vietnamita; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; es un riesgo legal relevante para produccion.
- Sin benchmarks publicados, no hay evidencia cuantitativa de su calidad en la tarea de OCR.
- El modelo base de 2B tiene capacidad limitada de razonamiento y puede alucinar campos o valores en documentos complejos o de baja calidad.
- La atenuacion de capas visuales tempranas (0,55-1,0) puede degradar la percepcion de detalles finos en imagenes de alta resolucion.
- El adaptador solo modifica las capas del LLM, no el codificador visual; la calidad del OCR depende en gran medida del modelo base.
- Cero descargas y cero likes indican ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Hugging Face: https://huggingface.co/Meosama/qwen3-vl-2b-ocr-svd-att
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
