# BH-Language-AI/lumi-vl-8b-cua-4mp-gentle

## Resumen

Lumi VL 8B CUA 4MP Gentle es un adaptador LoRA experimental publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B, orientado a tareas de computer-use agents (CUA) y gui-grounding, es decir, la localizacion de elementos de interfaz grafica a partir de instrucciones en lenguaje natural sobre capturas de pantalla. El adaptador forma parte de una linea de trabajo por etapas (Stage-1, Stage-2 y Stage-6) cuyo objetivo es mejorar la precision de grounding sobre imagenes de alta resolucion (4 megapixeles) en el benchmark ScreenSpot-Pro.

Segun la model card, este repositorio concreto corresponde a la etapa Stage-6, un ajuste "gentle" de 150 pasos con learning rate 3e-6 que reproduce exactamente el resultado de Stage-2 (64,5 %, 258/400 muestras a 4 MP). El autor lo presenta como evidencia de que la degradacion observada en etapas intermedias se debia a un learning rate excesivamente alto y no a los datos. El modelo se declara explicitamente como experimental y no recomendado para produccion; la version de produccion indicada es Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`).

El modelo base Qwen3.5-9B cuenta con 9,41 mil millones de parametros, 32 capas, dimension oculta de 4096 y una ventana de contexto de 262 000 tokens, con capacidad multimodal (vision y texto). El adaptador se distribuye en formato PEFT/safetensors con un tamano de repositorio de 0,5 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3.5-9B |
| Capas | 32 |
| Dimension oculta | 4096 |
| Precision del base | bf16 (aprox. 18,8 GB) |
| Etapas de entrenamiento | Stage-6 (150 pasos, lr 3e-6) |
| Resolucion de evaluacion | 4 MP |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal de 32 capas con hidden size 4096 y contexto de 262 000 tokens que procesa tanto imagenes como texto. El repositorio contiene exclusivamente los pesos LoRA en formato PEFT, por lo que la inferencia requiere descargar y cargar el modelo base completo en bf16 (aproximadamente 18,8 GB) junto con el adaptador.

El entrenamiento se organiza en una cadena de etapas documentada por el autor: el modelo base parte de un 2,5 % en ScreenSpot-Pro, Stage-1 alcanza el 39 %, Stage-2 a 2 MP llega al 51,25 % y Stage-2 a 4 MP alcanza el 64,5 %. Esta Stage-6 es un ajuste de continuacion de 150 pasos con learning rate 3e-6 que no altera la metrica respecto a Stage-2, sirviendo como control experimental para descartar que la degradacion previa fuera causada por los datos. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Grounding de interfaz grafica (gui-grounding): localizacion de elementos de UI sobre capturas de pantalla a resolucion de 4 MP a partir de instrucciones en lenguaje natural.
- Computer-use agents: orientado a la interaccion con entornos de escritorio mediante la identificacion de coordenadas o regiones objetivo.
- Procesamiento multimodal: vision y texto, heredado del modelo base Qwen3.5-9B.
- Generacion de texto y comprension de instrucciones en lenguaje natural, segun el ejemplo de uso de la model card (consulta de stock y precio de un articulo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no documentado especificamente para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio (RPA con vision): el adaptador permite localizar botones, campos y menus sobre capturas de pantalla de 4 MP, lo que resulta adecuado para agentes que operan aplicaciones legacy sin API accesible.
- Testing de interfaces graficas: integrado en pipelines de QA, el modelo puede identificar si un elemento visual aparece en la posicion esperada tras un cambio de UI, sirviendo como comprobacion automatizada de regresiones visuales.
- Asistencia a usuarios en soporte tecnico: dado un pantallazo del usuario y una instruccion, el modelo puede senalar donde debe pulsar, aprovechando la ventana de contexto de 262 000 tokens del base para incluir historial de conversacion e imagenes.
- Extraccion de datos de aplicaciones de escritorio: localizacion de campos concretos (por ejemplo, un identificador de articulo) sobre capturas de alta resolucion para alimentar procesos de scraping visual controlado.
- Investigacion en grounding visual: el repositorio y el benchmark asociado (ScreenSpot-Pro con predicciones por item y scorer publicados) permiten reproducir y comparar resultados de tecnicas LoRA sobre modelos multimodales.
- Prototipado de agentes CUA en laboratorio: al ser un adaptador ligero de 0,5 GB sobre un base de 9,41 B, facilita experimentar con distintos ajustes sin reentrenar el modelo completo.
- Educacion y demos de computer-use: el ejemplo de la model card (consulta de stock y precio) ilustra un caso sencillo de asistente que interpreta una instruccion y la resuelve sobre una interfaz.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| ScreenSpot-Pro (400 muestras, 4 MP) | 64,5 % (258/400) | Este adaptador (Stage-6), identico a Stage-2 |
| ScreenSpot-Pro (400 muestras, 4 MP) | 64,5 % (258/400) | Stage-2, version de produccion |
| ScreenSpot-Pro (400 muestras, 2 MP) | 51,25 % | Stage-2 a 2 MP |
| ScreenSpot-Pro | 39 % | Stage-1 |
| ScreenSpot-Pro | 2,5 % | Modelo base |
| ScreenSpot-Pro (1.581 muestras) | 85,71 % (1.355/1.581) | Cascada GAMA de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B), no atribuible a este repositorio |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 18,8 GB, a lo que hay que sumar el adaptador y el overhead de activaciones y KV cache; en la practica se recomienda un minimo de 24 GB de VRAM.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas del adaptador; al ser un LoRA sobre un base multimodal, la cuantizacion del base (por ejemplo, 4 bits) reduciria el requisito a unos 6-8 GB, aunque no esta verificada en la informacion disponible.
- GPU recomendadas: A100 (40/80 GB) o H100 para produccion y contextos largos; RTX 4090 (24 GB) para inferencia en bf16 ajustada; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con bf16 y contexto moderado; con contextos cercanos a 262 000 tokens el KV cache puede exceder esa VRAM.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); vLLM y TGI requeririan fusionar el adaptador con el base o soporte de LoRA en runtime, no confirmado; llama.cpp/Ollama no disponibles para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumi VL 8B CUA 4MP Gentle (este) | 9,41 B (base) + LoRA | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Hugging Face (experimental) |
| Lumi VL 8B CUA Stage-2 | 9,41 B (base) + LoRA | 262k | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Hugging Face (produccion segun autor) |
| GAMA-Cascade (cascada de 3 modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.581 muestras) | no disponible | Hugging Face (`gama-cascade-sspro`) |
| Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % | Apache-2.0 | Hugging Face |

La comparativa con modelos de grounding de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado explicitamente como experimental por el autor: no recomendado para produccion; la version de produccion indicada es Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`).
- El resultado de 64,5 % corresponde a solo 400 muestras de ScreenSpot-Pro, frente a las 1.581 del benchmark completo; la comparacion directa con la cifra de 85,71 % de la cascada no es valida porque se calculan sobre conjuntos distintos.
- El repositorio contiene unicamente el adaptador LoRA (0,5 GB); es imprescindible descargar el modelo base Qwen3.5-9B, lo que incrementa el coste de almacenamiento y despliegue.
- No se documentan sesgos conocidos, comportamiento multilingue ni tasas de alucinacion; al tratarse de un adaptador de grounding, el riesgo principal es la localizacion incorrecta de elementos en interfaces no vistas durante el entrenamiento.
- La model card advierte de que los espejos en GitCode, AtomGit, CSDN y sitios similares no se actualizan; solo la version de Hugging Face es oficial (incluye correcciones como el tokenizer del 2026-12-05).
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3.5-9B conviene verificar las condiciones del modelo base, tambien Apache-2.0 segun la card.
- No hay datos publicados sobre tool calling, agentes multi-paso ni rendimiento en tareas de proposito general, por lo que no debe asumirse un comportamiento equivalente al del base en esos ambitos.
- El autor indica que las cifras no reproducibles se listan como retiradas en `cua/CLAIMS.md`; conviene consultar ese documento antes de citar resultados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-gentle
- Modelo de produccion (Stage-2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio del benchmark CUA: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
