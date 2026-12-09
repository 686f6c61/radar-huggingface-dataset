# geonmin-kim/d3-a2d-robodojo-lora

## Resumen

d3-a2d-robodojo-lora es un adaptador LoRA desarrollado por geonmin-kim que se aplica sobre el modelo base `vllm-sr/d3`, un backbone de 26.090 millones de parametros con licencia Apache-2.0. El adaptador especializa al modelo en decisiones de clasificacion multiple dentro de un dominio muy concreto: robotica bimanual simulada, en concreto una tarea de clasificacion de objetos en tres cestas. Las decisiones cubren donde ha caido un objeto liberado (D1) y si un paso en ejecucion ha terminado (D3).

El objetivo declarado es servir como "system one" en una arquitectura de agente: un modelo pequeno y rapido que responde primero a decisiones frecuentes y solo delega en un planificador mayor cuando su confianza es baja. El adaptador anade 108,8 millones de parametros entrenables (rango 16) sobre las 64 capas del modelo de lenguaje, manteniendo congelados el codificador visual y el mecanismo de lectura de codigos (`readout.safetensors`).

Es relevante porque demuestra un patron de especializacion barata (LoRA sobre un backbone grande) para tareas de percepcion-decision en robotica, con metricas de exactitud muy altas en el conjunto de test, aunque sobre un conjunto pequeno y en un unico dominio simulado. No es un modelo de proposito general: es un artefacto de investigacion acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre backbone `vllm-sr/d3` (clase `Qwen3_5Model`), con capas de atencion completa y Gated DeltaNet |
| Parametros totales | 108,8 M en el adaptador; modelo base de 26,09 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en su formato original) |
| Idiomas soportados | no disponible (el dominio es texto e imagen de simulacion en ingles) |
| Licencia | Nota license (`license: other`, `license_name: nota-license`); el base es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se inyecta en las 64 capas del modelo de lenguaje del backbone `d3` (`Qwen3_5Model`), afectando a las proyecciones de atencion completa (`q/k/v/o_proj`), a las proyecciones del bloque Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y a las proyecciones MLP (`gate/up/down_proj`). El codificador visual y el `readout.safetensors` permanecen congelados. La configuracion LoRA es rango 16, alpha 32 y dropout 0,05.

El entrenamiento usa el dataset `geonmin-kim/robodojo-decision-sim` (revision `b7e455a`), con 12.004 items de entrenamiento (semillas de episodio sin 32-35) y 480 items de validacion (semillas 32-35). Las etiquetas se leen directamente del estado del simulador (posicion del objeto, pertenencia a cesta). Se optimiza con AdamW, lr 1e-4, warmup 3%, scheduler coseno, weight decay 0, batch efectivo 32, durante 751 pasos (2 epocas); el checkpoint del paso 300 se selecciona por perdida de validacion. La perdida es entropia cruzada sobre los codigos de opcion en la ultima posicion, ejecutada a traves del mismo forward que el runtime de d3 (capas no causales de atencion completa, readout en FP32). El muestreo de decisiones por batch es: release 25%, monitor de paso 25%, localizacion densa de objeto 40%, numero de objeto 5% y brazo 5%; el orden de opciones se baraja por muestra.

## Capacidades

- Clasificacion multiple (zero-shot-classification) sobre imagenes de camara cenital y recorte 3x, con opciones definidas en texto.
- Decision D1: determinar en que cesta (izquierda, central, derecha), en la mesa o fuera de la mesa ha caido un objeto liberado.
- Decision D3: determinar si un paso en ejecucion ha terminado ("done") o no, mapeando la localizacion al resultado del paso mediante el `task_map` del item.
- Localizacion densa de objeto (315 items en test) y eleccion de numero de objeto y de brazo.
- Salida con confianza por opcion, apta para umbrales tipo τ (τ_d1 = 0,852, τ_d3 = 0,999 calibrados en validacion).
- Integracion como "system one" en un agente: responder primero y delegar en un planificador mayor si la confianza es baja.
- No soporta tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido; sus capacidades se limitan al dominio de la tarea.

## Casos de uso

- **Bucle de control robotico simulado**: el adaptador responde en cada paso a preguntas de localizacion y finalizacion de paso, permitiendo cerrar el bucle de una politica de clasificacion de objetos en cestas sin llamar a un planificador grande en cada iteracion.
- **Enrutado system-one / system-two**: en un agente jerarquico, el adaptador atiende las decisiones de alta frecuencia y solo se invoca el planificador mayor cuando la confianza cae por debajo de τ_d1 o τ_d3, reduciendo coste y latencia.
- **Verificacion de liberacion de objeto**: tras abrir la pinza, el modelo comprueba en la imagen cenital (con anillo rojo) y el recorte 3x donde ha caido el objeto, con exactitud del 100% en el test reportado.
- **Monitorizacion de finalizacion de paso**: para decidir si un paso de la tarea ha concluido, sustituyendo comprobaciones por reglas en los casos en que la pinza no esta cerrada.
- **Prototipado de percepción-decision con LoRA**: servir como referencia de como adaptar un backbone multimodal grande a una tarea de robotica con un adaptador de 108,8 M y un dataset pequeno.
- **Generacion de datos etiquetados en simulacion**: usar el modelo para pre-etiquetar episodios nuevos del simulador antes de una revision humana, dado su alto acierto en el split de test.
- **Investigacion en calibracion de confianza**: emplear las salidas de confianza y los umbrales τ para estudiar el compromiso cobertura-exactitud en decisiones roboticas.

## Benchmarks y rendimiento

Resultados del split de test (semillas de episodio 36-39, 504 items), comparando d3 zero-shot con d3 + adaptador, mismo runtime y mismos prompts:

| Metrica | d3 zero-shot | d3 + adaptador |
|---|---|---|
| Todas las decisiones, exactitud de localizacion (504) | 95,0% | 100,0% |
| D1 release: exactitud de paso (58) | 91,4% | 100,0% |
| D1 release: AUROC | 0,943 | no disponible (indefinido) |
| D1 release: τ_d1 (validacion, objetivo 98%) | 0,792 | 0,852 |
| D1 release: respondidas en τ_d1 / exactitud de respondidas | 93,1% / 96,3% | 100,0% / 100,0% |
| D1 release: respondidas en τ con 98% en test | 86,2% | 100,0% |
| D1 release: avance erroneo (no en cesta, modelo dice en cesta) | 0 | 0 |
| D1 release: respuesta cambia al invertir opciones | 1,7% | 0,0% |
| D3 monitor de paso: exactitud de paso (50) | 86,0% | 100,0% |
| D3 monitor de paso: AUROC | 0,824 | no disponible (indefinido) |
| D3 monitor de paso: "done" erroneo | 0 | 0 |
| D3 monitor de paso: respuesta cambia al invertir opciones | 4,0% | 0,0% |
| Localizacion de objeto, densa (315) | 97,1% | 100,0% |
| Numero de objeto objetivo (31) | 100,0% | 100,0% |
| Eleccion de brazo (50) | 92,0% | 100,0% |

Notas del autor: τ_d3 = 0,999 responde al 84% de los items de monitor de test (todos correctos); en 0,77 responde a todos. El conjunto de validacion es pequeno (52 items de release y 16 de monitor), por lo que los umbrales deben recalibrarse en episodios propios. No hay imagenes de test en el split de entrenamiento (verificado por hash de fichero). No se ha ejecutado una evaluacion en bucle cerrado sobre episodios nuevos.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en safetensors; el peso real esta en el modelo base `vllm-sr/d3` de 26,09 B, que es lo que determina los requisitos.
- VRAM estimada para el base en FP16: en torno a 52 GB solo de pesos, mas activaciones y el codificador visual; no cabe en GPU de consumo en precision completa.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para el base sin cuantizar. No se dispone de datos de cuantizacion del base en la informacion proporcionada.
- En GPU de consumo (RTX 4090 24 GB) solo seria viable con cuantizacion agresiva del base; no hay datos publicados de ese escenario.
- Despliegue: el autor proporciona `d3_runtime.py` con la clase `D3`; el adaptador se carga con `PeftModel.from_pretrained` sobre `d3.backbone`. Para motores que no cargan LoRA en tiempo de ejecucion, indica fusionar con `merge_and_unload()` y conservar el `readout.safetensors` original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion mas directa es contra su propio backbone sin adaptador (ver tabla de benchmarks): el adaptador mejora la exactitud en todas las metricas reportadas y reduce a cero las respuestas que cambian al invertir el orden de opciones. Frente a alternativas de la misma categoria (adaptadores LoRA para decision en robotica) no hay datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| d3-a2d-robodojo-lora | 108,8 M (adaptador) sobre 26,09 B | no disponible | Nota license | Hugging Face |
| vllm-sr/d3 (base) | 26,09 B | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de robotica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio unico: una sola familia de tareas simuladas (clasificar objetos en tres cestas), un unico diseno de mesa y solo renderizado del simulador.
- Los conjuntos de validacion (52 items de release, 16 de monitor) y test (504 items) son pequenos; diferencias de uno o dos items estan dentro del ruido.
- No se ha ejecutado evaluacion en bucle cerrado sobre episodios nuevos.
- El monitor de paso no cubre items con pinza cerrada; esos casos deben resolverse por regla.
- Eleccion de brazo y numero de objeto tuvieron poco peso de entrenamiento (5% cada uno).
- Riesgo de alucinacion en entradas fuera de distribucion (imagenes reales, otras mesas, otras opciones) no cuantificado.
- La licencia del adaptador es "Nota license" (`license: other`), distinta de la Apache-2.0 del base; verificar terminos de uso comercial antes de produccion.
- Requiere entradas muy especificas: imagen cenital con anillo rojo sobre el objeto y recorte 3x alrededor del anillo, en ese orden, ademas del texto de estado y la redaccion de opciones del dataset.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/d3-a2d-robodojo-lora
- Modelo base: https://huggingface.co/vllm-sr/d3
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/robodojo-decision-sim
- Revision del base: `62f07e54c6c3a5ff5f695107377edc43e1a86ea8`
- Revision del dataset: `b7e455a`
- Paper, blog, repositorio o demo: no disponibles
