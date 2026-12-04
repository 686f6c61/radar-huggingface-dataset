# MLL-Lab/VGD-InternVL3-8B-ScanNet

## Resumen

VGD-InternVL3-8B-ScanNet es un modelo vision-lenguaje especializado en planificacion de vistas interactiva (Interactive View Planning, IVP) para entornos de interior. Lo desarrolla MLL-Lab y parte del modelo base OpenGVLab/InternVL3-8B-hf, sobre el que se aplica un ajuste fino con una tecnica propia denominada View Graph Distillation (VGD). El modelo recibe una vista objetivo, una vista inicial y una vista cenital de una escena, y debe mover una camara mediante acciones discretas, observando la nueva vista despues de cada turno, hasta enviar la pose 6-DoF de la vista objetivo.

El modelo resuelve un problema de percepcion activa y control de camara en IA encarnada (embodied AI): no se limita a describir imagenes, sino que razona sobre la geometria de la escena y ejecuta una secuencia de acciones para alcanzar una pose concreta. Es relevante porque demuestra que un VLM de 8B parametros, entrenado con la receta adecuada, supera ampliamente a modelos mucho mayores en zero-shot: alcanza un 67,2 % de exito en IVP frente al 24,0 % de Gemini 3.1 Pro en el mismo entorno.

El checkpoint tiene 7.944.373.760 parametros (aproximadamente 8B), se distribuye en formato safetensors para transformers y esta entrenado y evaluado sobre escenas de ScanNet renderizadas con Habitat-Sim en ViewSuite. Su licencia se declara como "other" con nombre "qwen", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (InternVL3), con codificador visual y LLM decoder; el modelo base emplea atencion con rotary embeddings |
| Parametros totales | 7.944.373.760 (aproximadamente 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (context-length usado en el serving con SGLang) |
| Tipos de cuantizacion | no disponible (la evaluacion se hizo en bfloat16; no se documentan otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | other, con license_name "qwen" (enlace a la licencia de Qwen2.5-72B-Instruct) |
| Formato de pesos | safetensors (transformers); incluye chat_template.jinja y generation_config.json |
| Tamano del repositorio | 31,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | OpenGVLab/InternVL3-8B-hf (finetune) |

## Arquitectura y entrenamiento

El modelo es un finetune del InternVL3-8B en formato Hugging Face, que combina un codificador visual con un decoder de lenguaje de tipo transformer. Sobre esa base se aplica View Graph Distillation (VGD), una receta de entrenamiento orientada a la planificacion de vistas interactiva. El entorno de entrenamiento y evaluacion es ViewSuite sobre ScanNet: escenas de interior renderizadas con Habitat-Sim a 256 x 256 pixeles, con un espacio de acciones discreto de diez movimientos (avance/retroceso/desplazamiento lateral de 0,5 m en el plano horizontal, subida/bajada de 0,5 m en el eje vertical, giro de 30 grados de yaw y cabeceo de 30 grados de pitch limitado a mas-menos 60 grados, sin roll). Cada turno admite hasta cuatro acciones y el episodio dura hasta diez turnos, incluida la respuesta final.

El modelo se entrena para producir respuestas con etiquetas think seguidas de una etiqueta action con la secuencia de acciones, y en el turno final invoca `answer(tx, ty, tz, rx, ry, rz)` con la posicion camara-a-mundo en metros y angulos de Euler XYZ en grados. El exito se define como una pose enviada a menos de 0,5 m y 30 grados de la objetivo. La model card menciona entrenamiento con reinforcement learning entre sus tags, aunque no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de MLL-Lab/ViewSuite-ScanNet. La evaluacion se realizo con SGLang 0.5.13 en bfloat16, PyTorch 2.11 y Transformers 5.8.1, con temperatura 0, top-p 1, penalizacion de repeticion 1.0 y un maximo de 1.024 tokens nuevos.

## Capacidades

- Razonamiento espacial y geometrico sobre escenas de interior a partir de vistas 2D (objetivo, inicial y cenital).
- Planificacion de vistas interactiva (IVP): seleccion de secuencias de acciones de camara para alcanzar una pose 6-DoF.
- Control de camara con acciones discretas (traslacion en los tres ejes, yaw y pitch) y observacion del resultado tras cada turno.
- Razonamiento multi-paso con hasta diez turnos por episodio y hasta cuatro acciones por turno.
- Generacion de trayectorias de accion en formato estructurado mediante etiquetas think y action.
- Envio de pose final mediante llamada a funcion `answer(...)` con coordenadas y angulos de Euler.
- Capacidades heredadas del VLM base: comprension de imagen y texto, respuesta conversacional en ingles.
- Soporte de tool calling / function calling: no documentado de forma general; la unica llamada estructurada descrita es `answer(...)`.
- Capacidades multilingues: solo ingles.
- Modo thinking: si, mediante etiquetas think en la respuesta.

## Casos de uso

- Navegacion robotica hacia un punto de vista: el modelo recibe la vista objetivo y la vista actual de la camara de un robot y genera la secuencia de movimientos para alcanzarla, util para tareas de reubicacion o inspeccion en interiores.
- Inspeccion automatica de escenas: dado un objeto o zona de interes visible en una vista cenital, el modelo planifica los movimientos de camara para obtener una vista concreta del mismo, aplicable en drones o robots de vigilancia.
- Generacion de datos sinteticos de navegacion: las trayectorias producidas por el modelo pueden usarse para aumentar datasets de percepcion activa o para entrenar politicas de navegacion mas simples.
- Evaluacion de modelos de percepcion activa: sirve como referencia fuerte en benchmarks de planificacion de vistas, ya que supera ampliamente a modelos zero-shot como Gemini 3.1 Pro en el mismo entorno.
- Investigacion en embodied AI: permite estudiar como un VLM de 8B razona sobre geometria 3D y control de camara, con trayectorias de evaluacion publicadas para reproducir experimentos.
- Prototipado de asistentes de captura 3D: en flujos de fotogrametria o escaneo de interiores, el modelo puede sugerir los movimientos de camara necesarios para cubrir una vista objetivo concreta.
- Automatizacion en simulacion (Habitat-Sim): integracion en entornos simulados para tareas de navegacion y planificacion evaluadas de forma reproducible.

## Benchmarks y rendimiento

Resultados en el split de test de ViewSuite (ScanNet), 530 instancias por tarea, tasa de exito en porcentaje. Short y Long segun la distancia entre vista inicial y objetivo (d < 3 y d >= 3; 187 y 343 instancias respectivamente).

| Modelo | IVP Short | IVP Long | IVP All | IVP No-Submit | P2V | V2P |
|---|---|---|---|---|---|---|
| InternVL3-8B (base) | 0,0 | 0,0 | 0,0 | 5,3 | 31,9 | 27,5 |
| VGD-InternVL3-8B-ScanNet | 81,8 | 59,2 | 67,2 | 75,8 | 23,6 | 30,6 |
| Gemini 3.1 Pro (zero-shot) | no disponible | no disponible | 24,0 | no disponible | no disponible | no disponible |
| Qwen2.5-VL-7B con la misma receta | no disponible | no disponible | 55,8 | no disponible | no disponible | no disponible |

Notas: IVP mide el exito cuando la pose enviada queda dentro de los umbrales de posicion y rotacion de la objetivo; No-Submit acredita un episodio en cuanto una pose observada queda dentro de los umbrales, independientemente de lo enviado. P2V (Path-to-View) y V2P (View-to-Path) son preguntas de opcion multiple de cuatro opciones sobre una secuencia de acciones (azar 25 %). Los resultados corresponden a experimentos actualizados (renderizado con Habitat-Sim y espacio de acciones en el plano horizontal) y difieren de los numeros de arXiv v1.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el checkpoint de aproximadamente 8B parametros requiere del orden de 16 GB solo para los pesos, mas memoria para el codificador visual, el procesador de imagenes y la cache KV; en la practica se recomienda una GPU con 24 GB o mas.
- GPU recomendadas: A100, H100 o L40S para serving con SGLang; en consumer, una RTX 4090 (24 GB) es el minimo razonable en bfloat16.
- Cabe en consumer GPU: si, en RTX 4090 o superiores en bfloat16; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: SGLang 0.5.13 (unico servidor evaluado por el autor, con `--context-length 32768` y el `chat_template.jinja` del checkpoint); transformers 5.8.1 con `InternVLForConditionalGeneration`; vLLM no ha sido probado con este checkpoint. llama.cpp, Ollama y TGI no estan documentados.
- Latencia y throughput estimados: no disponibles. El autor advierte que el serving por lotes no es bit-determinista incluso con temperatura 0, por lo que una repeticion puede diferir ligeramente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IVP All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGD-InternVL3-8B-ScanNet | 7,94B | 32.768 | 67,2 | other (qwen) | Hugging Face, safetensors |
| InternVL3-8B (base) | 8B | no disponible | 0,0 | no disponible | Hugging Face |
| Qwen2.5-VL-7B (misma receta VGD) | 7B | no disponible | 55,8 | no disponible | Hugging Face |
| Gemini 3.1 Pro (zero-shot) | no disponible | no disponible | 24,0 | propietaria | API de Google |

La comparativa se limita a los modelos reportados en la model card. El checkpoint especializado supera al InternVL3-8B base (0 % en IVP) y al Qwen2.5-VL-7B entrenado con la misma receta (55,8 %), y multiplica por mas de dos el resultado zero-shot de Gemini 3.1 Pro. En las tareas de opcion multiple P2V y V2P, en cambio, el modelo especializado no mejora al base en P2V (23,6 frente a 31,9) y solo lo supera ligeramente en V2P (30,6 frente a 27,5), lo que sugiere una especializacion clara hacia la tarea IVP.

## Limitaciones y advertencias

- Modelo altamente especializado: esta entrenado para ViewSuite (ScanNet) con un espacio de acciones concreto y puede degradarse fuera de ese entorno o con otra parametrizacion de camara.
- Solo ingles: la model card declara unicamente el idioma en.
- Rendimiento inferior al base en P2V (23,6 frente a 31,9), lo que indica que el finetune puede sacrificar capacidades generales de razonamiento sobre secuencias de acciones.
- Riesgo de alucinacion: como VLM, puede generar poses o secuencias de acciones plausibles pero incorrectas; el exito en IVP Long cae al 59,2 % frente al 81,8 % en Short.
- Licencia "other" con nombre "qwen": es necesario revisar el enlace de licencia de Qwen2.5-72B-Instruct antes de cualquier uso comercial; la model card no aclara los terminos exactos aplicables a este checkpoint.
- Requiere Transformers 5 (probado con 5.8.1); Transformers 4.x no lee la configuracion de rotary embeddings almacenada en `rope_parameters`.
- El serving solo se ha validado con SGLang; vLLM y otros servidores no han sido probados.
- No es bit-determinista en serving por lotes incluso con temperatura 0.
- Depende de codigo externo del entorno (repositorio viewagent) para construir los mensajes, el prompt de sistema y la sintaxis de acciones; no es un modelo de uso directo sin ese contexto.
- El checkpoint es reciente (creado el 28 de noviembre de 2026) y tiene muy poca traccion (28 descargas, 0 likes), por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLL-Lab/VGD-InternVL3-8B-ScanNet
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper "Planning with the Views": https://arxiv.org/abs/2605.29563
- Dataset de entrenamiento: https://huggingface.co/datasets/MLL-Lab/ViewSuite-ScanNet
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/MLL-Lab/ViewSuite-Eval-Trajectories
- Codigo del entorno y evaluacion: https://github.com/mll-lab-nu/viewagent
- Licencia (Qwen2.5-72B-Instruct): https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
