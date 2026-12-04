# MLL-Lab/VGD-Qwen2.5-VL-7B-ScanNet

## Resumen

VGD-Qwen2.5-VL-7B-ScanNet es un ajuste fino de Qwen/Qwen2.5-VL-7B-Instruct desarrollado por MLL-Lab para planificacion interactiva de vistas (Interactive View Planning, IVP) en escenas interiores de ScanNet. Dado un objetivo visual, una vista inicial y una vista cenital, el modelo controla una camara mediante acciones discretas, observa la nueva vista tras cada turno y finalmente entrega la pose 6-DoF de la vista objetivo. Es relevante porque transforma un VLM generico en un agente de percepcion activa con control motor discreto, un paso hacia la IA encarnada.

El modelo se entrena con View Graph Distillation (VGD), una receta de tres rondas que combina PPO con destilacion de un grafo de vistas, y se evalua en el benchmark ViewSuite sobre ScanNet. Con 8.292 millones de parametros, hereda la arquitectura Qwen2.5-VL (transformer multimodal con vision tower y LLM) y una ventana de contexto de 32.768 tokens segun la configuracion de servicio del autor.

Su interes practico reside en que supera ampliamente al modelo base en la tarea objetivo (55,8 % de exito frente a 0,4 %) y se situa por encima de Gemini 3.1 Pro en modo zero-shot (24,0 %), lo que lo convierte en una referencia para investigacion en navegacion y control de camara con VLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (vision tower + LLM decoder) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio del autor); nativa de Qwen2.5-VL-7B: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (evaluado en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct (revision `cc594898`), un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. Sobre esa base se aplica un ajuste fino con View Graph Distillation en tres rondas: en cada ronda la politica actual explora las escenas de entrenamiento con PPO (60 pasos de 128 episodios, 7.680 episodios registrados) y se destila informacion de un grafo de vistas. Los datos provienen del split de entrenamiento de ViewSuite ScanNet: 3.419 instancias sobre 193 escenas, con seleccion de checkpoint sobre 100 de las 378 instancias de desarrollo.

El entorno renderiza escenas de ScanNet con Habitat-Sim a 256 x 256 pixeles. El espacio de acciones es discreto: diez acciones (avanzar/retroceder/desplazarse izquierda/derecha en el plano horizontal a 0,5 m, subir/bajar 0,5 m en el eje vertical, girar izquierda/derecha 30 grados de yaw y mirar arriba/abajo 30 grados de pitch limitado a +-60 grados, sin roll). Se permiten hasta cuatro acciones por turno y diez turnos incluyendo la respuesta final. El formato de respuesta usa etiquetas think seguidas de una etiqueta action con acciones separadas por barras, y en el turno final una llamada `answer(tx, ty, tz, rx, ry, rz)` con posicion camara-mundo en metros y angulos de Euler XYZ en grados. El exito se define como una pose enviada a menos de 0,5 m y 30 grados del objetivo. El autor indica que el checkpoint se sirvio con SGLang 0.5.13 en bfloat16 (PyTorch 2.11, Transformers 5.8.1).

## Capacidades

- Planificacion interactiva de vistas: dado un objetivo, una vista inicial y una vista cenital, genera secuencias de acciones de camara y entrega la pose 6-DoF final.
- Razonamiento multi-turno con observacion: procesa la nueva imagen renderizada tras cada turno y ajusta el plan.
- Control de camara discreto: diez acciones de traslacion y rotacion en el plano horizontal y vertical.
- Comprension de imagenes: hereda las capacidades visuales de Qwen2.5-VL-7B-Instruct (descripcion, grounding, OCR, entre otras).
- Respuesta estructurada: produce etiquetas think para el razonamiento y etiquetas action para las acciones, ademas de la llamada `answer(...)`.
- Capacidades de VQA espacial: responde preguntas de opcion multiple Path-to-View (P2V) y View-to-Path (V2P) sobre secuencias de acciones.
- Soporte de tool calling / function calling: no documentado de forma generica; el unico "tool" es la accion de entorno y la llamada `answer`.
- Capacidades de agente: orientado a agentes de percepcion activa en entornos simulados.
- Multilingue: solo ingles declarado.

## Casos de uso

- Navegacion autonoma en interiores simulados: el modelo planifica trayectorias de camara en escenas ScanNet renderizadas con Habitat-Sim, lo que permite prototipar algoritmos de exploracion antes de trasladarlos a robots reales.
- Investigacion en percepcion activa: sirve como politica de referencia para comparar estrategias de seleccion de vistas y de control de camara en entornos 3D.
- Localizacion de vistas objetivo en reconstrucciones 3D: dado un objetivo visual y una vista cenital, el modelo estima la pose 6-DoF, util para tareas de relocalizacion y realidad aumentada.
- Generacion de trayectorias para captura de datos: puede emplearse para disenar rutas de camara que cubran un espacio interior de forma eficiente en pipelines de escaneo y reconstruccion.
- Evaluacion de VLMs en razonamiento espacial: los subconjuntos P2V y V2P permiten medir comprension de secuencias de acciones en modelos multimodales.
- Formacion y simulacion: integrado en entornos de entrenamiento para agentes encarnados, permite generar demostraciones de control de camara con anotaciones de pose.
- Benchmarking de politicas de RL: al estar entrenado con PPO y destilacion, sirve como baseline para comparar recetas de aprendizaje por refuerzo en tareas de planificacion de vistas.

## Benchmarks y rendimiento

Resultados en el split de test de ViewSuite (ScanNet), 530 instancias por tarea, tasa de exito en porcentaje. Short/Long: distancia de vista unificada entre inicio y objetivo d < 3 / d >= 3 (187 / 343 instancias).

| Modelo | IVP Short | IVP Long | IVP All | IVP No-Submit | P2V | V2P |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (base) | 1,1 | 0,0 | 0,4 | 4,5 | 28,5 | 27,9 |
| VGD-Qwen2.5-VL-7B-ScanNet | 66,3 | 50,1 | 55,8 | 67,4 | 27,0 | 33,0 |

- Gemini 3.1 Pro, el mejor modelo zero-shot evaluado en el mismo entorno, alcanza un 24,0 % en IVP.
- Con renders de Gaussian splatting 3D de las mismas escenas de test (reconstrucciones SceneSplat-7K) en lugar de mallas, IVP All es 46,6 %.
- Configuracion de evaluacion: temperatura 0, top-p 1, penalizacion por repeticion 1,0, maximo 1.024 tokens nuevos, SGLang 0.5.13 en bfloat16.
- El autor advierte que el servicio por lotes no es bit-determinista incluso con temperatura 0, por lo que una repeticion puede diferir ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17 GB solo para pesos (2 bytes por parametro sobre 8.292 millones), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100, H100, L40S para servicio en produccion; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: SGLang 0.5.13 (unico servidor probado por el autor), Transformers 5.8.1 con `Qwen2_5_VLForConditionalGeneration`; vLLM no ha sido probado con este checkpoint.
- Transformers 4.x no lee correctamente los ajustes de rotary embedding almacenados en `rope_parameters`; se requiere Transformers 5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IVP All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGD-Qwen2.5-VL-7B-ScanNet | 8,29 B | 32.768 | 55,8 % | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7 B (aprox.) | no disponible en la informacion | 0,4 % | Apache 2.0 | Hugging Face |
| Gemini 3.1 Pro (zero-shot) | no disponible | no disponible | 24,0 % | propietaria | API de Google |

La comparativa se limita a estos tres porque son los unicos modelos con resultados reportados en la misma configuracion de evaluacion. No se dispone de datos de otros ajustes especificos para IVP.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente en escenas interiores de ScanNet renderizadas con Habitat-Sim a 256 x 256; el rendimiento en escenas reales o con otras camaras no esta validado.
- Solo ingles declarado; el prompt de sistema y el formato de acciones los genera el codigo del entorno, no el modelo de forma autonoma.
- Degradacion con renders sinteticos distintos: con Gaussian splatting 3D el exito baja de 55,8 % a 46,6 %.
- El rendimiento en IVP Long (50,1 %) es notablemente inferior al de IVP Short (66,3 %), lo que indica dificultad con distancias largas.
- En las tareas de opcion multiple P2V y V2P el modelo no supera al base en P2V (27,0 frente a 28,5) y mejora solo moderadamente en V2P (33,0 frente a 27,9), cerca del azar (25 %).
- Requiere Transformers 5; con Transformers 4.x la configuracion de rotary embedding no se lee correctamente.
- Solo se ha probado con SGLang; otros servidores como vLLM no estan validados.
- El servicio por lotes no es bit-determinista incluso con temperatura 0, lo que complica la reproducibilidad exacta.
- Riesgo de alucinacion en la descripcion de escenas y en la estimacion de pose fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios terminos que deben verificarse.
- Sesgos: no documentados por el autor; al entrenarse solo con ingles y escenas ScanNet, puede presentar sesgos de dominio y de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLL-Lab/VGD-Qwen2.5-VL-7B-ScanNet
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper "Planning with the Views": https://arxiv.org/abs/2605.29563
- Codigo del entorno: https://github.com/mll-lab-nu/viewagent
- Dataset de entrenamiento: https://huggingface.co/datasets/MLL-Lab/ViewSuite-ScanNet
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/MLL-Lab/ViewSuite-Eval-Trajectories
