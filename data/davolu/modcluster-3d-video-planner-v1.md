# davolu/modcluster-3d-video-planner-v1

## Resumen

ModCluster 3D Video Scene Planner v1 (Modelet #1) es un modelo especializado de davolu, obtenido por ajuste fino completo (bf16) de Qwen/Qwen2.5-0.5B-Instruct. Su tarea es convertir indicaciones de texto breves o de varios pasos en planes JSON estructurados con el esquema VideoSpec 3.0.0, pensados para alimentar la generacion de video 3D 100 % offline en el navegador (3D Video Studio de modcluster.com).

Con 494 millones de parametros, la arquitectura es la de un transformer decoder-only Qwen2, con la configuracion de Qwen2.5-0.5B-Instruct (la longitud exacta de contexto no se detalla en la informacion disponible). Se distribuye en safetensors y en dos cuantizaciones GGUF (q4_k_m de 397,8 MB y q8_0 de 531,1 MB) para ejecucion en CPU local y via WebAssembly.

Su relevancia practica esta acotada: no es un modelo generalista, sino un planificador de escenas fiable en un dominio cerrado. Los resultados publicados por el autor muestran un 95,7 % de salidas JSON validas y conformes al esquema en un conjunto de validacion de 69 indicaciones, y un 93,3 % de validez de esquema en 15 indicaciones nuevas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q4_k_m y q8_0; pesos nativos en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Punto de partida: Qwen/Qwen2.5-0.5B-Instruct, con ajuste fino completo en bf16 (no adaptadores LoRA). El entrenamiento empleo 700 ejemplos de planificacion de escenas 3D validados contra esquema y con licencia abierta (631 para entrenamiento y 69 de evaluacion estratificada, con 5 categorias, 5 entornos, 5 tipos de clima y 3 estilos de indicacion). Hiperparametros: 8 epocas, optimizador AdamW, planificacion de learning rate coseno, lr=5e-5, tamano de lote efectivo 16 y funcion de perdida enmascarada sobre los tokens de la indicacion. Todo el entrenamiento se ejecuto en una NVIDIA H100 en 89,7 segundos.

No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. La innovacion principal es la especializacion del formato de salida: el modelo funciona con la plantilla de chat de Qwen (etiquetas im_start/im_end) y responde con objetos JSON de VideoSpec 3.0.0 que referencian activos 3D con licencias abiertas (CC0/MIT).

## Capacidades

- Generacion de planes JSON conforme al esquema VideoSpec 3.0.0 a partir de indicaciones de texto.
- Interpretacion de indicaciones casuales y de varios pasos (multi-step).
- Control de atributos de escena: color (fidelidad del 100 % en el conjunto de validacion), entorno, clima y estilo de indicacion.
- Referencia a activos 3D con licencias abiertas (CC0/MIT) en las especificaciones generadas.
- Conversacion mediante la plantilla de chat de Qwen (etiquetas im_start/im_end); el modelo se declara conversacional.
- Ejecucion 100 % offline, incluso en navegador mediante WebAssembly con el GGUF q4_k_m y almacenamiento local via Cache API.
- Compatible con endpoints inferencia estandar.
- No hay soporte documentado de tool calling, agentes generales, vision, audio ni razonamiento matematico generalista.

## Casos de uso

- Generacion de video 3D en navegador sin conexion: el modelo traduce una frase como "un coche deportivo rojo derrapa por una ciudad de neon lluviosa de noche" a un plan JSON que el reproductor WebAssembly puede interpretar directamente; el GGUF q4_k_m (397,8 MB) cabe en el cache local del navegador.
- Herramienta interna de storyboarding: un editor introduce descripciones breves de escenas y obtiene especificaciones estructuradas reutilizables en su propio motor de render 3D, evitando redactar JSON a mano.
- Pipelines de previsualizacion en produccion audiovisual: integracion del modelo via endpoint HTTP para convertir guiones textuales en planes de escena y validar el esquema antes de encargar activos 3D con licencia abierta.
- Filtro de calidad en catalogos de activos: el modelo decide que activos CC0/MIT (entorno, clima, objetos) encajan con una indicacion, y la salida estructurada permite comprobar automaticamente la conformidad de licencias.
- Prototipado educativo y demos: al ejecutarse en CPU con 397,8-531,1 MB y ser Apache-2.0, sirve para talleres y demos en portatiles sin GPU sobre planificacion de escenas y salida estructurada.
- Pruebas de prototipos de agentes de diseno: motor de especificaciones para un flujo multi-paso que descompone una secuencia de escenas y produce un JSON por paso, validado contra esquema en cada iteracion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Conjunto | Indicaciones | JSON valido | Esquema valido | Conformidad de licencia abierta | Consistencia estricta con la indicacion |
|---|---|---|---|---|---|
| Validacion reservada | 69 | 66/69 (95,7 %) | 66/69 (95,7 %) | 66/69 (95,7 %) | 57/66 (86,4 %), fidelidad de color del 100 % |
| Indicaciones nuevas no vistas | 15 | 15/15 (100,0 %) | 14/15 (93,3 %) | 14/15 (93,3 %) | 10/15 (66,7 %), 11/11 colores principales conservados |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el safetensors en bf16 ocupa 988,1 MB, por lo que la inferencia completa requiere alrededor de 1-1,5 GB de memoria (pesos mas cache KV); q8_0 necesita unos 531,1 MB y q4_k_m unos 397,8 MB de memoria.
- GPU recomendadas: no hay requisitos publicados; el autor destaca ejecucion en CPU nativa y en navegador via WebAssembly, por lo que GPU dedicada no es necesaria.
- Cabe en GPU de consumo: si, en cualquier GPU con 1-2 GB de memoria libre (por ejemplo, GTX 1650, RTX 3050, integradas con memoria compartida); tambien en CPU.
- Opciones de despliegue: llama.cpp/WebAssembly para los GGUF, y runtimes compatibles con safetensors (transformers, vLLM o TGI si se desea servir el modelo en bf16), ademas de endpoints compatibles.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo duro 89,7 segundos en una H100, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModCluster 3D Video Scene Planner v1 | 494 M | No disponible | 95,7 % JSON y esquema validos en validacion (69 indicaciones) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M (aprox., familia 0.5B) | No disponible en la informacion proporcionada | Generalista; no especializado en VideoSpec 3.0.0 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | No disponible | No disponible | Generalista | No disponible | Hugging Face |
| SmolLM2-360M-Instruct | No disponible | No disponible | Generalista | No disponible | Hugging Face |

La ventaja del modelo de davolu es el cumplimiento de esquema JSON en su dominio; frente a los modelos generalistas de tamano similar, la comparacion directa de calidad solo es posible en la tarea de planificacion de escenas, donde el autor publica metricas. En el resto de tareas generales no hay datos.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; no hay garantia de funcionamiento en castellano ni en otros idiomas.
- Entrenado con solo 700 ejemplos; la generalizacion fuera de su dominio (5 categorias, 5 entornos, 5 climas) es limitada. En indicaciones nuevas no vistas la consistencia estricta cae al 66,7 %.
- Riesgo de alucinacion de activos 3D o campos no previstos por VideoSpec 3.0.0; conviene validar siempre la salida contra el esquema (entre el 4,3 % y el 6,7 % de las indicaciones evaluadas fallaron en JSON o esquema).
- Limitaciones de contexto no documentadas en la informacion disponible; indicaciones largas o multi-escena complejas pueden degradar la salida.
- Licencia Apache-2.0, permisiva para uso comercial, pero los activos 3D referenciados deben ser CC0/MIT; un plan que cite un activo no abierto incumple los terminos esperados.
- Al ser un ajuste fino de Qwen2.5-0.5B, hereda los sesgos y el conocimiento linguistico del modelo base; no es adecuado como modelo conversacional general.
- En produccion, conviene servir con validator de esquema estricto y reintento ante JSON invalido, porque la tasa de fallo no es cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-3d-video-planner-v1
- Studio referenciado en la model card: https://modcluster.com/dashboard/3d-video-studio
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
