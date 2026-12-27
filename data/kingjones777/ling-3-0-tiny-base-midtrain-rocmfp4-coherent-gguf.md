# kingjones777/Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits en formato ROCmFP4 del checkpoint base `inclusionAI/Ling-3.0-tiny-base-midtrain`, uno de los seis checkpoints base publicados por inclusionAI el 20 de agosto de 2026. El modelo original ronda los 8.210 millones de parámetros y utiliza la arquitectura `bailing-hybrid`, que combina atención lineal KDA con MLA (multi-head latent attention) de consultas comprimidas de rango bajo (`q_lora_rank` = 256) y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

La relevancia de esta variante es práctica: permite ejecutar el modelo en GPUs AMD con HSA/ROCm, concretamente el chip Radeon 8060S (gfx1151) del Ryzen AI Max+ 395 (Strix Halo), alcanzando 107,8 tokens/segundo sin drafter y 113,3 tokens/segundo con MTP, sobre un archivo de 4,77 GB. El precio técnico es alto: requiere una bifurcación (`fork`) concreta de llama.cpp que implemente conjuntamente la arquitectura `bailing-hybrid` y los tipos de tensor ROCmFP4, porque ninguna versión upstream los cubre ambos.

Al tratarse de un checkpoint base y no de un modelo instruido, no está optimizado para conversación: aunque el paquete incluye `chat_template.jinja`, las respuestas fiables se obtienen en modo de continuación de texto. Es material pensado para preentrenamiento continuado, adaptación de dominio y ajuste fino, no para uso directo en producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid`: atención lineal KDA + MLA (consultas comprimidas de rango bajo) + cabeza MTP |
| Parametros totales | 8.209.997.600 (8,21 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por cada 32 pesos), Q6_K para cabezales, Q8_0 y FP32 para routers y capas recurrentes; 4,64 bits/peso de media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype `102`, `Q4_0_ROCMFP4_COHERENT`), 4.769.679.040 bytes |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailing-hybrid` de inclusionAI, una mezcla de atención lineal KDA (kernelized feature attention) para las capas recurrentes y MLA con consulta comprimida en dos fases. En concreto, la variante *tiny* fija `q_lora_rank` en 256, de modo que las capas MLA ejecutan `q_a_proj`, normalización RMS y `q_b_proj`, a diferencia de Ling-3.0-flash, que usa `q_lora_rank: null` y un único `q_proj` ancho. El archivo GGUF tiene 549 tensores y `block_count` 25 (24 capas más una capa MTP).

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens de preentrenamiento ni el uso de RLHF o DPO. La model card solo indica que se trata de un checkpoint base/midtrail lanzado el 20 de agosto de 2026 entre seis checkpoints de la familia Ling-3.0, orientado a preentrenamiento continuado y ajuste. La cuantización fuerza a Q6_K los tensores `output.weight` y `token_embd.weight` (1536 × 157184 cada uno), una operación relevante porque `tie_word_embeddings` es `false`; el resto de pesos (expertos, cabezal de borrador integrado, atención y capas recurrentes) permanece en ROCmFP4, y los routers y capas recurrentes se guardan en FP32. La cabeza MTP se conserva íntegra.

## Capacidades

- Generación de texto mediante continuación de secuencia; el modelo está entrenado como base y no como modelo de instrucciones.
- Decodificación especulativa con la cabeza MTP integrada: mejora medida de +5,1 % en tokens/segundo con `--spec-type draft-mtp --spec-draft-n-max 3` frente a la ejecución sin drafter.
- Ventana de contexto de 262.144 tokens, adecuada para tareas de rellenado y continuación sobre documentos largos.
- Soporte de arquitectura mixta con capas recurrentes y atención lineal, lo que reduce el coste por token frente a un transformer denso convencional.
- Inferencia sobre GPUs AMD mediante ROCm 7.2.4 y el backend HIP de llama.cpp.
- No dispone de soporte contrastado de tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades específicas, al no estar instruido.
- Multiingüismo y cobertura de idiomas: no disponible.

## Casos de uso

- Preentrenamiento continuado sobre corpus de dominio: el checkpoint base sirve de punto de partida para entrenar con datos propios (legales, médicos, técnicos) sin partir de cero, dado que conserva los pesos originales y la cabeza MTP.
- Ajuste fino supervisado (SFT) previo al despliegue: se parte de los pesos base y se entrena en instrucciones específicas, aprovechando que el archivo mantiene la arquitectura completa y el cabezal de borrador para inferencia acelerada.
- Rellenado y continuación de código o texto técnico: la ventana de 262.144 tokens permite completar, condensar o prolongar documentos extensos en modo `fill-in-the-middle` o continuación pura.
- Prototipado de modelos cuantizados en hardware AMD: el repositorio actúa como caso de referencia para validar cuantizaciones ROCmFP4 sobre Strix Halo junto con la bifurcación de llama.cpp necesaria.
- Experimentación con decodificación especulativa MTP: permite medir el rendimiento real de la cabeza de borrador en distintos checkpoints de la familia, comparando configuraciones con y sin drafter.
- Despliegue de bajo huella de memoria en equipos con medida de memoria unificada: con 4,77 GB de archivo cabe en un Ryzen AI Max+ 395 y en configuraciones de memoria compartida reducidas.
- Evaluación comparativa de calidad base frente a otros checkpoints Ling-3.0-tiny: sirve como artefacto reproducible para experimentos de evaluación de perplejidad y benchmarks de base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento son de throughput, medidos en un Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con `llama-cli -dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234` y 3 repeticiones:

| Configuración | Indicadores | Generación (mediana) | Ejecuciones (t/s) |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 107,8 t/s | 107,9 / 107,7 / 107,8 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 113,3 t/s | 113,3 / 109,1 / 115,1 |

El autor advierte de que el rendimiento del drafter MTP varía entre checkpoints: +7,5 % en `tiny-base`, +5,1 % en `tiny-base-midtrain` y −4,4 % en `tiny-base-30T`, con comparaciones disjuntas respecto a una dispersión base del 0,2–0,7 %. Por tanto, hay que medir antes de activarlo.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 4,77 GB; con la memoria de trabajo y el contexto de 2048 tokens durante las pruebas cabe en memoria unificada de GPU de 8 GB o más sin problemas.
- GPU validadas: Radeon 8060S (gfx1151) del Ryzen AI Max+ 395; no se han documentado pruebas sobre otras GPU AMD ni NVIDIA.
- No se indica si cabe o no en GPU de consumo convencionales; las mediciones se hicieron exclusivamente sobre memoria unificada de Ryzen AI Max+ 395.
- Software obligatorio: bifurcación de llama.cpp `kingjones30/ROCmFPX`, que combina la arquitectura `bailing-hybrid` (con `q_lora_rank` opcional) y los tipos ROCmFP4. La compilación se realiza con `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y `cmake --build build --target llama-server llama-quantize`.
- El `llama.cpp` estándar no carga el archivo. Para verificar que la compilación incluye el parche, ejecutar `strings libllama.so | grep bailing-hybrid`.
- Throughput medido: 107,8 t/s sin drafter y 113,3 t/s con MTP n-max 3, con contexto de 2048 tokens, 512 tokens de generación y temperatura 0.
- La latencia no se ha publicado por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF | 8,21 mil millones | 262.144 | GGUF ROCmFP4, MIT | 107,8–113,3 t/s en gfx1151 | Hugging Face |
| Ling-3.0-tiny-base-midtrain (original) | 8,21 mil millones | no disponible | safetensors, MIT | no disponible | Hugging Face |
| Ling-3.0-tiny-base (checkpoint hermano) | no disponible | no disponible | GGUF ROCmFP4, MIT | MTP +7,5 % | Hugging Face |
| Ling-3.0-tiny-base-30T (checkpoint hermano) | no disponible | no disponible | GGUF ROCmFP4, MIT | MTP −4,4 % | Hugging Face |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar frente a modelos de otros proveedores con prestaciones equivalentes.

## Limitaciones y advertencias

- Es un modelo base: no está instruido ni alineado para conversación. El `chat_template.jinja` incluido es un recurso del tokenizador y no convierte los pesos en conversacionales. Para chat hay que usar `inclusionAI/Ling-3.0-tiny`.
- Riesgo de alucinación propio de un modelo base en modo de continuación: sin plantilla de instrucciones puede derivar en texto gramatical pero factualmente incorrecto.
- Dependencia dura de software: sin la bifurcación `kingjones30/ROCmFPX` con el parche de `q_lora_rank` no hay carga del archivo. La rama upstream `charlie12345/ROCmFPX` no incluye `bailing-hybrid`.
- Las etiquetas y herramientas de Hugging Face no reconocen los tipos ROCmFP4, por lo que los tamaños mostrados por la plataforma pueden diferir del tamaño real de los tensores.
- El MTP puede perjudicar el rendimiento según el checkpoint; medir con el `--spec-draft-n-max` apropiado antes de admitir a producción.
- Los datos de idioma no están declarados; no se puede asumir cobertura multilingüe.
- La licencia MIT permite uso comercial, pero al derivar de un modelo base sin ajuste de instrucciones no se debe asumir un comportamiento seguro o filtrado en aplicación directa.
- No hay resultados de benchmarks publicados ni comparaciones con modelos externos; no se puede garantizar calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base-midtrain
- Bifurcación de llama.cpp con la arquitectura y los tipos ROCmFP4: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
