# ambitionmagician/drbrentallenjensen-soap-and-candles

## Resumen

drbrentallenjensen-soap-and-candles es un ajuste fino (fine-tune) por LoRA del modelo base HuggingFaceTB/SmolLM2-1.7B, publicado por el autor ambitionmagician bajo la linea "Deep Archives" de Radical Blueprinting Research. El modelo esta especializado en la fabricacion historica de jabones y velas a partir de textos de dominio publico: saponificacion, grasas y lejias, recuperacion de glicerina, perfumado y coloreado de jabones, moldes, mechas, velas por inmersion y sebo. Segun su model card, es el primer modelo de lenguaje publicado sobre esta materia concreta.

Tecnicamente es un transformer decoder-only de 1.711.376.384 parametros (1,7B) con ventana de contexto heredada de SmolLM2 (no especificada en la informacion disponible). Se distribuye unicamente como cuantizacion GGUF Q4_K_M de 1.055.608.896 bytes, lo que lo hace ejecutable en hardware de consumo. No emplea formato de chat: espera instrucciones en un formato plano de instruccion/respuesta.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de ajuste fino de bajo coste sobre un modelo pequeno para nichos documentales muy especificos, con evaluacion mediante un examen sellado de 50 preguntas y control de fuga de datos. No compite en capacidades generales, sino en recuperar y reproducir conocimiento practico historico con fidelidad terminologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 (1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-1.7B; no confirmada en la informacion) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (pesos); textos fuente en dominio publico |
| Formato de pesos | GGUF (soap-and-candles-Q4_K_M.gguf) |
| Tamano del artefacto | 1.055.608.896 bytes (~1,06 GB) |
| SHA-256 | 3d40ae7ece6a3b86bd0adb597ac0ea81bfcecaad4f0394ab0c9e102966cc955d |
| Metodo de ajuste | LoRA (r8, proyecciones q/v), fusionado y convertido |
| Formato de prompt | Instruccion/respuesta plano (no chat) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1,7B parametros. Sobre el se aplico un ajuste fino LoRA con rango 8 unicamente sobre las proyecciones de query y value de la atencion, posteriormente fusionado con los pesos base y convertido a GGUF Q4_K_M mediante el pipeline de publicacion del autor. No se documentan innovaciones arquitectonicas propias: la contribucion esta en el dataset y el protocolo de evaluacion, no en la arquitectura.

El entrenamiento se realizo sobre un paquete de 744 pares pregunta-respuesta de entrenamiento y 132 de validacion, extraidos con un pipeline denominado QA Miner a partir de tres obras en dominio publico: *Modern Soaps, Candles and Glycerin* de Lamborn, *Chemistry Applied to the Manufacture of Soap and Candles* de Morfit y *Soap Making Manual* de Thomssen. El paquete paso una auditoria de fuga contra el examen sellado con solapamiento cero. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares instruccion-respuesta.

## Capacidades

- Generacion de texto especializada en tecnologia historica de fabricacion de jabon y velas.
- Recuperacion de procedimientos concretos: saponificacion, tratamiento de grasas y lejias, recuperacion de glicerina.
- Formulacion y practica de fabrica: recetas, proporciones y metodos de produccion segun las fuentes.
- Perfumado y coloreado de jabones, uso de moldes y tecnicas de moldeado.
- Fabricacion de velas: mechas, inmersion, sebo y materiales.
- Respuesta en formato instruccion/respuesta plano, sin soporte de chat multi-turno nativo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Consulta de referencia para artesanos: el modelo responde preguntas sobre proporciones de lejia y grasas citando la practica de las fuentes, util como asistente de consulta para jaboneros que trabajan con metodos tradicionales.
- Reconstruccion de procedimientos historicos: investigadores de historia de la tecnica pueden interrogar al modelo sobre terminologia y pasos descritos en Lamborn, Morfit y Thomssen sin releer los volumenes completos.
- Material didactico para talleres: generar explicaciones y fichas de procedimiento sobre saponificacion o inmersion de velas a partir de las respuestas del modelo, con revision humana posterior.
- Base para un asistente local sin conexion: al pesar ~1,06 GB en Q4_K_M, puede desplegarse en un portatil o en una Raspberry Pi con recursos suficientes y funcionar como referencia offline en un taller.
- Punto de partida para nuevos ajustes de nicho: su receta (LoRA r8 sobre q/v + examen sellado) sirve de plantilla reproducible para especializar SmolLM2 en otros corpus documentales pequenos.
- Demostracion de evaluacion con control de fuga: el protocolo de examen sellado y la auditoria de solapamiento son un ejemplo metodologico para proyectos de fine-tune de bajo presupuesto.

## Benchmarks y rendimiento

Examen sellado propio del autor: 50 preguntas retenidas, metrica token-set F1. Se puntua primero el modelo base y despues cada checkpoint candidato.

| Modelo | Token-set F1 |
|---|---|
| SmolLM2-1.7B (base) | 0.2494 |
| ckpt-200 | 0.3481 |
| ckpt-225 | 0.3424 |
| ckpt-250 (este modelo) | 0.3530 |
| ckpt-275 | 0.3496 |
| ckpt-300 | 0.3511 |

El umbral fijado por el autor era base + 0,05 (0,2994), con la condicion adicional de que ningun libro fuente puntuara por debajo del base. El modelo supera ambos criterios. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con Q4_K_M, mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien valido en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con memoria compartida).
- Despliegue: llama.cpp, Ollama (modelo publicado como ambitionmagician/drbrentallenjensen-soap-and-candles), y runtimes compatibles con GGUF. vLLM y TGI requeririan pesos en safetensors, no publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera generacion en tiempo real en CPU moderna y muy rapida en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-soap-and-candles | 1,7B | no disponible | Jabon y velas historicos | Apache 2.0 | GGUF + Ollama |
| SmolLM2-1.7B (base) | 1,7B | no disponible | Proposito general | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 360M | no disponible | Proposito general | Apache 2.0 | safetensors, GGUF |

La comparacion relevante es contra su propio modelo base: el ajuste mejora el F1 en el examen sellado de 0,2494 a 0,3530, a costa de perder generalidad y de no publicarse en safetensors. Frente a SmolLM2-360M, este modelo ofrece mas capacidad pero mayor huella. No se conocen otros modelos publicos especializados en jabon y velas con los que comparar directamente.

## Limitaciones y advertencias

- Sesgos: el corpus son tres tratados historicós de los siglos XIX y principios del XX; el modelo reproduce terminologia, supuestos y practicas de esa epoca, incluidos posibles sesgos culturales o de genero propios de las fuentes.
- Riesgo de alucinacion: con solo 744 pares de entrenamiento, es probable que genere procedimientos plausibles pero no respaldados por las fuentes, especialmente fuera del dominio. No debe usarse como unica referencia para manipulacion de lejia o sustancias quimicas.
- Contexto e idioma: solo ingles y sin datos de longitud de contexto confirmados; no soporta conversacion multi-turno nativa (formato instruccion/respuesta plano).
- Licencia: los pesos son Apache 2.0 y los textos fuente dominio publico, pero la compilacion, el paquete de entrenamiento y el propio entrenamiento estan declarados como (c) del autor; conviene revisar los terminos antes de un uso comercial del dataset.
- Produccion: no hay pesos en safetensors, por lo que no es desplegable directamente en vLLM o TGI; solo GGUF. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa.
- Seguridad quimica: el contenido trata manipulacion de lejia y grasas; cualquier uso practico requiere supervision de un profesional y verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-soap-and-candles
- Ollama: ambitionmagician/drbrentallenjensen-soap-and-candles (referencia en la model card)
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
