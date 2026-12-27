# kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF

## Resumen

Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF es una cuantización en formato GGUF de 8 bits del modelo MoE Mistral-Small-4-119B-2603 (119B parámetros totales, 6,5B activos), publicada por el usuario kingjones777. El trabajo no es una re-cuantización desde un build de menor precisión, sino una conversión directa desde el checkpoint BF16 original (222 GiB), lo que conserva la fidelidad de los pesos. Emplea el formato propietario ROCmFPX (ftype `Q8_0_ROCMFPX`, id 111), orientado a aceleración ROCm en hardware AMD Strix Halo (gfx1151) y Ryzen AI MAX+ 395.

El build ocupa 114,38 GiB con 8,26 bits por peso de media y 579 tensores, y su interés radica en ser una de las pocas rutas para ejecutar un MoE de 119B a 8 bits en GPUs AMD con memoria unificada grande o en configuraciones de descarga parcial a CPU. El autor advierte explícitamente de que **no cabe** en una máquina Strix Halo de 128 GB (llama.cpp solo direcciona 113,03 GiB) y de que forzar `-ngl 999` provoca un cuelgue duro del sistema (livelock SVM/KFD que requiere reinicio físico). Para ese hardware el autor recomienda su build de 4 bits (63,07 GiB, 37,86 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), etiquetado en el repo como Mistral 4 / MoE; el modelo base es `mistralai/Mistral-Small-4-119B-2603` |
| Parametros totales | 118.972.826.624 (119B) |
| Parametros activos | 6,5B (A6.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits ROCmFPX (Q8_0_ROCMFPX, ftype 111): 8,26 bits/peso de media; expertos y atención a 8,25 bpw (120,63 GB), shared experts, output head e input embedding en Q8_0 (8,5 bpw, 2,10 GB), routers en FP32 (32 bpw, 76 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3 (`Mistral-Small-4-119B-2603-Q8_0_ROCMFPX.gguf`), 579 tensores, 59 pares KV; tamaño del repo 122,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Transformer con arquitectura de mezcla de expertos (MoE): 119B parámetros totales con 6,5B activos por token. La model card de esta cuantización no detalla la composición del dataset ni si hubo RLHF, DPO u otro posentrenamiento, por lo que esa información no está disponible en la documentación analizada.

La innovación técnica de este build es el esquema de cuantización ROCmFPX, específico del fork `charlie12345/ROCmFPX` de llama.cpp: el override `--tensor-type shexp=q8_0` alcanzó 108 tensores de shared experts, y los routers (que seleccionan expertos) se mantienen en FP32 para no degradar la puntuación de enrutamiento. La generación se hizo con `--output-tensor-type q8_0 --token-embedding-type q8_0 --tensor-type shexp=q8_0`. La validación estructural confirmó topología GGUF v3 con 579 tensores y 59 pares KV coincidentes con la fuente. Las pruebas de correctitud se limitaron a CPU (`-ngl 0`): 17×23 devolvió 391, "capital of Japan" devolvió Tokyo, con carga desde disco en 256 s.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (`conversational`, pipeline `text-generation`).
- Arquitectura MoE con activación dispersa (6,5B activos), lo que reduce el coste computacional por token frente a un denso de 119B.
- Capacidad de razonamiento aritmético básico verificada (17×23 = 391).
- Soporte de tool calling: no verificado; el autor no ejecutó pruebas de tool-calling.
- Soporte de agentes y razonamiento multi-paso: no verificado. Existe una variante separada con ftype `Q8_0_ROCMFPX_AGENT` (id 115), pero no se documenta qué aporta ese perfil.
- Capacidades multilingües: limitadas a inglés según la card.
- Contexto largo: no verificado ni documentado.

## Casos de uso

- Investigación en hardware AMD: es una de las pocas cuantizaciones de un MoE de 119B con formato nativo ROCmFPX, útil para evaluar rendimiento de llama.cpp sobre GPUs AMD con gfx1151 y memoria unificada grande.
- Despliegue con descarga parcial a CPU: el propio autor sugiere uso "CPU / partial-offload inference" en equipos con suficiente RAM del sistema, aprovechando la activación dispersa de 6,5B.
- Servidores con GPUs AMD de 128 GB o más: en máquinas con memoria direccionable superior a 114,38 GiB, el build permite inferencia casi en GPU con fidelidad de 8 bits, adecuada para generación de texto de calidad.
- Generación de texto en inglés para prototipos y evaluación de calidad de cuantización: como referencia "lossless-side" frente a builds de 4 bits en estudios de trade-off entre precisión y memoria.
- Entorno de laboratorio sin acceso a NVIDIA: permite comparar el comportamiento de Mistral-Small-4-119B en ROCm frente a implementaciones CUDA.
- Pruebas de tolerancia de llama.cpp a tipos de tensor nuevos: útil para desarrolladores que contribuyen al fork ROCmFPX, dado que el autor documenta los pasos de construcción y verificación estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no hay prueba de decodificación en GPU (no cabe en su memoria direccionable), no hay ejecución de perplejidad, ni comparativa de calidad (A/B) frente al modelo fuente, ni pruebas de contexto largo o tool-calling. Los únicos datos publicados son:

| Dato | Valor |
|---|---|
| Carga en CPU (`-ngl 0`) | 256 s |
| Prueba aritmética (17×23) | 391 (correcto) |
| Prueba factual (capital de Japón) | Tokyo (correcto) |
| Decodificación en GPU | no medida (no cabe) |

## Requisitos de hardware

- VRAM: 114,38 GiB para el build Q8_0 plano; 116,15 GiB para la variante AGENT. llama.cpp direcciona 113,03 GiB en un Ryzen AI MAX+ 395 con 128 GB, por lo que **no cabe** en Strix Halo.
- GPU recomendadas: GPUs AMD con más de 114 GiB direccionables (p. ej. configuraciones multi-GPU o aceleradores de mayor memoria); no se documentan modelos concretos.
- Consumer GPU: no cabe en ninguna RTX 4090/5090 ni equivalente de 24-32 GB. Opción en Strix Halo: el build de 4 bits de 63,07 GiB del mismo autor (37,86 tok/s).
- Opciones de despliegue: llama.cpp compilado desde el fork `charlie12345/ROCmFPX` (el llama.cpp estándar devuelve `invalid ggml type 103`). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles para este build. Referencia del autor para 4 bits en Strix Halo: 37,86 tok/s en decodificación.
- Advertencia operativa: `-ngl 999` en memoria insuficiente cuelga el sistema (livelock SVM/KFD que sobrevive a resets de GPU); `-fit off` no evita el fallo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-ROCmFPX Q8_0 (este) | 119B (6,5B activos) | no disponible | GGUF 8-bit, 114,38 GiB | Apache 2.0 | Hugging Face (150 descargas) |
| Mistral-Small-4-119B-ROCmFPX Q8_0 AGENT | 119B (6,5B activos) | no disponible | GGUF 8-bit, 116,15 GiB | Apache 2.0 | Hugging Face (repo del mismo autor) |
| Mistral-Small-4-119B-ROCmFP4 | 119B (6,5B activos) | no disponible | GGUF 4-bit, 63,07 GiB | Apache 2.0 | Hugging Face (37,86 tok/s en Strix Halo) |
| Mistral-Small-4-119B-2603 (base) | 119B (6,5B activos) | no disponible | BF16, 222 GiB | Apache 2.0 | Hugging Face (Mistral AI) |

Nota: no se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- No cabe en una Strix Halo de 128 GB; intentar cargarlo con `-ngl 999` provoca un cuelgue duro que requiere ciclo de alimentación.
- Requiere un llama.cpp modificado (fork `charlie12345/ROCmFPX`); los binarios estándar fallan con `invalid ggml type 103`.
- Los tipos de tensor ROCmFPX no son reconocidos por Hugging Face, por lo que la etiqueta de precisión del Hub puede mostrar un valor incorrecto.
- Sin benchmarks de perplejidad ni evaluación de calidad frente al BF16 fuente; no hay evidencia publicada de degradación por cuantización.
- Solo inglés en la card; comportamiento en otros idiomas no verificado.
- Riesgo de alucinación no evaluado; pruebas de tool-calling, contexto largo y agentes no ejecutadas.
- Licencia Apache 2.0 heredada del modelo base: requiere mantener avisos de copyright y atribución a los autores originales.
- Cuantización generada por un usuario individual (150 descargas, 0 likes); no es un build oficial de Mistral AI.
- Los routers en FP32 añaden 76 MB, pero el resto de rutas de control no fue auditado más allá de la comprobación estructural.

## Enlaces

- Repo Hugging Face: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Variante 4 bits: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF
- Fork de llama.cpp con tipos ROCmFPX: https://github.com/charlie12345/ROCmFPX
