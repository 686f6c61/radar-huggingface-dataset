# Hammour/SCENARIO

## Resumen

SCENARIO es un adaptador de generacion de video controlable que se monta sobre el modelo base Wan2.2-TI2V-5B (Wan-AI). Su proposito es generar videos de interacciones de cuerpos rigidos a partir de un primer fotograma, un prompt de texto y una escena fisica estructurada. El repositorio publicado por Hammour no contiene un modelo completo, sino los pesos adicionales que dotan al modelo base de control fisico explicito sobre la simulacion: un codificador de objetos, un flujo de trayectorias, un flujo de interacciones y un LoRA de atencion cruzada.

El modelo aborda un problema clasico de la generacion de video: la incoherencia fisica. En lugar de confiar unicamente en el prompt textual para que el modelo "adivine" el movimiento, SCENARIO incorpora una representacion estructurada de la escena (objetos, trayectorias e interacciones previstas) que guia la difusion. Esto lo hace relevante para aplicaciones donde la plausibilidad fisica es critica, como animacion de prototipos, simulacion visual o generacion de datos sinteticos.

La publicacion es muy reciente (noviembre de 2026) y de nicho: cero descargas y cero likes en el momento de la consulta, con un tamano de repositorio de solo 0,2 GB, lo que confirma que se trata de pesos de adaptador y no del modelo completo. La licencia es MIT, aunque el uso de Wan2.2 queda sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre difusion de video Wan2.2-TI2V-5B (codificador de objetos, flujo de trayectorias, flujo de interacciones y LoRA de atencion cruzada) |
| Parametros totales | no disponible (solo se publican los pesos del adaptador; el modelo base no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto depende de las capacidades del modelo base) |
| Licencia | MIT (el uso de Wan2.2 se rige por su propia licencia) |
| Formato de pesos | safetensors (adapter.safetensors) + adapter.json con la configuracion de los modulos |

## Arquitectura y entrenamiento

SCENARIO no es un modelo autonomo, sino una extension del modelo de difusion de video Wan2.2-TI2V-5B. Sobre el se anaden cuatro componentes: un codificador de objetos que procesa la escena fisica estructurada, un flujo de trayectorias que modela el movimiento de los cuerpos, un flujo de interacciones que representa colisiones y contactos, y un LoRA de atencion cruzada que inyecta esta informacion en el proceso de difusion del modelo base. La generacion parte de un primer fotograma y un prompt de texto, y la escena fisica estructurada actua como guia adicional para producir interacciones de cuerpos rigidos fisicamente plausibles.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El paper asociado (arXiv 2611.39719) y la pagina del proyecto son las fuentes indicadas por el autor para los detalles tecnicos, pero no se han proporcionado datos numericos en la informacion disponible. El conjunto de evaluacion es SCENARIO-Bench, publicado como dataset en Hugging Face.

## Capacidades

- Generacion de video image-to-video a partir de un primer fotograma y un prompt de texto.
- Control fisico explicito mediante una escena estructurada: objetos, trayectorias e interacciones.
- Generacion de interacciones de cuerpos rigidos (colisiones, contactos, movimientos fisicamente plausibles).
- Integracion con el modelo base Wan2.2-TI2V-5B, heredando sus capacidades de generacion de video.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (dependen del modelo base).
- Capacidades especiales: control de fisica estructurada, que es la innovacion central del adaptador.

## Casos de uso

- Animacion de prototipos de producto: a partir de un fotograma inicial de un objeto y una escena fisica definida, el modelo genera secuencias donde el objeto interactua con otros cuerpos de forma plausible, util para previsualizar mecanismos antes de fabricarlos.
- Generacion de datos sinteticos para entrenamiento: SCENARIO-Bench y el control fisico permiten producir videos etiquetados de interacciones rigidas para entrenar modelos de vision o de fisica.
- Simulacion visual en educacion: generar demostraciones de colisiones y movimientos fisicos a partir de una escena estructurada, con trayectorias controladas por el usuario.
- Previsualizacion en estudios de animacion: el flujo de trayectorias permite especificar el movimiento de los personajes u objetos y generar un borrador de video con coherencia fisica.
- Investigacion en generacion de video controlable: el adaptador sirve como base para experimentar con control fisico sobre modelos de difusion de video.
- Pruebas de concepto en robotica o ingenieria: generar videos de interacciones entre cuerpos rigidos para comunicar hipotesis de movimiento sin una simulacion fisica completa.
- Evaluacion comparativa de modelos de video: el benchmark SCENARIO-Bench permite medir la plausibilidad fisica de distintos generadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Wan2.2-TI2V-5B requiere su propio presupuesto de VRAM, no especificado en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el autor proporciona un script de inferencia (`tools/scenario/infer.py`) en el repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Control fisico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCENARIO (adaptador sobre Wan2.2-TI2V-5B) | no disponible (adaptador) | no disponible | Si, escena estructurada | MIT (base con licencia propia) | Hugging Face, codigo en GitHub |
| Wan2.2-TI2V-5B | 5B (modelo base) | no disponible | No nativo | Licencia propia de Wan | Hugging Face |
| Otros generadores image-to-video | no disponible | no disponible | No disponible en la informacion | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio solo contiene el adaptador; es imprescindible descargar por separado el modelo base Wan2.2-TI2V-5B, cuyo uso se rige por su propia licencia, mas restrictiva que la MIT del adaptador.
- No se han publicado datos de sesgos, alucinacion o rendimiento en la informacion disponible.
- El control fisico depende de la calidad de la escena estructurada proporcionada; una escena mal definida puede producir resultados fisicamente incoherentes.
- El soporte de idiomas del prompt de texto no esta documentado y depende del modelo base.
- Proyecto muy reciente y sin adopcion (0 descargas, 0 likes), por lo que no hay evidencia de comunidad ni de mantenimiento a largo plazo.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.
- El paper esta fechado en 2026 y no se ha verificado su contenido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hammour/SCENARIO
- Paper: https://arxiv.org/abs/2611.39719
- Pagina del proyecto: https://scenario-video.github.io/
- Codigo: https://github.com/Hammour-steak/SCENARIO
- Dataset de evaluacion (SCENARIO-Bench): https://huggingface.co/datasets/Hammour/SCENARIO-Data
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
