# muradil211/AetherSearch-SFT

## Resumen

AetherSearch-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario muradil211, orientado a construir un agente de busqueda compacto. El modelo aprende a decidir cuando y que consultar antes de responder, emitiendo trazas de razonamiento, peticiones de busqueda y respuestas finales dentro de un protocolo XML propio. No es un servicio de QA autocontenido: el runtime anfitrion debe ejecutar cada consulta y devolver la evidencia recuperada.

El modelo parte de una arquitectura transformer causal Qwen2 con 3.085.938.688 parametros en BF16 y una ventana de contexto de 32.768 posiciones (las secuencias de entrenamiento se limitaron a 4.096). Se entreno durante una unica epoca sobre 2.600 trayectorias completas de agente, con una mezcla de 600 ejemplos de respuesta directa, 1.025 de busqueda unica y 975 de busqueda multiple.

Su relevancia actual reside en que ofrece un punto de partida reproducible y ligero para experimentar con politicas de busqueda agente y generacion aumentada por recuperacion, con codigo de entrenamiento, checksum del dataset y pruebas de esquema publicados. Es un modelo unicamente en ingles y su licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 causal language model (transformer decoder-only) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones; entrenamiento limitado a 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (revision aa8e72537993ba99e69dfaafa59ed015b17504d1) |
| Etapa de entrenamiento | SFT de trayectoria completa, una epoca |
| Tamano del repositorio | 6,2 GB |
| Descargas / likes | 48 / 1 |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de la familia Qwen2, con atencion causal estandar y sin componentes MoE ni SSM. El ajuste no modifica la arquitectura del modelo base: se aplica un unico estadio de SFT sobre trayectorias completas de agente. El entrenamiento uso una epoca, learning rate 2e-6, scheduler coseno, precision BF16 con TF32, gradient checkpointing, padding dinamico, batch global efectivo de 24 y DeepSpeed ZeRO-3 sobre una topologia de tres workers (batch por dispositivo 1 y acumulacion de gradientes 8). El checkpoint final se exporta como `final_model/`.

La innovacion principal esta en el contrato de supervision y el protocolo de interaccion. Se enmascaran los tokens de sistema, usuario y pregunta, asi como los spans completos de informacion recuperada, de modo que la perdida solo se calcula sobre los spans de razonamiento, busqueda y respuesta del asistente, mas el token final de fin de turno. El modelo emite etiquetas think para razonar sobre lo que falta, etiquetas search con la consulta de recuperacion y etiquetas answer con la respuesta final; el runtime debe parsear la consulta, ejecutarla contra un backend de busqueda o RAG, insertar la evidencia como informacion y reanudar la generacion hasta que aparezca la respuesta. El dataset canonico `final_sft_2600.jsonl` tiene SHA-256 `5619896ccc30bfb9d39c2676ec058cb59a0295c31082645153318102da0a7ec8`.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat del modelo base.
- Razonamiento previo a la respuesta mediante etiquetas think.
- Decision autonoma de buscar o responder directamente, segun la mezcla de trayectorias de entrenamiento.
- Formulacion de consultas de busqueda enfocadas dentro de etiquetas search.
- Encadenamiento de busquedas multiples cuando la evidencia inicial es insuficiente.
- Generacion de respuestas fundamentadas en la evidencia recuperada dentro de etiquetas answer.
- Integracion con backends de recuperacion externos (el modelo no recupera por si mismo).
- Soporte de tool calling generico y de agentes multi-paso: no disponible como funcion nativa documentada; el unico mecanismo de accion documentado es el protocolo de busqueda XML.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio y modo thinking extendido: no disponibles.

## Casos de uso

- Asistente de busqueda documental interna: el modelo decide que consulta lanzar contra un indice corporativo, recibe los fragmentos como evidencia y redacta una respuesta citando lo recuperado. Su ventana de 32K permite mantener varias rondas de evidencia en contexto.
- Atencion al cliente con base de conocimiento: se conecta a un buscador sobre articulos de soporte; el modelo emite consultas acotadas y responde con la informacion devuelta, reduciendo respuestas inventadas al anclarse en evidencia.
- Investigacion web asistida: en un pipeline que ejecute las consultas contra un motor de busqueda, el modelo encadena varias busquedas para preguntas que requieren sintetizar fuentes distintas.
- Generacion de respuestas con trazabilidad: al conservar los spans de busqueda y evidencia en la salida, permite auditar que consultas se hicieron y sobre que pasajes se construyo la respuesta.
- Prototipado de agentes RAG en entornos con recursos limitados: sus 3B parametros permiten iterar en una sola GPU consumer antes de escalar a un modelo mayor con el mismo protocolo.
- Evaluacion de recuperadores: al fijar la politica de busqueda, sirve como componente controlado para medir como afecta la calidad del retriever a la respuesta final.
- Filtrado y enrutamiento de consultas: la rama de respuesta directa permite clasificar preguntas que no necesitan recuperacion, evitando llamadas innecesarias al backend de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 6,2 GB solo para pesos, mas memoria para KV cache y activaciones; con contexto largo la huella crece de forma apreciable.
- Cuantizacion a 8 bits: aproximadamente 3,1 GB de pesos; a 4 bits, en torno a 1,6 GB, aunque el autor no publica artefactos cuantizados.
- GPU recomendadas: A100 o H100 para entrenamiento y servicio de alta concurrencia; L40S o RTX 4090 para inferencia comoda en BF16.
- GPU consumer: cabe en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits, siempre que se genere el artefacto cuantizado.
- Despliegue: transformers con `device_map="auto"` es la via documentada; vLLM, TGI, llama.cpp y Ollama son compatibles en principio con el formato Qwen2, pero no estan validados en la model card.
- Latencia y throughput: no disponibles; dependen del backend de recuperacion, que domina la latencia en el bucle de busqueda.
- Entrenamiento de referencia: DeepSpeed ZeRO-3 sobre tres workers con batch por dispositivo 1 y acumulacion 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherSearch-SFT | 3,09B | 32K (entrenado a 4K) | Agente de busqueda con protocolo XML | no disponible | Hugging Face, 48 descargas |
| Qwen2.5-3B-Instruct | 3,09B | 32K | Chat general con tool calling | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Chat general, mayor capacidad | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,2B | 128K | Chat general multilingue | Llama 3.2 Community License | Hugging Face |

Frente a su modelo base, AetherSearch-SFT sacrifica generalidad y multilinguesimo a cambio de una politica de busqueda especializada y un formato de salida parseable. Frente a alternativas de mayor tamano, ofrece menor coste de despliegue pero tambien menor capacidad de razonamiento y una unica epoca de ajuste sobre 2.600 ejemplos, lo que limita su robustez fuera de la distribucion de entrenamiento.

## Limitaciones y advertencias

- Licencia no declarada: no hay base explicita para uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Dependencia total del runtime: sin un ejecutor que procese las consultas y devuelva evidencia, el modelo no puede completar el bucle y su utilidad se reduce a respuestas directas.
- Fragilidad del protocolo: alteraciones en el formato XML de las etiquetas de busqueda, informacion y respuesta pueden romper el parseo.
- Entrenamiento muy acotado: una epoca sobre 2.600 trayectorias reduce el riesgo de sobreajuste, pero limita la cobertura de dominios y estilos.
- Solo ingles: no se documenta soporte de otros idiomas y el modelo base no garantiza un comportamiento fiable fuera del ingles tras el ajuste.
- Riesgo de alucinacion: aunque el entrenamiento incentiva el anclaje en evidencia, el modelo puede responder directamente cuando deberia buscar o ignorar evidencia contradictoria.
- Sin benchmarks publicados: no hay medicion objetiva de calidad de recuperacion ni de exactitud de respuesta.
- Ventana efectiva de 4K en entrenamiento: aunque el contexto nativo es de 32K, el comportamiento mas alla de 4.096 tokens no esta validado.
- Ecosistema minimo: 48 descargas y 1 like indican poca validacion externa; no hay artefactos cuantizados ni integraciones de terceros documentadas.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del corpus de Qwen2.5-3B-Instruct y los del dataset de trayectorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muradil211/AetherSearch-SFT
- Dataset de SFT: https://huggingface.co/datasets/muradil211/AetherSearch_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del proyecto: https://github.com/Muradil-mamat-211/AetherSearch
- Codigo de entrenamiento: https://github.com/Muradil-mamat-211/AetherSearch/tree/main/sft
