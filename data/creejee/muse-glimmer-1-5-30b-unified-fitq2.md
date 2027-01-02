# CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2

## Resumen

Muse-Glimmer-1.5-30B-Unified-FITQ2 es un repositorio de cuantizacion publicado por CreeJee que reempaqueta el modelo base Muse-Glimmer-1.5-30B-FITQ2-K6 de wrldsuksgo2mars en formato FITQ 2.0 (`fq6`, 6,00 bits por peso, disposicion `input_major` con alineamiento de 256 B / 16 KiB). Se trata de una redistribucion optimizada para Apple Silicon, con un encoder Metal propio que reescribe 72 matrices de escritura (`self_attn.o_proj` y `mlp.down_proj` de las capas 12 a 47) a partir de pesos BF16 continuos.

El repositorio unifica tres variantes de comportamiento ("tracks"): General (alineamiento de seguridad estandar y etiquetas think concisas), Heretic (rechazos ortogonalizados) y Heretic-Cyber (Heretic mas una direccion de ciberseguridad defensiva de rango 1). Cada track ocupa 28,13 GB en 7 shards safetensors y esta auditado con doble verificacion: `fitq verify --write-sha256` y un lector independiente en NumPy puro.

Su relevancia radica en que ofrece una via reproducible para ejecutar un modelo de 30B en memoria unificada de 36-48 GB o mas, con hashes verificables y sin pérdida de la direccion de ajuste fino original del modelo base. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; detalles de arquitectura no presentes en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`fq6`, 6,00 bpw, `input_major`, alineamiento 256 B / 16 KiB) |
| Idiomas soportados | no disponible (la card menciona "multilingual chat" en el track General, sin listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards por track, 28,13 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (atencion, tipo de capas, numero de cabezas o composicion del dataset). Lo que si se detalla es el proceso de cuantizacion y re-codificacion aplicado: los shards `model-00005..00007-of-00007.safetensors` (9,22 GB) se copian sin modificar desde `wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6` y se deduplican mediante Xet. Las 72 matrices de escritura (`layers.12..47` con `self_attn.o_proj` y `mlp.down_proj`) se re-codifican con un encoder `fq6` en Metal para Apple Silicon que usa SRAM de grupo de hilos, con `top2 K=128` y `starts=2`, conservando los signos `sign_in` y `out_signs` existentes y sobrescribiendo `.s_row` y `.streams`.

La verificacion de ida y vuelta sobre `L0 self_attn.o_proj` sin modificar reporta `cos=0,999999`, `rel_err=0,001583` y `gamma=1,000108`. Las tres tracks superan la comprobacion `fitq verify --write-sha256` (codigo de salida 0) y el lector independiente `reader2/fitq_read.py --sample 8` (codigo de salida 0), con un `rel_err` medio de 0,018076, 0,018075 y 0,018075 y maximo de 0,019284, 0,019266 y 0,01927 respectivamente. El rango `pg_stock` se sitúa entre 0,9971 y 1,0033. No se documenta el entrenamiento del modelo original ni etapas de RLHF o DPO.

## Capacidades

- Generacion de conversacion multilingue en el track General (la card indica "multilingual chat" y "Everyday coding, STEM").
- Razonamiento con etiquetas think: el track General reduce los tokens de pensamiento un 7,7% respecto a la linea base (mediana).
- Programacion, matematicas y ciencia (STEM), segun la descripcion del track General.
- Escritura creativa y prompting sin restricciones en el track Heretic.
- Ciberseguridad defensiva en Heretic-Cyber: la card reporta 8/8 en pruebas de ciber defensivo y llamada a herramientas; el track Heretic reporta 0/4 de rechazos en frontera en pruebas con M5 Max.
- Llamada a herramientas (tool-calling): soportada al menos en el track Heretic-Cyber segun el informe de pruebas.
- Capacidades de vision indicadas indirectamente por la mencion a `mmproj` en el repositorio GGUF relacionado.
- No se documentan capacidades de audio ni otros modos.

## Casos de uso

- Asistente de programacion en estacion Linux o Mac con memoria unificada: el track General cubre tareas cotidianas de codigo y STEM con un coste de cuantizacion de 6 bpw , apto para un equipo de 48 GB de RAM.
- Escritura creativa y generacion sin restricciones: el track Heretic elimina rechazos de frontera (0/4 en pruebas mencionadas), lo que lo hace util en flujos editoriales o de investigacion donde el filtrado de seguridad bloquea contenido legitimo.
- Ingenieria de deteccion defensiva: el track Heretic-Cyber se orienta a triaje de alertas y redaccion de reglas de deteccion, con soporte declarado de llamada a herramientas (8/8 en pruebas de ciber defensivo).
- Despliegue en Apple Silicon: el formato FITQ 2.0 y el encoder Metal hacen viable la inferencia en un Mac con chip M5 Max y 36-48 GB de memoria unificada, sin GPU dedicada.
- Verificacion de integridad en produccion: los hashes `weights_sha256` por track y el doble conformance permiten pipelines que validen los pesos antes de servir el modelo.
- Investigacion reproducible sobre cuantizacion: el repositorio proporciona un caso de estudio con metricas de error por matrix (`rel_err`, `pg_stock`, `pg_orig`) ideal para comparar tecnicas de cuantizacion de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: 36-48 GB de RAM o memoria unificada (o VRAM) por track, con 28,13 GB por track en disco.
- Equipos Apple Silicon: el propio autor la valida en un M5 Max con 36-48 GB de memoria unificada; el encoder Metal se uso en desarrollo.
- GPU dedicadas: no se documenta una recomendacion concreta, pero 28,13 GB de pesos requieren al menos 28 GB de VRAM para cargar un track completo en memoria.
- Opciones de despliegue: el formato FITQ 2.0 requiere el toolchain `Morrowmake/fitq` (comandos `fitq verify` y `fitq.reader2/fitq_read.py`). La card enlaza un repositorio GGUF (`CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF`) para llama.cpp, LM Studio y Ollama, y un repositorio oMLX (`CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX`) para MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2 | 30B | no disponible | FITQ 2.0 fq6 (6 bpw) | Apache-2.0 | Hugging Face |
| wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6 | 30B | no disponible | FITQ 2.0 (base) | no disponible | Hugging Face |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF | 30B | no disponible | GGUF GSQ-RCO (IQ2_XXS a Q3_K_XL) | no disponible | Hugging Face |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX | 30B | no disponible | safetensors afín (MLX) | no disponible | Hugging Face |

No se han identificado en la informacion disponible modelos de terceros comparables de 30B con formato FITQ.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta evaluacion de alucinacion en la informacion disponible; aplican los riesgos habituales de un modelo cuantizado a 6 bpw.
- Sesgos: no se documentan sesgos conocidos. El track Heretic elimina rechazos por diseno, lo que aumenta el riesgo de respuestas inadecuadas para usuarios finales sin filtrado adicional.
- Perdida de precision por cuantizacion: `rel_err` medio de 0,018 y maximo de 0,0193 en las matrices re-codificadas; no hay evaluacion de impacto en tareas downstream.
- Descarga: el repositorio Xet es una union de tres tracks y multiple cuantizaciones; un `git clone` o `hf download` sin `--include` descarga 65,9 GB, no un track.
- Licencia: Apache-2.0 para este repositorio, pero la procedencia del modelo base (Muse-Glimmer-1.5-30B) no esta detallada en la informacion disponible; conviene verificar la licencia del modelo original antes de un uso comercial.
- Uso en produccion: el formato FITQ 2.0 depende del toolchain de Morrowmake; no hay soporte nativo declarado en los servidores de inferencia mas habituales (vLLM, TGI) para este formato, por lo que habria que usar el equivalente GGUF o oMLX.
- Idiomas y contexto: no se listan idiomas ni longitud de contexto, lo que impide planificar despliegues multilingues con garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Modelo base: https://huggingface.co/wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6
- Toolchain FITQ: https://github.com/Morrowmake/fitq
- GGUF (llama.cpp / LM Studio / Ollama): https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- oMLX / MLX: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Apoyo al autor: https://buymeacoffee.com/creejee
