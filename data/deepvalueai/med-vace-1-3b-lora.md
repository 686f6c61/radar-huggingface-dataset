# DeepValueAI/med-vace-1.3b-lora

## Resumen

med-vace-1.3b-lora es un adaptador LoRA (PEFT) de 63 MB en BF16 desarrollado por DeepValueAI sobre el modelo base Wan-AI/Wan2.1-VACE-1.3B-diffusers. Su funcion es convertir mapas de profundidad metrica alineados con la camara y renders semanticos de 16 clases de arquitectura en videos de recorrido (walkthrough) de interiores hospitalarios con iluminacion clinica neutra (~4500 K), sin necesidad de imagenes de referencia en inferencia.

El problema que resuelve es concreto: los modelos de video generalistas, cuando reciben mapas de profundidad o semanticos de plantas hospitalarias, tienden a derivar hacia interiores calidos de hotel o residenciales, aplanan los cabeceros medicos o copian los colores de la paleta semantica en el video de salida. Este adaptador se entrena para mapear un flujo de control combinado (0,65 de profundidad + 0,35 de semantico, con un 20 % de dropout de canal semantico durante el entrenamiento) directamente a acabados hospitalarios neutros: suelos de PVC mate, barandillas de doble nivel, consolas de cabecero medicas de aluminio, soportes de suero, controles de enfermeria e iluminacion clinica.

Es relevante porque demuestra que un adaptador de bajo rango y bajo coste (32,81 M de parametros entrenables, el 1,50 % del backbone) puede especializar un modelo de video-to-video de 1,3 B de parametros en un dominio vertical muy concreto, y porque es composable con LoRAs de aceleracion temporal de 4 pasos: fusionado con un LoRA temporal estandar de Wan2.1-1.3B, genera 49 fotogramas a 832x480 en unos 6,1 s (denoise + decode en una RTX PRO 6000 / G4; ~9,7 s incluyendo la codificacion compartida) frente a ~62,4 s con 35 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre el transformer 3D de Wan2.1-VACE-1.3B (diffusion transformer de video) |
| Parametros totales | 32,81 M entrenables en el adaptador (1,50 % del backbone); backbone base de 1,3 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal de entrenamiento: 9 latentes; inferencia: 49 fotogramas a 16 fps) |
| Tipos de cuantizacion | BF16 (checkpoint en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (la salida es video; los prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA) |
| Modelo base | Wan-AI/Wan2.1-VACE-1.3B-diffusers |
| Tipo de adaptador | PEFT LoRA (r=16, lora_alpha=16, lora_dropout=0.05) |
| Modulos objetivo | to_q, to_k, to_v, to_out.0, ffn.net.0.proj, ffn.net.2 |
| Tamano del checkpoint | 63 MB |
| Resolucion y longitud | 832x480, 49 fotogramas, 16 fps |
| Libreria | peft / diffusers |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

El adaptador se aplica sobre WanVACETransformer3DModel, el transformer de difusion de video del modelo Wan2.1-VACE-1.3B, mediante PeftModel.from_pretrained(...).merge_and_unload(). Los modulos atacados son las proyecciones de atencion (to_q, to_k, to_v, to_out.0) y las capas feed-forward (ffn.net.0.proj, ffn.net.2), con rango 16 y alpha 16. El pipeline usa AutoencoderKLWan como VAE, el scheduler UniPCMultistepScheduler con flow_shift=3.0 y una guia de escala 5,0 en el ejemplo de referencia.

El entrenamiento consistio en 160 pasos con lr=5e-5 (cosine), grad_accum=2, ventana temporal de 9 latentes y un 20 % de dropout del canal semantico, con un pico de 9,17 GB de VRAM en una unica NVIDIA L4. Los datos son 12 clips sinteticos de recorrido 3D generados offline en Blender headless a partir de plantas arquitectonicas anonimizadas de dos tipos de hospital (unidades de hospitalizacion estandar y una clinica de aislamiento/fiebre de tres zonas), con 10 prompts especificos por departamento. No se incluyen planos CAD en bruto, datos de pacientes, identificadores hospitalarios ni fotografias clinicas reales. La evaluacion se hizo tanto en salas no vistas de las mismas plantas como en un hospital completamente distinto (6 departamentos: sala de TAC, sala de control de TAC, UCI, sala de observacion, esclusa y pasillo limpio).

## Capacidades

- Generacion de video a partir de video de control (video-to-video) con condicionamiento conjunto de profundidad y semantica.
- Conversion de profundidad metrica inversa normalizada (0,65 m a 16 m mapeados a [0, 255]) y renders semanticos de 16 clases en recorridos de interior hospitalario.
- Renderizado de acabados clinicos: suelos de PVC mate, barandillas de doble nivel, consolas de cabecero de aluminio, soportes de suero, controles de enfermeria e iluminacion LED clinica de ~4500 K.
- Inferencia sin imagenes de referencia (reference_images=None).
- Composicion con LoRAs de aceleracion temporal de 4 pasos (por ejemplo, Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32) para previsualizacion rapida.
- Control de estilo mediante prompt positivo y prompt negativo (el negativo recomendado penaliza iluminacion calida de hotel, paredes de madera naranja, artefactos cian neón y sombras oscuras).
- Paleta semantica fija de 16 clases documentada en palette_16.json (window_glass, wall_column, floor, ceiling_light, medical_door, corridor_handrail, room_signage, elevator_stair, hospital_bed, medical_headwall, iv_pole_medical_eq, overbed_cabinet, nurse_station_desk, bathroom_handwash, medical_cart_stretcher, other_furniture).
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Visualizacion de interiores hospitalarios para arquitectura y diseno: a partir de una planta y un render de profundidad y semantica, el adaptador genera un recorrido de 49 fotogramas a 832x480 con acabados clinicos realistas, util para presentar propuestas a equipos de infraestructura sanitaria sin modelado manual.
- Previsualizacion rapida en bucle de diseno: fusionado con un LoRA temporal de 4 pasos, permite iterar sobre layouts en ~6,1 s por clip en una RTX PRO 6000, lo que hace viable revisar decenas de variantes de pasillo, control de enfermeria o habitacion en una sesion.
- Generacion de material de formacion y orientacion: recorridos de salas de TAC, salas de control, UCI y pasillos limpios para videos de induccion de personal, con la ventaja de que los datos de entrenamiento son sinteticos y no contienen informacion de pacientes.
- Prototipado de gemelos digitales de planta: convertir mapas de profundidad y semanticos de un gemelo digital en video fotorrealista para validar la legibilidad de senaletica, barandillas y cabeceros antes de construir.
- Evaluacion de condiciones de iluminacion clinica: el modelo esta sesgado a ~4500 K y acabados neutros, por lo que sirve para comprobar como se lee un espacio bajo luz clinica estandar frente a alternativas mas calidas.
- Control de calidad de renders semanticos: al depender de una paleta de 16 clases fija, el adaptador actua como verificador implicito de que el render semantico y el mapa de profundidad estan correctamente alineados y etiquetados; desalineaciones producen artefactos visibles en el video.
- Aplicaciones de observation windows (por ejemplo, salas de control de TAC): la model card documenta el truco de mantener el marco opaco en profundidad/semantica y ocultar el cristal interior para que el equipamiento detras quede visible en el flujo de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de rendimiento son de latencia: 49 fotogramas a 832x480 en ~6,1 s (denoise + decode en una RTX PRO 6000 / G4; ~9,7 s incluyendo la codificacion compartida) con el LoRA de 4 pasos fusionado, frente a ~62,4 s a 35 pasos. El entrenamiento tuvo un pico de 9,17 GB de VRAM en una NVIDIA L4.

## Requisitos de hardware

- VRAM de inferencia: no se publica una cifra exacta para inferencia; el entrenamiento del adaptador alcanzo un pico de 9,17 GB en una NVIDIA L4, por lo que la inferencia del backbone de 1,3 B en BF16 cabe holgadamente en GPUs de 16 GB o mas.
- GPU recomendadas: NVIDIA L4 (entrenamiento), RTX PRO 6000 / G4 (inferencia rapida de 4 pasos, ~6,1 s por clip), y en general cualquier GPU con 16 GB o mas de VRAM para BF16.
- GPU de consumo: no se documenta explicitamente; por tamano del backbone (1,3 B) y del adaptador (63 MB) es previsible que quepa en GPUs consumer de 16 GB o mas, aunque no hay mediciones publicadas.
- Despliegue: diffusers (WanVACEPipeline + AutoencoderKLWan + UniPCMultistepScheduler) y PEFT para cargar y fusionar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: ~6,1 s por clip de 49 fotogramas a 832x480 con LoRA de 4 pasos fusionado; ~62,4 s a 35 pasos (medido en RTX PRO 6000 / G4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| med-vace-1.3b-lora (DeepValueAI) | 32,81 M entrenables sobre backbone de 1,3 B | 49 fotogramas, 16 fps, 832x480 | ~6,1 s por clip con LoRA de 4 pasos | Apache-2.0 | Hugging Face, PEFT/diffusers |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers | 1,3 B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face, diffusers |
| Wan2.1-1.3B con LoRA temporal CausVid (Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32) | LoRA sobre 1,3 B | No disponible | Aceleracion a 4 pasos | No disponible en esta ficha | Hugging Face |

La comparativa se limita al ecosistema Wan2.1: el adaptador no compite con modelos de video generalistas de gran tamano, sino que especializa un backbone de 1,3 B en un dominio vertical. No se dispone de datos de benchmarks para comparar calidad frente a alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta entrenado exclusivamente con 12 clips sinteticos de interiores hospitalarios de dos tipos de planta; fuera de ese dominio (exteriores, otros usos industriales, residencial) el comportamiento no esta garantizado.
- Dependencia de la paleta de 16 clases: el flujo de control exige renders semanticos con la paleta fija de palette_16.json y profundidad metrica normalizada entre 0,65 m y 16 m; etiquetas o rangos distintos degradaran la salida.
- Riesgo de artefactos: la model card advierte de deriva hacia iluminacion calida, aplanado de cabeceros medicos y copia de colores de la paleta si el condicionamiento no es correcto; el prompt negativo recomendado mitiga pero no elimina estos fallos.
- Datos sinteticos: los resultados se evaluaron sobre clips generados en Blender y sobre un hospital retenido, no sobre video real de hospitales; la transferencia a grabaciones reales no esta documentada.
- Sesgo de iluminacion: el modelo esta sesgado a ~4500 K y acabados neutros por diseno; no reproduce variaciones de iluminacion calida o ambientes no clinicos.
- Licencia: Apache-2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero el usuario debe cumplir tambien la licencia del modelo base Wan2.1-VACE-1.3B.
- Sin datos de benchmarks de calidad ni de idiomas soportados; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa publica.
- La model card esta truncada en la seccion de previsualizacion de 4 pasos; el script completo esta en infer.py del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/DeepValueAI/med-vace-1.3b-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Paleta semantica: palette_16.json (en el repositorio del adaptador)
- Script de inferencia: infer.py (en el repositorio del adaptador)
- LoRA temporal de aceleracion citado: Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32 (referenciado en la model card)
