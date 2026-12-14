# lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB

## Resumen

Qwen4-35B-A3B-COTW-MLX-24GB es una cuantizacion GPTQ de 3 bits del modelo multimodal Qwen/Qwen4-35B-A3B (commit `c93e56b`), empaquetada especificamente para ejecutarse en Macs con Apple Silicon y 24 GB de memoria unificada mediante la libreria MLX. El autor es lazzyfair, bajo el sello The Code of the West (COTW), y la publicacion corresponde a la version v2 (`B2-C6`), fechada el 10 de diciembre de 2026. El objetivo es claro: hacer caber un modelo MoE multimodal cuyo peso completo en BF16 requiere unos 113,7 GB en un equipo de consumo con 24 GB de RAM, sin degradar de forma catastrofica la calidad.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion agresiva (3 bits) combinada con calibracion GPTQ sobre 1.048.576 tokens disjuntos, manteniendo a plena precision los controles internos de routing del MoE. El autor reporta que recupera el 47,2 % de la brecha de perplejidad combinada frente al modelo completo, y que iguala la perplejidad en codigo (2,779 frente a 2,788). Ademas incluye decodificacion especulativa mediante una cabeza MTP con K=3, vision y OCR, y tool calling nativo.

El modelo base es un transformer MoE (etiqueta `qwen4_moe`) con capacidades de imagen-a-texto. El nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token, aunque la model card menciona ademas "56.8B" en el texto descriptivo; el recuento de parametros no esta verificado y no debe inferirse de los pesos. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con cabeza MTP para decodificacion especulativa |
| Parametros totales | No disponible (el nombre indica 35B; la model card menciona 56,8B; recuento sin verificar) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos; sin verificar) |
| Longitud de contexto | No disponible de forma explicita (se documentan pruebas con prompts de 12,5K tokens) |
| Tipos de cuantizacion | 3 bits, GPTQ calibrado (variante B2-C6); pesos base sin modificar salvo cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX), con tabla de lookup de 10,88 GB en SSD |
| Tamano del repo | 38,2 GB (25,0 GB en disco tras la carga) |
| Memoria GPU en carga | 14,15 GB (pico de 16,17 GB con prompt frio de 12,5K tokens) |
| Hardware objetivo | Apple Silicon (M1/M2/M3/M4), macOS arm64, 24 GB+ de memoria unificada |
| Descargas / likes | 779 / 4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que integra capacidades multimodales de imagen a texto. La version COTW no reentrena el modelo: aplica cuantizacion GPTQ de 3 bits calibrada sobre 1.048.576 tokens sin solapamiento, cubriendo las 40 capas y 10.240 expertos, y mantiene a plena precision los controles internos de routing. Una innovacion destacable es la eliminacion del particionado hot/cold de kernels MoE (de 210 a 105 lanzamientos por token), lo que reduce la sobrecarga de computo. Tambien incorpora la cabeza fast-draft MTP K=3 actualizada de Qwen (`c93e56b`) para decodificacion especulativa, y una tabla de lookup de 10,88 GB que se lee directamente desde el SSD con `F_NOCACHE` para evitar que macOS consuma RAM en cache de ficheros.

El pipeline de inferencia incluye capas de entrada FWHT (Fast Walsh-Hadamard Transform) que no soportan los cargadores estandar como Ollama, LM Studio o `mlx_lm.server` de serie; por eso el autor distribuye un script `run.sh` que compila un lector de SSD con clang de Apple y crea un entorno Python fijado. El servidor expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con streaming.
- Razonamiento con modo thinking controlable (etiquetas think) y control de esfuerzo.
- Vision y OCR: la model card reporta 4/4 comprobaciones superadas en tareas de vision y reconocimiento optico de caracteres.
- Tool calling / function calling nativo.
- Capacidades de agente y razonamiento multi-paso (soporte de tool calling integrado).
- Generacion de codigo (la model card reporta 76,8 tok/s en streaming de codigo Python).
- Decodificacion especulativa mediante cabeza MTP K=3 para acelerar la generacion.
- Multilingue limitado al ingles segun los metadatos; no se declaran otros idiomas.
- Servidor compatible con OpenAI para integrarse con Open WebUI, Cursor, Cline o el SDK de `openai`.

## Casos de uso

- Asistente local en Mac: un desarrollador con un MacBook de 24 GB puede ejecutar un modelo multimodal de gran tamano sin conexion, gracias a la carga de 14,15 GB en GPU y al apagado a 0,00 GB en reposo. Adecuado para privacidad y trabajo sin red.
- Generacion de codigo en el editor: integrado via API compatible con OpenAI en Cursor o Cline, el modelo soporta tool calling y streaming a 76,8 tok/s en Python, lo que permite autocompletado y refactorizacion en local.
- Procesamiento de documentos con OCR: la capacidad de vision y OCR (4/4 PASS) permite extraer texto de imagenes y PDFs escaneados en un flujo local, sin enviar datos a la nube.
- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con contexto de hasta 12,5K tokens probados, con tiempos de prefill de 0,23 s en cache caliente y 5,31 s de reactivacion desde reposo.
- Agentes autonomos con herramientas: el tool calling nativo y el razonamiento multi-paso permiten construir agentes que consultan APIs o ejecutan comandos en un entorno controlado, con la ventaja de que todo el procesamiento ocurre en el equipo.
- Prototipado e investigacion de cuantizacion: el repo incluye informes de cuantizacion y registros de verificacion (22/22 comprobaciones superadas), lo que lo convierte en una referencia practica para estudiar el impacto de GPTQ de 3 bits en modelos MoE.
- Despliegue de demo local: el servidor compatible con OpenAI permite montar una demo de chatbot multimodal en un Mac sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre velocidad y calidad relativa, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin inventar cifras adicionales.

| Metrica | Resultado reportado |
|---|---|
| Perplejidad en codigo (vs. BF16) | 2,779 vs. 2,788 (practicamente igual) |
| Brecha de perplejidad combinada recuperada | 47,2 % (61,6 % en prosa) |
| Trivia no vista | 24/24 |
| KL teacher-forced en etiquetas think (vs. v1) | 0,0665 vs. 0,0593 (+12,2 %) |
| Prefill en frio a 12,5K tokens | 632 tok/s (0,23 s en cache caliente) |
| Streaming a temp=0,7 | 56-77 tok/s (76,8 tok/s en codigo, 57,2 tok/s en prosa) |
| Generacion greedy | 73-93 tok/s |
| Arranque en frio | ~63 s (6,4 s en reinicio caliente) |
| Memoria en reposo | 0,00 GB (reactivacion en 5,31 s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,15 GB en carga, 16,17 GB de pico con prompt frio de 12,5K tokens; limite cableado de macOS de 17,16 GB.
- Espacio en disco: ~25 GB (repo de 38,2 GB).
- Hardware: Apple Silicon M1/M2/M3/M4 con macOS arm64 y 24 GB o mas de memoria unificada.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB VRAM) por la dependencia de MLX y del lector de SSD con `F_NOCACHE`; no esta pensado para CUDA.
- Despliegue: exclusivamente mediante `./run.sh` del repo; no compatible de serie con Ollama, LM Studio ni `mlx_lm.server` por las capas FWHT y los sidecars de vision/MTP.
- Latencia y throughput: ver tabla de benchmarks (56-93 tok/s en generacion, 632 tok/s de prefill en frio).

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio modelo base Qwen/Qwen4-35B-A3B en BF16 requiere ~113,7 GB y no cabe en un Mac de 24 GB, mientras que esta version de 3 bits lo hace con una perdida de calidad parcial documentada. No se dispone de comparaciones con otras cuantizaciones (por ejemplo, GGUF de llama.cpp o variantes MLX de la comunidad) en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-COTW-MLX-24GB | no verificado (nombre: 35B-A3B) | no disponible | Apache 2.0 | MLX, Apple Silicon 24 GB |
| Qwen/Qwen4-35B-A3B (BF16) | no verificado (nombre: 35B-A3B) | no disponible | Apache 2.0 | Requiere ~113,7 GB |
| Otras cuantizaciones de la comunidad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce perdida de calidad: el autor reconoce un aumento del 12,2 % en KL teacher-forced en etiquetas think respecto a v1 y un incremento de 0,39 GB en RAM de arranque.
- El modelo solo declara soporte de ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la compresion agresiva; no se han publicado evaluaciones de robustez frente a alucinaciones.
- Dependencia de hardware muy especifica: solo Apple Silicon con 24 GB+ y macOS arm64; no funciona en CUDA ni en cargadores estandar.
- El pipeline de inferencia requiere compilar un lector de SSD con clang y usar el script `run.sh`; no es un modelo plug-and-play.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos deben respetar tambien las condiciones de Qwen/Qwen4-35B-A3B.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos; la discrepancia entre 35B y 56,8B en la documentacion genera ambiguedad.
- La fecha de publicacion (diciembre de 2026) y el ecosistema MLX implican que las herramientas de soporte pueden cambiar rapidamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision v1 de respaldo: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/tree/v1-b1-hot64
- Datasheet PDF (2 paginas): ./assets/COTW-Qwen4-35B-A3B-B2-C6-Datasheet.pdf
- Informe de cuantizacion B2-C6: ./evals/b2-c6-quantization-report.md
- Registro de verificacion: ./evals/standalone-verification-log.md
- Dispatch 01 (vision general): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Dispatch 02 (analisis profundo): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Dispatch 03 (historia): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Sitio del autor: https://thecodeofthewest.us
- Instagram del autor: https://www.instagram.com/thecodeofthewest
