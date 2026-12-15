# austinpatel/pi05_libero_regenerated_lora

## Resumen

`pi05_libero_regenerated_lora` es un checkpoint de ajuste fino con LoRA del modelo de robotica pi0.5 (base `physical-intelligence/pi05_base`), publicado por el usuario austinpatel junto con el trabajo "What Enables In-Context Behavior Prompting for Manipulation?". El modelo esta orientado a control de manipulacion robotica y se ha entrenado sobre las cuatro suites originales del benchmark LIBERO, utilizando una conversion propia del dataset a formato LeRobot a 256x256 (`austinpatel/libero_regenerated_openpi`).

Se distribuye como checkpoint nativo de openpi en formato Orbax (no como safetensors ni GGUF) e incluye los directorios `params/`, `train_state/`, `assets/` y `_CHECKPOINT_METADATA` de un unico paso de entrenamiento (step 29999). El repositorio ocupa 9,6 GB y la libreria declarada es `openpi`, con pipeline `robotics`.

Su relevancia es acotada: no es un modelo de proposito general sino un artefacto de investigacion reproducible para evaluar tecnicas de behavior prompting en manipulacion, con licencia Apache-2.0 pero sujeto adicionalmente a los terminos de uso de Gemma por heredar de PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base pi0.5, construido sobre PaliGemma) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint Orbax en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeto ademas a Gemma Terms of Use |
| Formato de pesos | Orbax (checkpoint openpi: `params/`, `train_state/`, `assets/`, `_CHECKPOINT_METADATA`) |
| Modelo base | physical-intelligence/pi05_base |
| Tipo de ajuste | LoRA |
| Paso de entrenamiento | 29999 |
| Config de entrenamiento | `pi05_libero_lora_my_regeneration` |
| Nombre de experimento | `pi05_libero_my_regeneration_lora_seed0_v1` |
| Dataset de entrenamiento | austinpatel/libero_regenerated_openpi (256x256, LeRobot) |
| Tamano del repositorio | 9,6 GB |
| Libreria | openpi |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base pi0.5: la model card solo indica que deriva de `pi05_base` y que este se construye sobre PaliGemma. No se especifican numero de capas, dimensiones, mecanismo de atencion, ni si incorpora componentes de difusion o flujo para la generacion de acciones, aunque el pipeline declarado es `robotics`.

El entrenamiento consiste en un ajuste fino con LoRA sobre las cuatro suites originales de LIBERO, empleando una regeneracion propia del dataset en formato LeRobot a resolucion 256x256 (`austinpatel/libero_regenerated_openpi`), distinta del dataset LIBERO que provee openpi. El checkpoint corresponde al paso 29999 de la configuracion `pi05_libero_lora_my_regeneration` con semilla 0. No se documentan en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control de manipulacion robotica en las cuatro suites originales del benchmark LIBERO.
- Ejecucion de politicas condicionadas por instrucciones en lenguaje natural (behavior prompting en contexto, segun el paper asociado).
- Integracion con el ecosistema openpi para servir y evaluar politicas.
- Reanudacion de entrenamiento gracias a la inclusion de `train_state/`.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision de proposito general, tool calling, agentes multi-paso ni soporte multilingue.

## Casos de uso

- Evaluacion reproducible en LIBERO: cargar el checkpoint en la rama `liberogen` del fork de openpi y ejecutar las cuatro suites originales para medir la tasa de exito de la politica ajustada con LoRA.
- Investigacion en behavior prompting: usar el modelo como politica de referencia para estudiar como las instrucciones en contexto modulan el comportamiento manipulatorio, tal como propone el paper asociado.
- Comparativa de metodos de ajuste: servir como linea base LoRA frente a ajustes completos o a otras configuraciones de regeneracion del dataset.
- Reanudacion y continuacion de entrenamiento: aprovechar `train_state/` para extender el entrenamiento desde el paso 29999 con nuevos datos o hiperparametros.
- Validacion de pipelines de conversion de datos: comprobar el efecto de usar una conversion propia a LeRobot 256x256 frente al dataset LIBERO estandar de openpi.
- Prototipado de politicas de manipulacion en simulacion: desplegar la politica en entornos simulados compatibles con openpi para pruebas de integracion antes de escalar a otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 9,6 GB e incluye `train_state/`, que puede excluirse con `--exclude "train_state/*"` para reducir el espacio en disco en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (formato Orbax); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_regenerated_lora | no disponible | no disponible | no disponible | Apache-2.0 + Gemma Terms | Hugging Face (openpi, Orbax) |
| physical-intelligence/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints LIBERO de openpi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El checkpoint esta especializado exclusivamente en LIBERO; no debe esperarse generalizacion fuera de ese dominio sin nuevo ajuste.
- Se entrena sobre una regeneracion propia del dataset (`libero_regenerated_openpi`), por lo que los resultados no son directamente comparables con los obtenidos usando el dataset LIBERO estandar de openpi.
- El formato Orbax requiere el fork de openpi (`liberogen`) y una estructura de directorios concreta; no es cargable directamente en frameworks habituales de inferencia.
- La licencia Apache-2.0 se complementa con los Gemma Terms of Use por herencia de PaliGemma; es necesario revisar ambas para uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- Incluye `train_state/`, que incrementa el tamano del repositorio y no es necesario para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austinpatel/pi05_libero_regenerated_lora
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/austinpatel/libero_regenerated_openpi
- Paper: https://huggingface.co/papers/2606.30457
- Codigo: https://github.com/real-stanford/behavior_prompting
- Fork de openpi: https://github.com/austinapatel/openpi
- openpi original: https://github.com/Physical-Intelligence/openpi
- Documentacion de evaluacion LIBERO: https://github.com/real-stanford/behavior_prompting/blob/main/docs/libero_openpi.md
