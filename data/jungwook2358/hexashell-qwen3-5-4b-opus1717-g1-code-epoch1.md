# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-G1-Code-Epoch1

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-G1-Code-Epoch1 es un checkpoint de ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. El modelo se presenta como el "Code Expert" de un proyecto de robotica denominado HexaShell corrupto? No: el proyecto se llama HexaShell y este checkpoint corresponde al primer epoch de un plan de entrenamiento de tres epochs (paso de optimizador 412).

El modelo anade a la base Qwen3.5-4B dos cabezas auxiliares para tareas de grounding visual y prediccion de rotacion: una CNN que opera sobre la atencion normalizada por vista en un marcador de punto y predice un parche de imagen fusionado mas un desplazamiento continuo, y una cabeza de rotacion que predice seno y coseno para pitch, yaw y roll. El entrenamiento utilizo un corpus de 1.717 episodios y 13.183 turnos con supervisacion de codigo E-B y objetivos espaciales y de rotacion.

Es relevante porque muestra la tendencia de adaptar modelos de lenguaje multimodal de ~4.500 millones de parametros a dominios roboticos concretos mediante cabezas especializadas, manteniendo el cableado estandar de Transformers para el modelo de lenguaje y la vision. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) con cabezas auxiliares CNN de grounding y de rotacion |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (incluye ground_head.safetensors) y ground_head.pt |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se carga mediante la clase `Qwen3_5ForConditionalGeneration` de Transformers, que cubre el modelo de lenguaje y el modelo de vision. Sobre esa base se anaden dos cabezas auxiliares: una CNN que actua sobre la atencion normalizada por vista en el marcador de punto y predice un parche de imagen fusionado junto con un desplazamiento continuo, y una cabeza de rotacion que estima seno y coseno de pitch, yaw y roll. Ambas cabezas se almacenan junto con el checkpoint principal.

El entrenamiento se realizo con supervisacion de codigo E-B y objetivos espaciales y de rotacion sobre un corpus de 1.717 episodios y 13.183 turnos, con un tamano de lote global de 32. El checkpoint corresponde al paso 412 de optimizador, tras un epoch de un plan de tres. Los ficheros de validacion contienen resultados para 191 puntos en 210 vistas y 45 componentes de angulo. No se indica en la informacion disponible si se empleo RLHF, DPO u otra tecnica de alineacion.

## Capacidades

- Generacion de texto y codigo condicionada por imagenes (pipeline image-text-to-text).
- Grounding visual: prediccion de un punto (parche fusionado y desplazamiento continuo) a partir de vistas de camara.
- Estimacion de rotacion: prediccion de angulos pitch, yaw y roll mediante cabeza de seno/coseno.
- Razonamiento espacial orientado a robotica, con tokens especiales para numeros, semantica, plan y punto.
- Soporte de codigo E-B para supervisar la salida del experto de codigo.
- Capacidad multilingue: no disponible.
- Tool calling, agentes, modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Localizacion de objetos en vistas de robot: dado un marcador de punto y una vista de camara, el modelo predice el parche objetivo y su desplazamiento continuo, util para servoing visual.
- Estimacion de pose de herramientas o piezas: la cabeza de rotacion proporciona pitch, yaw y roll, aplicable a agarre y alineacion.
- Generacion de codigo de control para episodios de manipulacion: el experto de codigo traduce instrucciones y observaciones en planes codificados con los tokens especiales del proyecto.
- Anotacion asistida de episodios roboticos: dado un prefijo de codigo de referencia, se generan puntos de grounding para validar trayectorias.
- Evaluacion de polizas en bucle abierto: el modelo permite calcular error L2 de punto y de angulo sobre conjuntos de validacion con vistas separadas de agente y muneca.
- Investigacion en adaptacion de VLM a robotica: sirve como caso de estudio de incorporacion de cabezas auxiliares a un modelo Qwen3.5-4B sin cambiar el cargador estandar de Transformers.
- Prototipado de interfaz de vision-lenguaje-accion: integrable con el cargador `GroundHead("g1")` y `code_guide.txt` del proyecto para inferencia.

## Benchmarks y rendimiento

Resultados de validacion con teacher forcing publicados en la model card. Los 16 episodios de evaluacion tuvieron retirados sus objetivos de grounding y rotacion; las imagenes y el codigo permanecieron en el entrenamiento del modelo de lenguaje. Las metricas miden prediccion de punto dado el prefijo de codigo y la vista seleccionada, y no demuestran generalizacion a episodios no vistos ni exito en bucle cerrado.

| Metrica | 0,5 epoch (paso 206) | 1 epoch (paso 412) |
|---|---:|---:|
| Error L2 medio en pixeles | 48,46 | 41,07 |
| PCK a 8 pixeles | 10,00 % | 16,67 % |
| PCK a 16 pixeles | 33,33 % | 37,14 % |
| PCK a 32 pixeles | 53,33 % | 60,95 % |
| Error L2 medio vista de agente (px) | 40,90 | 33,85 |
| Error L2 medio vista de muneca (px) | 56,77 | 49,01 |
| MAE angular (grados) | 7,36 | 3,50 |
| CE de codigo en ejemplos vistos | 0,1526 | 0,1254 |
| Perdida de grounding | 1,4816 | 1,3238 |
| Perdida de rotacion | 0,0244 | 0,0113 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB solo para pesos (tamano del repo), mas activaciones y cache; por encima de 10-12 GB en la practica.
- GPUs recomendadas: A100, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB si se cuantiza, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: carga mediante `AutoProcessor` y `Qwen3_5ForConditionalGeneration` de Transformers; la card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Adicionalmente, el uso de las cabezas auxiliares requiere el cargador del proyecto (`GroundHead("g1")`, `ground_head.safetensors` o `ground_head.pt`, `expert.json` y `code_guide.txt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-G1-Code-Epoch1 | 4.539.265.536 | No disponible | Validacion de grounding: L2 41,07 px; MAE angular 3,50 grados | No disponible | 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | No disponible en la ficha | No disponible | No disponible | No disponible | Modelo base publico |
| Otros modelos de robotica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa con alternativas equivalentes de grounding y rotacion.

## Limitaciones y advertencias

- Las metricas de validacion se obtienen con teacher forcing y no establecen exito en tareas en bucle cerrado ni generalizacion a episodios no vistos.
- El conjunto de evaluacion solo tiene 16 episodios; los PCK a 8 y 16 pixeles son bajos (16,67 % y 37,14 %).
- No hay declaracion de licencia: se debe contactar con el autor antes de cualquier uso comercial.
- No se declaran idiomas soportados.
- El modelo esta atado a un entorno de inferencia especifico: los IDs de tokens especiales (`<NUM>`, `<SEM>`, `</SEM>`, `<PLAN>`, `</PLAN>`, `<POINT>` en `expert.json`) y el cargador de cabezas son propios del proyecto.
- El checkpoint es el primero de tres epochs; podria no representar el comportamiento final de la serie.
- Riesgo de sesgo y de alucinacion en el dominio visual: no documentado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-G1-Code-Epoch1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ficheros auxiliares citados en la card: `ground_head.pt`, `ground_head.safetensors`, `expert.json`, `code_guide.txt` (en el repositorio del modelo).
