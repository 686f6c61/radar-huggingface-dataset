# HoonheeCho/dvla-mujoco-mt3w2-ckpt-20261112

## Resumen

RE-VLA (EventVLA) es un conjunto de checkpoints para el benchmark de simulación RE-VLA, desarrollado por HoonheeCho sobre la base de DynamicVLA. Se trata de un sistema vision-language-action (VLA) orientado a robótica manipulativa que combina una cámara RGB convencional con una cámara de eventos, sobre el simulador MuJoCo con robosuite y un brazo Panda. El modelo se organiza en dos componentes: un "System 2" (DynamicVLA, construido sobre SmolVLA con fusión de tres fotogramas) que actúa como política de alto nivel, y un "System 1" (variante rSM con latente hindsight) que ejecuta el control de bajo nivel.

El repositorio publicado no contiene pesos de un modelo de lenguaje general, sino un artefacto de investigación reproducible: checkpoints de entrenamiento, ablaciones, pesos de inicialización conjunta y sumas SHA256 para restaurar el entorno original. El control opera a 250 Hz con percepción a 25 Hz (RGB y eventos), y evalúa cuatro tareas: basket, place, wander (con un rediseño que incluye inicio lejano y cruce turbulento con objetos escalados a la mitad) y leafcatch.

Es relevante para investigadores en VLA y robótica con sensores neuromórficos porque publica resultados en bucle cerrado con 100 semillas por tarea y varias ablaciones del mecanismo de latente, lo que permite reproducir y comparar variantes del diseño de aprendizaje. El tamaño del repositorio (25,4 GB) corresponde a los múltiples checkpoints y artefactos de entrenamiento, no a un único modelo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) en dos niveles: System 2 basado en SmolVLA con fusión de 3 fotogramas; System 1 variante rSM con latente hindsight |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y checkpoints .pt) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | safetensors y checkpoints PyTorch (.pt) |
| Frecuencia de control | 250 Hz (control), 25 Hz (RGB y cámara de eventos) |
| Entorno de simulación | MuJoCo + robosuite, brazo Panda |
| Tareas evaluadas | basket, place, wander, leafcatch |
| Tamaño del repositorio | 25,4 GB |

## Arquitectura y entrenamiento

La arquitectura sigue un esquema de dos sistemas. El System 2 es DynamicVLA, descrito como SmolVLA con fusión de tres fotogramas, entrenado durante 12 épocas sobre los datos de cuatro tareas (mt3w2). Todos los System 1 se ejecutan sobre este System 2. El System 1 principal es la variante rSM, que incorpora un latente hindsight z y se entrena desde cero a partir de los pesos de inicio conjunto (joint start weights), con una función de pérdida que combina la pérdida de acción con un término KL de CVAE ponderado por 10.

El repositorio incluye además varias ablaciones que aíslan componentes del diseño: una sin latente z, sin predicción de futuro y con inicialización aleatoria (pérdida L_act + 10·KL_cvae); otra sin latente z pero conservando el renderizador de eventos rSM, la pérdida de predicción de futuro y los pesos de inicio conjunto (pérdida L_occ + 0,5·L_cnt + L_act + 10·KL_cvae); y una variante con latente z activo pero sin predicción de eventos futuros, donde z modula únicamente las consultas de acción. Existe también una variante con media del profesor absoluta y balanceo KL de 1,0, en la que el espacio del profesor no se mueve con el alumno. La configuración completa de cada entrenamiento se guarda en `args.json`, cuyo campo `model_code` referencia el fichero de modelo del repositorio de código.

## Capacidades

- Control robótico manipulativo en simulación sobre brazo Panda en MuJoCo/robosuite.
- Percepción multimodal que combina imágenes RGB y cámara de eventos a 25 Hz.
- Política de acción en dos niveles: planificación de alto nivel (System 2) y control de bajo nivel (System 1).
- Predicción de eventos futuros mediante renderizador de eventos en las variantes que lo conservan.
- Aprendizaje con latente hindsight (z) para modelar incertidumbre y mejorar la política de acción.
- Ejecución de cuatro tareas específicas: basket, place, wander y leafcatch.
- Soporte de evaluación en bucle cerrado con semillas reproducibles.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto libre ni multilingüismo.

## Casos de uso

- Reproducción de resultados de investigación: descargar el repositorio en `repro_vla`, verificar las sumas SHA256 y ejecutar la evaluación del checkpoint reportado (`model_step50000.pt`) para replicar la tasa de éxito del 56,5 % de media.
- Estudio del diseño de latentes en VLA: comparar el System 1 rSM con las ablaciones sin latente, sin predicción de futuro o con media del profesor absoluta para aislar la contribución de cada componente.
- Investigación en sensores de eventos: utilizar la combinación de cámara RGB y cámara de eventos a 25 Hz para estudiar cómo la información neuromórfica afecta al control a 250 Hz en tareas de manipulación.
- Desarrollo de políticas de manipulación en simulación: emplear los pesos de inicio conjunto (`yh_mt3w2e12_c1_joint`) como punto de partida para entrenar nuevas variantes sobre las cuatro tareas.
- Evaluación comparativa de arquitecturas VLA: usar el conjunto de checkpoints y las semillas publicadas para contrastar el rendimiento de SmolVLA con fusión de fotogramas frente a otras políticas en las mismas escenas.
- Docencia y formación en robótica: aprovechar la estructura de dos sistemas y los scripts de evaluación del repositorio de código para ilustrar el flujo completo de entrenamiento y evaluación en bucle cerrado.

## Benchmarks y rendimiento

Resultados en bucle cerrado publicados en la model card (tasa de éxito, 100 semillas por tarea):

| Modelo | wander (nuevo diseño) | basket | place | leafcatch | media |
|---|---|---|---|---|---|
| rSM, step 50k (reportado) | 49 % | 48 % | 75 % | 54 % | 56,5 % |
| rSM, step 58.844 (`model.pt`) | 54 % | 48 % | 69 % | 50 % | 55,3 % |
| Ablaciones | no evaluadas todavía | | | | |

Las semillas de wander corresponden a `wander_wf{a,b}50_0{0..3}`; el resto de tareas usan las escenas del artículo y las semillas `{task}_{main,aux}50_0{0..3}`. Los ficheros de semillas se incluyen en la rama de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el repositorio no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la evaluación se realiza mediante el wrapper de código de la rama `to_youngho_server` del repositorio `mickeykang16/DynamicVLA`.
- Almacenamiento: se requieren al menos 25,4 GB para descargar el repositorio completo de checkpoints.
- Latencia y throughput: no disponible; el control opera a 250 Hz y la percepción a 25 Hz, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RE-VLA (EventVLA) rSM | VLA con cámara de eventos, dos sistemas | no disponible | 56,5 % de media en 4 tareas (100 semillas) | other | Hugging Face (checkpoints) |
| SmolVLA | VLA compacto (base del System 2) | no disponible | no disponible en esta ficha | no disponible | no disponible |
| DynamicVLA | VLA con fusión de fotogramas (base del System 2) | no disponible | no disponible en esta ficha | no disponible | repositorio `mickeykang16/DynamicVLA` |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Licencia "other": es una licencia personalizada; deben revisarse los términos antes de cualquier uso comercial o redistribución.
- Los resultados proceden exclusivamente de simulación (MuJoCo + robosuite); no hay evidencia de transferencia a un robot físico.
- Las ablaciones no han sido evaluadas todavía, según la propia model card, por lo que no se puede atribuir el rendimiento a componentes concretos.
- El repositorio es un artefacto de investigación con estructura de rutas específica (`/home/irteam/ws/repro_vla`); restaurarlo requiere respetar esa disposición y verificar las sumas SHA256.
- La variante `with_l_no_joint_r10k` se publicó como instantánea en el paso 57.000 mientras el entrenamiento seguía en curso hasta 58.844, por lo que no representa el final del entrenamiento.
- No se documentan idiomas soportados ni capacidades de lenguaje general; el modelo está especializado en control robótico.
- No se publican datos sobre sesgos, alucinación o robustez fuera de las escenas y semillas evaluadas.
- El rendimiento en la tarea wander depende de un conjunto específico de 100 semillas cribadas, lo que puede limitar la comparabilidad con otras evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/HoonheeCho/dvla-mujoco-mt3w2-ckpt-20261112
- Repositorio de código: https://github.com/mickeykang16/DynamicVLA (rama `to_youngho_server`, fichero `repro/TO_YOUNGHO_SERVER.md`)
