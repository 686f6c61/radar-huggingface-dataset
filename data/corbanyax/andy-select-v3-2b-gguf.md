# corbanyax/andy-select-v3-2b-GGUF

## Resumen

Andy-Select v3 2B es un modelo de seleccion de acciones para agentes Android, desarrollado por corbanyax como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B. Su funcion es concreta: dado un objetivo, el arbol de accesibilidad de la pantalla y una lista numerada de acciones permitidas, el modelo elige la siguiente accion y estima su grado de confianza, de modo que el agente pueda ejecutarla o ceder el control al usuario. No es un agente generalista, sino un componente especializado de un solo paso dentro de un pipeline mayor.

La version v3 se entrena sobre el conjunto completo de AndroidControl (68.710 pasos convertidos) con etiquetas suaves fusionadas de dos profesores (distilacion), ademas de ejemplos de finalizacion (`done`) y de cesion al usuario (`handoff`) provenientes de UGIF. Esto le permite reconocer cuando una tarea ha terminado o cuando debe delegarse. El modelo tiene 1.881.825.088 parametros y se distribuye en formato GGUF para su uso con llama.cpp, pensado para inferencia en dispositivo.

La relevancia actual del modelo reside en su enfoque en la eficiencia y la calibracion: con cuantizacion Q8_0 (2,01 GB) alcanza una precision por paso de 0,685 sobre una muestra de validacion de 600 pasos de AndroidControl, frente al 0,315 del modelo base sin ajustar. Ademas, incorpora un umbral de calibracion (tau80 = 0,476) que le permite ceder el 20,2% de los pasos al usuario manteniendo una precision del 0,766 en el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, ajuste fino supervisado con destilacion) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (n_ctx configurado en el ejemplo de uso) |
| Tipos de cuantizacion | Q8_0 y BF16 (no se publica Q4_K_M por perdida de precision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Qwen3.5-2B, tambien Apache 2.0) |
| Formato de pesos | GGUF (Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 1.880 millones de parametros, y se ajusta mediante aprendizaje supervisado para una tarea de seleccion de acciones en un conjunto cerrado de candidatos. La innovacion principal no esta en la arquitectura, sino en el procedimiento de entrenamiento: v3 se entrena sobre los 68.710 pasos de entrenamiento convertidos de AndroidControl, con etiquetas suaves fusionadas de dos profesores distintos (frente a un solo profesor en v2), lo que constituye una forma de destilacion por ensemble. Adicionalmente se incorporan ejemplos de `done` y `handoff` extraidos de UGIF, lo que ensena al modelo a reconocer el final de una tarea o la necesidad de delegar en el usuario.

El mecanismo de decision es de puntuacion por verosimilitud: cada accion candidata se puntua mediante log-likelihood, se aplica softmax con una temperatura T = 0,713 para obtener probabilidades, y el agente solo actua si la probabilidad de la accion principal supera el umbral tau80 = 0,476; en caso contrario, cede el paso al usuario. La calibracion se realiza sobre el archivo Q8_0, que es el evaluado y calibrado; el BF16 no se evalua ni calibra por separado.

## Capacidades

- Seleccion de la siguiente accion en un conjunto cerrado de candidatos numerados, a partir del arbol de accesibilidad de la pantalla y un objetivo en lenguaje natural.
- Estimacion de confianza calibrada por paso, con umbral configurable para decidir entre actuar o ceder al usuario.
- Reconocimiento de finalizacion de tarea (`done`) y de cesion al usuario (`handoff`), entrenado con ejemplos de UGIF.
- Procesamiento de texto en ingles; no soporta otros idiomas.
- No dispone de vision: no procesa pixeles, solo el arbol de accesibilidad.
- No soporta tool calling generico ni function calling fuera del esquema de candidatos cerrados.
- No esta disenado para razonamiento multi-paso autonomo; opera un unico paso por invocacion.

## Casos de uso

- Agentes Android en dispositivo: el modelo selecciona la siguiente accion en un conjunto cerrado de candidatos extraidos del arbol de accesibilidad, lo que permite ejecutar agentes de automatizacion de UI sin conexion y con baja latencia en moviles.
- Automatizacion de pruebas de UI: integrado en pipelines de test, el modelo puede predecir la accion correcta en cada paso de un flujo de aplicacion y detectar cuando el flujo ha terminado, reduciendo la necesidad de scripts fragiles.
- Asistencia a usuarios con accesibilidad reducida: dado un objetivo y la pantalla actual, el modelo propone la siguiente accion y, si su confianza es baja (por debajo de tau80), cede el control al usuario, evitando acciones erroneas.
- Enrutamiento con intervencion humana: en produccion, el umbral calibrado permite delegar el 20,2% de los pasos al usuario manteniendo una precision del 0,766 en el resto, lo que facilita un diseno de agente supervisado.
- Prototipado rapido de agentes moviles: al ser un GGUF de 2,01 GB que corre con llama.cpp, permite iterar sobre el diseno de agentes Android en hardware de consumo sin infraestructura de servidor.
- Investigacion en calibracion y destilacion: el modelo sirve como caso de estudio de destilacion con multiples profesores y de calibracion de confianza en tareas de seleccion de acciones.
- Despliegue en entornos con recursos limitados: su tamano y cuantizacion Q8_0 lo hacen viable en telefonos y dispositivos embebidos donde no cabe un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Precision por paso (AndroidControl validacion, 600 pasos) | Tamano de archivo |
|---|---|---|
| Andy-Select v3 2B Q8_0 (este repo) | 0,685 | 2,01 GB |
| Andy-Select v2 2B Q4_K_M | 0,680 | 1,27 GB |
| Qwen3.5 2B BF16 (base sin ajustar) | 0,315 | 3,78 GB |

Notas del autor: v3 Q8_0 y v2 Q4_K_M estan estadisticamente empatados en los mismos 600 pasos (McNemar p = 0,77). En el umbral tau80 = 0,476, v3 cede el 20,2% de los pasos al usuario y es 0,766 preciso en el resto. v3 pierde aproximadamente 4 puntos en Q4_K_M (0,648 en los mismos pasos), por lo que solo se publican Q8_0 y BF16. El split de test de 2.003 pasos no se ejecuto para Q8_0; la build Q4_K_M obtuvo 0,643 en ese split (v2 Q4_K_M: 0,655).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Q8_0 (2,01 GB de pesos mas overhead de contexto y logits) y aproximadamente 4,5-5 GB para BF16 (3,78 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas. El modelo esta pensado para ejecucion en CPU en dispositivos Android.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas para Q8_0; en BF16 requiere al menos 6 GB.
- Opciones de despliegue: llama.cpp y llama-cpp-python (soporte oficial), Ollama (compatible con GGUF), y cualquier runtime que acepte GGUF. No se menciona soporte nativo de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo usa `logits_all=True` para puntuar todos los candidatos, lo que incrementa el coste por paso respecto a una generacion simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por paso (AndroidControl val., 600 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy-Select v3 2B Q8_0 | 1,88 B | 4.096 | 0,685 | Apache 2.0 | GGUF en HF |
| Andy-Select v2 2B Q4_K_M | 1,88 B | 4.096 | 0,680 | Apache 2.0 | GGUF en HF |
| Qwen3.5 2B BF16 (base) | 1,88 B | no disponible | 0,315 | Apache 2.0 | HF |

No se dispone de datos de otros selectores de acciones Android comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Seleccion de un solo paso a partir del arbol de accesibilidad; no ve pixeles, por lo que los iconos sin etiqueta son invisibles para el modelo.
- La precision por paso offline no equivale al exito de la tarea en un telefono real.
- El split de test de 2.003 pasos no se ejecuto para Q8_0; solo hay datos de validacion de 600 pasos.
- Solo soporta ingles; no se ha validado en otros idiomas.
- No se publica Q4_K_M porque pierde aproximadamente 4 puntos de precision (0,648 frente a 0,685).
- El archivo BF16 no esta evaluado ni calibrado por separado; la calibracion (T = 0,713, tau80 = 0,476) corresponde exclusivamente al Q8_0.
- Riesgo de alucinacion en la seleccion de acciones cuando la confianza es baja; el umbral tau80 mitiga parcialmente este riesgo cediendo el paso al usuario.
- Licencia Apache 2.0, sujeta a la licencia del modelo base Qwen3.5-2B (tambien Apache 2.0); no se indican restricciones adicionales para uso comercial.
- El modelo depende del formato exacto de prompt y del helper `andy_select.py`; un cambio en el renderizado del prompt puede degradar el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Version v2: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- Version v1: https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Adaptadores LoRA (v1 y v2): https://huggingface.co/corbanyax/andy-select-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset AndroidControl (Google DeepMind, Apache 2.0): no disponible en la informacion proporcionada
- Dataset UGIF (CC BY 4.0): no disponible en la informacion proporcionada
