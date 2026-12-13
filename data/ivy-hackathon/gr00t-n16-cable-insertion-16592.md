# IVY-Hackathon/gr00t-n16-cable-insertion-16592

## Resumen

GR00T-N1.6 cable insertion (step 16592) es un ajuste fino del modelo fundacional de robótica GR00T N1.6 3B de NVIDIA, desarrollado por el equipo IVY-Hackathon durante el Forgis x NVIDIA Physical AI Hackathon celebrado en Schlieren (Suiza) entre el 11 y el 13 de diciembre de 2026. El modelo está especializado en una tarea concreta de manipulación: desenchufar ambos extremos de un cable de fibra SFP-to-SC de sus soportes, insertar el módulo SFP en una tarjeta de red y conectar el conector SC en un puerto SC, todo ello sobre un brazo KUKA LBR iisy en simulación.

Se trata de un modelo visión-lenguaje-acción (VLA) que hereda la arquitectura del GR00T N1.6 de 3.000 millones de parámetros y que ha sido reentrenado parcialmente: solo las 4 capas superiores del modelo de lenguaje, el proyector y la cabeza de acción, manteniendo congelado el codificador visual. El entrenamiento se realizó sobre 815 episodios expertos simulados generados con Isaac Sim 6.2 e Isaac Lab 3.0, con cámaras de muñeca y lateral.

Su relevancia es doble. Por un lado, documenta con transparencia un caso de ajuste fino de un VLA para una tarea de precisión milimétrica en robótica de inserción. Por otro, sus propios resultados son una advertencia: el modelo logró una única ejecución completa correcta de 6 escenas no vistas, y solo con una guarda de inserción basada en torque que recibía la pose real en mano del extremo del cable (información oráculo del simulador). Sin ese oráculo, no completó ninguna tarea completa. Es, por tanto, un checkpoint de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de NVIDIA GR00T N1.6; transformer con codificador visual congelado, proyector, modelo de lenguaje y cabeza de accion |
| Parametros totales | 3.000 millones (heredados del modelo base GR00T-N1.6-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de la tarea son en ingles: "pick SFP", "plug SFP", "pick SC", "plug SC") |
| Licencia | other (los pesos de GR00T N1.6 son de uso no comercial segun la model card de NVIDIA) |
| Formato de pesos | no disponible (servido mediante Isaac-GR00T, rama `n1.6-release`) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.6 3B, un VLA que combina un codificador visual, un proyector que alinea las representaciones visuales con el espacio del modelo de lenguaje y una cabeza de accion que produce comandos motores. En este ajuste fino se entrenaron unicamente las 4 capas superiores del modelo de lenguaje, el proyector y la cabeza de accion; el codificador visual permanecio congelado. La accion se emite en bloques de 16 pasos por llamada: pose de la herramienta relativa a la actual (xyz mas rotacion 6D) y estado absoluto del gripper. El estado de entrada incluye pose de la herramienta, apertura del gripper y 6 angulos articulares. Cada paso recibe una instruccion de lenguaje distinta (pick SFP, plug SFP, pick SC, plug SC).

El entrenamiento utilizo el conjunto `all_815`, compuesto por 815 episodios expertos simulados generados en Isaac Sim 6.2 e Isaac Lab 3.0 con el cable simulado, y camaras de muneca y lateral. Se ejecutaron 16.592 pasos con tamano de batch 32 y tasa de aprendizaje 1e-4. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La evaluacion se realizo con `tools/eval_vla.py` del entorno `cable_sim` (ejecuciones `gate_m16592` y `grip_check/m16592_base`).

## Capacidades

- Manipulacion robotica de precision: desenchufar y enchufar conectores de fibra optica (SFP y SC) sobre un brazo KUKA LBR iisy simulado.
- Generacion de acciones en bloques de 16 pasos con pose relativa de herramienta (xyz + rotacion 6D) y control absoluto de gripper.
- Seguimiento de instrucciones de lenguaje de un solo paso para secuenciar subtareas (pick SFP, plug SFP, pick SC, plug SC).
- Percepcion visual multimodal a partir de camaras de muneca y lateral.
- Integracion con el stack Isaac-GR00T mediante la etiqueta de embodiment `NEW_EMBODIMENT`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso general, agentes ni modos de pensamiento extendido.

## Casos de uso

- Investigacion en insercion de precision: sirve como punto de partida reproducible para estudiar por que un VLA de 3B falla en tareas de encaje fino y como afecta la realimentacion de fuerza (torque) al exito, usando el simulador Isaac Lab como banco de pruebas.
- Desarrollo de guardas de seguridad en manipulacion: el resultado con guarda de torque y pose oraculo (1/6 tareas completas) frente a sin oraculo (0/6) permite evaluar estrategias de supervision en tiempo de ejecucion antes de trasladarlas a un robot real.
- Generacion de datos sinteticos para robotica: el pipeline de 815 episodios expertos en Isaac Sim 6.2 puede reutilizarse como plantilla para crear conjuntos de entrenamiento de tareas de cableado y conectores.
- Benchmarking de ajuste fino parcial: permite medir el impacto de entrenar solo las 4 capas superiores del LM, el proyector y la cabeza de accion frente a un ajuste completo del VLA.
- Prototipado de estaciones de ensamblaje de red: en un contexto de laboratorio, el modelo puede evaluarse como controlador de una celula simulada de montaje de tarjetas de red con modulos SFP y puertos SC.
- Docencia y hackathons: sirve como ejemplo documentado de flujo completo (datos simulados, entrenamiento, evaluacion con escenas no vistas y semilla fija) para equipos que se inicien en VLA y en el ecosistema Isaac-GR00T.

## Benchmarks y rendimiento

Resultados en celula simulada con cable activo, 6 escenas no vistas y semilla 75644 (segun la model card):

| Metrica | Con guarda (pose oraculo) | Con guarda (asistencia, sin oraculo) |
|---|---|---|
| Recoger el extremo SFP | 5 / 6 | 6 / 6 |
| Insertar el modulo SFP | 1 / 5 | 3 / 6 |
| Recoger el extremo SC | 1 / 1 | 1 / 3 |
| Insertar el conector SC | 1 / 1 | 0 / 1 |
| Tarea completa | 1 / 6 | 0 / 6 |

Latencia: mediana de aproximadamente 180 ms por llamada de GR00T con 8 muestras de accion sobre una GPU H100.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 3.000 millones de parametros, lo que orienta el orden de magnitud, pero no se documenta una cifra concreta.
- GPU recomendadas: H100 para la medicion de latencia publicada (unos 180 ms por llamada con 8 muestras de accion). No se documentan pruebas en A100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas con cuantizacion ni con GPU consumer.
- Opciones de despliegue: servidor de Isaac-GR00T, rama `n1.6-release`, con etiqueta de embodiment `NEW_EMBODIMENT`, por ejemplo `gr00t/eval/run_gr00t_server.py --embodiment-tag NEW_EMBODIMENT --model-path <carpeta del modelo>`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de aproximadamente 180 ms por llamada en H100; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IVY-Hackathon, cable insertion, step 16592) | 3.000 M | no disponible | Insercion de cable SFP/SC en simulacion | other, uso no comercial | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.6-3B | 3.000 M | no disponible | VLA fundacional generalista | other, uso no comercial | Hugging Face (modelo base) |
| IVY-Hackathon/gr00t-n16-cable-insertion (step 7476) | 3.000 M | no disponible | Misma tarea, entrenamiento mas corto | other, uso no comercial | Hugging Face |

No se dispone de datos de rendimiento comparables de otros VLA de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea completa: 1 de 6 escenas no vistas con pose oraculo y 0 de 6 sin oraculo. No es apto para uso autonomo en produccion.
- Dependencia de informacion oraculo: el unico exito completo requirio una guarda de insercion basada en torque alimentada con la pose real en mano del extremo del cable del simulador.
- Entrenado exclusivamente en simulacion (Isaac Sim 6.2 e Isaac Lab 3.0); no se documenta validacion en robot real ni transferencia sim-a-real.
- Especifico de una sola tarea y un solo embodiment (KUKA LBR iisy); no generaliza a otras tareas de manipulacion.
- Vocabulario de instrucciones muy restringido (cuatro comandos en ingles); no se documenta capacidad multilingue.
- Licencia `other`: los pesos de GR00T N1.6 son de uso no comercial segun NVIDIA, lo que restringe su explotacion comercial.
- Riesgo de sobreajuste al conjunto simulado de 815 episodios y a las condiciones de iluminacion y camaras de la celula de entrenamiento.
- Checkpoint de hackathon con 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- No se han publicado datos de sesgos, alucinacion en el sentido linguistico ni evaluaciones de robustez fuera del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IVY-Hackathon/gr00t-n16-cable-insertion-16592
- Checkpoint anterior del mismo equipo: https://huggingface.co/IVY-Hackathon/gr00t-n16-cable-insertion
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
