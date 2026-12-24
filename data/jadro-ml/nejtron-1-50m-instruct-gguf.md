# Jadro-ML/Nejtron-1-50M-Instruct-GGUF

## Resumen

Nejtron-1-50M-Instruct-GGUF es la distribucion en formato GGUF de Nejtron-1-50M-Instruct, un modelo de chat conversacional muy pequeno (51,9 millones de parametros) desarrollado por Jadro ML. Se ha entrenado desde cero sobre cuentos infantiles sencillos y posteriormente se ha ajustado con unas 20.000 conversaciones basicas en ingles, lo que le permite saludar, responder preguntas simples, dar consejos elementales y contar historias cortas. Su archivo mas pequeno ocupa apenas 10,4 MB y el recomendado en cuantizacion Q4_K_M ronda los 32,2 MB.

El modelo es relevante como referencia practica de lo que un LM de escala minima puede hacer en inferencia local y en el navegador: la demo oficial ejecuta el archivo Q4_K_M dentro del navegador mediante llama.cpp/WASM. La model card documenta una comparativa completa de cuantizaciones, desde F16 (16 bits por peso) hasta Q1_0 (1,6 bits por peso), con observaciones empiricas sobre la degradacion de cada nivel, lo que lo convierte en un caso de estudio interesante de cuantizacion extrema.

La longitud de contexto, el numero exacto de tokens de entrenamiento y los detalles completos de la arquitectura no estan disponibles en la informacion proporcionada. El modelo esta bajo licencia Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible; tag `llama.cpp`/`gguf`, modelo base `Jadro-ML/Nejtron-1-50M-Instruct`) |
| Parametros totales | 51.919.360 (51,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, Q2_K, Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, Q2_K_S, IQ2_XXS/XS/S/M, IQ3_XXS/XS/S/M, IQ4_NL, IQ4_XS, Q1_0, Q2_0 (2,0 a 16,0 bits por peso) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio, Ollama y derivados) |

## Arquitectura y entrenamiento

La model card describe un modelo Transformer decoder-only de 51,9 M de parametros entrenado desde inicializacion aleatoria. El preentrenamiento se realizo sobre cuentos infantiles sencillos ("simple children's stories", con etiqueta `tinystories`), simulado como prediccion autoregresiva del siguiente token. El tag `arxiv:2305.07759` apunta a un paper de referencia sobre TinyStories. Tras el preentrenamiento, se aplico un ajuste fino supervisado sobre unas 20.000 conversaciones simples en ingles para obtener la variante Instruct. No se mencionan RLHF ni DPO, y no se indica el numero total de tokens de entrenamiento.

Las cuantizaciones distintas de F16 y Q8_0 se generaron con una importance matrix (imatrix) calculada sobre 1.500 de las conversaciones de entrenamiento. La model card senala que la tabla de embeddings/token table se mantiene a mayor precision en todas las cuantizaciones, por lo que los bits por peso reales quedan por encima de lo que sugiere el nombre del tipo (por ejemplo, Q4_K_M reporta 5,0 bits/peso). Los ficheros incluyen chat template y tokens de parada con la etiqueta `end`, y no insertan el token de inicio de secuencia en el prompt, coherente con el entrenamiento.

## Capacidades

- Generacion de texto en ingles con respuestas conversacionales simples.
- Saludos, presentaciones y preguntas basicas de conocimiento cotidiano.
- Consejos sencillos y conversacion de uno o pocos turnos.
- Generacion de cuentos infantiles cortos coherentes.
- Formato Instruct con plantilla de chat y parada por token `end`.
- Capacidades multilingues: limitadas al ingles declarado.
- No soporta tool calling, function calling, razonamiento multi-paso complejo, vision, audio, atencion prolongada ni modo de pensamiento.

## Casos de uso

- Demo educativa en navegador: usando el archivo Q4_K_M (32,2 MB) con llama.cpp/WASM, el modelo puede ejecutarse en el cliente sin instalacion, como hace la demo oficial en chat.jadroml.com, para demostrar como funciona un LM y como afecta la cuantizacion.
- Banco de pruebas de cuantizacion: comparar el comportamiento entre F16 (104,1 MB), Q8_0 (55,4 MB), Q4_K_M (32,2 MB), IQ2_XXS (15,8 MB) e IQ1_S (13,3 MB) permite estudiar la degradacion (olvido de identidad, falta de coherencia) en modelos pequenos.
- Generacion de cuentos para prototipos de interfaz: las variantes Base y este Instruct producen historias cortas infantiles; util para pruebas de UI de chatbots literarios o demos didacticas.
- Ensenanza de inferencia local en dispositivos modestos: el archivo Q2_K_S (19,5 MB) o IQ3_XXS (21,1 MB) cabe en Raspberry Pi, navegadores o microcontroladores con memoria reducida, ideal para talleres y asignaturas de ML.
- Evaluacion de pipelines GGUF/llama.cpp: validar carga de chat template, token de parada y comportamiento de imatrix en un pipeline de CI sin coste elevado de GPU.
- Prototipos de chat de bajo consumo: respuestas simples a saludos y preguntas cerradas en entornos sin conectividad y con recursos minimos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona graficos (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) con la observacion cualitativa de que los modelos Base "puntuan cerca de adivinar" en la mayoria de los benchmarks estandar, y una evaluacion manual de chat con 30 preguntas por modelo Instruct, pero sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM para inferencia: 104,1 MB en F16; 55,4 MB en Q8_0; 32,2 MB en Q4_K_M; 21,1 MB en IQ3_XXS; 13,3 MB en IQ1_S. (Cifras de tamano de fichero; la memoria en tiempo de ejecucion incluye buffer KV, que no se detalla.)
- GPU recomendadas: cualquier GPU consumer moderna (RTX 4090, RTX 3060, iGPU) sobredimensionada; el modelo esta pensado para CPU y navegador.
- Cabe con holgura en GPUs consumer de cualquier generacion, en CPU y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (y apps derivadas), demo WASM en chat.jadroml.com, endpoints compatibles con la API de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la ejecucion en CPU y WASM es inmediata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Nejtron-1-50M-Instruct-GGUF | 51,9 M | no disponible | en | Apache 2.0 | HF (GGUF, 29 cuantizaciones) | Chat simple + cuentos infantiles |
| TinyStories (modelos de referencia) | 1M-30M aprox. | no disponible | en | varía (paper arXiv:2305.07759) | Repos academicos | Referencia en cuentos infantiles; no es Instruct |
| GPT-2 small | 124 M | 1.024 tokens | en | MIT | HF | Mucho mayor, base no Instruct |
| Otros modelos Instruct sub-100M | no disponible | no disponible | en | varía | HF | No se dispone de datos comparativos en la informacion proporcionada |

La model card compara cualitativamente los modelos Base de Nejtron con otros modelos pequenos entrenados en cuentos y con GPT-2 en calidad de historia; no aporta cifras numericas. Para comparativas cuantitativas con alternativas no hay datos disponibles.

## Limitaciones y advertencias

- Conocimiento del mundo practicamente nulo: la model card indica que puntua cerca de adivinar en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA).
- Alucinacion elevada: al ser entrenado solo con cuentos y conversaciones simples, no puede fundamentar hechos reales.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Cuantizaciones extremas: Q2_0 y Q1_0 estan rotas (ensalada de palabras o repeticion). IQ1_M e IQ1_S escriben frases pero pierden identidad (por ejemplo, se confunden sobre quien es). IQ2_XXS aun conversa pero mezcla hechos pequenos.
- No usar en produccion para tareas de razonamiento, codigo, matematicas, tool calling ni atencion al cliente real; el chat Instruct esta por detras de otros modelos en evaluacion manual (30 preguntas por modelo).
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos; es necesario conservar el fichero de licencia.
- La memoria de ejecucion y las capacidades exactas de contexto no estan documentadas; conviene validar cualquier despliegue antes de usarlo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Demo en navegador: https://chat.jadroml.com
- Paper de referencia (tag `tinystories`): https://arxiv.org/abs/2305.07759
- Recursos graficos de la model card:
  - https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF/resolve/main/assets/nejtron-1-light.webp
  - https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF/resolve/main/assets/training-light.png
  - https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF/resolve/main/assets/stories-light.png
  - https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF/resolve/main/assets/benchmarks-light.png
  - https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF/resolve/main/assets/quality_size-light.png
