# Jaeho0810/PlayGround-predictor

## Resumen

PlayGround-predictor es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por el autor Jaeho0810 en el contexto del proyecto PlayGround del laboratorio CVLAB de KAIST. No es un modelo de propósito general, sino un componente especializado dentro de un sistema de generación automática de diseños gráficos: recibe como entrada la instrucción de un planificador (planner) junto con el lienzo renderizado hasta el momento, los elementos disponibles y cinco diseños de referencia recuperados, y produce la geometría (caja de píxeles), el orden de apilamiento (z-order) y, para texto, la tipografía de cada elemento del grupo.

El modelo parte de la arquitectura Qwen3-VL de 8.000 millones de parámetros, un transformer multimodal con torre de visión y capacidad image-text-to-text, y se entrena mediante ajuste fino supervisado (SFT) sobre 18.157 diseños del dataset Crello, cada uno convertido en una conversación multi-turno. El entrenamiento congela la torre de visión, los embeddings y la cabeza del modelo de lenguaje, y actualiza mediante LoRA (r 32, alpha 64, dropout 0.05) todas las capas lineales del LM, además del merger visión-lenguaje completo, que se guarda por separado.

Su relevancia es acotada pero clara: demuestra cómo un modelo de 8B puede especializarse en una tarea de predicción estructurada de layout mediante PEFT, manteniendo la licencia Apache 2.0 del modelo base. Al tener cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (torre de visión + LM) con adaptador LoRA |
| Parametros totales | 8B en el modelo base; adaptador LoRA (r 32) + merger visión-lenguaje completo entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (LoRA), `non_lora_state_dict.bin` (merger), `vision_config.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imágenes y texto. Sobre él se aplica un adaptador LoRA con rango 32, alpha 64 y dropout 0.05 en todas las capas lineales del modelo de lenguaje, mientras que el merger visión-lenguaje se entrena de forma completa (no como parte del adaptador). Permanecen congelados la torre de visión, los embeddings y la cabeza del LM. El adaptador y el merger se distribuyen en ficheros separados, y es obligatorio cargar ambos junto con `vision_config.json`, que define el preprocesado de imagen usado en entrenamiento.

El entrenamiento se realizó sobre `sft/predictor_train.json`, con 18.157 diseños de Crello, cada uno como una conversación multi-turno. Se ejecutaron 10 épocas con batch global 64, learning rate 1e-4 para el adaptador y 1e-5 para el merger, scheduler coseno, warmup del 3% y checkpoint final en el paso 2840. Las imágenes se procesan en bloques de 32x32 píxeles: el artwork de cada elemento entre 16 y 784 bloques, el lienzo en curso hasta 1.536 y las referencias hasta 512; los píxeles transparentes se componen sobre un tablero de ajedrez gris. El prompt se construye como cadena de chat cruda, sin mensaje de sistema.

## Capacidades

- Predicción de layout gráfico: genera la caja de píxeles y el z-order de cada elemento de un grupo a partir de la instrucción del planner.
- Predicción de tipografía para elementos de texto.
- Comprensión de imágenes: procesa el lienzo renderizado, el artwork de los elementos y cinco diseños de referencia recuperados.
- Razonamiento multimodal condicionado: integra instrucción textual, estado visual del lienzo y referencias en una única conversación multi-turno.
- Salida estructurada orientada a un pipeline de renderizado (coordenadas, orden de apilamiento, atributos tipográficos).
- No se documentan capacidades de tool calling, agentes autónomos, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación automática de plantillas de diseño: el modelo predice la disposición de cada grupo de elementos a partir de una instrucción de layout, lo que permite construir plantillas de forma programática en herramientas de diseño asistido.
- Composición de banners y piezas publicitarias: dado un conjunto de elementos (imágenes, textos, formas) y referencias recuperadas, calcula posición y orden de apilamiento para producir composiciones coherentes sin intervención manual.
- Investigación en layout generation: sirve como baseline reproducible para experimentos de predicción de geometría y tipografía sobre Crello, con código de inferencia publicado en el repositorio del proyecto.
- Asistencia a diseñadores en edición iterativa: al recibir el lienzo en curso, puede proponer la disposición del siguiente grupo de elementos en un flujo multi-turno.
- Automatización de tipografía: predice atributos tipográficos de los elementos de texto de un grupo, útil para sistemas de maquetación que necesitan coherencia estilística.
- Evaluación de modelos multimodales en tareas estructuradas: permite estudiar cómo un VLM de 8B se adapta mediante LoRA a una tarea de salida geométrica precisa, midiendo la brecha frente a modelos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 8B, la inferencia requiere cargar el modelo base completo. En precisión de 16 bits se estima en torno a 16-18 GB de VRAM para los pesos, más el coste de las imágenes de entrada (hasta 1.536 bloques de 32x32 px en el lienzo y 512 en las referencias), que puede elevar el consumo.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con imágenes grandes y batch; RTX 4090 (24 GB) para inferencia en 16 bits con batch pequeño.
- GPU de consumo: posible en RTX 4090, RTX 3090 y, con cuantizacion agresiva del modelo base, en GPUs de 12-16 GB; no confirmado en la información disponible.
- Opciones de despliegue: el repositorio del proyecto proporciona código de inferencia específico que carga el modelo base, el merger y el adaptador. El uso de vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlayGround-predictor | 8B (base) + LoRA | No disponible | Predicción de layout y tipografía | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-VL-8B-Instruct | 8B | No disponible | VLM general image-text-to-text | Apache 2.0 | Hugging Face |
| Modelos especializados en layout generation (p. ej. baselines de Crello) | Variable | No disponible | Layout generation | Variable | No disponible en la informacion proporcionada |

La comparación directa con alternativas especializadas en layout generation no puede completarse con los datos disponibles; el modelo base Qwen3-VL-8B-Instruct es el referente natural, del que este adaptador hereda arquitectura, licencia y contexto.

## Limitaciones y advertencias

- Modelo de nicho: solo predice geometría, z-order y tipografía dentro del pipeline PlayGround; no es un asistente conversacional general ni un generador de imágenes.
- Dependencia estricta del código de inferencia del repositorio: el prompt debe construirse como cadena de chat cruda sin mensaje de sistema, y deben cargarse el adaptador y el merger por separado; un uso incorrecto produce resultados inválidos.
- Entrenado exclusivamente sobre Crello (18.157 diseños), lo que limita la generalización a otros dominios de diseño.
- Riesgo de alucinación en coordenadas y atributos tipográficos: al ser una salida estructurada, los errores se manifiestan como cajas fuera de rango u órdenes de apilamiento incoherentes.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de evaluación.
- Sin descargas ni validación comunitaria: no hay evidencia pública de calidad en producción.
- El tamaño del repo (0.5 GB) corresponde al adaptador y al merger, no al modelo base, que debe descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Jaeho0810/PlayGround-predictor
- Repositorio del proyecto PlayGround: https://github.com/cvlab-kaist/PlayGround
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
