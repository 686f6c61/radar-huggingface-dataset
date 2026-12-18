# approximatelabs/OpenSkydive-9B-preview

## Resumen

OpenSkydive-9B-preview es un modelo de vision-lenguaje (image-text-to-text) de 9.000 millones de parametros orientado a control de escritorio en tiempo real, desarrollado por approximatelabs como derivado de LumineResearch/Lumine2 y de su propio checkpoint previo approximatelabs/OpenSkydive-9B-v0.1-pre-alpha. Su proposito es actuar como politica motora para agentes GUI: dado un frame de pantalla y una instruccion, predice acciones de raton y teclado continuas (clicks, arrastres diagonales, aborts por voz) en lugar de limitarse a etiquetar coordenadas.

El modelo se distribuye como research preview en un repositorio canonico unico donde se publican checkpoints pre-v0.2, pre-v0.3, etc. La model card reporta mejoras sustanciales respecto a v0.1-pre-alpha en tareas de arrastre continuo (30,8 % a 81,7 % exacto), abstenccion cuando el objetivo no existe (26,0 % a 98-100 % sin falsos clicks) y anotaciones visuales sobre pantalla (0,0 % a 93,3 % de acierto con 0 % de clicks accidentales).

Es relevante ahora porque propone una politica motora abierta y de bajo coste (9B) para computer use, con cifras medidas en escritorios Ubuntu 22.04 KVM en vivo y sin fuga de datos de entrenamiento de OSWorld. La licencia es research-preview-upstream-lumine2-ccby4-mit, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (family qwen3_5, pipeline image-text-to-text); modo denso K=880 por defecto con router desactivado |
| Parametros totales | 9B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona KV cache en paged_fp8) |
| Idiomas soportados | no disponibles |
| Licencia | research-preview-upstream-lumine2-ccby4-mit (etiqueta "other") |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se etiqueta como vision-language model de tipo image-text-to-text, con la arquitectura base de la familia qwen3_5 y un pipeline de control de escritorio. La model card describe un modo de servicio por defecto "Dense K=880" con la variable DISABLE_ROUTER=1 y KV cache en paged_fp8, lo que sugiere un componente de enrutamiento (posible mezcla de expertos) que se desactiva en la configuracion recomendada. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

En cuanto a datos, la model card afirma que el post-entrenamiento usa datos 100 % comercialmente seguros (CC-BY-4.0 + MIT) y que no hay fuga de OSWorld (0/369 verificados contra el digest canonico OSWorld-369). Las innovaciones destacadas son de tipo control motor: calibracion de arrastre continuo, emision de anotaciones estructuradas con etiquetas think que contienen marcas ANNOTATE con cajas delimitadoras, abstenccion ante objetivo ausente y aborto fisico o por voz en mitad de un arrastre. La model card tambien menciona una "2-Look Fovea" para recorte y re-mirada de regiones.

## Capacidades

- Generacion de acciones GUI: prediccion de clicks, arrastres continuos (incluidos diagonales) y trayectorias de raton sobre pantalla en resolucion 1080p.
- Control de escritorio en tiempo real: modos action_only y reasoning con latencias de dos cifras de milisegundos.
- Anotaciones visuales sobre pantalla: emision de cajas ANNOTATE dentro de etiquetas think antes de actuar, con 0 % de clicks accidentales reportados.
- Abstenccion ante objetivo ausente: rechazo explicito cuando el elemento solicitado no esta en pantalla (98-100 % en Target-Absent Refusal-50).
- Gestion de interrupciones: aborto de arrastre por override fisico o por voz (88-90 %), y cumplimiento de espera silenciosa por voz (100 %).
- Razonamiento multimodal: pipeline image-text-to-text con modo reasoning opcional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio supervisadas: el modelo actua como politica motora que recibe frames de Ubuntu 1080p y emite clicks y arrastres; la model card recomienda operacion supervisada, no ejecucion desatendida.
- Agentes GUI de navegador: en ComponentBench v1_96 (96 tareas de UI de navegador) alcanza 76,04 % con mediana de 5,46 s, adecuado para flujos de rellenado de formularios y navegacion multi-paso.
- Arrastre preciso en herramientas de diseno: con 81,7 % exacto en CleanDrag v1 y 100 % en canvas de GIMP y scrubbers de timeline, sirve para mover capas, sliders y clips con trayectorias continuas.
- Tutoria visual interactiva: emite cajas ANNOTATE para senalar el elemento objetivo antes de hacer click, util en asistentes que explican al usuario donde pulsar.
- Asistencia por voz con interrupcion: el modelo respeta esperas silenciosas y aborta arrastres ante orden de voz, lo que permite integrarlo en stacks de control por microfono.
- Agentes con abstenccion fiable: cuando el elemento no existe en pantalla, el modelo rechaza actuar (98-100 % sin falsos clicks), reduciendo acciones erroneas en produccion.
- Evaluacion de investigacion en computer use: checkpoints pre-v0.2 y pre-v0.3 publicados en el mismo repositorio permiten reproducir experimentos fijando revision.

## Benchmarks y rendimiento

| Benchmark | v0.1-pre-alpha | OpenSkydive-9B-v0.2 |
|---|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17 % | 40,00 % (24/60, 0 errores, 125,4 ms) |
| OSWorld Holdout-60 (Same-Harness Plain) | 29,17 % | 33,33 % (20/60, 0 errores, 149,5 ms) |
| ComponentBench v1_96 | 65,62 % (mediana 15,47 s) | 76,04 % (mediana 5,46 s) |
| CleanDrag v1 exacto (120 arrastres) | 30,83 % / 28,33 % | 81,67 % / 81,67 % (12,8 px de error) |
| Primer click en Ubuntu 1080p (N=3, 51 ensayos) | 72,5 % | 93,3 % |
| Arrastre diagonal continuo | 50,0 % | 100,0 % (3/3) |
| Anotacion ANNOTATE (0 % click) | 0,0 % | 93,3 % / 91,7 % |
| Target-Absent Refusal-50 | 26,0 % | 98,0 % / 100,0 % |
| Cumplimiento de espera por voz | 75,0 % | 100,0 % / 100,0 % |
| Aborto de arrastre por voz u override | 20,0 % | 90,0 % / 88,0 % |
| OSWorld-G Refined Dense K=880 (564) | 34,22 % / 33,87 % | 37,94 % / 39,89 % (43,73 % solo G) |
| OSWorld-G Refined 2-Look Fovea (564) | 50,00 % | 52,84 % / 54,96 % (86,9 % recall de recorte) |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92 % / 83,82 % | 72,91 % / 72,41 % (83,82 % 2f) |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79 % | 41,37 % / 39,47 % (40,42 % media) |

La model card declara explicitamente una regresion de -5,37 puntos en ScreenSpot-Pro como compromiso asumido. No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 19,4 GB, lo que da una referencia del peso en disco pero no de la VRAM necesaria segun cuantizacion.
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX PRO 6000 Blackwell Max-Q; no se detallan otras GPU.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111,7 ms p50 (9,0 Hz) en modo action_only y 129,6 ms p50 (7,7 Hz) en modo reasoning sobre RTX PRO 6000 Blackwell Max-Q; en OSWorld Holdout-60, 125,4 ms con el stack de tres carriles y 149,5 ms en modo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview (v0.2) | 9B | no disponible | OSWorld Holdout-60 33,33 % plano / 40,00 % stack; ComponentBench 76,04 % | research-preview-upstream-lumine2-ccby4-mit | Hugging Face, research preview |
| OpenSkydive-9B-v0.1-pre-alpha | 9B | no disponible | OSWorld Holdout-60 29,17 %; ComponentBench 65,62 % | misma familia | Hugging Face, baseline congelado |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de otros modelos de computer use comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un research preview: la model card recomienda operacion supervisada y desaconseja explicitamente la ejecucion desatendida de escritorio.
- Regresion en ScreenSpot-Pro: baja de 45,79 % a 40,42 % de media respecto a v0.1-pre-alpha, un compromiso reconocido por el autor.
- Licencia restrictiva: research-preview-upstream-lumine2-ccby4-mit (etiqueta "other"), con condiciones heredadas de Lumine2; revisar antes de cualquier uso comercial.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Contexto no declarado: no se especifica la longitud de contexto, lo que limita el diseno de flujos multi-paso largos.
- Riesgo de alucinacion en coordenadas: aunque la abstenccion es alta (98-100 %), el modelo puede predecir clicks sobre elementos incorrectos en pantallas no vistas; no hay datos de sesgos.
- Dependencia de vision: el rendimiento depende de la calidad y resolucion del frame de entrada; las cifras reportadas son en Ubuntu 1080p y no cubren otras resoluciones o sistemas.
- Recuento de parametros no verificado: el tamano de 9B proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Baseline congelado v0.1-pre-alpha: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.1-pre-alpha
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Demos en el repositorio: demos/v01_vs_v02_live_diagonal_drag_1x.mp4, demos/v01_vs_v02_live_tutor_then_act_1x.mp4, demos/v01_vs_v02_live_diagonal_drag_1x.contact_sheet.png, demos/v01_vs_v02_live_tutor_then_act_1x.contact_sheet.png
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
