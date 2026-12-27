# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF es una distribucion en formato GGUF de un ajuste fino japones del modelo Qwen4-35B-A3B, publicado por el usuario executionakata. Parte de la base abliterated SC117/Qwen4-35B-A3B-abliterated-UD-GGUF y del modelo original Qwen/Qwen4-35B-A3B, y anade un LoRA en japones denominado Self Clean v2 (rango 16, alpha 32, una epoca, 887 muestras de entrenamiento y 47 de validacion) integrado con un factor de merge de 0,65.

El artefacto se distribuye como Full-GGUF con cinco niveles de cuantizacion UD (Q4_K_M a Q8_K_XL) y dos perfiles funcionales, Coding y Novel, lo que suma diez configuraciones. Incluye un `output.weight` condicionado para japones con 53.510 filas anuladas, orientado a evitar fugas de caracteres chinos y a modular la mezcla de idiomas en salidas japonesas. La arquitectura subyacente es MoE, con 56.376.690.560 parametros segun los metadatos del Hub (35B activos y 3B activos segun la nomenclatura del modelo base, aunque el dato exacto de parametros activos no se detalla en la model card).

Es relevante ahora porque demuestra como un modelo MoE de gran tamano puede ejecutarse en una sola GPU gracias al offload de expertos MoE y PLE a CPU en `llama-server`, con diez variantes verificadas por el autor mediante pruebas de humo. La licencia es Apache-2.0, aunque parte de una base abliterated que elimina mecanismos de rechazo, lo que introduce caveats importantes para uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas Attention / Gated DeltaNet y modulos PLE |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial aproximado 35B |
| Parametros activos | No disponible (la nomenclatura del modelo base indica 3B, pero no se detalla en la model card) |
| Longitud de contexto | No disponible (el autor realizo pruebas con c=4096 y c=8192) |
| Tipos de cuantizacion | UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de dos ficheros; cada configuracion incluye `00001-of-00002.gguf` y `00001-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con capas de atencion y Gated DeltaNet, ademas de modulos PLE (Per-Layer Embeddings). El proceso de ajuste anade un LoRA japones de 100% licencia Apache-2.0 denominado Self Clean v2, con rango 16 y alpha 32, entrenado durante una epoca sobre 887 muestras y 47 de validacion, integrado con multiplicador 0,65. Sobre esa base se construyo un head de salida condicionado a japones, que anula exactamente 53.510 filas de `output.weight` para suprimir caracteres chinos en respuestas japonesas.

La tecnica clave del proyecto es la preservacion estructural: 130 proyecciones de atencion y Gated DeltaNet se convierten a BF16 para el merge y despues se recodifican al tipo tensor original de cada cuantizacion, restaurando la configuracion de 911 tensores del distribuidor original. Los expertos MoE, capas auxiliares y el PLE del segundo shard son bit-exactos respecto al modelo upstream SC117/Unsloth. Se emplea una sonda Paired Loop-Invariant (`lp1`) con AUROC 0,999991 y `code_in_ja p95 = 0.4194` para validar el condicionamiento linguistico.

La base es abliterated (SC117), lo que suprime los comportamientos de rechazo del modelo original mediante manipulacion de activaciones.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con especializacion en japones.
- Programacion y asistencia de codigo en dialogo tecnico mixto japones/codigo, gracias al perfil Coding.
- Escritura creativa, novela y roleplay conversacional en japones, gracias al perfil Novel.
- Comprension de Rust y terminos tecnicos, preservados integros en el head condicionado.
- Modo pensamiento (etiquetas think), con recomendacion de configuracion oficial de Qwen4.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card).
- Capacidades de vision posibles mediante el archivo `mmproj` de `unsloth/Qwen4-35B-A3B-GGUF`, aunque no se incluye en este repo.
- Control de mezcla de idiomas en salida: supresion de fugas de caracteres chinos y atenuacion condicionada de prosa en ingles.

## Casos de uso

- Atencion al cliente en japones: el perfil Novel mantiene el registro conversacional y el head condicionado evita mezclar chino en respuestas japonesas, lo que es critico para la coherencia linguistica percibida por el usuario.
- Generacion de codigo en produccion con anotaciones tecnicas en japones: el perfil Coding preserva terminos de Rust y codigo, y el modelo puede integrarse en un pipeline con `llama.cpp` y una API local via `llama-server`.
- Ficcion y escritura de novelas en japones: el perfil Novel invierte la allowlist de escape para cerrar caminos de fuga, adecuado para generacion de prosa larga y roleplay.
- Asistencia interna para desarrolladores japoneses: el modelo responde en japones con contexto de codigo, evitando respuestas bilingues no deseadas, por lo que funciona como copiloto de chat tecnico en local.
- I+D en modelos abliterated: los investigadores pueden estudiar los efectos del condicionamiento de la matriz de salida (53.510 filas anuladas) y la atenuacion de prosa, con la familia completa de repos (Coding, Novel, Strata, GSQ-RCO) como控制和 de ablatision.
- Prototipado de agentes multi-paso en japones: combinacion de modo thinking, tool calling heredado y contexto extendido (hasta 8192 en las pruebas) permite construir agentes conversacionales.
- Generacion de documentacion tecnica en japones: conversacion codigo/texto con terminos tecnicos preservados, utiles para generar READMEs y manuales en japones sin mezcla de otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta pruebas de humo (`llama-server`) sobre dos preguntas (`tech` y `prose`, `seed=42`, `max_tokens=2048`) en las diez configuraciones. Los resultados cualitativos son:

| Configuracion | Finish | Observacion |
|---|---|---|
| UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL (Coding y Novel) | stop | 16 respuestas conformes, todas las palabras clave presentes, 0 flags de caracteres extranos |
| UD-Q4_K_M Coding (prose) | length | 0 caracteres emitidos, faltan `雨` y `時計`, flags=0 |
| UD-Q4_K_M Novel (prose) | length | 0 caracteres emitidos, faltan `雨` y `時計`, flags=0 |

Reintento de UD-Q4_K_M con c=8192:

| Configuracion | Seed | Finish | Caracteres | Palabras faltantes |
|---|---:|---|---:|---|
| UD-Q4_K_M Coding | 42 | stop | 101 | ninguna |
| UD-Q4_K_M Novel | 42 | stop | 101 (segun el texto, c=6144) | ninguna |

En la reejecucion con `Novel` y `seed=202` quedo una expresion japonesa coloquial poco natural que no detecto la comprobacion automatica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa, pero el tamano de cada configuracion GGUF (35,18 GB a 62,29 GB) es un proxy util. Con offload de MoE y PLE a CPU, como hace el autor, el requisito de VRAM puede reducirse notablemente.
- GPU recomendadas: no disponibles como recomendacion formal del autor. Las pruebas se ejecutaron con una unica GPU CUDA 13 (backend de LM Studio con `llama.cpp` 2.86.1) y `--n-cpu-moe 40` y `-ot "per_layer_token_embd=CPU"`, lo que implica un modelo de GPU consumer con VRAM moderada.
- Cabe en GPU consumer: si, con la configuracion de offload documentada; la model card no especifica el modelo de GPU.
- Opciones de despliegue: `llama-server` (llama.cpp), LM Studio, Ollama (listado en tags), y el formato propietario `.strata` en repos hermanos.
- Latencia y throughput estimados: no disponible (no se aportan mediciones).
- Comando de referencia del autor: `llama-server -m <modelo-00001-of-00002.gguf> -ngl 99 --n-cpu-moe 40 -ot "per_layer_token_embd=CPU" -fa on -c 4096 -np 1 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF (este) | 56.376.690.560 totales, MoE | no disponible | Apache-2.0 | HF, 5 cuantizaciones x 2 perfiles |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF (version segura) | 56.376.690.560 totales, MoE | no disponible | Apache-2.0 | HF, 9 cuantizaciones UD-Q4_K_S a UD-Q8_K_XL |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF (ligero) | 56.376.690.560 totales, MoE | no disponible | Apache-2.0 | HF, 3 cuantizaciones IQ3_S a IQ2_S, 14 a 17 GB |
| executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF | 56.376.690.560 totales, MoE | no disponible | Apache-2.0 | HF, base CHiPS-Abliterated |
| unsloth/Qwen4-35B-A3B-GGUF (base sin ajuste japones) | 56.376.690.560 totales, MoE | no disponible | Apache-2.0 | HF, incluye `mmproj` de vision |

No se han publicado resultados de benchmarks comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La base es abliterated (SC117): los mecanismos de rechazo estan suprimidos, por lo que el modelo puede producir contenido inapropiado o inesperado. La model card advierte explicitamente de revisar las salidas.
- El head condicionado funciona por anulacion de filas de `output.weight` a `logit = 0.0` (no `-inf`), por lo que es obligatorio usar `top_k=20` o `min_p >= 0.01`; sin ello la supresion no se garantiza.
- Los parametros de muestreo oficiales recomendados son `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`; desviarse puede reintroducir fugas de chino o degenerar la respuesta.
- En configuracion UD-Q4_K_M se observo degeneracion con `finish=length` en tareas de prosa con `max_tokens=2048`; se necesita mayor contexto (c=8192) para completar la tarea.
- En la reejecucion con `seed=202` de UD-Q4_K_M Novel quedo una expresion japonesa coloquial poco natural no detectada por la comprobacion automatica.
- La model card esta en japones; los datos y explicaciones de compatibilidad con tool calling y modo think proceden del modelo base y no estan detallados para el ajuste japones.
- Licencia Apache-2.0 heredada del modelo base, pero el proceso abliterated puede alterar la utilidad en escenarios que requieran comportamiento seguro por defecto.
- El repo pesa 343,0 GB, lo que exige planificar el almacenamiento y la descarga selectiva de las dos shards de una sola configuracion.
- No se detallan los datos de entrenamiento del LoRA (composicion completa, calidad de las 887 muestras) ni los parametros activos exactos.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Kit de japonés del autor: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Versión segura: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Versión ligera GSQ-RCO abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Versión ligera GSQ-RCO estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Versión nativa `.strata` estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Versión nativa `.strata` abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Versión CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Toolkit japonés (heads, sondas, scripts, tabla BAN): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Base abliterated SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth (incluye `mmproj` de vision): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
