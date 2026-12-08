# Anciank/xgo-mini2s-sa-act-v3

## Resumen

XGO-Mini2s SA-ACT v3 es una política de manipulación móvil visual de extremo a extremo desarrollada por Anciank para el robot cuadrúpedo Luwu Dynamics XGO-Mini2s, equipado con un brazo superior de 3 grados de libertad, una pinza paralela y una cámara RGB frontal ov5647. El modelo combina una política de imitación basada en Action Chunking Transformer (ACT) con un módulo de locomoción por aprendizaje por refuerzo a 50 Hz, y se ejecuta de forma nativa en la CPU de una Raspberry Pi 5 sin sensores externos.

La propuesta técnica central es un cuello de botella espacial de 12 dimensiones que obliga al modelo a predecir odometría egocéntrica, coordenadas 3D del objetivo, presencia en memoria visual y error angular de la cara del cubo, todo a partir de píxeles RGB de 320×240. Esta representación intermedia permite un agarre con error medio de cara plana de 0,0° y detección de deslizamiento visual.

El modelo se distribuye como dos módulos ONNX (un codificador visual de 45,3 MB y un decodificador de política de 22,7 MB) con un coste de inferencia de aproximadamente 34 ms por paso. Está pensado para investigación en sim-to-real sobre hardware de bajo coste, no para despliegues comerciales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SA-ACT v3.5: ResNet18 (codificador visual) + Transformer temporal + cuello de botella espacial 12D + decodificador de acciones 8D; RL de locomoción separado a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 fotogramas temporales en offsets (0, 4, 9, 18) + 24 pasos de historial de propriocepción 12D |
| Tipos de cuantizacion | no disponible (exportado directamente a ONNX float32) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

La política se compone de dos etapas. El codificador visual `sa_vision_encoder.onnx` procesa un fotograma RGB de 320×240 con un ResNet18 y un módulo RayCoord calibrado que produce 80 tokens de 256 dimensiones, almacenados en un búfer circular. El decodificador `sa_policy_decoder.onnx` consume cuatro fotogramas apilados (offsets 0, 4, 9 y 18) junto con 24 pasos de historial de propriocepción de 12 dimensiones, y emite un chunk de 24×8 acciones físicas más una lectura espacial de 12 dimensiones. En inferencia determinista el vector latente `z_latent` se fija a ceros.

El entrenamiento se realizó en una A100 durante 6000 pasos sobre un entorno MuJoCo con cinco capas de endurecimiento visual (domain randomization) y un modelo MJCF calibrado del XGO-Mini2s con fricción de contacto prioritaria. Se empleó Speed-Reward Advantage-Weighted Regression, que permite velocidades de hasta 0,44 m/s con pre-posicionamiento solapado del brazo. La locomoción de bajo nivel es una política RL independiente (`policy_ice_carpet_final.onnx`) entrenada para suelos con coeficiente de fricción entre 0,05 y 0,12 y resistente a empujones externos.

## Capacidades

- Manipulación móvil visual de extremo a extremo: agarre y elevación de cubos con tiempo medio de 4,62 s.
- Predicción de odometría egocéntrica (dx, dy, dyaw) para detección visual de deslizamiento del pie.
- Estimación de coordenadas 3D del objetivo y de alcanzabilidad de cara plana.
- Conciencia de orientación del cubo con error angular firmado de cara plana (MAE de validación de 2,3° desde píxeles RGB).
- Órbita lateral tipo cangrejo con guiñada y giro de brazo de hasta ±29° para evitar esquinas a 45°.
- Búsqueda activa de objetivos fuera del campo de visión: secuencia bow, reverso rápido y escaneo de guiñada izquierda/derecha.
- Recuperación de punto ciego en campo cercano (objetivo a menos de 12,5 cm bajo el chasis).
- Retroalimentación de fuerza blanda sin sensor táctil mediante detección de bloqueo de la pinza (`gripper_load`) y reagarre automático.
- Apertura automática de pinza cerrada o semicerrada al arrancar.
- Locomoción cuadrúpeda RL a 50 Hz con resistencia a suelos resbaladizos y empujones.

## Casos de uso

- Investigación en sim-to-real sobre cuadrúpedos de bajo coste: el modelo permite validar políticas de manipulación móvil directamente en una Raspberry Pi 5 sin GPU ni sensores adicionales, reduciendo el coste de los experimentos.
- Manipulación móvil en interiores con obstáculos: la órbita lateral y la búsqueda activa permiten al robot recolocarse alrededor de objetos fuera de vista sin planificación externa.
- Agarre de precisión en superficies resbaladizas: la política RL de locomoción con fricción de 0,05 a 0,12 y el reagarre automático son adecuados para entornos con suelos pulidos o mojados.
- Detección de fallos de agarre en producción: la señal `gripper_load` derivada del bloqueo de la pinza permite monitorizar y reintentar agarres sin hardware táctil dedicado.
- Docencia y prototipado de robótica encarnada: el repositorio incluye entorno MuJoCo, scripts de recolección de datos, entrenamiento y evaluación cerrada en 16 escenarios, útil para cursos y laboratorios.
- Despliegue embebido con API HTTP: el servidor `robot_server_v3_pi5.py` expone un motor de 50 Hz RL más 12,5 Hz ONNX con API HTTP, lo que facilita la integración en sistemas de orquestación externos.
- Evaluación comparativa de arquitecturas ACT: el cuello de botella espacial 12D sirve como referencia para estudiar representaciones intermedias interpretables en políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta métricas internas de validación y evaluación cerrada: MAE de error angular de cara de 2,3°, error medio de cara de agarre de 0,0°, tiempo medio de agarre y elevación de 4,62 s, velocidad máxima de 0,44 m/s, latencia de aproximadamente 34 ms por paso y supervivencia con fricción de 0,05. No se ofrecen comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse nativamente en la CPU de una Raspberry Pi 5, sin GPU.
- VRAM estimada: no aplica en el despliegue de referencia (CPU); en GPU, los dos módulos ONNX suman unos 68 MB de pesos en float32, por lo que la VRAM necesaria es mínima (inferior a 1 GB).
- GPU recomendadas: no se especifican; el checkpoint PyTorch se entrenó en una A100, pero la inferencia no requiere GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en hardware embebido.
- Opciones de despliegue: ONNX Runtime en Raspberry Pi 5 mediante `deploy/robot_server_v3_pi5.py`; el checkpoint `.pt` permite reexportación con `eval_and_export_onnx.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 34 ms por paso con el motor de tokens en caché; el codificador visual se ejecuta a 12,5 Hz y el decodificador cada 2 pasos de acción.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XGO-Mini2s SA-ACT v3 (este) | no disponible | 4 fotogramas + 24 pasos de historial | MAE angular 2,3°; agarre en 4,62 s; 34 ms/paso en CPU | MIT | Hugging Face, ONNX + PyTorch |
| Políticas ACT genéricas (p. ej. ALOHA ACT) | no disponible | típicamente 1 fotograma o ventana corta | no disponible | habitualmente MIT | repositorios públicos |
| Políticas de manipulación móvil con RL (p. ej. basadas en MuJoCo) | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos comparativos verificables en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo específico para el hardware XGO-Mini2s con cámara ov5647 y pinza de mandíbula paralela; no es transferible a otros robots sin reentrenamiento.
- Entrenado principalmente en simulación MuJoCo con domain randomization; el rendimiento en el mundo real puede degradarse ante condiciones de iluminación o texturas no cubiertas.
- Sin capacidades lingüísticas ni de texto: no procesa instrucciones en lenguaje natural.
- Depende de una calibración concreta de la cámara (fovy de 70,4°); cambios en la óptica invalidan el módulo RayCoord.
- El vector latente se fija a ceros en inferencia determinista, lo que elimina la diversidad estocástica de la política.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de falsos positivos en la detección de alcanzabilidad y en la estimación de memoria visual.
- La licencia MIT permite uso comercial, pero no se ofrece garantía ni soporte; el autor no reporta validación fuera de los 16 escenarios de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación independiente por terceros.
- No se documentan sesgos demográficos ni de otro tipo; el modelo no procesa datos personales.

## Enlaces

- Hugging Face: https://huggingface.co/Anciank/xgo-mini2s-sa-act-v3
- Vídeo de evaluación cerrada: `media/eval_sa_act_v3_closedloop.mp4` (incluido en el repositorio)
- Montaje HUD: `media/eval_sa_act_v3_hud_montage.png` (incluido en el repositorio)
- Comprobación de frustum de cámara: `media/camera_frustum_v3_check.png` (incluido en el repositorio)
- Muestras de domain randomization visual: `media/visual_dr_v3_montage.png` (incluido en el repositorio)
- No se han encontrado papers, blogs ni demos externos en la información disponible.
