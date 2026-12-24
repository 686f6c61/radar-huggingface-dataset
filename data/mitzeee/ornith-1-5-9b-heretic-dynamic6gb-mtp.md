# Mitzeee/Ornith-1.5-9B-Heretic-Dynamic6GB-MTP

## Resumen

Ornith-1.5-9B-Heretic-Dynamic6GB-MTP es una redistribucion cuantizada en GGUF de Ornith-1.5-9B-Heretic, una variante "abliterada" (sin rechazos) del modelo multimodal Ornith-1.5-9B de ornith-ai, construida por el usuario Mitzeee mezclando tensores de precision mixta para caber en 6 GB de VRAM. El modelo parte de la cuantizacion Q4_K_S de Thunder13240 y le injerta la cabeza Multi-Token Prediction (MTP) oficial de ornith-ai/Ornith-1.5-9B-GGUF, sin re-cuantizar el modelo completo.

La relevancia de esta build es de ingenieria: logra un archivo de 5.103 GiB con mejor perplejidad que la base Q4_K_S uniforme (4.6201 frente a 4.6760) y con la cabeza MTP oficial intacta para decodificacion especulativa, todo en una GPU de portatil de 6 GB. El pipeline declarado es image-text-to-text, coherente con el soporte multimodal del modelo base mediante un proyector mmproj separado.

Se trata de un modelo derivado de la rama Qwen3.5 (tag qwen3_5), por lo que su arquitectura base es la hibrida de Qwen3.5 con estado recurrente DeltaNet, a la que se anade la cabeza MTP de prediccion multiple de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5 (tag `qwen3_5`, con estado recurrente DeltaNet) con cabeza Multi-Token Prediction (MTP, `blk.32.*`) |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens verificados en la configuracion recomendada (`-c 32768` con KV en `q8_0`) |
| Tipos de cuantizacion | Mezcla de `Q4_K_S`, `IQ4_XS` y `Q6_K`; KV cache en `q8_0`; proyector multimodal en `f16` (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.0` (MIT + No Claude License) para la build; pesos upstream bajo MIT |
| Formato de pesos | GGUF (5.103 GiB en total) |

## Arquitectura y entrenamiento

La build no entrena ningun modelo: recombina tensores de dos checkpoints GGUF existentes mediante splicing por byte-range HTTP. Sobre la base `Q4_K_S` de Thunder13240/Ornith-1.5-9B-heretic-GGUF (4.98 GiB, sin cabeza MTP) se injertan 15 tensores `blk.32.*` (144,0 MiB) procedentes de ornith-ai/Ornith-1.5-9B-GGUF sin modificar, ajustando `qwen35.block_count = 33` y `qwen35.nextn_predict_layers = 1` para habilitar la prediccion multi-token.

Ademas, se aplican tres ajustes de precision: 24 tensores de las 8 capas de atencion completa (`attn_k`, `attn_v`, `attn_output`) suben a `Q6_K` (+49,0 MiB); dos tensores de frontera (`blk.0.ffn_down` y `blk.31.ffn_down`) suben a `Q6_K` (+23,2 MiB); y 60 tensores intermedios (`blk.1` a `blk.30`, `ffn_gate` y `ffn_up`) bajan a `IQ4_XS` (-90,0 MiB). El resultado son 101 tensores empalmados y un archivo 2 MiB menor que un `Q4_K_S + MTP` uniforme.

La variante "heretic" procede de la ablación de rechazos realizada por Thunder13240, con `0/100` rechazos y una divergencia KL de 0,0376 respecto al modelo base, segun la model card. Los cuantizados de Thunder13240 usan matrices de importancia (imatrix).

## Capacidades

- Generacion de texto conversacional multirrumo, con plantilla Jinja (`--jinja`).
- Razonamiento con modo thinking activable (la model card menciona las etiquetas think; la configuracion recomendada incluye `--no-reasoning-preserve`).
- Capacidades multimodales de imagen a texto mediante proyector `mmproj-Ornith-1.5-9B-heretic-f16.gguf` (pipeline `image-text-to-text`).
- Generacion de codigo verificada en `ornith-bench-v2` sobre 5 bugs multiproceso en Python, con 6/6 tests pasando.
- Tool calling y function calling con salida JSON bien formada (0 errores de JSON en la verificacion de 10 pasos de herramienta).
- Razonamiento en varios pasos y bucles de herramientas multidiscursivos.
- Decodificacion especulativa nativa mediante la cabeza MTP (`--spec-type draft-mtp,ngram-mod --spec-draft-n-max 4`, 50,3 % de aceptacion).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en portatil con GPU de 6 GB: la build cabe en 5.741 de 6.141 MiB con 32K de contexto y KV `q8_0`, y resuelve bugs multiproceso en Python con tool calling funcional.
- Agente de escritorio con bucles de herramientas multidiscursivos: el MTP con 50,3 % de aceptacion aporta decodificacion especulativa sin salir del presupuesto de VRAM, util en entornos sin GPU de datacenter.
- Asistente multimodal ligero: con `mmproj` en CPU (`--no-mmproj-offload`) se puede describir imagenes, leer capturas o transcribir texto visible sin cargar el proyector en VRAM.
- Generacion de codigo en pipelines de CI/CD: los 6/6 tests pasados en `ornith-bench-v2` y la ausencia de rechazos permiten automatizar parches sobre repositorios sin intervencion humana por politicas de contenido.
- Prototipado de chat sin filtros en investigacion de seguridad: el modelo abliterado con `0/100` rechazos y KL 0,0376 frente al base sirve para estudiar comportamiento de modelos sin alineamiento de rechazo.
- Servidor local compatible con OpenAI (`endpoints_compatible`): se despliega con `llama-server --jinja` y se expone a una aplicacion cliente sin cambiar el codigo de integracion.
- Evaluacion comparativa de cuantizaciones: la receta de splicing por precision mixta (Q6_K en atencion y frontera, IQ4_XS en medio) permite reproducir mediciones de perplejidad en otras configuraciones.

## Benchmarks y rendimiento

Multi-domain 8-chunk perplexity sobre 28.236 bytes (modulos de la stdlib de Python y prosa tecnica en Markdown), `c=2048`, `-fa on`, en RTX 4050 Laptop 6 GB con `llama.cpp b13678`:

| Build | Tamano | PPL 8 chunks | Velocidad por pasada | Notas |
|---|---:|---:|---:|---|
| `Q4_K_S + IQ4_XS MTP` uniforme | 5.105 GiB | 4,6760 ± 0,226 | 1,90 s/pass | Base injertada |
| `Q4_K_S + Q6_K Attn + MTP oficial` | 5.173 GiB | 4,6413 ± 0,223 | 1,91 s/pass | Solo aditivo (+68 MiB) |
| `Dynamic6GB-MTP` (este archivo) | 5.103 GiB | 4,6201 ± 0,221 | 1,79 s/pass | Menor tamano y menor PPL |

Verificacion en vivo de agente de codigo (`ornith-bench-v2`, 5 bugs multiproceso en Python, Thinking ON, KV `q8_0` de 32K y `mmproj` en CPU):

| Metrica | Resultado |
|---|---|
| Tests `unittest` | 6/6 (codigo de salida 0) |
| Errores de JSON en tool calls | 0 |
| Velocidad de decodificacion | 56,0 tok/s promedio |
| Aceptacion de borrador MTP | 50,3 % en 10 pasos de herramienta |
| Ocupacion de VRAM | 5.741 / 6.141 MiB (180 MiB libres a 32.768 de contexto) |

No hay resultados tipo MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 5,1 GiB de pesos en disco; 5.741 MiB ocupados en produccion a 32K de contexto con KV `q8_0` (`-ctk q8_0 -ctv q8_0`), que deja 180 MiB libres sobre una GPU de 6.141 MiB.
- GPU de referencia medida: NVIDIA RTX 4050 Laptop GPU de 6 GB, con `llama.cpp b13678` y `-ngl 99 -np 1`.
- Encaje en consumer GPU: si, en tarjetas de 6 GB o superiores (RTX 2060 6 GB, RTX 3060 6 GB, RTX 4050 Laptop, RTX 4060 8 GB, entre otras).
- Despliegue: `llama-server` y, por dependencia del formato, otras herramientas compatibles con GGUF como `llama.cpp` u Ollama; el proyector multimodal se carga con `--mmproj` y `--no-mmproj-offload` para dejarlo en CPU.
- Latencia y rendimiento: 1,79 s/pass en el benchmark de perplejidad y 56,0 tok/s de decodificacion con MTP (`--spec-draft-n-max 4`) en una RTX 4050 Laptop de 6 GB.
- Ajuste de contexto: el uso de `--no-cache-prompt` evita el rollback del estado recurrente DeltaNet de Qwen3.5 en bucles de herramientas multidiscursivos dentro de `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic-Dynamic6GB-MTP (este) | 5.103 GiB | 32.768 | PPL 4,6201; 56,0 tok/s con MTP | MITNC-1.0 | Hugging Face (0 descargas) |
| `Q4_K_S + IQ4_XS MTP` uniforme | 5.105 GiB | 32.768 | PPL 4,6760; 1,90 s/pass | MIT (upstream) | Hugging Face |
| `Q4_K_S + Q6_K Attn + MTP oficial` | 5.173 GiB | 32.768 | PPL 4,6413; 1,91 s/pass | MIT (upstream) | Hugging Face |
| Thunder13240/Ornith-1.5-9B-heretic-GGUF (sin MTP) | 4,98 GiB | no disponible | no disponible | MIT | Hugging Face |

Las alternativas comparadas son las tres builds de la misma familia que aparecen en la model card; no se han publicado comparativas frente a modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion de rechazos reduce las barreras de seguridad, por lo que conviene evaluar su salida antes de exponerlo a usuarios finales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking y el uso de herramientas agravan la necesidad de validar sus salidas.
- La licencia MITNC-1.0 (MIT + No Claude) restringe el uso comercial en relacion con Claude; revisar el archivo `LICENSE` antes de integrarlo en productos.
- El modelo base y los pesos upstream estan bajo MIT con atribucion obligatoria a ornith-ai y Thunder13240.
- La longitud de contexto maxima del modelo no esta verificada mas alla de 32.768 tokens; no hay datos de idiomas soportados.
- Arquitectura hibrida DeltaNet: en `llama.cpp` el estado recurrente puede sufrir rollback en bucles de herramientas multidiscursivos, por lo que la model card recomienda `--no-cache-prompt`.
- El recuento de parametros de 9B proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-24, sin batalla de uso comunitario; el soporte a largo plazo es incierto.
- El proyector multimodal (`mmproj`, 180 MiB en la medicion) queda fuera de la VRAM solo con `--no-mmproj-offload`; sin esa bandera puede exceder el presupuesto de 6 GB.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Mitzeee/Ornith-1.5-9B-Heretic-Dynamic6GB-MTP
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial con cabeza MTP: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Cuantizaciones heretic e imatrix: https://huggingface.co/Thunder13240/Ornith-1.5-9B-heretic-GGUF
- Licencia: https://huggingface.co/Mitzeee/Ornith-1.5-9B-Heretic-Dynamic6GB-MTP/blob/main/LICENSE
