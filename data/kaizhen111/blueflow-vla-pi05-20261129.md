# Kaizhen111/blueflow-vla-pi05-20261129

## Resumen

blueflow-vla-pi05-20261129 es un checkpoint experimental de tipo vision-language-action (VLA) desarrollado por el usuario Kaizhen111 dentro del proyecto BlueFlow. Se trata de un fine-tuning mediante LoRA (rango 32) del modelo base OpenPI π₀.₅ de Physical Intelligence, orientado a una tarea muy concreta: el agarre de una botella de té verde con el brazo derecho de un robot humanoide Unitree G1 en posición estacionaria, usando el prompt fijo "Pick up the green tea bottle.".

El modelo parte de la arquitectura π₀.₅ de OpenPI, que combina un backbone vision-language (derivado de PaliGemma, según el tokenizador referenciado) con un cabezal de acciones que genera chunks de 30 pasos a 30 Hz. El entrenamiento se realizó sobre 50 demostraciones simuladas con variaciones de iluminación durante 3 épocas, alcanzando el paso 3.693. El repositorio ocupa 8,8 GB e incluye los pesos base completos en PyTorch más los parámetros LoRA.

La relevancia de esta ficha es principalmente documental y metodológica: el propio autor reporta que 0 de 50 escenas de evaluación superaron el criterio de éxito físico (levantar la botella al menos 5 cm y mantenerla sin apoyo durante los últimos 1,4 segundos), por lo que se trata de un artefacto de investigación que ilustra un pipeline de imitation learning sobre OpenPI, no de un modelo listo para producción. No se ha evaluado en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en OpenPI π₀.₅, con backbone vision-language tipo PaliGemma y cabezal de acciones; fine-tuning LoRA rango 32 |
| Parametros totales | no disponible (pesos completos en el repo de 8,8 GB, sin desglose publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch; el smoke test usa precisión nativa con PEFT) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use, con restricciones de la Sección 3.2) |
| Formato de pesos | PyTorch (checkpoint completo con pesos base + LoRA), acompañado de `deployment.yaml`, estadísticas de normalización y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre OpenPI π₀.₅. La entrada combina dos vistas RGB (cámara de cabeza orientada hacia abajo, `head_down`, y cámara de muñeca derecha, `right_wrist_rgb`, ambas a 300×400) con el estado medido del robot: siete ángulos articulares del brazo derecho en radianes (shoulder pitch, shoulder roll, shoulder yaw, elbow, wrist roll, wrist pitch, wrist yaw) más un estado binario de pinza (0 cerrada, 1 abierta). La salida es un chunk de 30 acciones de 8 dimensiones que representan objetivos articulares absolutos a 30 Hz, con la última componente como comando binario de pinza.

El entrenamiento consistió en imitation learning supervisado sobre 50 demostraciones simuladas con iluminación variada, durante 3 épocas, hasta el paso 3.693. Se aplicó LoRA de rango 32 sobre el modelo base, y el checkpoint publicado contiene tanto los pesos base como los adaptadores. La transformación de salida de RLinf aplica la normalización de entrenamiento y convierte los offsets predichos relativos al estado observado en ángulos absolutos. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset más allá de las 50 demos, ni etapas de RLHF o DPO.

## Capacidades

- Generación de chunks de acción de 30×8 para control de brazo derecho y pinza de un Unitree G1 estacionario.
- Percepción visual multimodal a partir de dos cámaras RGB sincronizadas con el estado propioceptivo.
- Ejecución de una única tarea de manipulación condicionada por el prompt fijo "Pick up the green tea bottle.".
- Acondicionamiento por lenguaje (prompt) heredado del backbone vision-language de π₀.₅.
- Inferencia en GPU única (validada en RTX 4090) con asignación pico de tensores CUDA de aproximadamente 7,3 GiB.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni otras capacidades de texto general; es un modelo de política robótica, no un LLM conversacional.

## Casos de uso

- Reproducción de experimentos de imitation learning: sirve como referencia para replicar un pipeline de fine-tuning LoRA sobre OpenPI π₀.₅ con un dataset pequeño (50 demos) y comparar curvas de éxito en simulación.
- Estudio de fallos en agarre simulado: dado que el autor reporta 0/50 éxitos, el checkpoint es útil como caso negativo para analizar por qué un VLA con pocas demos y pocas épocas no generaliza al criterio físico de éxito.
- Validación de infraestructura de despliegue: el smoke test documentado permite verificar que un entorno RLinf/OpenPI con PyTorch 2.11 y PEFT 0.20 carga correctamente pesos y estadísticas de normalización antes de lanzar entrenamientos mayores.
- Base para fine-tuning adicional: al incluir pesos base y LoRA, puede reutilizarse como punto de partida para datasets mayores o para otras tareas de manipulación con el mismo robot Unitree G1.
- Docencia y divulgación sobre VLA: ilustra de forma concreta el contrato de entrada/salida (cámaras, estado articular, prompt, chunk de acciones) de un modelo visión-lenguaje-acción.
- Pruebas de integración sim2real: el repositorio referenciado (rama `sim2real/unitree-g1` de RLinf) está pensado para conectar simulación y robot, aunque la transferencia real no se ha evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta la evaluación de la tarea Photo50 en simulación: 0 de 50 escenas cumplieron el criterio de éxito físico (levantar la botella ≥5 cm y mantenerla sin apoyo durante los últimos 1,4 s), reutilizando las configuraciones de iluminación del entrenamiento.

| Evaluación | Resultado |
|---|---|
| Photo50, escenas con éxito (simulación) | 0 / 50 |
| Forma del chunk de acciones generado | 30 × 8, valores finitos |
| Inferencia en GPU única | correcta (smoke test) |
| Rendimiento en robot real | no evaluado |

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,3 GiB de asignación pico de tensores CUDA en el smoke test (RTX 4090, PyTorch 2.11.0+cu128).
- GPU recomendadas: NVIDIA con CUDA; el autor valida RTX 4090. No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 con el stack indicado.
- Opciones de despliegue: entorno RLinf OpenPI (versión 0.1.1) con PEFT 0.20.0 y Transformers 4.57.6; instalación vía `uv` y `requirements/install.sh embodied --model openpi --env libero`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blueflow-vla-pi05-20261129 | VLA fine-tuned (LoRA r32) sobre π₀.₅ | no disponible | no disponible | gemma | Hugging Face (0 descargas) |
| OpenPI π₀.₅ (Physical Intelligence) | VLA base | no disponible en la información | no disponible | según OpenPI | Checkpoints en el repo de OpenPI |
| Otros VLA de manipulación (p. ej. RT-2, OpenVLA) | VLA | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparación se limita a la relación de derivación (este checkpoint es un fine-tuning de OpenPI π₀.₅).

## Limitaciones y advertencias

- Rendimiento nulo en la evaluación reportada: 0/50 escenas de éxito en simulación, incluso reutilizando las condiciones de iluminación del entrenamiento.
- Sin evaluación en robot real; la transferencia sim2real está pendiente.
- Tarea única y prompt fijo: no es un modelo generalista, solo ejecuta la política condicionada por "Pick up the green tea bottle.".
- Dataset muy pequeño (50 demostraciones) y entrenamiento corto (3 épocas, paso 3.693), lo que limita la generalización.
- Riesgo de sobreajuste a las condiciones de iluminación y a la configuración de cámaras del simulador.
- Idioma: solo inglés en el prompt.
- Licencia Gemma con restricciones de uso en la Sección 3.2 de los Gemma Terms of Use; revisar antes de cualquier uso comercial.
- Dependencia de un stack concreto (RLinf en revisión fijada, OpenPI 0.1.1, PEFT 0.20.0, PyTorch 2.11.0+cu128, Transformers 4.57.6); cambios de versión pueden romper la carga.
- El tokenizador debe descargarse por separado desde RLinf/openpi_tokenizer en la revisión indicada y verificarse su SHA-256.
- No apto para producción: es un artefacto experimental de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaizhen111/blueflow-vla-pi05-20261129
- Repositorio OpenPI de Physical Intelligence: https://github.com/Physical-Intelligence/openpi
- Checkpoints de OpenPI: https://github.com/Physical-Intelligence/openpi#model-checkpoints
- Repositorio RLinf (rama sim2real/unitree-g1): https://github.com/BlueFlow-Project/RLinf/tree/sim2real/unitree-g1
- Revisión fijada de RLinf: https://github.com/BlueFlow-Project/RLinf/tree/1fc9bc9fa2e04d65eec81c61e707f8862ea07667
- Tokenizador OpenPI de RLinf: https://huggingface.co/RLinf/openpi_tokenizer/commit/befaa248e4f82954b625a421658f933dfd1a97a0
- Licencia Gemma (referenciada en el repo como LICENSE_GEMMA.txt): https://ai.google.dev/gemma/terms
