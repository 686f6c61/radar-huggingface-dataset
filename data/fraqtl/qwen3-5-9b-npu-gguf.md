# fraQtl/Qwen3.5-9B-NPU-GGUF

## Resumen

Qwen3.5-9B-NPU-GGUF es una cuantizacion GGUF Q4_0 del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario fraQtl y optimizada especificamente para ejecutarse en la NPU Hexagon de los SoC Snapdragon mediante el backend Hexagon de llama.cpp. El modelo conserva la licencia Apache 2.0 del original y pesa 5.375.223.008 bytes (aproximadamente 5,4 GB), lo que lo hace apto para despliegue en dispositivos moviles de gama alta.

La relevancia de esta publicacion no reside en el modelo base, sino en el proceso de cuantizacion: el autor aplica redondeo GPTQ ponderado por Hessiano y selecciona manualmente cinco tensores que eleva a Q8_0 para reducir la divergencia respecto al modelo original en bf16. Segun la model card, esta seleccion medida supera a la regla por defecto `use_more_bits` de llama.cpp en cercania al original (KL de 0,0816 frente a 0,0877) y reduce el numero de respuestas correctas del modelo original que se rompen en el benchmark BFCL v4 live (88 frente a 141 de la cuantizacion de unsloth).

El modelo base Qwen3.5-9B cuenta con 8.953.803.264 parametros y esta orientado a conversacion y tool calling. Esta ficha se centra en la version cuantizada publicada por fraQtl, que mantiene el soporte de function calling y esta pensada para inferencia en el propio dispositivo (on-device).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B); cuantizacion GGUF para llama.cpp |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con 5 tensores elevados a Q8_0 (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo: Qwen3.5-9B-fraQtl-NPU-Q4_0.gguf) |
| Tamano del archivo | 5.375.223.008 bytes (5,4 GB) |
| Backend objetivo | llama.cpp backend Hexagon (NPU Snapdragon); tambien CPU/GPU |
| sha256 | 36399979a37c130cd1b5f2959b189cc1b3fd9f1a71c794d02229d3c7394a1024 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de 8.953.803.264 parametros desarrollado por Alibaba Qwen. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion. El autor aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) sobre una cuantizacion Q4_0 con imatrix, y despues selecciona cinco tensores concretos para elevarlos a Q8_0. La eleccion de estos tensores se basa en mediciones de KL frente al modelo original bf16 sobre ventanas de texto congeladas (tarea = instrucciones y tool calling; general = conocimiento y razonamiento), usando bootstrap emparejado con intervalos de confianza del 95 %. El resultado se compara con un fichero de control construido con la regla `use_more_bits` de llama.cpp, que eleva dos tensores `ffn_down` y consume un 9 % mas de bytes en mejoras. A pesar de ello, la seleccion de fraQtl obtiene menor KL (0,0816 frente a 0,0877, un 7 % menos, con intervalo [−12,5, −1,6]) y un 4 % menos de respuestas de MMLU-Pro alteradas respecto al original (387 frente a 481 respuestas discordantes, p < 0,001 unilateral). Las ventanas usadas para elegir los tensores y las usadas para evaluar el KL estan disjuntas.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y orientado a dialogos multi-turno.
- Tool calling / function calling: soporte nativo, validado con el benchmark oficial BFCL v4 live (2.251 prompts), incluyendo llamadas simples, multiples, en paralelo y paralelo-multiple.
- Deteccion de irrelevancia: capacidad de decidir cuando no invocar una herramienta (633 aciertos en BFCL v4 live frente a 686 del modelo original bf16).
- Razonamiento y conocimiento general: evaluado con MMLU-Pro (12.032 preguntas) y GSM8K (1.319 problemas).
- Matematicas: resolucion de problemas aritmeticos de varios pasos (GSM8K).
- Generacion de codigo: evaluado con EvalPlus (563 tareas).
- Seguimiento de instrucciones: evaluado con IFEval en modo estricto (541 tareas).
- Modo thinking: la model card menciona que las evaluaciones se realizaron con thinking desactivado, lo que implica que el modelo base dispone de etiquetas think.
- Inferencia on-device: ejecutable en la NPU Hexagon de Snapdragon 8 Elite Gen 6 mediante llama.cpp, ademas de CPU y GPU.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz y texto en dispositivos moviles: el modelo cabe en 5,4 GB y se ejecuta en la NPU Hexagon del Snapdragon 8 Elite Gen 6 con 15,33 tok/s de decodificacion y 1.031 tok/s de prefill, lo que permite asistentes conversacionales locales sin conexion a la nube.
- Agentes de tool calling en el telefono: con soporte validado de BFCL v4 live (1.721 puntos totales), el modelo puede orquestar llamadas a APIs del sistema (calendario, contactos, mapas) y decidir cuando no invocar una herramienta, reduciendo llamadas innecesarias.
- Automatizacion de tareas ofimaticas en el dispositivo: generacion de borradores de correo, resumenes y respuestas a partir de instrucciones en lenguaje natural, aprovechando el seguimiento de instrucciones medido con IFEval.
- Tutoria y resolucion de problemas matematicos: los 1.249 aciertos sobre 1.319 en GSM8K lo hacen util para asistencia educativa paso a paso en aplicaciones moviles.
- Asistencia a la programacion en local: los 366 aciertos sobre 563 en EvalPlus permiten autocompletado y explicacion de fragmentos de codigo en editores moviles o entornos sin acceso a red.
- Procesamiento de documentos confidenciales: al ejecutarse integramente en el dispositivo, permite analizar y resumir textos sensibles sin enviarlos a servidores externos, cumpliendo requisitos de privacidad.
- Prototipado rapido de agentes en llama.cpp: al ser un GGUF compatible con el backend Hexagon y con CPU/GPU, sirve como base para experimentar con pipelines de function calling en hardware de bajo consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las evaluaciones se hicieron con thinking desactivado, decodificacion greedy y en la misma ejecucion para cada fichero.

| Benchmark | Original bf16 | fraQtl NPU Q4_0 | unsloth Q4_0 | Diferencia (Holm p) |
|---|---|---|---|---|
| BFCL v4 live (2.251) | 1.761 | 1.721 | 1.685 | +36 vs unsloth [cota inferior +15,2] |
| MMLU-Pro (12.032) | 6.434 | 6.303 | 6.165 | +1,15 pt (0,001) |
| GSM8K (1.319) | no disponible | 1.249 | 1.232 | +1,29 pt (0,13) |
| IFEval strict (541) | no disponible | 453 | 455 | −0,37 pt (1,0) |
| EvalPlus (563) | no disponible | 366 | 355 | +1,95 pt (1,0) |

Desglose de BFCL v4 live:

| Metrica | Original bf16 | fraQtl NPU Q4_0 | unsloth Q4_0 |
|---|---|---|---|
| Total | 1.761 | 1.721 | 1.685 |
| Llamadas a herramienta | 1.062 | 1.074 | 1.076 |
| Aciertos de no-llamada | 686 | 633 | 594 |
| Respuestas correctas del original rotas | — | 88 | 141 |

Cercania al modelo original (KL sobre 144 ventanas congeladas, bootstrap emparejado):

| Metrica | fraQtl NPU Q4_0 | unsloth Q4_0 | Cambio |
|---|---|---|---|
| KL tarea | 0,03151 | 0,05116 | −38,4 % [−42,4, −34,2] |
| KL general | 0,02034 | 0,02629 | −22,7 % [−25,5, −19,8] |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, media de dos ejecuciones):

| Fichero | Decode tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 15,24 | 1.029 | 0 |
| fraQtl NPU Q4_0 | 15,33 | 1.031 | 0 |

Las diferencias de velocidad estan dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,4 GB para los pesos en Q4_0; se recomienda reservar entre 6 y 7 GB considerando el contexto y el estado de inferencia (estimacion, no publicada en la model card).
- NPU objetivo: Qualcomm Snapdragon 8 Elite Gen 6 (SM8975) con backend Hexagon de llama.cpp; validado con 15,33 tok/s de decodificacion y 1.031 tok/s de prefill.
- GPU de escritorio: al ser un GGUF de 5,4 GB, cabe en GPUs consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); tambien puede ejecutarse en CPU.
- GPU de datacenter: A100 y H100 pueden ejecutarlo sin problema, aunque el modelo esta pensado para despliegue en el borde mas que para servidor.
- Opciones de despliegue: llama.cpp (backend Hexagon para NPU, CPU y GPU), Ollama y otros runners compatibles con GGUF. No se menciona soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: en el Snapdragon 8 Elite Gen 6, 15,33 tok/s de decodificacion y 1.031 tok/s de prefill. No se publican cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | BFCL v4 live | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fraQtl Qwen3.5-9B NPU Q4_0 | 8,95 B | GGUF Q4_0 + 5 tensores Q8_0 | no disponible | 1.721 | 6.303 | Apache 2.0 | Hugging Face |
| unsloth Qwen3.5-9B Q4_0 | 8,95 B | GGUF Q4_0 | no disponible | 1.685 | 6.165 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B original bf16 | 8,95 B | safetensors bf16 | no disponible | 1.761 | 6.434 | Apache 2.0 | Hugging Face |

La comparativa se limita a las tres variantes evaluadas en la misma ejecucion por el autor. No se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: el fichero Q4_0 rompe 88 respuestas correctas del modelo original en BFCL v4 live y altera 2.093 respuestas de MMLU-Pro respecto al bf16; para tareas que requieran maxima fidelidad conviene usar el modelo original o una cuantizacion mayor (Q8_0, bf16).
- Dependencia de hardware especifico: el rendimiento validado corresponde al Snapdragon 8 Elite Gen 6 con backend Hexagon; en otras NPU o versiones de llama.cpp el comportamiento puede diferir.
- Contexto no documentado: la longitud de contexto no se especifica en la model card; conviene consultar la del modelo base antes de usarlo en produccion con ventanas largas.
- Idiomas no documentados: no se indica que idiomas soporta esta cuantizacion; el modelo base Qwen suele ser multilingue, pero no hay confirmacion en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el autor no publica evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de las herramientas usadas en la cuantizacion (llama.cpp, GPTQ).
- Benchmark autoevaluado: las cifras de BFCL, MMLU-Pro, GSM8K, IFEval y EvalPlus han sido generadas por el propio autor del fichero, no por un tercero independiente.
- Fecha de publicacion: el repositorio se creo el 26 de noviembre de 2026, por lo que el ecosistema de herramientas alrededor del backend Hexagon puede estar en evolucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion de referencia (unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Imagen del repositorio: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF/resolve/main/Qwen3.5-9B-NPU-GGUF.png
- Paper de referencia del metodo de redondeo (GPTQ, Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- llama.cpp (backend Hexagon): https://github.com/ggml-org/llama.cpp
- Benchmark BFCL v4: https://gorilla.cs.berkeley.edu/leaderboard.html
