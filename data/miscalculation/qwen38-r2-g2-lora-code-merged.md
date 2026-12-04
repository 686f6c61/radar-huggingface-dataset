# miscalculation/qwen38-r2-g2-lora-code-merged

## Resumen

qwen38-r2-g2-lora-code-merged es un modelo derivado de Qwen3.8-27B al que se le ha fusionado un adaptador LoRA entrenado para una tarea muy concreta: la generación del argumento `code` en llamadas a la herramienta `python_exec` dentro de un entorno de robótica de sobremesa. Lo publica el usuario miscalculation en Hugging Face y no es un modelo de propósito general, sino un artefacto de investigación orientado a control robótico mediante código generado. El adaptador original (sin fusionar) está disponible por separado en el repositorio `miscalculation/qwen38-r2-g2-lora-code`.

El entrenamiento se realizó sobre 264 trayectorias exitosas de Codex en un conjunto de 161 tareas de manipulación con pinza Franka. Solo se supervisó el argumento `code` de cada llamada a `python_exec`; el argumento `explanation` se incluyó en el prompt pero quedó fuera de la función de pérdida (la receta que el autor denomina G2). El adaptador fusionado corresponde al paso 99 de 3 épocas de entrenamiento supervisado, con r=32 y alpha=64, y la suma en fp32 se redondeó de vuelta a bf16.

El modelo hereda la arquitectura y el tamaño del base: 27.781.427.952 parámetros totales según los safetensors, con un repositorio de 55,6 GB. Es relevante para quien trabaje en agentes robóticos que traducen instrucciones en lenguaje natural a código Python ejecutable, pero no debe confundirse con un modelo conversacional o de código general: su distribución de entrenamiento es extremadamente estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-27B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 55,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parámetros. Sobre él se aplicó un adaptador LoRA con rango 32 y alpha 64, entrenado durante 3 épocas (el checkpoint publicado corresponde al paso 99) sobre 264 trayectorias exitosas generadas por Codex en un conjunto de 161 tareas de manipulación con pinza Franka sobre mesa. La fusión se hizo sumando el adaptador en fp32 y redondeando el resultado a bf16, de modo que el artefacto final es un modelo denso estándar sin capas adicionales en inferencia.

La innovación técnica no está en la arquitectura sino en la receta de supervisión: solo se calcula pérdida sobre el argumento `code` de cada llamada a `python_exec`, mientras que el argumento `explanation` permanece en el prompt sin ser entrenado (receta G2). El formato de rollout esperado es específico: `python_exec` recibe un `explanation` obligatorio más `code`, el `content` del mensaje va vacío, `reasoning_effort` en bajo, sin modo thinking, sin skills, temperatura 1.0 e imágenes de cámara de 512x512. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Generación del argumento `code` para llamadas a la herramienta `python_exec` en el formato SFT exacto del autor.
- Control robótico de sobremesa: producción de código Python que opera una pinza Franka en tareas de manipulación.
- Entrada multimodal imagen-texto: acepta imágenes de cámara de 512x512 junto con el prompt textual.
- Tool calling restringido al esquema `python_exec` con `explanation` y `code`.
- Razonamiento de un solo paso por llamada, con `reasoning_effort` bajo y sin modo thinking.
- No se documentan capacidades multilingües, de visión general, audio ni agentes multi-paso fuera del bucle de ejecución robótica.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: el modelo traduce la instrucción de la tarea y la imagen de la cámara en código Python que mueve la pinza Franka, aprovechando que fue entrenado exactamente sobre ese esquema.
- Investigación en agentes que escriben código para actuar: sirve como política de generación de acciones en un bucle percepción-código-ejecución, con el formato de prompt fijado por el autor.
- Reproducción de experimentos de SFT sobre trayectorias: al estar el adaptador original publicado por separado, permite comparar el efecto de la fusión frente al adaptador puro en las mismas 161 tareas.
- Evaluación de recetas de enmascarado de pérdida: útil para estudiar cómo afecta entrenar solo `code` y no `explanation` en la calidad de las acciones generadas.
- Prototipado de pipelines de robótica con modelos de 27B en entornos controlados, siempre que se respete el formato de rollout documentado.
- Base para fine-tuning posterior en dominios robóticos similares, partiendo de un checkpoint ya adaptado a la sintaxis de `python_exec`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 55-60 GB solo para pesos, más overhead de activaciones y KV cache; se requiere al menos una GPU de 80 GB para comodidad.
- Cuantización a 8 bits: aproximadamente 28-30 GB de pesos, viable en una A100 40 GB o H100 40 GB con margen ajustado.
- Cuantización a 4 bits: aproximadamente 14-16 GB de pesos, cabe en RTX 4090 (24 GB) y en GPUs consumer de gama alta, aunque la calidad sobre el formato SFT no está validada por el autor.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16; A100 40 GB o L40S para 8 bits; RTX 4090 o RTX 5090 para 4 bits.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de vLLM o TGI si se valida la compatibilidad del formato; llama.cpp u Ollama solo si se generan GGUF, no publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen38-r2-g2-lora-code-merged | 27,8 B | no disponible | Generacion de codigo para robotica Franka | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27,8 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| miscalculation/qwen38-r2-g2-lora-code | 27,8 B + LoRA | no disponible | Misma tarea, adaptador sin fusionar | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 264 trayectorias de 161 tareas: la distribución es muy estrecha y la generalización fuera de ese conjunto no está demostrada.
- El formato de prompt es rígido: `explanation` obligatorio, `content` vacío, `reasoning_effort` bajo, sin thinking, sin skills, temperatura 1.0 e imágenes de 512x512; desviarse puede degradar gravemente la salida.
- Riesgo alto de alucinación de código fuera de la sintaxis `python_exec` esperada.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad.
- Uso comercial permitido por Apache-2.0, pero la idoneidad para producción no está avalada por benchmarks ni por el autor.
- El modelo ejecuta código Python en un entorno físico: cualquier despliegue real requiere sandboxing y límites de seguridad externos.
- Repositorio con 21 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code-merged
- Adaptador LoRA original: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code
