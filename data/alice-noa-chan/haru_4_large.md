# alice-noa-chan/haru_4_large

## Resumen

Haru v4 Large es un modelo de lenguaje causal de tipo decoder-only, denso, desarrollado por alice-noa-chan y publicado en Hugging Face con licencia MIT. Con 98.761.216 parametros entrenables, 14 capas de decoder, una anchura oculta de 768 y un vocabulario de 16.384 tokens, esta especializado en la continuacion de cuentos cortos en coreano. No dispone de ajuste por instrucciones ni de formato de chat: la entrada esperada es la frase inicial de una historia.

El modelo forma parte de la familia Haru v4, que incluye variantes base, Large, Student y Reasoning. La version Large se entrenó durante tres pasadas sobre un subconjunto depurado de cuentos coreanos derivado de `psymon/Tiny-Ko-Stories`, y segun la model card obtuvo la menor perdida de prediccion de cuentos dentro de la comparativa v4. Su contexto configurado es de 2.048 tokens, aunque la ventana maxima utilizada durante el entrenamiento fue de 256 objetivos, por lo que las longitudes superiores no han sido validadas.

Su relevancia actual es limitada pero concreta: es un modelo pequeno ( aproximadamente 99 millones de parametros, repo de 0,4 GB ) orientado a generacion creativa en coreano, con pesos en safetensors float32, codigo personalizado y una evaluacion interna de perplejidad de 6,12 sobre 9.078 historias de validacion no usadas para seleccionar el checkpoint. Resulta util como caso de estudio de entrenamiento reproducible en un idioma de recursos medios y como base para experimentos de generacion de historias, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (causal LM) con RoPE parcial, normalizacion de query y key, puertas de cabeza de atencion, SwiGLU y embeddings atados |
| Parametros totales | 98.761.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 configurados; ventana maxima de entrenamiento de 256 objetivos |
| Tipos de cuantizacion | no disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT (codigo y pesos); el dataset de origen mantiene CC BY 4.0 |
| Formato de pesos | safetensors (float32) |

Datos adicionales de arquitectura recogidos en la model card:

| Propiedad | Valor |
|---|---|
| Capas de decoder | 14 |
| Anchura oculta | 768 |
| Cabezas de query / key-value | 12 / 4 |
| Anchura feed-forward | 1.984 |
| Vocabulario | 16.384 |
| Actualizaciones seleccionadas / totales | 61.968 / 61.968 |
| Objetivos de prediccion hasta la actualizacion seleccionada | 404.460.612 |
| Tamano de batch de entrenamiento | 64 ventanas |
| ID de padding / EOS | 0 / 1 |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 14 capas con atencion multi-cabeza agrupada (12 cabezas de query y 4 de key-value), anchura oculta de 768 y anchura feed-forward de 1.984 con activacion SwiGLU. Incorpora posiciones rotatorias parciales, normalizacion de query y key, puertas de cabeza de atencion y embeddings atados entre entrada y salida. La model card no describe innovaciones de decodificacion especulativa, atencion lineal ni arquitecturas hibridas; se trata de un transformer causal convencional con modificaciones de atencion.

El entrenamiento se realizo en BF16 combinando los optimizadores Muon y AdamW, con 620 actualizaciones de calentamiento seguidas de decaimiento coseno. El proceso parte del modelo padre (Haru v4), que completo una pasada sobre los mismos cuentos coreanos; sobre ese padre se anadio una puerta de canal de rango seis en la ultima capa de atencion, se reiniciaron los optimizadores y se entrenaron todos los pesos durante dos pasadas adicionales. La tabla de la model card contabiliza actualizaciones y objetivos desde ese reinicio, mientras que el checkpoint seleccionado acumula 606.690.916 objetivos de prediccion entre ambas ejecuciones, incluyendo historias repetidas. Los datos proceden de un split de cuentos coreanos depurado de `psymon/Tiny-Ko-Stories` (CC BY 4.0), con eliminacion de duplicados y registros marcados, separacion de historias de validacion y codificacion de cada documento en ventanas independientes. No se menciona uso de RLHF, DPO ni preferencias humanas.

## Capacidades

- Continuacion de cuentos cortos en coreano a partir de una frase inicial, sin formato de chat ni ajuste por instrucciones.
- Generacion de texto autoregresiva con control de muestreo (temperatura y top-p configurables en el ejemplo oficial).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso en el modelo base; la model card remite a la variante `haru_4_reasoning` para un modulo experimental de razonamiento con cinco niveles de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`) que ejecutan 0, 1, 2, 4 y 8 pasadas extra, respectivamente.
- Capacidad multilingue limitada al coreano segun el campo `language` del repositorio.
- Capacidades de vision, audio o codigo no estan documentadas.
- El tokenizador propio del modelo debe usarse obligatoriamente; el padding es el ID 0 y el EOS el ID 1.

## Casos de uso

- Generacion de cuentos infantiles en coreano: el modelo esta entrenado especificamente sobre cuentos y acepta una frase inicial para continuar la historia, por lo que encaja en herramientas de creacion de relatos breves con post-edicion humana.
- Prototipado de sistemas de storytelling interactivo: al ser un modelo causal sin ajuste de instrucciones, puede emplearse como generador de continuaciones dentro de flujos donde el usuario elige ramas y el modelo completa cada segmento.
- Experimentacion academica con modelos de ~100M de parametros: por su tamano y su documentacion de entrenamiento (Muon, AdamW, decaimiento coseno, datos filtrados), sirve como referencia reproducible para estudiar tecnicas de preentrenamiento en idiomas de recursos medios.
- Evaluacion de tecnicas de inferencia y cuantizacion: al estar en float32 safetensors y ejecutarse con `transformers`, es util como banco de pruebas para comparar cuantizaciones en un modelo pequeno antes de escalar a modelos mayores.
- Filtrado y depuracion de datasets de historias: la perplejidad del modelo sobre textos coreanos puede usarse como puntuacion auxiliar para detectar o priorizar historias en etapas de preparacion de datos.
- Educacion y demostraciones de transformer causal: la arquitectura (RoPE parcial, GQA, SwiGLU, embeddings atados) permite ilustrar componentes modernos de transformers en un modelo que cabe en una GPU de consumo.
- Generacion asistida de prompts de escritura: dada una primera linea en coreano, el modelo puede producir varias continuaciones candidatas para que un autor seleccione y edite, usando el muestreo con temperatura 0,8 y top-p 0,92 del ejemplo oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos de evaluacion son internos:

| Metrica | Valor | Conjunto |
|---|---|---|
| NLL medio por objetivo no padding | 1,8116 nats | 9.078 historias de validacion no usadas en la seleccion del checkpoint |
| Perplejidad | 6,12 | 9.078 historias de validacion no usadas en la seleccion del checkpoint |
| Diagnostico interno de pares de preguntas | 2 de 48 pares correctos | Diagnostico interno; en 46 pares el modelo eligio la misma respuesta en ambas variantes |

La model card advierte que las puntuaciones por token dependen del vocabulario y no son comparables directamente entre modelos con tokenizadores distintos, y que estos controles de desarrollo no demuestran razonamiento general, creatividad ni rendimiento en benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4 GB para pesos (98,7M de parametros a 4 bytes), mas activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU de consumo.
- En cuantizacion de 16 bits la huella de pesos seria de unos 0,2 GB, pero no se publican checkpoints cuantizados oficiales ni formatos GGUF.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3060, RTX 4090) deberia ser suficiente; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, con margen amplio; el limite practico lo marca el contexto (2.048 tokens configurados).
- Opciones de despliegue: la via documentada es `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`, y una CLI propia en GitHub (`python -m haru.hub_inference`) que descarga y verifica checksums. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica comparacion interna mencionada es la de la propia familia Haru v4 (base, Large, Student y Reasoning), donde la variante Large se presenta como la de menor perdida de prediccion de cuentos en la comparativa v4, aunque no se ofrecen cifras de las otras variantes en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru v4 Large | 98.761.216 | 2.048 (entrenado con ventanas de 256 objetivos) | Perplejidad 6,12 en validacion interna | MIT | Hugging Face (`alice-noa-chan/haru_4_large`) |
| Haru v4 (base) | no disponible | no disponible | no disponible | MIT (segun repositorio de la familia) | Hugging Face |
| Haru v4 Student | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Haru v4 Reasoning | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede inventar detalles, contradecir hechos anteriores y repetir texto.
- Seguridad de contenido: puede producir material inapropiado; se recomienda revisar las salidas antes de compartirlas con ninos. El filtrado del dataset no garantiza seguridad ni privacidad.
- Razonamiento limitado: en un diagnostico interno acerto 2 de 48 pares de preguntas y eligio la misma respuesta en 46 pares, por lo que no debe asumirse capacidad de razonamiento factual.
- Contexto no validado: la ventana maxima de entrenamiento fue de 256 objetivos, mientras que el contexto configurado es de 2.048 tokens; las longitudes superiores a las usadas en entrenamiento no han sido probadas.
- Idioma: solo coreano. No hay soporte documentado de otros idiomas, y las puntuaciones de perplejidad no son comparables con modelos de vocabulario distinto.
- Formato de uso: no hay ajuste por instrucciones ni de chat; alimentarlo con prompts conversacionales no es el uso previsto.
- Codigo personalizado: la model card exige revisar los archivos Python incluidos antes de habilitar `trust_remote_code`, lo que implica evaluar el codigo por seguridad antes de ejecutarlo.
- Licencia: pesos y codigo bajo MIT, con permiso de uso comercial, pero el dataset de origen `psymon/Tiny-Ko-Stories` mantiene su propia licencia CC BY 4.0, que debe respetarse en la medida en que afecte al uso de los datos derivados.
- Madurez: repositorio publicado el 25 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante base Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Variante Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Variante Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Coleccion de la familia Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documentacion de comparativa de prompts del modulo de razonamiento: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset de origen: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
