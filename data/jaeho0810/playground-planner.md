# Jaeho0810/PlayGround-planner

## Resumen

PlayGround-planner es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por Jaeho0810 en el contexto del proyecto de investigación PlayGround (cvlab-kaist). No es un modelo de propósito general, sino un componente especializado: el planificador de un sistema de generación automática de diseños gráficos. En cada turno lee el lienzo renderizado hasta el momento, los elementos que quedan por colocar y cinco diseños de referencia recuperados, y responde con el siguiente grupo de elementos a colocar, junto con un rol, una justificación y una instrucción de disposición en lenguaje natural.

El modelo resuelve el problema del razonamiento composicional iterativo en diseño gráfico: en lugar de generar un layout completo de una vez, descompone la tarea en pasos guiados por la observación del estado visual actual. Se entrena mediante SFT sobre 18.157 diseños de Crello, cada uno convertido en una conversación multiturno.

Es relevante para quienes investigan agentes multimodales con planificación visual y para desarrolladores que quieran reproducir o extender el pipeline de PlayGround. Su licencia Apache 2.0 y su naturaleza de adaptador (0,5 GB) lo hacen ligero de distribuir, aunque requiere cargar el modelo base de 8B parámetros para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con adaptador LoRA y merger vision-lenguaje entrenado |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct); el adaptador LoRA y el merger se suman sobre esa base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (adaptador) y bin (merger) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adapter_model.safetensors (LoRA), non_lora_state_dict.bin (merger), vision_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct. Se entrenan mediante LoRA (r 32, alpha 64, dropout 0,05) todas las capas lineales del modelo de lenguaje, además del merger vision-lenguaje completo. Permanecen congelados el vision tower, los embeddings y la LM head. El merger no forma parte del adaptador estándar y se distribuye aparte en `non_lora_state_dict.bin`, por lo que debe cargarse explícitamente junto con el adaptador.

El entrenamiento usa `sft/planner_train.json`: 18.157 diseños de entrenamiento de Crello, cada uno como una conversación multiturno. El schedule es de 6 épocas, batch global 64, learning rate 1e-4 (1e-5 para el merger), cosine con warmup del 3%, checkpoint final en el paso 1704. Las imágenes de entrada se procesan con bloques de artwork de elementos de 16 a 784 bloques de 32x32 px, lienzo en curso de hasta 1.536 px y referencias de hasta 512 px; los píxeles transparentes se componen sobre un tablero de ajedrez gris. El preprocesado exacto se guarda en `vision_config.json` y se relee en inferencia.

## Capacidades

- Lectura del lienzo renderizado y razonamiento sobre el estado visual parcial de un diseño.
- Selección del siguiente grupo de elementos a colocar entre los pendientes, con rol asignado.
- Generación de una justificación (rationale) y de una instrucción de disposición en lenguaje natural (`layout_instruction`).
- Aprovechamiento de cinco diseños de referencia recuperados por turno como contexto visual.
- Conversación multiturno: cada paso del planificador es un turno dentro de una sesión de planificación.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (visión-lenguaje, texto), aunque el ajuste está orientado exclusivamente a la tarea de planificación.
- No se documenta soporte específico de tool calling, agentes genéricos ni modo thinking en la información disponible.

## Casos de uso

- Reproducción del pipeline PlayGround: cargar el modelo base, el merger y el adaptador con el código de inferencia del repositorio para generar layouts paso a paso sobre diseños Crello.
- Investigación en planificación visual iterativa: usar el modelo como planificador de referencia para comparar estrategias de descomposición de layouts en trabajos académicos.
- Generación asistida de plantillas gráficas: integrar el planificador en una herramienta que proponga la secuencia de colocación de elementos (título, imagen, texto, formas) sobre un lienzo.
- Evaluación de modelos multimodales en tareas de disposición: emplear las instrucciones de layout generadas como señal intermedia para medir la calidad del razonamiento espacial.
- Fine-tuning adicional: partir del adaptador como inicialización para dominios de diseño distintos (presentaciones, UI, carteles) reutilizando el merger ya entrenado.
- Estudio de LoRA sobre modelos vision-lenguaje: analizar el efecto de entrenar el merger completo frente a solo las capas lineales del LM en tareas de planificación.
- Prototipado de agentes de diseño: conectar el planificador a un ejecutor que renderice las instrucciones y realimente el lienzo en el siguiente turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB, pero la inferencia requiere cargar el modelo base Qwen3-VL-8B-Instruct completo.
- VRAM estimada en BF16/FP16: aproximadamente 16-18 GB para los pesos del modelo base más overhead de activaciones e imágenes de hasta 1.536 px.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es la opción realista en FP16.
- Cuantización a 8 bits o 4 bits podría permitir GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- Despliegue: el repositorio de PlayGround proporciona el código de inferencia específico; al ser un adaptador PEFT sobre Qwen3-VL, puede servirse con frameworks compatibles con PEFT y modelos multimodales, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlayGround-planner (este) | 8B base + LoRA | no disponible | Planificacion de layouts graficos | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| Otros planificadores de layout | no disponible | no disponible | Generacion de layouts | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de planificación de layouts con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de planificación de layouts sobre Crello su comportamiento no está validado y puede degradarse respecto al modelo base.
- Dependencia estricta del preprocesado: debe usarse `vision_config.json` y el pipeline del repositorio; un preprocesado distinto invalida los pesos del merger.
- El merger no está incluido en el adaptador estándar; olvidar cargar `non_lora_state_dict.bin` produce resultados incorrectos.
- Entrenado solo con diseños Crello; posible sesgo hacia ese estilo, resolución y conjunto de elementos.
- Riesgo de alucinación en las justificaciones e instrucciones de layout, que son texto generado no verificado.
- Idiomas soportados no documentados; el entrenamiento parece orientado a instrucciones en inglés.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes); no hay evidencia pública de robustez en producción.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-VL-8B-Instruct, no detallada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Jaeho0810/PlayGround-planner
- Repositorio PlayGround: https://github.com/cvlab-kaist/PlayGround
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
