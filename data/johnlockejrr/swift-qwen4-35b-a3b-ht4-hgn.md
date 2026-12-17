# johnlockejrr/Swift-Qwen4-35B-A3B-ht4-HGN

## Resumen

Swift-Qwen4-35B-A3B-ht4-HGN es un checkpoint cuantizado en formato propietario `.hgn` (HT4, 4 bits por peso, layout `pk16`) del modelo Swift-Qwen4-35B-A3B, un finetune de Qwen/Qwen4-35B-A3B con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario johnlockejrr a partir del trabajo de UkisAI, y esta pensado exclusivamente para el motor de inferencia halogen, orientado a hardware AMD Strix Halo (gfx1151, ROCm).

El modelo base Swift se distingue por su eficiencia de razonamiento: segun la model card, reduce un 54,2 % los tokens de pensamiento en mediana (48,2 % de media) en Terminal-Bench 2.1 respecto a Qwen4-35B-A3B, mientras mejora el rendimiento en codigo, matematicas, seguimiento de instrucciones y tareas agenticas (aproximadamente +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench). El paquete incluye ademas una tabla de lookup n-gram, una cabeza de borrador (draft head) para decodificacion especulativa y una torre de vision opcional.

Su relevancia practica es acotada pero clara: permite ejecutar un MoE de 35B en equipos con 128 GB de memoria unificada como los Ryzen AI Max (Strix Halo) con un peso de 18,4 GB y 262.144 tokens de contexto, a cambio de quedar atado a un unico runtime y no ser compatible con Transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con torre de vision opcional |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | 262.144 tokens (valor por defecto del servidor halogen) |
| Tipos de cuantizacion | HT4 / pk16 (4 bits por peso, pesos con codificacion trellis, codebook id 3) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen; no carga en Transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Swift-Qwen4-35B-A3B, que a su vez es un finetune de Qwen/Qwen4-35B-A3B. La arquitectura es MoE con 35B parametros totales y 3B activos. El proceso de cuantizacion se realizo con la herramienta `bf16-to-hgn` (CUDA) a partir de los safetensors BF16 de UkisAI, generando pesos HT4 con codificacion trellis a 4 bits por peso y el layout `pk16`. El repositorio incluye cuatro componentes: el checkpoint del tronco y expertos (18,4 GB), una tabla de lookup n-gram leida desde disco en la capa 1 (20,5 GB, nunca residente en memoria), una cabeza de borrador entrenada para decodificacion especulativa (510 MB, requiere halogen >= 0.22.4) y una torre de vision opcional (893 MB, requiere halogen >= 0.22.2).

Segun la model card, el entrenamiento de Swift combina destilacion on-policy contextual con "adaptive entropy-sparing" y destilacion desacoplada por modulos de MoE y atencion. Los protocolos y tablas completos se remiten a la model card BF16 de UkisAI. El autor recomienda usar `reasoning_effort="xhigh"`, que es la configuracion con la que se entreno y midio el modelo.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort`, recomendado `xhigh`).
- Razonamiento eficiente en tokens: reduccion del 54,2 % en mediana de tokens de pensamiento frente al base en Terminal-Bench 2.1.
- Generacion de codigo y tareas de programacion (mejora de +7,1 pp en LiveCodeBench segun la model card).
- Matematicas (mejora de +1,3 pp en AIME 2026 segun la model card).
- Tareas agenticas y de terminal (mejora de ~+7,0 pp en Terminal-Bench 2.1 y +1,2 pp en DeepSWE v1.1).
- Seguimiento de instrucciones.
- Capacidad de vision mediante la torre de vision opcional (imagenes, desde halogen 0.22.2).
- Decodificacion especulativa mediante cabeza de borrador entrenada (draft head v2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo con Ryzen AI Max (Strix Halo): el modelo cabe en memoria unificada con 18,4 GB de checkpoint y ofrece 262.144 tokens de contexto, suficiente para cargar repositorios completos en la ventana y mantener conversaciones largas sobre el codigo.
- Agentes de terminal y automatizacion de tareas de sistema: el finetune mejora ~+7,0 pp en Terminal-Bench 2.1 respecto al base, lo que lo hace adecuado para agentes que ejecutan comandos y resuelven tareas multi-paso en entornos de shell.
- Razonamiento matematico y analisis tecnico con presupuesto de tokens reducido: el modo de pensamiento eficiente recorta casi la mitad de los tokens de razonamiento, util en entornos donde el throughput de un iGPU limita la latencia.
- Analisis de imagenes y documentos escaneados: con la torre de vision opcional (893 MB) el modelo puede procesar imagenes dentro del mismo runtime halogen, sin servidores adicionales.
- Generacion de codigo en pipelines internos sin GPU dedicada: al ejecutarse sobre ROCm en gfx1151, permite integrar generacion y revision de codigo en flujos de desarrollo local sin depender de la nube.
- Despliegue de un asistente conversacional multi-turno con contexto muy largo: los 262.144 tokens de contexto permiten mantener historiales extensos o documentos de referencia completos en memoria.
- Evaluacion e investigacion de tecnicas de razonamiento eficiente: el par Swift frente a Qwen4-35B-A3B sirve como banco de pruebas para estudiar el trade-off entre tokens de pensamiento y precision.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mejoras relativas de Swift frente a Qwen4-35B-A3B:

| Benchmark | Diferencia frente al base |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (Terminal-Bench 2.1) | -54,2 % en mediana; -48,2 % de media |

No se han publicado resultados absolutos de benchmarks ni mediciones de rendimiento del checkpoint cuantizado HT4 en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: 18,4 GB para el checkpoint, hasta 20,5 GB de cache de fichero para la tabla n-gram (no residente) y 510 MB para la cabeza de borrador. Con los valores por defecto del servidor (4 slots, contexto de 262.144 tokens) se fijan unos 17 GiB de pesos y se reservan unos 25 GiB para el pool KV y memoria de trabajo, mas la cache de la tabla.
- GPU recomendadas: AMD Strix Halo (gfx1151, Ryzen AI Max) con ROCm; es el unico hardware soportado segun la model card.
- GPU de consumo: si, en equipos con memoria unificada de 128 GB (Ryzen AI Max). No hay soporte indicado para GPUs NVIDIA ni para GPUs de consumo con VRAM discreta.
- Opciones de despliegue: exclusivamente halogen 0.22.0 o superior (`ghcr.io/peonist-ai/halogen-flash-server:0.22.4` o posterior para el draft head v2). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-ht4-HGN (este) | 35B totales / 3B activos | 262.144 | `.hgn` / halogen | Apache-2.0 | Solo AMD Strix Halo; incluye draft head y vision |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 safetensors | Apache-2.0 | Version sin cuantizar del mismo finetune |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Compatible con llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | no disponible | Modelo base sin el finetune de eficiencia de razonamiento |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | no disponible | `.hgn` / halogen | no disponible | Cuantizacion HT4 del base con el mismo layout pk16 |

## Limitaciones y advertencias

- Los pesos estan en formato `.hgn` propietario y no cargan en Transformers, vLLM ni llama.cpp; el modelo queda atado al servidor halogen y a su version minima (0.22.0, o 0.22.4 con draft head v2).
- El hardware soportado se limita a AMD Strix Halo (gfx1151) con ROCm; no hay soporte documentado para otras GPU.
- La tabla n-gram ocupa hasta 20,5 GB de cache de fichero adicional, lo que debe tenerse en cuenta en el presupuesto de disco y memoria.
- El checkpoint es una cuantizacion a 4 bits: cabe esperar cierta perdida de precision frente al BF16, aunque no se han publicado mediciones concretas de esa degradacion.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B no declara licencia en la informacion disponible; conviene verificar la licencia upstream antes de un despliegue comercial.
- El autor recomienda `reasoning_effort="xhigh"`; otros valores pueden degradar el rendimiento respecto a las cifras publicadas.
- El repositorio tiene un numero muy bajo de descargas (56) y cero likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/johnlockejrr/Swift-Qwen4-35B-A3B-ht4-HGN
- Modelo base BF16 (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version GGUF (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de layout HT4 de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
