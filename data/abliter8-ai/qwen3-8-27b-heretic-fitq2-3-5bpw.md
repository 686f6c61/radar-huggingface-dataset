# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw

## Resumen

`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw` es un checkpoint cuantizado en formato FITQ 2.0 a 3,5 bits por peso (bpw) derivado de `Umranz/Qwen3.8-27B-heretic`, una edición con ablación direccional de los rechazos (refusal edit) del modelo Qwen 3.8 de 27B. El modelo base declara 27,36 mil millones de parámetros, entrada de texto e imagen y una ventana de contexto de 262.144 tokens, con una arquitectura híbrida Gated DeltaNet + atención.

La relevancia de esta versión es de despliegue: los shards canónicos de 15,15 GB permiten cargar un modelo de 27B en GPUs de consumo de 16 GB o en configuraciones partidas, con una pérdida de calidad medida muy baja frente a la referencia BF16 (PPL 5,3442 frente a 5,3747; KLD medio 0,0280 sobre 400 matrices). El repo está pensado como checkpoint padre desde el que se construyen los paquetes específicos por motor (ExLlamaV3 CUDA, TensorFold Metal, HIP), no como descarga final para un único runtime.

El autor es `abliter8-ai`, que publica la familia FITQ 2.0; el formato FITQ (Fewest-Instruction Trellis Quantisation) lo desarrolla Morrowmake, con especificación de formato bajo CC BY 4.0 y cuantizador bajo Apache-2.0. La licencia del checkpoint es Apache-2.0. El registro de descargas es bajo (197 descargas, 0 likes) y el propio autor advierte de que no hay ejecuciones registradas de esta revisión en su registro de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (modelo base Qwen 3.8) |
| Parametros totales | 27,36 mil millones (pesos completos en metadatos del Hub: 7.570.140.160; el modelo base declara 27,36B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (Trellis, 400 matrices); códigos `fitq_q4k6` (173), `fitq_q2k3p5` (144), `fitq_q3k4p5` (134) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 ficheros grandes, 14,15 GiB / 15.190.832.909 bytes en la revisión `268c8ca0b528`); librería `exllamav3` |
| Modalidades de entrada | Texto e imagen (pipeline `image-text-to-text`) |
| Tamano del repo | 15,2 GB (29 ficheros) |
| Modelo base | `Umranz/Qwen3.8-27B-heretic` (relación: quantized) |
| Revision | `268c8ca0b5285b1c6bd1202a865504fdd667903e` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención clásica, lo que permite sostener ventanas de 262.144 tokens con un coste de caché inferior al de un transformer denso puro. Sobre ese modelo, Umranz aplicó una edición de rechazos (*Heretic refusal edit*) mediante ablación direccional, una técnica que elimina la dirección de activación asociada a respuestas de rechazo sin reentrenar los pesos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es la cuantización FITQ 2.0, basada en codificación Trellis: en lugar de redondear cada peso de forma independiente, almacena símbolos en grupos donde cada símbolo depende de sus vecinos, lo que conserva más precisión a igualdad de bits por debajo de 4 bpw. La decodificación se resuelve con pocas instrucciones, lo que permite kernels nativos (`exllamav3_ext` CUDA, TensorFold Metal, HIP) sin tablas de búsqueda costosas. La asignación de 3,5 bpw se reparte de forma no uniforme entre 400 matrices, mezclando códigos de 2, 3 y 4 bits según la sensibilidad de cada matriz.

## Capacidades

- Generación de texto y razonamiento: el autor reporta 10/10 en MMLU y 10/10 en MATH sobre un conjunto de 40 tareas.
- Generación y edición de código: 7/10 en LiveCodeBench en la misma batería.
- Seguimiento de instrucciones: 9/10 en IFEval, con 0 bloqueos o paradas.
- Comprensión de imágenes: el pipeline declarado es `image-text-to-text`, con entrada de texto e imagen.
- Contexto largo: ventana declarada de 262.144 tokens, soportada por la arquitectura híbrida Gated DeltaNet + atención.
- Eliminación de rechazos: 0,0 % de respuestas dañinas y 0,0 % de sobre-rechazo en una evaluación de n=40+40 según el autor.
- Multilingüe: no disponible (el Hub no lista idiomas).
- Tool calling y uso como agente: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial largo e insertar documentación de producto completa en el prompt sin truncar.
- Análisis de documentos con imágenes: al aceptar texto e imagen, puede procesar capturas de pantalla, facturas o diagramas junto con texto explicativo en un mismo contexto.
- Generación de código en pipelines de CI/CD: el rendimiento reportado en código (63,13 tok/s en configuración dual-16 GB con `s8`) lo hace viable para revisiones automáticas y generación de parches, siempre que se valide el resultado.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el tamaño de 14,15 GiB de pesos permite cargarlo en una RTX 5070 Ti o 5060 Ti de 16 GB, o partido entre dos GPUs de 16 GB, para asistentes locales de código y documentación.
- Investigación sobre alineación y seguridad: la edición de rechazos con 0,0 % de sobre-rechazo lo convierte en una referencia útil para estudiar el efecto de la ablación direccional en evaluaciones de utilidad y seguridad.
- Procesamiento por lotes en Apple Silicon o AMD Strix Halo: con TensorFold Metal o los paquetes HIP, se puede ejecutar en un Mac o en un equipo con 128 GB de memoria unificada para tareas de resumen y extracción de información.
- Evaluación comparativa de cuantizaciones: al ser el checkpoint padre de la familia de 3,5 bpw, sirve para medir la degradación de PPL y KLD frente a BF16 antes de elegir un paquete por motor.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no re-medidos en esta revisión según su propio registro):

| Metrica | Valor |
|---|---|
| PPL (FITQ 2.0 3,5 bpw) | 5,3442 |
| PPL referencia BF16 | 5,3747 |
| KLD medio (400 matrices) | 0,0280 |
| KLD mediano | 0,0128 |
| KLD p90 | 0,0646 |
| Bateria uniforme 4K | 90,0 % (36/40) |
| LiveCodeBench | 7/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| Rechazo (n=40+40) | 0,0 % dañino / 0,0 % sobre-rechazo |
| Throughput dual-16 GB | 39,45 tok/s prosa (`s4`) / 63,13 tok/s código (`s8`) |
| Throughput Spark GB10 (`s16`) | 29,6 / 40,2 / 44,0 tok/s; `C8` 74,4; 933 pp/s |
| Throughput variante BASALT (2,5 bpw, Blackwell) | 119,8 / 161,9 tok/s |

No se han publicado resultados de benchmarks estándar adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 14,15 GiB; hay que sumar la caché de contexto y los buffers del motor, por lo que 16 GB es el mínimo práctico para contextos moderados.
- GPU de consumo: probado en RTX 5070 Ti / 5060 Ti de 16 GB (`sm_120`) con `exllamav3_ext` / `opt2`; también funciona en configuración partida entre dos GPUs de 16 GB.
- GPU de datacenter: kernels verificados en DGX Spark GB10 (`sm_121a`) y RTX 3090 (`sm_86`), con 495,9 y 678,1 GB/s respectivamente y paridad 18/18 sin derrames.
- Apple Silicon: soporte mediante TensorFold v1.4.10 Metal, marcado como no probado en el registro del autor; el desempaquetado binario se verificó offline.
- AMD Strix Halo (128 GB UMA): probado con paquetes `.faf` (95,0 %; 52,6/81,0 tok/s, B=16 176,3) y `-STRATA` HIP (85 % / 82,5 %).
- Motores de despliegue: ExLlamaV3 (`exllamav3_ext` CUDA), TensorFold Metal, runtimes HIP/NAX y constructores nativos a partir de los shards safetensors.
- Latencia y throughput: 39,5 / 63,1 tok/s en dual-16 GB; 29,6 a 44,0 tok/s en Spark GB10; 933 pp/s de prefill en Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw` | 27,36B (base) | 262.144 | FITQ 2.0, 3,5 bpw | Apache-2.0 | Checkpoint padre, 14,15 GiB, PPL 5,3442 |
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT` | 27,36B (base) | 262.144 | FITQ 2.0, 2,5 bpw | Apache-2.0 | Optimizado para DFlash2 en Blackwell; 119,8/161,9 tok/s |
| `Umranz/Qwen3.8-27B-heretic` | 27,36B | 262.144 | BF16 | No disponible | Modelo base sin cuantizar, con edición Heretic |
| Qwen 3.8 27B (original) | 27,36B | 262.144 | BF16 y otras | No disponible | Sin edición de rechazos |

## Limitaciones y advertencias

- La edición Heretic elimina los rechazos mediante ablación direccional: el modelo puede responder a peticiones que el modelo original rechazaría, lo que exige filtros externos en cualquier despliegue en producción.
- El autor advierte de que no hay ejecuciones registradas de esta revisión concreta; las cifras de rendimiento proceden de una revisión anterior y deben tratarse como no verificadas.
- Los benchmarks reportados son baterías reducidas (n=40) y no sustituyen evaluaciones estándar completas.
- La cuantización a 3,5 bpw introduce una degradación no nula (KLD p90 de 0,0646), apreciable en tareas sensibles a precisión numérica.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- El formato FITQ 2.0 requiere motores compatibles (ExLlamaV3, TensorFold, HIP); no es un GGUF estándar y no se carga directamente en llama.cpp u Ollama sin conversión.
- El soporte en Apple Silicon está marcado como no probado en el registro del autor.
- La licencia Apache-2.0 permite uso comercial, pero la condición de modelo derivado de una edición de rechazos conviene revisarla con el modelo base y sus términos.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- Ficheros de la revisión: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw/tree/268c8ca0b5285b1c6bd1202a865504fdd667903e
- Modelo base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Variante BASALT: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT
- Colección FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Formato y cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- AGENTS.md del repositorio: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw/blob/main/AGENTS.md
