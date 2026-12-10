# corbanyax/andy-select-2b-lora

## Resumen

Andy-Select 2B LoRA es un conjunto de adaptadores LoRA (v1, v2 y v3) publicados por el usuario corbanyax que convierten el modelo base Qwen3.5-2B en un selector de acciones de un solo paso para agentes Android. Dado un objetivo, el arbol de accesibilidad de la pantalla y una lista numerada de acciones permitidas, el modelo elige la siguiente accion y estima su grado de confianza mediante puntuacion por log-verosimilitud, de modo que el agente pueda actuar o ceder el control al usuario.

El modelo resuelve un problema muy concreto: la seleccion calibrada de acciones en entornos moviles con recursos limitados, dentro de un conjunto cerrado de candidatos. No es un chatbot general ni un planificador multi-paso; es un componente de investigacion para agentes on-device pequenos. La relevancia actual radica en su tamano (2B parametros, adaptadores de 62,6 MB) y en que supera al modelo base y a Qwen3.5 4B en la tarea de seleccion de acciones sobre AndroidControl.

La arquitectura subyacente es la del Qwen3.5-2B, un transformer con capas de atencion lineal, sobre el que se aplican adaptadores LoRA de rango 16. El repositorio incluye los adaptadores en safetensors, la configuracion PEFT y el estado del optimizador para reanudar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con capas de atencion lineal (base Qwen3.5-2B) + adaptadores LoRA |
| Parametros totales | 2B (modelo base); 15,6M parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 (GGUF en repos derivados); adaptadores en safetensors BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); GGUF en los repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder con atencion lineal en parte de sus capas, y aplica sobre el adaptadores LoRA de rango 16, alpha 32 y dropout 0 (15,6M parametros entrenables, PEFT 0.21.2). Los adaptadores se dirigen a las proyecciones de atencion, de entrada/salida de atencion lineal y de MLP de las capas del decoder del modelo de lenguaje.

El entrenamiento consistio en un ajuste LoRA de una epoca sobre 67.907 pasos de entrenamiento de AndroidControl, renderizados con el prompt 1 (v1) o el prompt 2 (v2 y v3). Las etiquetas se destilaron a partir de las etiquetas suaves de un profesor propietario mezcladas con las respuestas oficiales. La v1 corresponde al mejor checkpoint de la ejecucion completa (1.463 actualizaciones); la v2 es un checkpoint detenido tempranamente en la actualizacion 1.250 (de 1.835); la v3 usa etiquetas suaves de DeepSeek V4.1 Flash y alcanzo 0,687 en validacion de AndroidControl a los 600 pasos. El modelo fusionado no incluye capa de prediccion multi-token, lo que obliga a corregir `qwen35.block_count` a 24 y `qwen35.nextn_predict_layers` a 0 antes de cuantizar.

## Capacidades

- Seleccion de acciones de un solo paso en Android: dado un objetivo, el arbol de accesibilidad y una lista numerada de acciones candidatas, elige una accion.
- Puntuacion calibrada por log-verosimilitud: el modelo asigna una confianza a cada candidato, con temperatura T y umbral tau80 ajustados sobre validacion.
- Lectura de texto estructurado: procesa el arbol de accesibilidad de la pantalla, no pixeles.
- Clasificacion sobre conjunto cerrado de candidatos: el llamador construye la lista y el modelo puntua.
- Capacidad de fusion y re-exportacion: los adaptadores pueden fusionarse en Qwen3.5-2B y convertirse a GGUF para despliegue on-device.
- Soporte de reanudacion de entrenamiento mediante `trainer.pt` (estado del optimizador).
- No soporta tool calling general, agentes multi-paso ni razonamiento abierto; su alcance es la seleccion de accion.

## Casos de uso

- Agente Android on-device con control humano en el bucle: el modelo elige la siguiente accion entre las candidatas y, si la confianza cae por debajo de tau80, el paso se deriva al usuario. Es adecuado por su tamano (1,27 GB en Q4_K_M) y su calibracion explicita.
- Investigacion en calibracion de agentes pequenos: permite reproducir y extender el trabajo de Andy-Select midiendo precision por paso y fiabilidad de la confianza sobre AndroidControl.
- Automatizacion de tareas repetitivas en movil con salvaguardas: el llamador restringe las acciones a un conjunto cerrado (por ejemplo, navegacion entre pantallas o rellenado de formularios) y el modelo selecciona el paso siguiente.
- Evaluacion de ruido de etiquetas en AndroidControl: al comparar predicciones con las etiquetas oficiales, el modelo sirve para identificar errores de anotacion en el dataset.
- Prototipado de asistentes de accesibilidad: el arbol de accesibilidad como entrada permite construir agentes que operen sobre la interfaz sin vision por computador, con el modelo como selector de accion.
- Destilacion y ajuste fino posterior: los adaptadores y el estado del optimizador permiten continuar el entrenamiento con nuevos datos o profesores, y re-exportar a GGUF para despliegue.
- Despliegue en dispositivos de gama media: la cuantizacion Q4_K_M (1,27 GB) permite ejecutar el modelo fusionado en moviles con llama.cpp, integrado en una aplicacion que aplica las reglas de seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre AndroidControl, muestra de test de 2.003 pasos, tarea de seleccion de accion de un solo paso con conjunto cerrado de candidatos:

| Modelo | Precision por paso | Tamano |
|---|---|---|
| Andy-Select v2 fusionado, Q4_K_M | 0,655 | 1,27 GB |
| Andy-Select v1 fusionado, Q4_K_M | 0,635 | 1,27 GB |
| Andy-Select v1 fusionado, BF16 | 0,664 | no disponible |
| Qwen3.5 4B Q4_K_M | 0,501 | 2,74 GB |
| Qwen3.5 2B Q4_K_M (base sin adaptador) | 0,335 | 1,28 GB |

La model card incluye una tercera metrica de 0,635 etiquetada como "merged, Q4_K_M, candidate scoring" que coincide con la v1; el autor no aclara la discrepancia con la primera entrada de 0,655.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para el modelo fusionado en Q4_K_M; alrededor de 4 GB en BF16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M; A100 o H100 no son necesarias para inferencia, solo para reentrenamiento.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en dispositivos moviles via llama.cpp.
- Opciones de despliegue: llama.cpp con los GGUF de los repos derivados; PEFT + transformers para cargar los adaptadores y fusionar; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: antes de cuantizar, corregir `qwen35.block_count` a 24 y `qwen35.nextn_predict_layers` a 0 en el BF16 para evitar el error `blk.24.attn_norm.weight not found`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision AndroidControl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy-Select v2 (Qwen3.5-2B + LoRA) | 2B | no disponible | 0,655 (Q4_K_M) | Apache-2.0 | Hugging Face (adaptadores y GGUF) |
| Qwen3.5 4B | 4B | no disponible | 0,501 (Q4_K_M) | no disponible en la informacion | Hugging Face |
| Qwen3.5 2B (base) | 2B | no disponible | 0,335 (Q4_K_M) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo lee solo texto (arbol de accesibilidad); no procesa pixeles.
- La precision por paso no equivale al exito de la tarea completa.
- Parte de los errores medidos son ruido de etiquetas de AndroidControl.
- Entrenado y evaluado solo sobre AndroidControl; centrado en ingles.
- La v2 es un checkpoint detenido tempranamente, no el resultado de la ejecucion completa.
- No es un chatbot general ni un planificador multi-paso; no debe usarse en operacion desatendida.
- Las reglas de seguridad (no enviar mensajes, no borrar contenido, no comprar, no introducir contrasenas, no conceder permisos) las aplica la aplicacion, no el modelo.
- La calibracion (T y tau80) depende de los ficheros liberados; una re-exportacion no es identica byte a byte y requiere reajustar T y tau80 sobre validacion.
- `trainer.pt` es un pickle de PyTorch que la inferencia no necesita; cargarlo solo si se confia en el.
- Licencia Apache-2.0 para los adaptadores; la licencia del modelo base debe consultarse en su repositorio.

## Enlaces

- Repositorio de adaptadores LoRA: https://huggingface.co/corbanyax/andy-select-2b-lora
- GGUF v3: https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- GGUF v2: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- GGUF v1: https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/corbanyax/andy-android-steps
- Dataset de evaluacion AndroidControl: no disponible en la informacion proporcionada
- Paper o blog: no disponible en la informacion proporcionada
