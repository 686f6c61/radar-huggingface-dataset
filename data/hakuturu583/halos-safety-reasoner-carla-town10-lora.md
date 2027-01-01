# hakuturu583/Halos-Safety-Reasoner-CARLA-Town10-LoRA

## Resumen
Halos-Safety-Reasoner-CARLA-Town10-LoRA es un adaptador LoRA no oficial para el modelo base nvidia/Halos-Safety-Reasoner, publicado por el usuario hakuturu583 en Hugging Face. El adaptador ajusta únicamente la primera pasada del razonador, la de clasificación (plantilla `decision_first.yaml`), que completa un prefill en formato JSON con etiquetas `confirmed`, `uncertain` o `not_observed` para dos categorías de seguridad vial: colisión con culpa del ego (`at_fault_collision`) y salida de la vía (`offroad`).

Se ha entrenado con escenas de conducción simuladas en CARLA Town10 mediante el simulador de escenarios autoware_carla_scenario. Concretamente, 660 ejecuciones repartidas en 7 tipos de escenario (frenada brusca del líder, cut-in, peatón que cruza, vehículo trasero que ignora a su líder, regla de tráfico, tráfico naturalista y salida de curva fuera de la calzada) y 5 tipos de conductor ego. La versión v2 añadió 150 ejecuciones adicionales de brake-check y cut-in con ego gestionado por el autopiloto de Traffic Manager a distancias cortas y velocidades altas. El resultado son 670 escenas de halos-safe.

La relevancia radica en su objetivo: la evaluación de seguridad en conducción autónoma basada en razonamiento multimodal sobre frames BEV e imágenes de cámara frontal. El adaptador pesa aproximadamente 0,5 GB y solo entrena la pasada de clasificación; la pasada explicativa no fue entrenada ni evaluada. No emplea datos reales, sino exclusivamente simulados, y las etiquetas se generan mediante reglas geométricas y cinemáticas, no por revisión humana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base nvidia/Halos-Safety-Reasoner (visual-language; el tipo exacto del modelo base no se indica en la información disponible) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base no indica el número de parámetros) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible como número fijo; se menciona un consumo mediano de 15.400 tokens por escena con cámara frontal y 13.100 sin ella |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Safetensors (librería PEFT) |

## Arquitectura y entrenamiento
El adaptador es un conjunto de pesos LoRA sobre nvidia/Halos-Safety-Reasoner, cargable con `PeftModel.from_pretrained` sobre `AutoModelForMultimodalLM` en precisión bfloat16. El modelo base combina imágenes BEV (denominadas `Gxx`) e imágenes de cámara frontal (denominadas `Fxx`) intercaladas en cada timestamp, junto con un contexto textual de escena que incluye definiciones y una lista de elementos no disponibles o no verificados.

El entrenamiento se realizó sobre 670 escenas derivadas de 660 ejecuciones de autoware_carla_scenario en CARLA Town10. Las etiquetas se asignan mediante reglas: para `at_fault_collision`, se toman posiciones y velocidades 0,3 s antes de cada contacto del ego, y se considera responsable al ego cuando su velocidad de aproximación hacia el otro usuario supera 0,5 m/s y es al menos la del otro hacia el ego; se marca `uncertain` si falta algún estado. La versión v2 añadió una comprobación de evitabilidad: si frenar con un retardo de 0,5 s y hasta 6 m/s² no hubiera impedido el contacto desde el inicio del peligro, se exime al ego, salvo que se hubiera aproximado a más de 1 m/s durante al menos 1 s. Esto reetiquetó 11 escenas de v1 de `confirmed` a `not_observed`. La versión v3 corrigió un defecto en esa exención, que asumía un vehículo ya delante y excusaba contactos en los que el ego había girado a la trayectoria del otro o lo había seguido de cerca; se reetiquetaron 5 escenas. Además, v3 entrena con cámara frontal opcional, descartando los fotogramas `F` en la mitad de los pasos.

## Capacidades
- Clasificación multimodal de seguridad en escenas de conducción: asigna `confirmed`, `uncertain` o `not_observed` a `at_fault_collision` y `offroad`.
- Consumo de imágenes BEV nativas (`Gxx`) y, opcionalmente, de cámara frontal intercalada (`Fxx`) en la misma secuencia temporal.
- Razonamiento sobre contexto de escena textual con definiciones, reglas y lista de elementos no verificados.
- Completado de prefill JSON (`{"at_fault_collision":"`) mediante `apply_chat_template` con `continue_final_message=True` y `enable_thinking=False`.
- Funcionamiento sin cámara frontal en la versión v3, con prompt adaptado (sin imágenes `F`, con texto de rubrica y definiciones reformulados y la entrada `Front camera images are not supplied.` en la lista de elementos no verificados).
- No cubre la pasada explicativa: solo la clasificación fue entrenada y evaluada.
- No se documentan tool calling, function calling ni capacidades de agente o razonamiento de múltiples pasos.

## Casos de uso
- Análisis post-mortem de colisiones en simulación: el adaptador clasifica cada contacto del ego como atribuible o no al ego, permitiendo filtrar escenas CARLA para auditoría de seguridad sin intervención humana.
- Evaluación de planificadores de conducción: se puede integrar en el evaluador `run_closed_loop_reasoner.py` de halos-safe para obtener una métrica de culpa por escena frente a distintos conductores ego (route follower, autopiloto TM, velocidad constante).
- Detección de salidas de calzada: la etiqueta `offroad` permite validar escenarios de curva con salida de vía y comprobar si el planificador evita la salida.
- Currículo de datos sintéticos: las etiquetas automáticas por regla permiten generar anotaciones masivas sobre las 670 escenas sin revisión humana, útil para iterar escenarios en autoware_carla_scenario.
- Reducción de coste de inferencia en produccion de simulación: la rama sin cámara frontal de v3 reduce el consumo de tokens en un 15 % (mediana 15,4k → 13,1k por escena) y aproximadamente un 30 % de los parches del codificador visual.
- Validación de reglas de atribución: al comparar v1, v2 y v3 sobre las 138 escenas retenidas se puede medir el impacto de cambios en las reglas de evitabilidad y de culpa por giro o seguimiento.
- Integración en pipelines de investigación: el adaptador se puede fusionar con `merge_and_unload()` para servirlo en el servidor de halos-safe, que carga el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para el adaptador. La model card solo menciona que sus escenas construidas sin cámara frontal (`acs_to_halos.py --no-front-camera`) obtuvieron el mismo resultado en las 138 escenas retenidas que la columna «v3, no front», sin ofrecer cifras. No se proporcionan valores de MMLU, HumanEval, GSM8K ni métricas de precisión por clase.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,5 GB, pero el modelo base multimodal requiere memoria adicional no especificada en la información proporcionada.
- GPU recomendadas: no disponibles; el código de ejemplo usa `device_map="cuda"` y precisión bfloat16, lo que apunta a GPUs con soporte BF16.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: PEFT con Transformers (`AutoModelForMultimodalLM`, `AutoProcessor`, `PeftModel`), y, para el servidor de halos-safe, fusión mediante `merge_and_unload()` en los pesos del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Como dato de coste, el input mediano sin cámara frontal baja de 15.400 a 13.100 tokens por escena, y aproximadamente un 30 % de parches visuales menos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Halos-Safety-Reasoner-CARLA-Town10-LoRA (v3) | LoRA sobre Halos-Safety-Reasoner | No disponible (peso 0,5 GB) | No disponible (mediana 13,1k–15,4k tokens/escena) | Sin benchmarks publicados | OpenMDW-1.1 | Hugging Face (hakuturu583), 40 descargas, 1 like |
| Halos-Safety-Reasoner (base, NVIDIA) | Modelo multimodal | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (nvidia/Halos-Safety-Reasoner) |
| Alternativas de clasificación de seguridad en CARLA | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Adaptador no oficial: no está afiliado ni respaldado por NVIDIA.
- Solo se entrena la pasada de clasificación; la pasada explicativa no fue entrenada ni evaluada, por lo que no se debe esperar razonamiento explicativo coherente.
- Las etiquetas las produce una regla geométrica y cinemática, no revisión humana; errores en la regla se trasladan directamente al adaptador.
- Sin datos reales: todo el entrenamiento proviene de CARLA Town10 con autoware_carla_scenario; el dominio y la distribución visual son sintéticos.
- Limitación de las revisiones: v1 (104 escenas retenidas), v2 y v3 (138 escenas retenidas). Los cambios de regla en v2 y v3 implican que las etiquetas no son comparables entre versiones.
- La exención por evitabilidad de v2 tenía un defecto que excusaba contactos tras giro o seguimiento pegado; v3 lo corrigió, pero es posible que existan casos límite similares.
- Si las poses del actor están registradas con mayor densidad que la cámara, los fotogramas muestreados cerca de eventos quedan más juntos que en el entrenamiento (10 Hz), lo que introduce desajuste de distribución.
- La rama sin cámara frontal exige reescribir manualmente las descripciones de las imágenes y la lista de elementos no verificados; un prompt mal adaptado puede degradar la clasificación.
- El despliegue en el servidor de halos-safe obliga a fusionar el adaptador con el modelo base (`merge_and_unload()`); esa ruta y los logs de AlpaSim no fueron probados (solo los tests unitarios de la rama).
- Licencia OpenMDW-1.1: debe revisarse sus términos antes de un uso comercial en producción.
- Sesgos lingüísticos, de idioma y de contexto: no disponibles en la información proporcionada.
- Riesgo de alucinación en la respuesta JSON: no documentado; al tratarse de un prefill de clasificación restringido a tres valores, el riesgo se limita a una clase incorrecta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hakuturu583/Halos-Safety-Reasoner-CARLA-Town10-LoRA
- Modelo base: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Repositorio halos-safe (rama con cámara frontal opcional): https://github.com/hakuturu583/halos-safe/tree/front-camera-optional
- Simulador de escenarios CARLA: https://github.com/autowarefoundation/autoware_carla_scenario
