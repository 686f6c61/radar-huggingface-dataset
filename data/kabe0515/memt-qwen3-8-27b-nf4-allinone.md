# kabe0515/memt-Qwen3.8-27b-nf4-allinone

## Resumen

MemT-Qwen3.8-27b-nf4-allinone es un paquete de inferencia "todo en uno" publicado por el usuario kabe0515 que combina el modelo base Qwen3.8-27B de Alibaba Cloud (27 000 millones de parametros, licencia Apache 2.0) con un mecanismo de memoria episodica externa denominado MemT (generacion v2, release 2.0). El modelo base permanece congelado y se carga cuantizado en NF4; sobre el se anaden 16 bloques de memoria (uno por cada capa de atencion completa del backbone de 64 capas) que suman 41,7 millones de parametros entrenables. El repositorio incluye los pesos del modelo base, los pesos y el codigo de MemT, y los scripts de arranque, de modo que no es necesario descargar nada adicional.

El problema que aborda es la persistencia de informacion factual a traves de turnos de conversacion: MemT permite escribir hechos en un estado de memoria (commit) y responder preguntas usando unicamente ese estado, incluso despues de descartar el contexto original. El estado de memoria completo ocupa solo 16,8 MB, lo que lo hace atractivo para escenarios de agentes con memoria de largo plazo donde no se quiere arrastrar una ventana de contexto gigante.

La relevancia actual radica en su enfoque: en lugar de ampliar la ventana de contexto, MemT genera dinamicamente una suerte de LoRA aditivo a partir del contexto mediante una regla de escritura delta con borrado, entrenada con destilacion de atencion desde el propio modelo con contexto presente. El checkpoint publicado (step 1500) alcanza un 81,5 % de acierto en un conjunto de desarrollo sintetico de 200 episodios, con un 97,8 % en el subconjunto de sobrescritura de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (48 capas linear/DeltaNet + 16 capas full-attention) con bloques de memoria MemTv2 anadidos sobre las capas de atencion completa |
| Parametros totales | 27 000 millones (modelo base) + 41,7 millones (bloques MemT entrenables) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 para el backbone (verificado); el paquete se distribuye en safetensors |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,9 GB); existe version ligera de solo pesos MemT de 167 MB |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de 64 capas: 48 capas lineales (DeltaNet) y 16 capas de atencion completa (capas 3, 7, ..., 63). Sobre cada una de esas 16 capas de atencion completa se inserta un bloque MemTv2; las capas lineales no se tocan. La escritura en memoria (commit) aplica, por token y por cabeza KV, una actualizacion con regla delta y borrado: S ← α·S + η · k ⊗ (v − β·(kᵀS)), donde k y v se obtienen de las proyecciones nativas mas adaptadores LoRA (Δk_LoRA, Δv_LoRA) y η, β, α son puertas aprendidas por cabeza leidas del estado oculto. Cada escritura es una acumulacion de rango 1, de modo que el estado funciona como un LoRA generado dinamicamente en inferencia, con un paso de borrado del que carece un LoRA estatico. La lectura es r = Sᵀq, con q anclada pre-RoPE a las q/k/v del backbone congelado, y se mezcla en la salida de atencion nativa mediante una puerta convexa aprendida justo antes de o_proj.

El entrenamiento del checkpoint publicado (step 1500) usa exclusivamente una perdida MVP de tres terminos: perdida de lenguaje sobre la respuesta (con los tokens de valor ponderados al alza), destilacion de atencion desde un profesor "0c" que es el propio modelo con el contexto presente (λ = 1,0) y BCE sobre la puerta de escritura (λ = 0,5). El backbone permanece congelado en NF4 y solo se entrenan los 41,7 M de parametros de los bloques. Se emplearon 1500 pasos, learning rate 1e-4 con decaimiento coseno, AdamW de 8 bits y semilla 1234, sobre episodios sinteticos. Experimentos posteriores con perdidas contrastivas InfoNCE y de separacion de claves no forman parte de la version 2.0 publicada. El decaimiento de estado α (sesgo inicial 4,0, σ ≈ 0,982) medido en step 1500 sobre los turnos de commit de los 200 episodios de desarrollo da una media global de 0,9955.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone Qwen3.8-27B.
- Memoria episodica persistente: escritura de hechos en un estado de 16,8 MB y consulta posterior sin el contexto original.
- Sobrescritura de hechos: cuando un hecho nuevo reemplaza a uno anterior, el modelo resuelve correctamente en el 97,8 % de los casos del subconjunto de desarrollo.
- Rechazo de preguntas no relacionadas con lo memorizado: 100 % en el subconjunto "unrelated" del dev-200.
- Capacidad de declinar cuando no se ha dado ningun hecho (80 % en el subconjunto "empty").
- Soporte bilingue japones/ingles en el formato de episodios sinteticos del generador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales con memoria de usuario: el modelo puede escribir preferencias y datos personales en el estado MemT y recuperarlos en sesiones posteriores sin mantener el historial completo en contexto, gracias al estado de 16,8 MB.
- Agentes de atencion al cliente: registrar datos de la incidencia (producto, numero de pedido, estado) durante la conversacion y responder consultas de seguimiento usando solo el estado, reduciendo el coste de tokens de contexto.
- Sistemas de gestion de hechos actualizables: el subconjunto de sobrescritura (97,8 %) lo hace adecuado para escenarios donde el usuario corrige informacion previa (por ejemplo, cambio de direccion o de preferencia) y el modelo debe priorizar el dato mas reciente.
- Prototipos de investigacion en memoria externa para LLM: el paquete incluye codigo y pesos, lo que permite reproducir el protocolo de evaluacion (commit de turnos, eliminacion del contexto, generacion greedy) y experimentar con la regla de escritura delta.
- Filtrado de preguntas fuera de dominio: la tasa del 100 % en el subconjunto "unrelated" permite usar el modelo como verificador de si una consulta es respondible con la memoria disponible antes de derivar a otro sistema.
- Despliegue en una unica GPU de 32 GB: al cargar el backbone en NF4, el paquete completo cabe en una GPU de gama profesional o de consumo alta (32 GB verificados), lo que facilita entornos de laboratorio y demos locales.
- Evaluacion comparativa de mecanismos de memoria: util como linea base frente a enfoques de ventana de contexto larga o RAG, dado que el estado es pequeno y el protocolo de evaluacion esta documentado.

## Benchmarks y rendimiento

Resultados sobre dev-200 (episodios sinteticos no vistos en entrenamiento; commit de todos los turnos, eliminacion del contexto, generacion greedy, juez fijo con conciencia de fronteras):

| Split | Acierto |
|---|---|
| Overall | 163/200 = 81,5 % |
| Basic | 46/60 = 76,7 % |
| Overwrite | 44/45 = 97,8 % |
| Mixed | 27/45 = 60,0 % |
| Unrelated (debe declinar) | 30/30 = 100 % |
| Empty (sin hecho dado) | 16/20 = 80,0 % |

Puntos de referencia citados por el autor: el diseno previo de 4 capas obtenia 25,5 % en el mismo dev-200; el modelo base con el contexto presente alcanza 94,5 % (condicion distinta y mas facil). En el conjunto de comprobacion de 20 episodios, el estudiante obtiene 16/20 frente a 17/20 del profesor 0c.

Contabilidad del commit a nivel de protocolo: 127 de los 200 episodios son elegibles para commit (basic 51, overwrite 36, mixed 40), con una precision de 100/127 = 78,7 % (basic 78,4 %, overwrite 97,2 %, mixed 62,5 %). La actividad de la puerta η y la norma ‖ΔS‖_F se reportan solo como diagnostico, no como criterio de conteo; el umbral fijo η ≥ 0,5 usado en una version anterior de la contabilidad seleccionaba 0/200 episodios en datos de retencion porque la mediana de η en desarrollo es aproximadamente 0,34.

## Requisitos de hardware

- VRAM: 32 GB verificados por el autor, con el backbone cargado en NF4.
- GPU recomendadas: no se especifican modelos concretos; una GPU con 32 GB de VRAM es el minimo documentado (por ejemplo, A100 de 40 GB, RTX 5090 o equivalentes; no confirmado por el autor).
- Cabe en GPU de consumo de gama alta con 32 GB o mas; no se documenta su funcionamiento en GPUs de 24 GB o menos.
- Software: Python 3.11 o superior, dependencias en requirements.txt, scripts run.sh y run_memt.py incluidos en el repositorio.
- Opciones de despliegue: el paquete incluye su propio launcher; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemT-Qwen3.8-27b-nf4-allinone | 27 000 M + 41,7 M | no disponible | Si, estado de 16,8 MB | Apache 2.0 | Hugging Face (kabe0515) |
| Qwen3.8-27B (base) | 27 000 M | no disponible | No | Apache 2.0 | Hugging Face (Qwen) |
| MemT ligero (memt-qwen38-27b-nf4) | 41,7 M (solo bloques) | no disponible | Si, estado de 16,8 MB | Apache 2.0 | Hugging Face (kabe0515) |

No se dispone de datos de benchmarks comparables con otras familias de modelos en la informacion proporcionada; la comparacion con el modelo base se limita a las cifras citadas por el autor (94,5 % con contexto presente frente a 81,5 % del estudiante sin contexto).

## Limitaciones y advertencias

- El modo de fallo principal es "mixed" (60,0 %): cuando un episodio contiene varios hechos, el modelo a veces responde con otro hecho del mismo episodio. El diagnostico indica que el contenido escrito sobrevive en el estado (coseno de retencion ≈ 0,87 incluso en fallos) y que el cuello de botella esta en el direccionamiento en lectura, no en el almacenamiento.
- Con ningun hecho comprometido ("empty"), el modelo responde en lugar de declinar en un 20 % de los casos.
- La evaluacion se limita a episodios sinteticos en el formato del generador (plantillas de mascotas y hechos en japones e ingles); no se reclama generalizacion en dominio abierto.
- Idiomas: solo japones e ingles documentados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero el fallo "empty" indica que el modelo puede generar respuestas sin base memorizada.
- La contabilidad de la puerta de escritura en versiones anteriores tenia un fallo de calibracion documentado por el autor; conviene leer las cifras junto con la seccion de contabilidad del commit.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; el modelo base es obra de Alibaba Cloud y se redistribuye bajo la misma licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabe0515/memt-Qwen3.8-27b-nf4-allinone
- Version ligera (solo pesos MemT, 167 MB): https://huggingface.co/kabe0515/memt-qwen38-27b-nf4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
