# navthings/lilstory

## Resumen

lilstory es un modelo de lenguaje de 8,29 millones de parametros desarrollado por el usuario navthings, entrenado desde cero sobre el dataset TinyStories de Ronen Eldan. Se trata de un modelo de estilo Llama, extremadamente pequeno, cuyo objetivo no es competir con modelos de produccion sino servir como objeto de estudio para investigar el efecto del tamano del corpus en el rendimiento de un LLM, tal y como documenta el autor en su articulo publicado en Zenodo.

El modelo genera cuentos cortos y simples en ingles que, segun la propia model card, "mayormente tienen sentido y luego se desvian un poco". Su relevancia es fundamentalmente academica y educativa: permite experimentar con el ciclo completo de entrenamiento, cuantizacion y despliegue de un transformer en hardware de consumo, en concreto un MacBook, con un coste computacional minimo.

La arquitectura es un transformer decoder-only de 4 capas, dimension oculta de 256 y 4 cabezas de atencion, con un tokenizador BPE propio de 8000 tokens. El repositorio ocupa 0,1 GB e incluye pesos en safetensors y en formato GGUF, ademas de un playground web para probarlo en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 8.292.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes no especificadas) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama con 4 capas, anchura de 256 dimensiones y 4 cabezas de atencion. El tokenizador es un BPE de 8000 tokens entrenado por el propio autor. No se especifican en la informacion disponible detalles como la funcion de activacion, el uso de RoPE, normalizacion RMSNorm ni la longitud de contexto nativa.

El entrenamiento se realizo desde cero sobre el dataset TinyStories, un corpus de cuentos infantiles sinteticos disenado para estudiar el aprendizaje linguistico en modelos pequenos. El autor indica que entreno en un MacBook con el optimizador AdamW, tasa de aprendizaje 1e-3 y tamano de batch 32. No se documenta el numero total de tokens vistos, la composicion exacta del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado posterior. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo corto en ingles, orientado a cuentos infantiles simples.
- Generacion de texto autoregresiva basica con coherencia limitada a unas pocas frases.
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Razonamiento matematico o generacion de codigo: no documentadas y poco probables dado el corpus de entrenamiento.

## Casos de uso

- Investigacion sobre corpus y escalado: el modelo sirve como punto de partida reproducible para estudiar como varia el rendimiento con el tamano del dataset, que es precisamente el objeto del paper del autor.
- Docencia y divulgacion: permite mostrar en clase el ciclo completo de entrenamiento, tokenizacion y generacion de un LLM sin necesidad de infraestructura GPU.
- Pruebas de pipelines de inferencia: al ser un GGUF de pocos megabytes, es util para validar integraciones con llama.cpp u Ollama antes de pasar a modelos mayores.
- Demos interactivas en navegador: el playground del autor ilustra como desplegar un modelo via WebAssembly o backend ligero para demostraciones publicas.
- Generacion de cuentos sinteticos de relleno: puede producir textos narrativos simples para poblar datasets de prueba o entornos de desarrollo.
- Experimentos de cuantizacion y compresion: su tamano minimo permite comparar variantes GGUF y medir el impacto en la calidad con recursos despreciables.
- Benchmarking de herramientas: util como modelo de referencia para medir el overhead de frameworks de serving en escenarios de latencia muy baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 33 MB de pesos) y aun menor en cuantizaciones GGUF de 4 u 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo, e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: Ollama (`ollama run navthings/lilstory`), llama.cpp con el archivo `lilstory.gguf`, y Transformers con `model.safetensors`, config y tokenizer.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia de milisegundos en CPU y practicamente instantanea en GPU.
- El autor entreno el modelo en un MacBook, lo que confirma que el ciclo completo es viable en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilstory | 8,29 M | no disponible | TinyStories desde cero | no disponible | Hugging Face, GGUF, playground |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-33M) | 1 M - 33 M | variable | TinyStories | variable | Hugging Face |
| SmolLM-135M | 135 M | 2048 | corpus web mixto | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 | corpus multilingue | Apache 2.0 | Hugging Face |

La comparacion se limita a la categoria de modelos muy pequenos; no se dispone de datos de rendimiento de lilstory frente a estas alternativas, por lo que la comparativa es estructural y no de calidad.

## Limitaciones y advertencias

- El propio autor advierte que los cuentos generados "mayormente tienen sentido y luego se desvian", lo que indica una coherencia limitada a corto plazo.
- Alta probabilidad de alucinacion y de deriva narrativa por el reducido numero de parametros y el corpus restringido.
- Entrenado exclusivamente con cuentos infantiles sinteticos, por lo que su vocabulario y estilo estan muy acotados y no es adecuado para tareas generales.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier uso en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con entradas largas.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No debe utilizarse como sustituto de modelos de proposito general en tareas de codigo, matematicas o atencion al cliente real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/navthings/lilstory
- Playground web: https://navthings.github.io/playground/
- Codigo fuente: https://github.com/navthings/lilstory
- Paper (Zenodo): https://doi.org/10.5281/zenodo.22340667
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
