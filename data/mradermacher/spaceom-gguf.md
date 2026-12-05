# mradermacher/SpaceOm-GGUF

## Resumen

SpaceOm es un modelo de lenguaje y vision (VLM) de 3.086 millones de parametros desarrollado por Remyx AI, disenado especificamente para razonamiento espacial cuantitativo. El modelo parte de la base de Qwen2.5-VL-3B-Instruct y se ha ajustado sobre el dataset SpaceThinker para tareas como estimacion de distancias, razonamiento espacial y computo en tiempo de inferencia (test-time compute) con modo de pensamiento explicito. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo.

La relevancia de SpaceOm radica en su especializacion: frente a los VLM genericos, incorpora capacidades de razonamiento espacial cuantitativo (estimar distancias, relaciones 3D, posiciones relativas) que son dificiles de obtener con modelos de proposito general del mismo tamano. Su modo de pensamiento (etiquetas think) y su enfoque en test-time compute lo orientan a tareas donde la precision geometrica importa mas que la fluidez conversacional.

Al tratarse de una cuantizacion GGUF, el modelo es desplegable con llama.cpp y compatible con entornos de inferencia local, lo que lo hace accesible para prototipado e investigacion sin necesidad de GPU de datacenter. La licencia heredada es qwen-research, con implicaciones importantes para uso comercial que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (license_name); apache-2.0 referenciada en metadatos, con license_link a Qwen2.5-VL-3B-Instruct |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

SpaceOm se construye sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. Sobre esa base, Remyx AI realiza un ajuste fino orientado a razonamiento espacial utilizando el dataset SpaceThinker, que aporta ejemplos de estimacion de distancias, relaciones espaciales y razonamiento cuantitativo sobre imagenes. El modelo incorpora un modo de pensamiento con etiquetas think que activa cadenas de razonamiento antes de la respuesta final, alineado con el paradigma de test-time compute.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset SpaceThinker ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal declarada es la especializacion en razonamiento espacial cuantitativo y el uso de computo adicional en inferencia para mejorar la precision en tareas geometricas.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes.
- Razonamiento espacial cuantitativo: estimacion de distancias, posiciones relativas y relaciones 3D.
- Modo de pensamiento (etiquetas think) para cadenas de razonamiento antes de responder.
- Test-time compute: el modelo puede beneficiarse de pasos de razonamiento adicionales.
- Comprension vision-lenguaje (VLM) heredada de Qwen2.5-VL-3B-Instruct.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmadas en la informacion disponible.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Estimacion de distancias en imagenes: el modelo puede analizar una fotografia y estimar distancias relativas entre objetos, util en robotica, conduccion asistida o analisis de escenas.
- Razonamiento espacial en entornos 3D: interpretacion de relaciones de posicion y orientacion a partir de capturas, aplicable a simulacion y videojuegos.
- Analisis de imagenes tecnicas: inspeccion de planos, diagramas o fotografias de obra donde la geometria es relevante.
- Asistencia en navegacion y localizacion: interpretacion de escenas visuales para tareas de orientacion o mapeo asistido.
- Investigacion en VLM: banco de pruebas para estudiar test-time compute y razonamiento espacial en modelos de 3B.
- Prototipado local con llama.cpp: despliegue en estaciones de trabajo con GPU de consumo para experimentacion rapida.
- Educacion y tutoria visual: explicacion de relaciones espaciales en material didactico con imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB. Anadir el mmproj (0,9-1,4 GB) para entrada visual y margen para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para mayor comodidad; A100/H100 no necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones Q4 y superiores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y entornos compatibles con GGUF; vLLM y TGI requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| SpaceOm (esta ficha) | ~3,09 B | no disponible | Razonamiento espacial cuantitativo | qwen-research | GGUF / safetensors |
| Qwen2.5-VL-3B-Instruct | ~3 B | no disponible | VLM generalista | qwen-research | safetensors |
| Otros VLM de ~3B | no disponible | no disponible | Vision-lenguaje general | variable | variable |

SpaceOm hereda la base de Qwen2.5-VL-3B-Instruct y anade especializacion en razonamiento espacial, por lo que frente a su modelo base gana en tareas geometricas a costa de un enfoque mas estrecho y limitado al ingles. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; revisar los terminos de Qwen2.5-VL-3B-Instruct antes de desplegar en produccion. Los metadatos mezclan apache-2.0 y qwen-research, lo que exige verificacion legal.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los VLM de 3B, especialmente en estimaciones numericas de distancia.
- Especializacion estrecha: puede rendir peor que un VLM generalista en tareas fuera del razonamiento espacial.
- Longitud de contexto no documentada en la informacion disponible.
- Las cuantizaciones de baja precision (Q2_K, Q3) degradan la calidad; se recomienda Q4_K_M o superior.
- El modo de pensamiento incrementa la latencia; valorar su coste en produccion.
- No se confirma soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/SpaceOm-GGUF
- Modelo base: https://huggingface.co/remyxai/SpaceOm
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/SpaceOm-i1-GGUF
- Dataset: https://huggingface.co/datasets/remyxai/SpaceThinker
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#SpaceOm-GGUF
- Licencia de referencia: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
