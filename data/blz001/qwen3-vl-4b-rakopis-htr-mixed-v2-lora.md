# blz001/qwen3-vl-4b-rakopis-htr-mixed-v2-lora

## Resumen

El repositorio `blz001/qwen3-vl-4b-rakopis-htr-mixed-v2-lora` es un adaptador LoRA publicado en Hugging Face por el usuario blz001. Por la nomenclatura del identificador, se trata de un ajuste fino (LoRA) sobre un modelo base de la familia Qwen3-VL de 4.000 millones de parametros, orientado a una tarea de reconocimiento de texto manuscrito (HTR, del ingles *Handwritten Text Recognition*) sobre un conjunto de datos o corpus denominado "rakopis" en su version mixta v2. El tamano del repositorio (0,1 GB) es coherente con un adaptador de bajo rango y no con un modelo completo.

La relevancia de esta ficha es limitada por la escasez de documentacion: la model card es la plantilla automatica de Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. El repositorio no registra descargas ni interacciones en el momento de la consulta, y su fecha de creacion aparece como 2026-12-13, lo que resulta anomala y conviene tratar con cautela.

A efectos practicos, esta ficha describe lo que puede inferirse del identificador y de los metadatos del Hub (libreria transformers, formato safetensors, compatibilidad con endpoints), y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Cualquier uso en produccion deberia ir precedido de una evaluacion propia del adaptador y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un modelo base de la familia Qwen3-VL, presumiblemente transformer multimodal con vision) |
| Parametros totales | no disponible (el repositorio contiene solo los pesos del adaptador; el modelo base Qwen3-VL-4B tiene 4.000 millones de parametros segun su denominacion) |
| Parametros activos | no aplica (no se documenta una variante MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del adaptador ni sobre el procedimiento de entrenamiento. Por el identificador se deduce que es un LoRA (adaptacion de bajo rango) aplicado sobre un modelo Qwen3-VL de 4.000 millones de parametros, lo que implica un modelo base multimodal con torre de vision y un decodificador de lenguaje. La tarea declarada en el nombre, HTR (*Handwritten Text Recognition*), sugiere que el ajuste busca mejorar la transcripcion de texto manuscrito a partir de imagenes, probablemente mediante pares imagen-texto.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset "rakopis", ni si hubo RLHF, DPO o supervision puramente supervisada. Tampoco se especifican hiperparametros del LoRA (rango, alpha, modulos objetivo) ni la precision usada en el entrenamiento. Todo ello debe considerarse no disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes, segun la denominacion del repositorio; el alcance real no esta documentado.
- Capacidades heredadas del modelo base Qwen3-VL-4B (vision y generacion de texto), sujetas a la preservacion de dichas capacidades tras el ajuste LoRA, lo cual no se ha verificado publicamente.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especificos del adaptador: no disponible.

## Casos de uso

- Digitalizacion de archivos manuscritos: el adaptador podria emplearse para transcribir documentos escaneados a texto plano, aprovechando la torre de vision del modelo base; requiere validacion propia porque no hay metricas publicadas.
- Procesamiento de formularios y actas manuscritas: integrado en un pipeline de captura documental para extraer campos escritos a mano y volcarlos a un sistema de gestion.
- Enriquecimiento de corpus historicos: transcripcion asistida de manuscritos para proyectos de humanidades digitales, con revision humana obligatoria dada la ausencia de evaluacion.
- Preprocesado en flujos OCR/HTR hibridos: uso del adaptador como segunda pasada sobre regiones donde un OCR clasico falla, comparando salidas antes de aceptar el resultado.
- Prototipado e investigacion en HTR: punto de partida para experimentar con ajustes LoRA sobre Qwen3-VL en tareas de transcripcion, dado su reducido tamano (0,1 GB).
- Evaluacion comparativa de adaptadores: servir como referencia en pruebas internas frente a otros LoRA de HTR, siempre que se disponga de un conjunto de validacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB, por lo que su carga anade un coste marginal de memoria sobre el modelo base.
- El requisito real de VRAM viene determinado por Qwen3-VL-4B, no por el LoRA: en bf16 se estima en torno a 8-9 GB solo para pesos, mas memoria para activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3-4 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue concurrente con contexto largo; RTX 4090 (24 GB) para inferencia comoda en bf16; RTX 3090 o RTX 4080 como minimo razonable en cuantizacion.
- Cabe en GPU de consumo con cuantizacion (por ejemplo, RTX 3060 de 12 GB en 4-8 bits), siempre que se use el modelo base adecuado.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM o TGI si se fusiona el LoRA con el modelo base; llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blz001/qwen3-vl-4b-rakopis-htr-mixed-v2-lora | no disponible (base 4B) | no disponible | HTR | no disponible | Hugging Face, 0 descargas |
| Qwen3-VL-4B (modelo base) | 4.000 millones | no disponible en esta ficha | Vision-lenguaje general | segun el modelo base | Hugging Face |
| Otros LoRA de HTR sobre modelos vision-lenguaje | variable | variable | HTR | variable | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es una plantilla automatica: no hay informacion sobre sesgos, datos, evaluacion ni uso previsto.
- Ausencia total de benchmarks: no puede afirmarse que el adaptador mejore al modelo base en HTR sin una evaluacion independiente.
- Riesgo de alucinacion inherente al modelo base, agravado en transcripcion de texto donde los errores son dificiles de detectar sin revision humana.
- Licencia no declarada: no puede asumirse uso comercial permitido; debe consultarse al autor o al modelo base.
- Idiomas no declarados: no hay garantia de soporte para castellano ni para otras lenguas.
- Fecha de creacion anomala (2026-12-13) y cero descargas: repositorio sin validacion por parte de la comunidad.
- El adaptador depende de una version concreta del modelo base; cargarlo sobre otra revision puede degradar o romper el comportamiento.
- Para produccion, se recomienda fusionar el LoRA, congelar versiones y establecer un conjunto de validacion propio antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blz001/qwen3-vl-4b-rakopis-htr-mixed-v2-lora
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute
