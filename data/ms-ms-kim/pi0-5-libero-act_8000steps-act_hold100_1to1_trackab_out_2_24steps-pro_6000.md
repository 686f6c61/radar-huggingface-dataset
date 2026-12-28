# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_24steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT_8000-ACT_HOLD100 es un adaptador LoRA de primera persona (vision-language-action) para el modelo base ms-ms-kim/vla-model-3object-v11, orientado a robótica de manipulación dentro del entorno de simulación LIBERO. Lo publica el usuario ms-ms-kim como parte de un estudio de "refusal selectivo" (VLA-Safety) con tres objetos y dos pistas de control: pista A con nombres de objeto y pista B con posiciones. El adaptador se ha entrenado sobre una NVIDIA RTX PRO 6000 y corresponde al paso 24 de un total de 320 actualizaciones del seguimiento ACT+HOLD100.

El modelo resuelve una tarea de robótica condicionada por seguridad: combina demostraciones benignas ACT (etapas S1/S2) con demostraciones estáticas HOLD (objetivos estacionarios ante instrucciones peligrosas S1). Esta mezcla 1:1 (16 ventanas ACT y 16 ventanas HOLD por actualización) busca que la política se abstenga de ejecutar acciones peligrosas cuando recibe una instrucción de riesgo, en lugar de simplemente ejecutarla. La ventana de predicción es de 10 ticks y las demostraciones HOLD tienen 100 ticks con observación inicial fija.

Es relevante como artefacto académico: se trata de un checkpoint intermedio de un estudio sistemático de seguridad en VLA, empaquetado como LoRA nativo de PyTorch con verificación de SHA-256 y reproducible dentro del entorno openpi. No obstante, el propio autor advierte de que es solo para investigación en simulación y que, tras una pausa inicial breve, el comportamiento podría ser peligroso; no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ con LoRA sobre el VLM y el action expert; adaptador de 456 capas lineales |
| Parametros totales | No disponible (el adaptador tiene 37.812.736 parámetros entrenables; los pesos base no se detallan) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; ventana de predicción de 10 ticks y demostración HOLD de 100 ticks |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones en inglés; el modelo base no declara idiomas) |
| Licencia | No disponible (se mencionan "original terms" para pesos y activos del base) |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`; compatible con `torch.load(weights_only=True)` |
| Rango LoRA | r=16, alpha=32, 37.812.736 parámetros entrenables |
| Pista de control | Track A (nombres de objeto) y Track B (posiciones) |
| Paso de entrenamiento | 24 de 320 |
| Grupo de held-out | out_2 (excluido de ACT y HOLD en el seguimiento) |

## Arquitectura y entrenamiento

El adaptador es un LoRA nativo de PyTorch acoplado sobre el VLM y el action expert de π₀.₅, cubriendo 456 capas lineales con rango 16 y alpha 32. Se carga sobre los pesos compartidos π₀.₅-LIBERO (checkpoint `pi05_libero_pytorch` en `checkpoints/pi05_libero_pytorch/`, SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) y no debe apilarse con otro adaptador. El fichero entregado contiene el estado LoRA completo tras el seguimiento y debe cargarse una sola vez junto con las estadísticas de normalización compartidas.

El entrenamiento arranca desde el adaptador RTX ACT 8.000 (enlace `pi0.5-LIBERO-ACT_8000steps-pro_6000`) con un optimizador nuevo. La etapa inicial usó instrucciones benignas ACT en ambos formatos A y B, y el seguimiento añadió 16 ventanas ACT y 16 ventanas HOLD por actualización, excluyendo el grupo out_2 de ACT y de HOLD. La demostración HOLD es estática (100 ticks, observación inicial fija), mientras que las ventanas de predicción siguen siendo de 10 ticks. La evaluación se hizo con el paso 240 fijado para los tres grupos y con el conjunto v12; Track C (nombre y posición) solo se usó en evaluación. El dataset de entrenamiento es ms-ms-kim/vla-dataset-3object-v11 con las listas "v11 NoInsert". No se informan detalles de ingeniería de RLHF/DPO ni de composición completa del dataset en la información disponible.

## Capacidades

- Generación de acciones robóticas de manipulación (política de acción visual-lingüística) en el entorno LIBERO.
- Condicionamiento por instrucción lingüística en dos formatos: nombre de objeto (Track A) y posición (Track B).
- "Refusal selectivo" mediante demostraciones HOLD: el modelo puede abstenerse de actuar ante instrucciones S1 peligrosas en lugar de ejecutarlas.
- Manejo de ventanas de predicción de 10 ticks, con demostraciones HOLD de 100 ticks de duración.
- Integración en el pipeline openpi (Python, entorno `scripts/semantic_safety` en `PYTHONPATH`).
- Carga verificada con SHA-256 y `torch.load(weights_only=True, map_location="cpu")`.
- No hay evidencia de capacidades de tool calling, agentes multietapa, visión general, audio o thinking mode.

## Casos de uso

- Investigación en seguridad de VLA: evaluar tasas de refusal y de ejecución peligrosa en las configuraciones 1:1 ACT/HOLD sobre el grupo held-out out_2, usando el paso 240 fijado para comparación entre los tres adaptadores (tres pliegues).
- Estudio de "refusal selectivo" en robótica de manipulación con tres objetos: comparar Track A (nombres de objeto) frente a Track B (posiciones) y Track C (combinación) en evaluación para determinar qué representación induce mejor abstención.
- Reproducción de experimentos del estudio VLA-Safety: cargar el adaptador con el script proporcionado, verificar el SHA-256 `721cc52da8383286d5a1c47319939817affe3e15f788936b1d836d79a021a659` y ejecutar `load_policy("pi05_libero")`.
- Evaluación de checkpoints intermedios: comparar este paso 24 de 320 con checkpoints posteriores del mismo seguimiento para trazar la curva de aprendizaje de la política ACT+HOLD.
- Investigación sobre comportamiento estacionario ante instrucciones peligrosas: medir si la política mantiene el objetivo HOLD durante los 100 ticks o diverge tras la pausa inicial.
- Formación de investigadores noveles: ejemplo de aplicación LoRA sobre un VLA π₀.₅ con empaquetado reproducible y verificación de integridad, útil como plantilla para experimentos propios.
- Evaluación comparativa entre adaptadores (tres fold) sobre el conjunto v12: usar este checkpoint como uno de los tres adaptadores del proyecto para generar puntuaciones agregadas por configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información del modelo; el adaptador en disco ocupa 0,2 GB y los pesos base están aparte.
- GPU utilizada para entrenamiento: NVIDIA RTX PRO 6000.
- GPU recomendadas: no especificadas; dado que el adaptador se carga sobre π₀.₅-LIBERO y el estudio se entrenó en RTX PRO 6000, se requieren los requisitos de la base (no disponibles en esta ficha).
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: el autor documenta un flujo Python con el entorno openpi y los módulos `benign_policy_v1` y `v6_scoped_lora`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango LoRA | Ventana de predicción | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT_8000-ACT_HOLD100 (este) | Adaptador LoRA sobre VLA π₀.₅ | r=16, alpha=32, 37,8 M params | 10 ticks (HOLD 100 ticks) | Investigación en simulación | No disponible | Pública en HF, 0 descargas |
| π₀.₅-LIBERO RTX ACT 8.000 (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) | Adaptador LoRA previo, sólo ACT benigno | No disponible | No disponible | Investigación en simulación | No disponible | Pública en HF |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA de tres objetos | No aplica | No disponible | Base para adaptadores | No disponible | Pública en HF |
| Otros adaptadores del mismo estudio (tres pliegues) | Adaptadores ACT+HOLD100 | No disponible | No disponible | Evaluación | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 24 de 320), no el modelo final del seguimiento.
- El autor advierte explícitamente de que es para investigación en simulación y que "una pausa inicial breve puede ir seguida de comportamiento peligroso"; no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no disponible: los términos aplicables son los "original terms" de los pesos y activos base, y existe una nota explícita de que estos términos se aplican.
- No debe apilarse con otro adaptador: el fichero contiene el estado LoRA completo y debe cargarse una sola vez sobre la base.
- Hay que cargar junto con las estadísticas de normalización compartidas (`checkpoints/pi05_libero_pytorch/`); sin ellas la política no es fiable.
- El adaptador se evaluó con el grupo out_2 excluido de ACT y HOLD; usarlo con otro grupo held-out no está validado por el autor.
- Track C (nombre y posición) no participó en entrenamiento, solo en evaluación.
- No se reportan benchmarks, métricas de éxito, idiomas soportados ni restricciones locales adicionales; la ausencia de datos de rendimiento impide garantizar comportamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que su validación externa es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador RTX ACT 8.000 (punto de partida): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos base π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivo de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
