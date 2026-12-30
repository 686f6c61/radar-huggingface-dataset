# FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF

## Resumen

Qwen2.5-1.5B-Sasori-v3-CPU-GGUF es una coleccion de ficheros GGUF cuantizados en 2 y 3 bits con codificacion trellis (TCQ) y precision mixta, generada a partir del modelo base Qwen/Qwen2.5-1.5B (1.543.714.304 parametros). El autor, FardoX, publica este repositorio como artefacto de investigacion orientado a inferencia en CPU, con cuatro variantes que combinan dos presupuestos de bits (mix242 y mix292, equivalentes en tamano a IQ2_S y Q2_K respectivamente) y dos modos de embedding (compacto y F16).

La propuesta tecnica es la cuantizacion trellis-coded aplicada al formato GGUF de llama.cpp: los pesos se vean a 2 y 3 bits con una asignacion de precision mixta que, segun la model card, reduce la perplejidad frente a las cuantizaciones de referencia IQ2_S y Q2_K del ecosistema llama.cpp manteniendo tamanos casi identicos (563,8 MB frente a 563,8 MB y 676,3 MB frente a 676,3 MB). El modelo es relevante para evaluar la viabilidad de ejecutar LLMs pequenos en hardware sin GPU, pero con una advertencia critica: los ficheros no cargan en llama.cpp de serie, ni en Ollama ni en LM Studio, sino que requieren un parche especifico del proyecto Sasori.

El repositorio tiene 2387 descargas y 0 likes, fue creado el 2026-12-26 y actualizado el 2026-12-27, ocupa 3,1 GB en el Hub y se distribuye bajo licencia Apache 2.0. No se proporcionan datos de idiomas soportados ni resultados de benchmarks de tareas (solo perplejidad y velocidad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2-bit y 3-bit con trellis-coded quantization (TCQ) y precision mixta; embedding compacto o F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizados; requiere el parche Sasori v3 para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen2.5-1.5B, un transformer decoder-only con atencion por causalidad y 1,54B de parametros. El repositorio no reentrena el modelo: es una relacion `quantized` respecto al base, de modo que las capacidades linguisticas y el conocimiento proceden integramente de Qwen2.5-1.5B y no de un proceso de entrenamiento posterior (no se menciona RLHF, DPO ni ajuste de instrucciones en la model card; el modelo indicado es el base).

La innovacion tecnica reside en el esquema de cuantizacion: trellis-coded quantization (TCQ) con precision mixta, implementado en el proyecto Sasori v3. Se ofrecen dos configuraciones de bits, `mix242` (equivalente en tamano a IQ2_S) y `mix292` (equivalente a Q2_K), y dos representaciones del embedding de tokens (compacto o F16). El paper asociado (doi:10.5281/zenodo.25668999) mide perplejidad sobre texto no visto con ventana 32x512 en tres dominios (codigo Java, facturas legales y noticias) y velocidad en una VM de 4 vCPU con AVX-512. Para ejecutar los ficheros hay que compilar llama.cpp en el commit 8b42ea7 y aplicar el parche `sasori/v3/patches/sasori_v3_0.patch` del repositorio de codigo.

## Capacidades

- Generacion de texto autoregresiva en modalidad conversacional y de continuacion de prompts (pipeline `text-generation`).
- Al ser el modelo base Qwen2.5-1.5B sin ajuste de instrucciones, el seguimiento de instrucciones complejas o de formato conversacional no esta garantizado; la etiqueta `conversational` del Hub no implica un modelo instruct.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles; el autor no lista idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion en CPU mediante AVX-512 (el rendimiento en AVX2 es notablemente inferior segun la propia model card).

## Casos de uso

- Inferencia offline en portatiles y equipos sin GPU: los ficheros de 563,8 MB (`mix242-compact`) permiten cargar el modelo completo en memoria RAM y ejecutar generacion de texto en una CPU con AVX-512, sin depender de CUDA ni de servicios en la nube.
- Prototipado de cuantizacion trellis-coded: los cuatro ficheros (dos presupuestos de bits y dos embeddings) permiten reproducir las mediciones de perplejidad del paper y comparar el impacto de la precision mixta frente a IQ2_S y Q2_K en un corpus propio.
- Evaluacion academica de la relacion tamano-perplejidad en LLMs de 1,5B: el modelo sirve como banco de pruebas para estudiar cuantos bits por peso son suficientes antes de degradar la calidad en dominios concretos (codigo, legales, noticias).
- Pipeline de generacion de codigo en entornos de investigacion: la perplejidad medida sobre codigo Java (4,49 con mix242-compact y 3,77 con mix292-compact) indica que el modelo conserva cierta capacidad de modelado de codigo tras la cuantizacion, util para experimentos controlados de completado de codigo en CPU.
- Despliegue con llama-server: la model card indica la compilacion de `llama-completion` y `llama-server`, por lo que se puede exponer una API HTTP local para integrar el modelo en demos o aplicaciones internas que no requieran GPU.
- Experimentos de continuacion de texto en dispositivos edge con arquitectura x86 AVX-512 (servidores de bajo coste o VMs de 4 vCPU), aprovechando las mejoras de prefill de hasta 2,09x frente a Q2_K reportadas en el paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perplejidad en texto no visto (32x512) y velocidad de inferencia.

| Modelo | Tamano (bytes) | Perplejidad Java | Perplejidad legales | Perplejidad noticias |
|---|---|---|---|---|
| mix242-compact | 563.777.536 | 4,49 | 4,15 | 14,50 |
| IQ2_S (referencia) | 563.809.472 | 5,54 | 5,16 | 18,75 |
| mix292-compact | 676.265.984 | 3,77 | 3,53 | 12,94 |
| Q2_K (referencia) | 676.304.576 | 4,44 | 4,18 | 15,73 |

Velocidad segun el paper (AVX-512, `pp512` / `tg128`): frente a IQ2_S, prefill 1,43x-1,44x y decode 1,26x-1,30x mas rapido; frente a Q2_K, prefill 1,87x-2,09x mas rapido y decode a paridad. En AVX2 la model card advierte de que los ficheros son lentos: una ejecucion informal de `mix242-compact` en un i5-10400F (4 hilos) genero aproximadamente 1,7 tokens/s.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo orientado a CPU). Memoria RAM necesaria: en torno a 0,6 GB para `mix242-compact` (563,8 MB de fichero) y en torno a 1 GB para `mix292-f16emb` (951,6 MB), mas la sobrecarga del runtime.
- GPU recomendadas: no aplica; la compilacion de ejemplo desactiva CUDA (`-DGGML_CUDA=OFF`). El autor no publica requisitos de GPU.
- Compatibilidad con GPU de consumo: no documentada; el formato y el parche estan enfocados a CPU.
- CPU: AVX-512 recomendado explicitamente; con AVX2 el rendimiento cae a unos 1,7 tokens/s en un i5-10400F de 4 hilos.
- Opciones de despliegue: llama.cpp en el commit 8b42ea7 con el parche Sasori v3 (`sasori_v3_0.patch`), compilando `llama-completion` y `llama-server`. No es compatible con llama.cpp sin parche, ni con Ollama, ni con LM Studio.
- Latencia y throughput: los datos del paper se limitan a ratios relativos (prefill 1,43x-2,09x y decode 1,26x-1,30x frente a las referencias) medidos en una VM de 4 vCPU con AVX-512; no se publican tokens/s absolutos en AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Sasori-v3 (mix242-compact) | 1,5B | no disponible | Perplejidad Java 4,49 / legales 4,15 / noticias 14,50 | Apache 2.0 | Hugging Face; requiere parche Sasori |
| IQ2_S de Qwen2.5-1.5B (llama.cpp) | 1,5B | no disponible en la informacion | Perplejidad Java 5,54 / legales 5,16 / noticias 18,75 | Apache 2.0 (heredada) | Disponible en el ecosistema llama.cpp sin parche |
| Q2_K de Qwen2.5-1.5B (llama.cpp) | 1,5B | no disponible en la informacion | Perplejidad Java 4,44 / legales 4,18 / noticias 15,73 | Apache 2.0 (heredada) | Disponible en el ecosistema llama.cpp sin parche |

La comparativa se limita a las cuantizaciones de referencia del propio ecosistema llama.cpp, que son las que el autor emplea como linea base. No se dispone de datos de modelos alternativos de 1,5B cuantizados con otros esquemas (por ejemplo AWQ o GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp sin el parche Sasori v3; tampoco en Ollama ni en LM Studio. Cualquier intento de uso con herramientas estandar fallara.
- El rendimiento solo se ha medido en AVX-512. En AVX2 el modelo es lento (aproximadamente 1,7 tokens/s en el ejemplo del i5-10400F).
- Es una release de investigacion: un unico modelo de 1,5B medido en una unica VM de 4 vCPU con AVX-512, por lo que las cifras de velocidad no son extrapolables sin validacion.
- El modelo base es Qwen/Qwen2.5-1.5B sin ajuste de instrucciones; no cabe esperar un seguimiento fiable de instrucciones complejas ni formatos estructurados de chat.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, veracidad o benchmarks de tareas, por lo que no hay evidencia cuantitativa del impacto de la cuantizacion a 2 y 3 bits en la calidad de las respuestas.
- Sesgos: no se documentan analisis de sesgos; al derivar de Qwen2.5-1.5B, hereda los sesgos del modelo base.
- Idiomas: no se especifican; la model card no lista idiomas soportados.
- Contexto: no se indica la longitud de contexto soportada en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias del parche Sasori y el commit concreto de llama.cpp (8b42ea7) deben verificarse por compatibilidad y mantenimiento futuro.
- Los datos de perplejidad proceden de 32x512 tokens en tres dominios concretos (codigo Java, facturas legales, noticias) y no cubren otras tareas.
- El repositorio presenta 0 likes y 2387 descargas, y fue actualizado el mismo dia de su publicacion; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25668999
- Codigo y parche Sasori v3: https://github.com/Adriel007/sasori/tree/main/v3
- llama.cpp: https://github.com/ggml-org/llama.cpp
