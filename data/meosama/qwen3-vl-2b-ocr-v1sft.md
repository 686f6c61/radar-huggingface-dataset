# Meosama/qwen3-vl-2b-ocr-v1sft

## Resumen

Qwen3-VL-2B-OCR-v1sft es un adaptador LoRA de PEFT publicado por el usuario Meosama sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje de 2.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador esta especializado en extraccion de documentos vietnamitas en formato JSON, es decir, convierte imagenes de documentos en salidas estructuradas. Se trata de un checkpoint de la etapa 1 de un entrenamiento supervisado completo (SFT) y esta preparado para pruebas A/B sobre un conjunto de evaluacion interno denominado `dev_quick_50`.

El interes de esta ficha es limitado pero concreto: no es un modelo nuevo, sino un ajuste fino ligero (LoRA con rango 32 y alpha 64) que demuestra el patron habitual de especializacion de un VLM pequeno para una tarea de OCR estructurado en un idioma de bajos recursos como el vietnamita. Su relevancia radica en que permite evaluar si un VLM de 2B, cuantizado y con un adaptador de apenas 0,1 GB, puede sustituir a pipelines de OCR tradicionales en produccion.

La informacion publica es muy escasa: el repositorio no incluye licencia declarada, no detalla el dataset de entrenamiento ni publica resultados de benchmarks. Cualquier evaluacion en produccion debe hacerse por cuenta del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base Qwen3-VL-2B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | vietnamita (objetivo del ajuste); el modelo base es multilingue, sin listado oficial en la ficha |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-2B-Instruct, un VLM de la familia Qwen3-VL que combina un codificador visual con un decoder de lenguaje transformer. Segun la model card, el adaptador es "LLM-only", lo que significa que el entrenamiento LoRA afecta unicamente a las capas del modelo de lenguaje y no al codificador visual. Los hiperparametros declarados son rango 32 y alpha 64, una configuracion relativamente agresiva para un adaptador de este tamano.

El checkpoint corresponde a la etapa 1 de un SFT completo, entrenado para la tarea de extraccion de JSON a partir de documentos vietnamitas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio ajuste LoRA. El nombre del directorio (`outputs/vast_v1/sft/adapter`) sugiere un entrenamiento realizado en infraestructura Vast.ai, pero es una inferencia, no un dato confirmado.

## Capacidades

- Extraccion de documentos vietnamitas a JSON estructurado, la tarea principal del ajuste.
- Procesamiento de imagenes de documentos (OCR) heredado del modelo base Qwen3-VL-2B-Instruct.
- Generacion de texto y razonamiento multimodal basicos, limitados por el tamano de 2B del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: el ajuste esta orientado al vietnamita; el resto de idiomas depende del modelo base y no esta verificado tras el SFT.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el adaptador convierte la imagen del documento en un JSON con campos estructurados, lo que permite alimentar directamente un ERP o un sistema contable sin pasos intermedios de parseo.
- Extraccion de datos de formularios administrativos: adecuado para procesar lotes de documentos escaneados en vietnamita y normalizar la salida a un esquema fijo, gracias a la especializacion del SFT en salida JSON.
- Pipeline de ingestion documental con validacion posterior: al devolver JSON, la salida se puede validar con un JSON Schema y marcar registros para revision humana, lo que reduce el coste de integracion frente a un OCR de texto libre.
- Prototipado rapido en entornos con GPU de consumo: al ser un adaptador de 0,1 GB sobre un modelo de 2B, se puede desplegar en una unica GPU consumer para pruebas de concepto y validacion de esquemas antes de escalar.
- Pruebas A/B de calidad de extraccion: el propio autor lo publica para comparar sobre `dev_quick_50`, de modo que un equipo puede reutilizar el mismo conjunto para medir la tasa de acierto campo a campo frente a su pipeline actual.
- Extraccion de datos de documentos en movil o edge: con cuantizacion del modelo base a 4 bits, el conjunto puede ejecutarse en dispositivos con poca VRAM para digitalizacion offline de documentos vietnamitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una evaluacion interna sobre el conjunto `dev_quick_50`, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB; en cuantizacion de 4 bits, alrededor de 1,5-2 GB, mas el overhead del codificador visual y del contexto.
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4 o A100 para despliegues con mayor concurrencia. Para pruebas, una RTX 3060 de 12 GB es suficiente en cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion agresiva.
- Opciones de despliegue: vLLM y TGI para servidores con el modelo base y el adaptador LoRA cargado; llama.cpp u Ollama si se fusiona el adaptador en el modelo base y se convierte a GGUF; transformers con PEFT para experimentacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-OCR-v1sft (este) | 2B + LoRA r=32 | no disponible | OCR vietnamita a JSON | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en esta ficha | VLM generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros adaptadores OCR sobre Qwen3-VL | variable | variable | OCR generico o por idioma | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base Qwen3-VL-2B-Instruct antes de desplegar.
- Sin benchmarks publicos: no hay evidencia cuantitativa de calidad; la unica referencia es una evaluacion interna no publicada.
- Riesgo de alucinacion: como todo VLM pequeno, puede inventar campos o valores en documentos con baja calidad de imagen, ruido o layouts no vistos durante el entrenamiento.
- Especializacion estrecha: el ajuste esta orientado a documentos vietnamitas; el rendimiento en otros idiomas o tipos de documento no esta verificado y puede degradarse.
- Adaptador "LLM-only": el codificador visual no se ajusta, lo que limita la mejora en tareas que dependan de una comprension visual fina.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad, por lo que conviene tratarlo como un experimento y no como un artefacto listo para produccion.
- Dependencia del modelo base: cualquier limitacion de contexto, idioma o licencia de Qwen3-VL-2B-Instruct se hereda en este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Meosama/qwen3-vl-2b-ocr-v1sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de Qwen3-VL: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
