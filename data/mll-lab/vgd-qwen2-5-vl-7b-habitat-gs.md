# MLL-Lab/VGD-Qwen2.5-VL-7B-Habitat-GS

## Resumen

VGD-Qwen2.5-VL-7B-Habitat-GS es un ajuste fino del modelo vision-language Qwen2.5-VL-7B-Instruct desarrollado por MLL-Lab para una tarea muy concreta: el control de camara en entornos 3D renderizados con Gaussian splatting dentro de Habitat-GS. Dado un punto de vista objetivo, un punto de vista inicial y una vista cenital de la escena, el modelo ejecuta acciones discretas de movimiento, observa la nueva vista tras cada turno y, al final, entrega la pose 6-DoF de la vista objetivo. Esta tarea se denomina en el paper Interactive View Planning (IVP).

El modelo se entrena mediante View Graph Distillation (VGD), un procedimiento en tres rondas que combina PPO con la construccion de un grafo de vistas visitadas para destilar comportamiento exploratorio. Es relevante porque aborda la percepcion activa y la planificacion de vistas en IA encarnada, un problema donde los modelos generalistas zero-shot rinden muy mal: el Qwen2.5-VL-7B-Instruct base obtiene un 0,0 % de exito en IVP, mientras que este checkpoint alcanza el 66,4 %.

La arquitectura subyacente es la de Qwen2.5-VL (transformer multimodal con vision encoder y LLM decoder), con 8.292.166.656 parametros totales y licencia Apache 2.0. El modelo esta pensado exclusivamente para ingles y para el pipeline image-text-to-text dentro del ecosistema de evaluacion del proyecto ViewAgent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: vision encoder + LLM decoder) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servido en SGLang) |
| Tipos de cuantizacion | no disponible (evaluado en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct (revision `cc594898`), un transformer multimodal que procesa imagenes y texto. Sobre esa base se aplica un ajuste fino con View Graph Distillation en tres rondas. En cada ronda, la politica actual explora las escenas de entrenamiento con PPO (60 pasos de 128 episodios, 7.680 episodios registrados por ronda); las vistas visitadas y las acciones entre ellas se fusionan en un grafo de vistas que se usa para destilar el comportamiento. Los datos de entrenamiento son el split de entrenamiento de Habitat-GS: 3.580 instancias sobre 98 escenas, con 12 escenas de desarrollo y 17 de test reservadas. La seleccion del checkpoint se hizo sobre 100 de las 409 instancias de desarrollo.

El entorno consiste en escenas 3D de Gaussian splatting (64 interiores de InteriorGS y 65 escenas reconstruidas por los autores de Habitat-GS, muchas de exterior), renderizadas a 256 x 256 pixeles con 90 grados de campo de vision. El paso de traslacion se fija por escena (1/46 de la diagonal del area navegable, acotado entre 0,25 y 8 m) y se indica en el prompt; el umbral de posicion es un paso y el de rotacion 30 grados. Las respuestas siguen el formato con etiquetas think seguidas de un bloque de accion, y el turno final invoca `answer(tx, ty, tz, rx, ry, rz)` con la posicion camera-to-world en metros y angulos Euler XYZ en grados.

## Capacidades

- Planificacion interactiva de vistas (IVP): mueve una camara con acciones discretas, observa la nueva vista tras cada turno y entrega la pose 6-DoF final de la vista objetivo.
- Razonamiento espacial multi-turno sobre imagenes renderizadas de escenas 3D.
- Control de camara con acciones discretas en un espacio de acciones del plano horizontal.
- Generacion de trayectorias de accion en formato estructurado (etiquetas think y bloque de accion).
- Respuesta a preguntas de opcion multiple sobre secuencias de acciones: P2V (Path-to-View) y V2P (View-to-Path).
- Procesamiento de tres imagenes simultaneas por turno: vista objetivo, vista inicial y vista cenital.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de tool calling generico, agentes de proposito general, audio ni thinking mode extendido mas alla del formato de respuesta del entorno.

## Casos de uso

- Navegacion autonoma en entornos reconstruidos: el modelo recibe la vista actual y una vista cenital y planifica los movimientos necesarios para alcanzar una pose objetivo, util para agentes roboticos o simulados que operan sobre reconstrucciones Gaussian splatting.
- Evaluacion de percepcion activa en investigacion: sirve como checkpoint de referencia para medir la capacidad de un VLM de planificar vistas en el benchmark Habitat-GS, con metricas IVP, P2V y V2P ya definidas.
- Generacion de trayectorias de camara para sintesis de vistas: dado un par de vistas, el modelo produce la secuencia de acciones intermedias, aprovechable para interpolacion o aumentacion de datos en pipelines de renderizado.
- Inspeccion virtual de interiores: en escenas de InteriorGS, el modelo puede guiar una camara virtual hasta puntos de interes concretos definidos por pose, adecuado para recorridos automatizados de inmuebles o gemelos digitales.
- Docencia y demostraciones de IA encarnada: el checkpoint y el entorno ViewAgent permiten reproducir experimentos de planificacion con RL y destilacion de grafos de vistas en un entorno controlado.
- Baseline para comparativas de modelos generalistas: al estar entrenado especificamente para IVP, sirve para contrastar cuanto mejora un ajuste fino frente a modelos zero-shot como Gemini 3.1 Pro (23,0 % IVP) o el Qwen2.5-VL base (0,0 %).
- Investigacion en destilacion de politicas: el procedimiento VGD con PPO y grafos de vistas puede replicarse o extenderse a otras tareas de control secuencial con observaciones visuales.

## Benchmarks y rendimiento

Resultados en el split de test de Habitat-GS, 235 instancias por tarea, tasa de exito en porcentaje. Short / Long corresponden a trayectorias de referencia de como maximo 5 acciones (81 instancias) y al menos 6 acciones (154 instancias).

| Modelo | IVP Short | IVP Long | IVP All | IVP No-Submit | P2V | V2P |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (base) | 0,0 | 0,0 | 0,0 | 1,7 | 28,9 | 25,5 |
| VGD-Qwen2.5-VL-7B-Habitat-GS | 76,5 | 61,0 | 66,4 | 77,0 | 20,9 | 38,7 |

- IVP: exito cuando la pose enviada queda dentro de los umbrales de posicion y rotacion del objetivo.
- No-Submit: acredita un episodio cuando alguna pose de camara observada queda dentro de los umbrales, independientemente de lo enviado.
- P2V y V2P son preguntas de opcion multiple de cuatro opciones (azar 25 %).
- Gemini 3.1 Pro, el modelo zero-shot mas fuerte evaluado en el mismo entorno, alcanza un 23,0 % en IVP.
- IVP All por familia de escena: 69,2 % en escenas InteriorGS y 62,9 % en las reconstrucciones de Habitat-GS.
- Configuracion de evaluacion: temperatura 0, top-p 1, penalizacion por repeticion 1,0, maximo 1.024 tokens nuevos, servido con SGLang 0.5.13 en bfloat16 (PyTorch 2.11, Transformers 5.8.1). El servido por lotes no es bit-determinista ni con temperatura 0.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 8.292 millones de parametros ocupan aproximadamente 16,6 GB solo en pesos, mas el vision encoder, el cache KV y el procesador de imagenes; en la practica se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100 y L40S para servido con SGLang; una RTX 4090 (24 GB) puede alojar el modelo en bfloat16 si se limita la longitud de contexto, aunque no se documenta una prueba oficial en consumer GPU.
- Cabe en consumer GPU: si, en tarjetas de 24 GB como la RTX 4090, con margen ajustado; en tarjetas de 16 GB seria necesario cuantizar, opcion no documentada por el autor.
- Opciones de despliegue: SGLang 0.5.13 es el unico servidor probado por los autores (`python -m sglang.launch_server --dtype bfloat16 --context-length 32768`). Tambien se puede usar Transformers 5 (probado con 5.8.1); Transformers 4.x no lee la configuracion de rotary embedding guardada en `rope_parameters`. vLLM y otros servidores no han sido probados con este checkpoint.
- Latencia y throughput: no disponibles. La evaluacion usa un servidor SGLang por GPU y no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IVP All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGD-Qwen2.5-VL-7B-Habitat-GS | 8,29 B | 32.768 | 66,4 % | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 8,29 B | 32.768 (configuracion de servido) | 0,0 % | Apache 2.0 | Hugging Face |
| Gemini 3.1 Pro (zero-shot) | no disponible | no disponible | 23,0 % | propietaria | API de Google |

La comparativa se limita a estos tres modelos porque son los unicos con resultados publicados en el mismo entorno de evaluacion. Frente al base, el ajuste fino multiplica la tasa de exito en IVP pero empeora en P2V (20,9 % frente a 28,9 %), lo que indica una especializacion clara en la tarea interactiva a costa de rendimiento en preguntas de opcion multiple sobre secuencias.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para IVP en Habitat-GS y no debe esperarse un rendimiento generalista comparable al de Qwen2.5-VL-7B-Instruct en otras tareas de vision-lenguaje.
- Dependencia del entorno: el prompt de sistema, los mensajes de observacion y la sintaxis de acciones los produce el codigo del entorno ViewAgent; usar el modelo fuera de ese formato degrada su comportamiento.
- Solo ingles: la model card declara unicamente el idioma en.
- Resolucion de imagen fija: las escenas se renderizan a 256 x 256 pixeles con 90 grados de campo de vision; otras resoluciones o campos de vision no estan cubiertos por el entrenamiento.
- Espacio de acciones restringido: las acciones se limitan al plano horizontal y el paso de traslacion depende de la escena, lo que condiciona la generalizacion a otros entornos.
- Riesgo de alucinacion: como todo VLM, puede generar poses o acciones plausibles pero incorrectas; la evaluacion con temperatura 0 reduce la varianza pero no elimina el error.
- No determinismo en servido por lotes: incluso con temperatura 0, SGLang por lotes puede producir resultados ligeramente distintos entre ejecuciones.
- Compatibilidad: requiere Transformers 5 o superior para leer correctamente la configuracion de rotary embedding; Transformers 4.x no es compatible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen2.5-VL-7B-Instruct y no se documentan restricciones adicionales.
- Sesgos: no se documentan sesgos especificos, aunque al derivar de Qwen2.5-VL puede heredar los del modelo base en usos fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLL-Lab/VGD-Qwen2.5-VL-7B-Habitat-GS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper "Planning with the Views": https://arxiv.org/abs/2605.29563
- Codigo del entorno ViewAgent: https://github.com/mll-lab-nu/viewagent
- Dataset de entrenamiento: https://huggingface.co/datasets/MLL-Lab/ViewSuite-Habitat-GS
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/MLL-Lab/ViewSuite-Eval-Trajectories
