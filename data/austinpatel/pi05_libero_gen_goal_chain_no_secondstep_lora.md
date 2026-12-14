# austinpatel/pi05_libero_gen_goal_chain_no_secondstep_lora

## Resumen
pi05_libero_gen_goal_chain_no_secondstep_lora es un checkpoint de ajuste fino mediante LoRA del modelo de robotica pi0.5 (pi05_base) de Physical Intelligence, publicado por el usuario austinpatel como material de ablacion del paper "What Enables In-Context Behavior Prompting for Manipulation?". El modelo esta especializado en el benchmark LIBERO-Gen, concretamente en la variante Goal Chain, y se entrena sin demostraciones de segundo paso (ablacion "no second step"), lo que permite estudiar el efecto del encadenamiento de objetivos en el comportamiento condicionado por prompt.

Se distribuye como checkpoint crudo de openpi en formato Orbax, no como pesos safetensors, e incluye el directorio completo de un paso de entrenamiento (`params/`, `train_state/`, `assets/`, `_CHECKPOINT_METADATA`) en el paso 100000. El repositorio ocupa 9,6 GB, lo que refleja el peso del modelo base pi0.5 (basado en PaliGemma) junto con los adaptadores LoRA y el estado de entrenamiento.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para reproducir una ablacion concreta del paper. Resulta util para investigadores en robotica que quieran comparar variantes de behavior prompting en LIBERO-Gen con la infraestructura openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en pi0.5, construida sobre PaliGemma; ajuste fino LoRA |
| Parametros totales | no disponible (el repo pesa 9,6 GB, incluyendo train_state) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint Orbax sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta ademas a los Gemma Terms of Use |
| Formato de pesos | Orbax (checkpoint openpi: `params/`, `train_state/`, `assets/`, `_CHECKPOINT_METADATA`) |

## Arquitectura y entrenamiento
El modelo parte de pi05_base, un modelo vision-lenguaje-accion que combina un backbone PaliGemma con cabezas de accion para control robotico. Sobre esta base se aplica un ajuste fino LoRA, lo que reduce el numero de parametros entrenables y permite iterar rapidamente sobre variantes del dataset. El checkpoint corresponde al paso 100000 del experimento `pi05_libero_gen_goal_chain_no_secondstep_lora_seed0_v2_no_horizontal_flip`, entrenado con la configuracion `pi05_libero_gen_goal_chain_no_secondstep_lora` de un fork de openpi.

El entrenamiento utiliza el dataset austinpatel/libero_gen_goal_chain_no_secondstep_train_openpi, derivado de LIBERO-Gen en la variante Goal Chain. La ablacion clave es que se entrena sin demostraciones de segundo paso, lo que permite al paper "What Enables In-Context Behavior Prompting for Manipulation?" aislar la contribucion del encadenamiento de objetivos al comportamiento condicionado por prompt. El nombre del experimento indica ademas que no se aplica volteo horizontal como aumento de datos. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades
- Control robotico por imitacion: genera acciones a partir de observaciones visuales y consignas de tarea, en el marco del benchmark LIBERO-Gen.
- Behavior prompting en contexto: el modelo esta disenado para evaluar como las demostraciones o prompts de comportamiento condicionan la politica aprendida.
- Encadenamiento de objetivos (goal chain): variante orientada a tareas con objetivos compuestos, aunque en esta ablacion se omite el segundo paso.
- Manipulacion visual: procesa imagenes como entrada gracias al backbone PaliGemma.
- Integracion con openpi: se sirve y evalua con las herramientas del ecosistema openpi.
- No se documentan capacidades de tool calling, agentes genericos, multilingueismo ni modos de razonamiento extendido, al tratarse de un modelo de robotica especializado.

## Casos de uso
- Reproduccion de ablaciones del paper: descargar el checkpoint en el fork de openpi y ejecutar la evaluacion de LIBERO-Gen Goal Chain para comparar con la variante que si incluye segundo paso.
- Investigacion en behavior prompting: usar el modelo como linea base para estudiar como afecta la ausencia de demostraciones de segundo paso al rendimiento en tareas encadenadas.
- Desarrollo de pipelines de evaluacion robotica: integrar el checkpoint en el flujo `docs/libero_openpi.md` para servir el modelo y medir tasas de exito en entornos simulados.
- Aprendizaje y docencia: ejemplo practico de ajuste fino LoRA sobre un VLA con openpi, util para cursos de robotica o IA aplicada.
- Punto de partida para nuevos ajustes: al ser un LoRA sobre pi05_base, sirve como inicializacion para experimentos propios en LIBERO-Gen.
- Comparacion de estrategias de aumento de datos: el sufijo `no_horizontal_flip` permite contrastar el efecto del volteo horizontal en el entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precision; el repo de 9,6 GB incluye train_state, por lo que los pesos de inferencia son menores, pero el modelo base pi0.5 (PaliGemma) requiere una GPU con memoria sustancial.
- GPU recomendadas: no disponible en la informacion; por el tamano del modelo base, se espera que requiera GPUs de datacenter (A100, H100) o equivalentes.
- Cabeza en GPU de consumo: no confirmado; probablemente no en GPUs de gama baja, aunque no hay datos oficiales.
- Opciones de despliegue: servidor de openpi (fork `liberogen`), con descarga via `hf download` y evaluacion segun `docs/libero_openpi.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_gen_goal_chain_no_secondstep_lora | no disponible (LoRA sobre pi05_base) | no disponible | VLA para LIBERO-Gen | Apache-2.0 + Gemma Terms | Hugging Face |
| pi05_base (Physical Intelligence) | no disponible | no disponible | VLA general | no disponible | Hugging Face |
| Otras variantes del paper Behavior Prompting | no disponible | no disponible | VLA para LIBERO-Gen | no disponible | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion acotado a LIBERO-Gen; no es un modelo de proposito general ni un chatbot.
- Es una ablacion sin demostraciones de segundo paso, por lo que su rendimiento en tareas encadenadas puede ser inferior al de la variante completa.
- El checkpoint es crudo de openpi (Orbax) e incluye `train_state/`; para inferencia conviene excluirlo con `--exclude "train_state/*"`.
- Requiere el fork especifico de openpi (`liberogen`) y seguir la documentacion del repo para servirlo correctamente.
- Licencia Apache-2.0 pero sujeta a los Gemma Terms of Use por herencia de PaliGemma; revisar restricciones para uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; en robotica, el fallo se manifiesta como acciones incorrectas o inseguras.
- Sin datos publicados de benchmarks, idiomas ni cuantizaciones; no apto para produccion sin evaluacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/austinpatel/pi05_libero_gen_goal_chain_no_secondstep_lora
- Paper: https://huggingface.co/papers/2606.30457
- Codigo (Behavior Prompting): https://github.com/real-stanford/behavior_prompting
- Documentacion de evaluacion LIBERO-openpi: https://github.com/real-stanford/behavior_prompting/blob/main/docs/libero_openpi.md
- Fork de openpi: https://github.com/austinapatel/openpi
- openpi original: https://github.com/Physical-Intelligence/openpi
- Dataset de entrenamiento: https://huggingface.co/datasets/austinpatel/libero_gen_goal_chain_no_secondstep_train_openpi
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
