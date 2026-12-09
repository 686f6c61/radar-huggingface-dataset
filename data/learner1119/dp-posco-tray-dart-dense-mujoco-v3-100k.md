# learner1119/dp-posco-tray-dart-dense-mujoco-v3-100k

## Resumen

`dp-posco-tray-dart-dense-mujoco-v3-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para una tarea de manipulación robótica bimanual concreta: colocar un saggar cuadrado con la mano derecha y un cilindro gris con la mano izquierda en sus bandejas correspondientes. No es un modelo de lenguaje, sino una política de imitación (imitation learning) que mapea observaciones multimodales (tres cámaras y estado articular) a acciones de 57 articulaciones a 10 Hz.

El modelo se construye sobre la implementación `DiffusionPolicy` de lerobot 0.4.4 con tamaños por defecto y un backbone visual ResNet-18, horizonte de predicción de 32 pasos y muestreo DDIM de 10 pasos. Se entrenó durante 100.000 pasos con batch 32 y AdamW sobre 100 episodios del dataset `posco_square_cylinder_tray_mp_dart_dense_mujoco` (revisión v2.1), que incluye variaciones DART B (4-6 empujones con ruido pequeño antes del agarre).

Su relevancia es acotada y experimental: se publica como artefacto de investigación con checkpoints cada 10.000 pasos y métricas de validación en episodios retenidos. El repositorio ocupa 3,3 GB, no tiene descargas ni likes, y la model card no declara licencia, idiomas ni pipeline, por lo que debe tratarse como material de laboratorio y no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (lerobot 0.4.4, tamaños por defecto, backbone visual ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de prediccion de 32 pasos de accion |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` de PyTorch) |
| Idiomas soportados | no aplica; el modelo no acepta lenguaje natural |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save`) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo generativo de difusión que predice secuencias de acciones (chunks) condicionadas por observaciones. La entrada combina tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 píxeles y el estado de 57 articulaciones. La tarea se codifica sin lenguaje: se inyecta un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión normalizada del estado correspondiente a `head_joint2` (índice 55), articulación que no se mueve en los datos. La salida son objetivos absolutos de las 57 articulaciones a 10 Hz, con horizonte 32 y 10 pasos de muestreo DDIM.

El entrenamiento usó 100.000 pasos, batch 32, AdamW con learning rate 1e-4, warm-up y decaimiento coseno, semilla 42, sobre 100 episodios a 10 fps del dataset `posco_square_cylinder_tray_mp_dart_dense_mujoco` (revisión v2.1). Los datos incluyen la variante DART B: entre 4 y 6 empujones con ruido pequeño antes del agarre, lo que introduce robustez ante perturbaciones iniciales. Se generó un checkpoint cada 10.000 pasos y se reservaron 4 episodios de saggar y 4 de cilindro para validación, con el error de acción en unidades normalizadas registrado en `val_mse.json`. El entrenamiento se ejecutó en una única NVIDIA B200 con el script `posco_act_train.py`.

## Capacidades

- Control robótico bimanual: genera comandos absolutos para 57 articulaciones a 10 Hz.
- Percepción visual multimodal: consume tres vistas de cámara (cabeza y dos muñecas) a 192 x 336.
- Condicionamiento por tarea binaria: selecciona el objetivo (saggar cuadrado o cilindro) mediante un valor +1/-1 en el estado de entrada.
- Ejecución de secuencias de agarre y colocación con variaciones de empuje previas (DART B).
- Predicción de chunks de acción con horizonte 32 y muestreo DDIM de 10 pasos, lo que reduce el coste de inferencia frente a difusión completa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en imitation learning: servir como baseline reproducible de Diffusion Policy sobre una tarea bimanual concreta, comparando checkpoints cada 10.000 pasos mediante `val_mse.json`.
- Evaluación de robustez ante perturbaciones: los datos DART B (4-6 empujones con ruido) permiten estudiar la tolerancia del modelo a estados iniciales desplazados antes del agarre.
- Replicación de experimentos en robótica de manipulación: el checkpoint incluye `stats` de normalización, `chunk`, `policy` y `tag_dim`, lo que facilita reconstruir la política con `make_dp_policy` y reproducir la inferencia.
- Estudio de condicionamiento sin lenguaje: analizar cómo un único escalar en la dimensión 55 del estado conmuta entre dos tareas de colocación distintas.
- Benchmarking de políticas visuomotoras: comparar el error de acción en episodios retenidos frente a otras políticas (ACT, DP con distintos horizontes) sobre el mismo dataset.
- Prototipado en simulación MuJoCo: el nombre del checkpoint y del dataset indican un entorno MuJoCo, útil para validar pipelines de entrenamiento antes de transferir a hardware real.
- Docencia y formación: ejemplo completo de extremo a extremo (dataset, script de entrenamiento, checkpoints y métricas de validación) para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona `val_mse.json`, que contiene el error de acción en unidades normalizadas sobre 4 episodios de saggar y 4 de cilindro retenidos, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 3,3 GB e incluye múltiples checkpoints (cada 10.000 pasos), por lo que un único `model.pt` es sustancialmente menor. Un backbone ResNet-18 con tres cámaras y horizonte 32 es ligero, pero no se especifica el tamaño exacto.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia, una GPU con al menos 8-16 GB de VRAM debería ser suficiente, aunque este dato no está confirmado en la información disponible.
- GPU de consumo: probablemente cabe en RTX 3060/4060 o superiores, pero no hay confirmación oficial.
- Opciones de despliegue: el checkpoint es un `torch.save` que requiere reconstruir la política con `posco_act_common.make_act_policy` / `make_dp_policy`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el muestreo DDIM de 10 pasos y la salida a 10 Hz sugieren que el coste por paso de control es moderado, pero no se aportan medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede situar frente a otras políticas de imitación visuomotoras:

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-tray-dart-dense-mujoco-v3-100k | no disponible | horizonte 32, DDIM 10 | solo `val_mse.json` sin valores | no disponible | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Diffusion Policy original (Chi et al.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen resultados comparativos publicados para esta tarea concreta.

## Limitaciones y advertencias

- Modelo altamente específico: solo resuelve la tarea de colocar un saggar cuadrado y un cilindro gris en sus bandejas; no generaliza a otras tareas ni objetos.
- Sin condicionamiento por lenguaje: la tarea se selecciona con un escalar +1/-1 en una articulación que no se mueve, lo que limita la interfaz y puede confundir a integradores.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue.
- Sin métricas de rendimiento publicadas: solo existe `val_mse.json` con error normalizado sobre 8 episodios retenidos, insuficiente para estimar robustez en producción.
- Riesgo de sobreajuste al dataset: 100 episodios a 10 fps es un volumen pequeño; la variabilidad DART B ayuda, pero no garantiza generalización a condiciones reales.
- Dependencia de tres cámaras calibradas y de un estado articular de 57 dimensiones; cualquier cambio en la configuración del robot invalida el checkpoint.
- Sesgos conocidos: no documentados; al ser un modelo de control, los sesgos se manifiestan como comportamientos repetitivos o fallos sistemáticos ante estados fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones incoherentes cuando la observación se aleja de la distribución de entrenamiento.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de reproducibilidad.
- Formato de pesos propietario de PyTorch (`model.pt`) que requiere código auxiliar (`posco_act_common`) no incluido explícitamente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-dart-dense-mujoco-v3-100k
- Dataset referenciado: `learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco` (revisión v2.1 / main)
- Repositorio lerobot (implementación DiffusionPolicy 0.4.4): no disponible en la información proporcionada
- Paper de Diffusion Policy (Chi et al.): no disponible en la información proporcionada
- Scripts de entrenamiento (`posco_act_train.py`) y utilidades (`posco_act_common`): no disponibles como enlaces en la información proporcionada
