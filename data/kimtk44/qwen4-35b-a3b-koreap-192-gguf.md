# kimtk44/Qwen4-35B-A3B-KoREAP-192-GGUF

## Resumen

Qwen4-35B-A3B-KoREAP-192-GGUF es una variante experimental del modelo MoE Qwen4-35B-A3B en la que el autor, kimtk44, ha eliminado el 25 % de los expertos enrutados de cada capa (de 256 a 192), partiendo directamente del GGUF `UD-IQ4_XS` publicado por Unsloth. La seleccion de expertos se hizo con puntuaciones REAP medidas sobre una mezcla de calibracion en coreano e ingles, de modo que el coreano sobrevive al recorte. El resultado es un unico archivo GGUF de 27,5 GB (frente a 32,04 GB del original) que reduce el peso en GPU un 22 % sin recuantizar ningun tensor.

Es relevante porque demuestra una via practica para reducir el coste de memoria de modelos MoE grandes manteniendo capacidades multilingues: los expertos conservados y las filas del router se copian byte a byte, y la tabla de embeddings por capa (10,73 GiB) se puede mantener en RAM del sistema. Con ello, un modelo que originalmente requiere unos 18,6 GiB de VRAM a 8K de contexto pasa a unos 14,5 GiB, acercandose al umbral de tarjetas de consumo de 16 GB, aunque el autor solo lo ha probado en una AMD RX 7900 XTX de 24 GB.

Se distribuye bajo licencia Apache 2.0, heredada del modelo fuente, e incluye un manifiesto JSON para reproducir el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP (multi-token prediction) |
| Parametros totales | 48.116.926.336 (metadatos del Hub); etiqueta original `256x23B`, recortada a `192x23B` aprox. |
| Parametros activos | A3B: aproximadamente 3.000 millones activos por token (no especificado con precision tras el recorte) |
| Longitud de contexto | 32.768 tokens en las pruebas publicadas; soporte de hasta 131.072 con KV cache q8_0 |
| Tipos de cuantizacion | UD-IQ4_XS (K-quants / I-quants de llama.cpp con imatrix); solo se conserva el original, no se ha recuantizado |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura MoE de Qwen4-35B-A3B: 41 bloques, de los cuales 40 son capas MoE y uno es el bloque MTP (`blk.40`), que la ruta normal de decodificacion no utiliza. Cada capa MoE tenia 256 expertos enrutados; esta variante conserva 192. Los expertos a mantener se eligieron con puntuaciones REAP medidas sobre 2.066.323 tokens de calibracion mezclando coreano e ingles. En el bloque MTP, no observado por el enrutado, el recorte se hizo por la norma L2 de las filas del router en F32.

La intervencion es puramente estructural: los tensores `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps` y las filas del router `ffn_gate_inp` se han troceado a los expertos seleccionados y `expert_count` se ha fijado en 192; el resto de tensores y metadatos se hereda sin cambios (por eso algunas herramientas seguiran mostrando `general.name` como `Qwen4-35B-A3B` y `general.size_label` como `256x23B`). No hubo reentrenamiento, RLHF, DPO ni recuantizacion adicional. El repositorio incluye `prune_manifest.json` con los expertos conservados en cada capa y la especificacion de seleccion, para reproducir el recorte desde el GGUF original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con respuestas fluidas en ambas lenguas segun las comprobaciones de carga publicadas.
- Razonamiento aritmetico corto con modo pensamiento activado (etiquetas think) en ingles.
- Tool calling / function calling (la prueba `get_weather` se resolvio correctamente en los tres backends probados).
- Trabajo agentico de varios pasos: se valido un agente de investigacion tipo Hermes que completo 3/3 tareas, con 45,7 items clasificados correctamente de 47.
- Generacion de codigo: 14 de 20 tareas pasaron pruebas ocultas (frente a 15 del original).
- Capacidad multilingue coreano-ingles, con degradacion controlada respecto al original (perplejidad coreana de 13,09 a 16,14).
- Soporte de contextos largos (hasta 131K con KV cache cuantizada q8_0).
- Etiquetas think heredadas del modelo base: no se describen cambios en el formato de razonamiento.

## Casos de uso

- Atencion al cliente bilingue coreano-ingles: el modelo mantiene fluidez en ambos idiomas con una perplejidad coreana de 16,14 y puede sostener conversaciones multi-turno de hasta 32K tokens de contexto.
- Despliegue de agentes con tool calling en entornos con presupuesto de memoria ajustado: el recorte ahorra 4,2 GiB de pesos en GPU y la prueba `get_weather` se supero en Vulkan y HIP.
- Automatizacion de agentes de investigacion: el modelo completo 3/3 tareas del harness Hermes con 45,7/47 items correctos en la evaluacion ciega.
- Generacion de codigo asistida en pipelines de desarrollo: soporta tool calling y obtuvo 14/20 tareas en pruebas ocultas, adecuado para entornos coreano/ingles donde la memoria es limitada.
- Traduccion ingles-coreano (FLORES en→ko con chrF++ de 31,70): util para localizacion ligera sin necesidad de GPU de 24 GB completa.
- Clasificacion y evaluacion de contenido en coreano mediante log-likelihoods (KoBEST COPA 0,757; HellaSwag 0,820).
- Inferencia en tarjetas de consumo con desplazamiento de la tabla de embeddings a RAM del sistema (`-ot per_layer_token_embd=CPU`), lo que reduce el peso en GPU a 14,89 GiB.
- Prototipado de razonamiento con modo pensamiento en ingles para tareas aritmeticas y de logica simple.

## Benchmarks y rendimiento

| Metrica | Original UD-IQ4_XS | Este archivo (REAP ko+en) | REAP calibrado solo con codigo/math/tool en ingles |
|---|---|---|---|
| Tasa de bandera de deriva P1 (menor mejor) | 0,260 | 0,280 | 1,000 (todas las 200) |
| P2 en→ko chrF++ (FLORES) | 32,75 | 31,70 | 1,40 |
| Perplejidad coreana | 13,09 | 16,14 | 662,3 |
| Perplejidad inglesa | 9,23 | 12,07 | 13,49 |
| KoBEST COPA acc | 0,768 | 0,757 | 0,506 |
| HellaSwag (en) acc_norm | 0,849 | 0,820 | 0,805 |
| Codigo: 20 tareas con pruebas ocultas | 15 | 14 | 8 (variante GSQ-RCO Q3_K) |
| Agente de investigacion completado | 3/3 | 3/3 | 3/3 |
| Items clasificados correctamente (media de 2 evaluadores ciegos) | 45,7 | 45,7 | 45,0 |
| Gate coreano (3 prompts x 2 esfuerzos x 2 repeticiones) | 12/12 | 12/12 | 12/12 |

Las diferencias frente al original en P1 y P2 no resultaron significativas en pruebas pareadas con correccion de Holm, lo que no demuestra equivalencia. La tercera columna ilustra que calibrar solo con codigo, matematicas y herramientas en ingles destruye el coreano en este nivel de profundidad. La comparativa con la variante Q3_K no recortada proviene de una unica semilla (McNemar exacto p = 0,11) y mezcla formatos de cuantizacion y otro imatrix.

## Requisitos de hardware

- VRAM estimada: 14,5 GiB (14.822 MiB) a 8K de contexto con KV q8_0 y `-ot per_layer_token_embd=CPU`; 15,2 GiB con Vulkan a 32K y KV f16; 16,2 GiB con Vulkan a 131K y KV q8_0; 15,7 GiB con HIP (ROCm 7.2) a 32K.
- Peso en GPU de los pesos: 14,89 GiB frente a 19,11 GiB del original (-22 %), manteniendo 10,73 GiB de tabla de embeddings en RAM del sistema.
- GPU recomendadas: AMD RX 7900 XTX (24 GB) es la unica probada; el autor indica que no se ha probado en tarjetas de 16 GB. Por memoria estimada seria compatible con NVIDIA RTX 4090, A100 o H100, aunque no hay mediciones publicadas.
- Cabe en tarjeta de consumo de 24 GB (RX 7900 XTX); para 16 GB no hay validacion experimental.
- Opciones de despliegue: llama.cpp con Vulkan o HIP (ROCm 7.2), probablemente tambien con Ollama y otros frontends que consuman GGUF; el modelo declara compatibilidad con endpoints.
- Latencia y throughput: llama.cpp b3814 reporta 99,4-99,5 t/s en generacion cuando ambos modelos caben en la GPU (frente a 100,7 t/s del original); en respuestas cortas, 70 t/s en coreano y 115 t/s en ingles con Vulkan a 32K; 80 t/s (ko) y 112 t/s (en) con KV q8_0 a 131K; 72 t/s (ko) y 80 t/s (en) con HIP.
- Comando de lanzamiento recomendado: `llama-server -m Qwen4-35B-A3B-KoREAP-192-UD-IQ4_XS.gguf -ngl 999 -ot per_layer_token_embd=CPU -fa on --jinja -c 32768 --parallel 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original UD-IQ4_XS, Unsloth) | 48,1B totales, ~3B activos, 256 expertos | 131K | Perplejidad ko 13,09; codigo 15/20; P1 0,260 | Apache 2.0 | GGUF abierto |
| Qwen4-35B-A3B-KoREAP-192 (este archivo) | 48,1B totales, ~3B activos, 192 expertos | 131K | Perplejidad ko 16,14; codigo 14/20; P1 0,280 | Apache 2.0 | GGUF abierto |
| Variante REAP calibrada solo en ingles (mencionada en la model card) | 192 expertos por capa | 131K | P1 1,000; chrF++ 1,40; perplejidad ko 662,3 | Apache 2.0 | No distribuida en este repo |
| Variante GSQ-RCO Q3_K sin recortar (mencionada en la model card) | 256 expertos por capa | 131K | Codigo 8/20; agente 3/3; 45,0/47 items | No disponible | No disponible |

No se han publicado comparativas con otros modelos comerciales o abiertos de tamano equivalente fuera de la propia model card.

## Limitaciones y advertencias

- Los resultados se basan en una unica semilla por comparacion y en harnesses propios del autor; solo las diferencias grandes son fiables.
- La perplejidad aumenta tras el recorte (coreano de 13 a 16, ingles de 9 a 12) aunque las puntuaciones de tarea se mantengan.
- En las comprobaciones de carga, dos de tres respuestas cortas en coreano con el GGUF plano mostraron una palabra o frase rara.
- La comparativa de tareas agenticas y de codigo se realizo con un LoRA solo-coreano del autor que no se incluye en el repositorio; esos numeros no se han medido sin el LoRA.
- El modelo solo esta validado en AMD RX 7900 XTX con llama.cpp Vulkan e HIP (ROCm 7.2); no hay pruebas en GPU NVIDIA ni en tarjetas de 16 GB.
- Los metadatos heredados muestran el nombre y tamano originales (`general.name`, `general.size_label`), lo que puede confundir a herramientas de inventario.
- El algebra aritmetica y el codigo pueden activar la bandera de deriva P1 incluso en el modelo original; parte de la tasa observada no proviene del recorte.
- Dos de los 200 prompts de P1 estaban presentes en los datos de calibracion, lo que introduce posible contaminacion leve.
- La licencia Apache 2.0 permite uso comercial, pero la variante deriva de pesos de Qwen4 bajo esa misma licencia: conviene verificar los terminos del modelo fuente antes de productos finales.
- El recorte reduce capacidades en codigo (de 15 a 14 tareas) y en metricas de comprension del coreano; no es una sustitucion gratuita del original.
- Riesgo de alucinacion no medido en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kimtk44/Qwen4-35B-A3B-KoREAP-192-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia del metodo REAP: arxiv:2510.13999
- Archivos del repositorio: `Qwen4-35B-A3B-KoREAP-192-UD-IQ4_XS.gguf` (27,5 GB), `prune_manifest.json`, `LICENSE`
