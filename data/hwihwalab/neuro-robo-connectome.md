# hwihwalab/neuro-robo-connectome

## Resumen

Neuro-Robo Connectome es un modelo fundacional de "IA física" (physical AI) desarrollado por Hwihwa Lab que no se basa en un transformer entrenado con texto, sino en la extracción y simulación del conectoma completo del cerebro de la mosca de la fruta (*Drosophila melanogaster*). El modelo integra dos reconstrucciones publicadas: el conectoma del sistema nervioso central de un macho adulto (MaleCNS, 166.745 neuronas) y el conectoma de hembra FlyWire FAFB (139.255 neuronas), dando lugar a una red de neuronas de disparo (SNN) con dinámica LIF y entre 2,75 y 3,28 millones de sinapsis, de las cuales 815 corresponden a neuronas motoras.

El objetivo del modelo es proporcionar un controlador sensoriomotor biomimético para robótica multi-cuerpo (hexápodo, cuadrúpedo, humanoide bípedo, ornitóptero, dron, AGV) que funcione en microcontroladores de bajo coste como ESP32-S3 o Arduino Uno/Nano, con una latencia de extremo a extremo declarada de 5,67 ms y un consumo de 0,05 W. Se distribuye como recurso compatible con LeRobot y con firmware C++ para sim-to-real.

Es relevante ahora porque propone una alternativa radical a los modelos visión-lenguaje-acción (VLA) basados en transformers: en lugar de escalar parámetros y GPUs, reutiliza un circuito biológico ya mapeado para obtener control reactivo con una eficiencia energética declarada de hasta 14.000 veces superior. El repositorio ocupa 0,1 GB y está publicado bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de disparo (SNN) con dinámica de neurona LIF, derivada de conectoma biológico (no transformer) |
| Parámetros totales | 166.745 neuronas simuladas (macho MaleCNS) / 139.255 (hembra FlyWire); 2,75M–3,28M sinapsis; 815 neuronas motoras |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo reactivo sin ventana de contexto textual) |
| Tipos de cuantización | No disponible (ejecución en punto fijo/microcontrolador, sin cuantizaciones publicadas tipo GGUF/AWQ) |
| Idiomas soportados | en, ko (documentación; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | No disponible como safetensors; se distribuye grafo de conectoma y firmware C++ para ESP32/Arduino (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo híbrido SSM: es una simulación de red neuronal de disparo construida a partir de grafos de conectoma biológico. Cada neurona se modela con dinámica LIF (leaky integrate-and-fire) y las conexiones sinápticas se toman de las reconstrucciones MaleCNS (Nature 2026) y FlyWire FAFB (Princeton). El bucle cerrado descrito es ORN (neurona receptora olfativa) → ALPN → DN (neurona descendente) → MN (neurona motora), lo que sugiere un pipeline sensoriomotor reactivo de tipo reflejo, no un modelo generativo.

No hay entrenamiento por descenso de gradiente en el sentido habitual: el proceso descrito es "biological-connectome-extraction", es decir, extracción y despliegue del grafo biológico. La model card menciona reinforcement learning entre las etiquetas, pero no se documenta ningún pipeline de RLHF, DPO ni ajuste fino supervisado. La innovación técnica declarada es la ejecución del circuito completo en microcontroladores (ESP32-S3, STM32, Arduino) con control PWM a nivel de microsegundos y una latencia de 5,67 ms a 100 Hz, lo que constituye un caso de sim-to-real embebido más que de inferencia en GPU.

## Capacidades

- Control sensoriomotor reactivo multi-cuerpo: locomoción para hexápodo, cuadrúpedo, humanoide bípedo, ornitóptero, dron y AGV (8 cuerpos robóticos declarados).
- Quimiotaxis: respuesta de evasión ante estímulos odorantes (citronela) con giro de 180°.
- Navegación multi-terreno: se declaran 6 terrenos y 400 episodios de validación empírica.
- Ejecución en tiempo real a 100 Hz sobre microcontroladores (ESP32-S3, Arduino Uno/Nano, STM32).
- Sim-to-real mediante firmware C++ y control de puentes H (L298N, TB6612FNG).
- Visualización interactiva 3D en navegador mediante Three.js/WebGL a 60 fps (Hugging Face Spaces).
- No soporta tool calling, function calling, generación de texto, código, matemáticas ni visión en el sentido de los LLM.
- Capacidades multilingües limitadas a documentación en inglés y coreano; el modelo no procesa lenguaje.

## Casos de uso

- Robótica de enjambre de bajo coste: desplegar el circuito en decenas de ESP32-S3 para coordinación reactiva de robots hexápodos en tareas de exploración, aprovechando el consumo declarado de 0,05 W por unidad.
- Robots de evasión y quimiotaxis: integrar el bucle ORN→MN en plataformas con sensores de gas para respuesta refleja ante olores (por ejemplo, detección de fugas), usando el giro de 180° documentado.
- Locomoción de humanoides y cuadrúpedos en entornos con restricciones energéticas: usar el controlador como capa reactiva de bajo nivel mientras un VLA en la nube gestiona planificación de alto nivel.
- Educación e investigación en neurociencia computacional: reproducir el conectoma MaleCNS/FlyWire en el Space interactivo 3D para estudiar circuitos sensoriomotores sin infraestructura de GPU.
- Prototipado rápido de firmware embebido: emplear el firmware C++ y la matriz de compatibilidad de hardware para validar control PWM en Arduino/STM32 antes de escalar a un robot completo.
- Drones y ornitópteros con autonomía extendida: sustituir el control reactivo basado en GPU por el circuito SNN para reducir el consumo en vuelo estacionario o planeo.
- Demostraciones de "green AI": usar la métrica de emisiones declarada (0,0001 kg CO2eq) como referencia en comparativas de eficiencia energética frente a pipelines VLA en cloud.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Métrica | Valor declarado |
|---|---|
| Tasa de alcance cinemático multi-terreno (%) | 100 |
| Tasa de giro evasivo de 180° ante citronela (%) | 100 |
| Latencia sensoriomotora de extremo a extremo (ms) | 5,67 |
| Consumo en edge (W) | 0,05 |
| Neuronas biológicas simuladas | 166.745 |
| Conexiones sinápticas | 2.753.975 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM. Tampoco se aportan comparaciones con otros controladores robóticos ni detalles del protocolo de los 400 episodios y 6 terrenos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en microcontroladores, no en GPU.
- Hardware objetivo: ESP32-S3, Arduino Uno/Nano, STM32, con puentes H L298N o TB6612FNG.
- GPU recomendadas: no disponibles; no se documenta despliegue en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No aplica; el despliegue es en MCU.
- Opciones de despliegue: firmware C++ incluido en el repositorio (`arduino_esp32_firmware.cpp`), compatible con LeRobot, y demo WebGL/Three.js en Hugging Face Spaces.
- Latencia y throughput: 5,67 ms de extremo a extremo y control a 100 Hz según el autor; no se documenta throughput en entornos GPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros/neuronas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neuro-robo-connectome | SNN derivada de conectoma de *Drosophila* | 166.745 neuronas, 2,75M sinapsis | No aplica | MIT | Hugging Face, 0 descargas |
| Modelos VLA tipo transformer (p. ej. familias OpenVLA/RT-2) | Transformer visión-lenguaje-acción | Miles de millones | Ventana textual | Variable | Hugging Face / APIs |
| Controladores RL clásicos para locomoción | Políticas MLP/transformer entrenadas con RL | Millones | No aplica | Variable | Repositorios de investigación |

No se dispone en la información proporcionada de comparaciones directas con otros modelos de conectoma robótico ni de cifras de rendimiento de las alternativas en el mismo benchmark; los datos de la tabla de alternativas son orientativos de categoría y no provienen de la model card.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; no hay validación independiente de la tasa del 100 % ni de la latencia de 5,67 ms.
- El modelo no es un LLM: no genera texto, no razona simbólicamente, no soporta tool calling ni agentes multi-paso en el sentido habitual.
- El alcance sensoriomotor es reactivo (reflejos ORN→MN); no se documenta planificación de alto nivel ni memoria de episodios.
- La evidencia empírica se limita a 400 episodios y 6 terrenos declarados; no se detalla la metodología ni el hardware exacto de cada experimento.
- Riesgo de sobreinterpretación de las etiquetas de la model card (reinforcement learning, agent, spatial-ai) que no se corresponden con un pipeline de entrenamiento documentado.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe comunidad ni soporte contrastado.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción ni sobre la seguridad del control en robots físicos.
- La documentación está solo en inglés y coreano; no hay traducción al castellano ni guías de integración detalladas.
- El modelo depende de reconstrucciones de conectoma de terceros (MaleCNS, FlyWire); posibles errores en esas reconstrucciones se propagan al controlador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/neuro-robo-connectome
- Demo interactiva 3D (Hugging Face Spaces): https://huggingface.co/spaces/hwihwalab/neuro-robo-studio
- Firmware ESP32/Arduino: https://huggingface.co/hwihwalab/neuro-robo-connectome/blob/main/arduino_esp32_firmware.cpp
- Documentación en coreano: README_KR.md en el repositorio del modelo
- LeRobot (Hugging Face): https://huggingface.co/lerobot
- Janelia Research Campus (conectoma MaleCNS): https://janelia.org
- Licencia MIT: https://opensource.org/licenses/MIT
