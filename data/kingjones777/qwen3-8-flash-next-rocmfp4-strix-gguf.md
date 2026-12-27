# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF es una cuantización GGUF del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario kingjones777 y optimizada específicamente para el acelerador integrado AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151) con 128 GiB de memoria unificada. El paquete usa una mezcla de cuantización de 4 y 8 bits (ROCmFP4 para expertos, atención y capas recurrentes; Q8_0 para el embedding de entrada) con una media de 5,51 bits por peso y un tamaño de 121,83 GB, lo que permite ejecutar un modelo de aproximadamente 177 000 millones de parámetros en hardware de consumo AMD de gama alta.

Su relevancia radica en que resuelve un problema práctico: hasta ahora este tipo de modelos de gran tamaño solo eran viables en GPUs de datacenter con HBM. El repositorio incluye instrucciones para compilar un fork de llama.cpp (kingjones30/ROCmFPX) que añade el soporte de la arquitectura `qwen4exp` y los tipos de tensor ROCmFP4, además de parches para decodificación especulativa basada en predicción multi-token (MTP). La información disponible no detalla arquitectura interna, contexto o datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (según el runtime que carga el GGUF); detalles internos del modelo base no disponibles |
| Parametros totales | 176.943.899.520 (~177 000 millones) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la documentación del repositorio (el tag indica long-context; los ejemplos de despliegue usan `-c 32768`) |
| Tipos de cuantizacion | Mezcla ROCmFP4 (4,25-4,5 bits/peso), Q8_0 (8,5 bits/peso), Q6_K (6,56 bits/peso) y FP32 (32 bits/peso); media de 5,51 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (múltiples shards; el repo completo ocupa 221,6 GB) |

## Arquitectura y entrenamiento

La información disponible no documenta en profundidad la arquitectura interna del modelo base Qwen3.8-Flash-Next. Lo que sí se puede extraer de la model card del repositorio es que el modelo emplea una arquitectura denominada `qwen4exp`, que incluye expertos (probablemente un diseño MoE, dado que el repositorio distingue entre "expertos" y "capa de enrutamiento" o routers en la tabla de precisión), capas recurrentes, capas feed-forward y expertos compartidos. También incorpora un módulo de predicción multi-token (MTP head) que actúa como borrador en decodificación especulativa: el modelo principal verifica cada token propuesto, por lo que la salida no cambia.

En cuanto al entrenamiento, no se dispone de datos sobre número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO). La información sobre el proceso de cuantización es detallada: los expertos, la atención, las capas recurrentes y las capas feed-forward se almacenan en formato ROCmFP4 (4,25 bits/peso con una escala cada 32 pesos, o 4,5 bits/peso con dos escalas cada 32 pesos); el embedding de entrada usa Q8_0 (8,5 bits/peso, 54,40 GB); los routers y capas recurrentes criticas se mantienen en FP32 (0,26 GB). Esta receta se denomina STRIX y fue construida con un imatrix propio.

## Capacidades

- Generación de texto conversacional (pipeline etiquetado como `text-generation` y `conversational`).
- Razonamiento y procesamiento de contexto largo (el tag del repositorio indica `long-context`; los benchmarks del autor miden prompts de hasta 22 200 tokens).
- Soporte de decodificación especulativa mediante MTP head para acelerar la inferencia (+27,7 % medido con aceptación de 0,94 en contexto corto con un head Q8_0).
- Compatibilidad con endpoints estándar del ecosistema llama.cpp (`llama-server`, flag `--jinja` para plantillas de chat).
- No se dispone de información específica sobre soporte de tool calling, capacidades multimodales, agentes o multilingüismo del modelo base.

## Casos de uso

- Ejecución de un modelo de ~177B en un mini-PC AMD Ryzen AI Max+ 395 (Strix Halo, 128 GiB): la cuantización ROCmFP4 reduce el peso a 121,83 GB, permitiendo que el modelo resida en memoria unificada del chip en lugar de requerir GPUs de datacenter con HBM.
- Asistente conversacional local con contexto largo: los benchmarks del autor demuestran prompt processing de 1 909 tok/s en prompts de 14 400-22 200 tokens a través de Lemonade, lo que habilita conversaciones de múltiples turnos con historiales extensos sin coste de API externa.
- Investigación en privacidad de datos: al ejecutarse completamente en local, el modelo puede procesar documentos sensibles (médicos, legales, empresariales) sin salida a servidores externos.
- Desarrollo e integración con ecosistema llama.cpp: el repositorio incluye el runtime ROCmFPX (fork de llama.cpp) y parches de compilación, sirviendo como plataforma de referencia para experimentar con la arquitectura `qwen4exp` y el formato ROCmFP4.
- Aceleración con decodificación especulativa: combinado con los MTP heads del repositorio kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF, el modelo puede alcanzar 31,80 tok/s frente a 24,9 tok/s sin draft en contexto de 2 048 tokens, útil para aplicaciones interactivas que necesitan baja latencia de generación.
- Benchmarking de hardware AMD: los datos publicados (2 171 tok/s de prompt processing en un prompt de 8 192 tokens; 86,5 tok/s de generación en Lemonade) permiten usar el modelo como referencia para medir el rendimiento de diferentes versiones de ROCm (el autor advierte que ROCm 10.2 rinde ~8 % menos en prompt processing que ROCm 7.13).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación de conocimiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia, medidos por el autor en un Ryzen AI Max+ 395 (gfx1151) con 128 GiB:

| Metrica | Valor | Condiciones |
|---|---|---|
| Prompt processing | 2 171 tok/s | Prompt de 8 192 tokens, release 0.22.8, engine benchmark |
| Prompt processing | 2 063 tok/s | Prompt de 2 048 tokens, mismo benchmark |
| Prompt processing vía Lemonade | 1 909 tok/s | Prompts de 14 400-22 200 tokens |
| Generación | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de tres primeras peticiones, sin caché de prompt |
| Generación con MTP (Q8_0 head) | 31,80 tok/s vs 24,9 tok/s sin draft (+27,7 %) | Contexto 2 048, aceptación 0,94, build Uncensored FAST imatrix; medido sobre otro tier de la familia, no sobre este repositorio |

Advertencia del autor: con ROCm 10.2 el prompt processing es ~8 % menor (1 909 vs 2 062 tok/s en Lemonade) respecto a ROCm 7.13; la generación se mantiene estable.

## Requisitos de hardware

- VRAM/RAM: el repositorio completo ocupa 221,6 GB, pero los archivos cuantizados suman 121,83 GB; el chip objetivo es el Ryzen AI Max+ 395 con 128 GiB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 / Strix Halo (gfx1151) es el objetivo primario y el único con velocidades publicadas. Preview build menciona compatibilidad con RDNA 3 (gfx1100/1101/1102/1103), otras RDNA 3.5 (gfx1150/1152) y RDNA 4 (gfx1200/1201), sin velocidades publicadas.
- En GPUs con menos memoria que el modelo, llamita.cpp puede mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: llama.cpp mediante el fork ROCmFPX (kingjones30/ROCmFPX, rama main) con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. No funciona con llama.cpp estándar; requiere los tipos de tensor ROCmFP4 y la arquitectura `qwen4exp`. Ejecución vía Super Roc / Lemonade 0.26.6.
- Compilación: aplicar antes de `cmake` los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (si se usa `--spec-type draft-mtp`). El autor reporta 0 errores de compilación en gfx1151 verificado el 2026-08-27.
- Parámetros de ejecución de referencia para MTP: `--spec-type draft-mtp --spec-draft-n-min 0 --spec-draft-n-max 1 --n-gpu-layers-draft 99 -ngl 999 -fa on -np 1 -c 32768 --jinja` (con `-np 1` obligatorio con draft-mtp).
- Latencia y throughput: ver tabla de benchmarks (hasta 86,5 tok/s de generación y 2 171 tok/s de prompt processing en Strix Halo).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, salvo variantes de la misma familia:

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (ROCmFP4 STRIX GGUF) | ~177B (177 943 899 520) | no disponible | 2 171 tok/s prompt, 86,5 tok/s gen (Strix Halo) | qwen-community-1.0 | Hugging Face (GGUF, llama.cpp fork) |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next-MTP-Heads-GGUF (Q8_0 head) | head auxiliar | no aplica | +27,7 % con MTP, aceptación 0,94 | no disponible | Hugging Face (kingjones777) |
| Build Uncensored FAST (imatrix) | no disponible | no disponible | 24,9 → 31,80 tok/s con MTP (contexto 2 048) | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad estricta de runtime: los archivos no cargan en llama.cpp estándar. Requieren el fork kingjones30/ROCmFPX con soporte de arquitectura `qwen4exp` y tipos de tensor ROCmFP4, además de aplicar los parches antes de compilar.
- La etiqueta de precisión de Hugging Face puede mostrarse incorrecta porque la plataforma aún no reconoce los tipos de tensor ROCmFP4; la cifra real es 5,51 bits/peso según los headers del archivo.
- Re-descarga recomendada si se obtuvo el parche `qwen4exp-mtp-graph.patch` antes del 2026-09-17: la versión anterior aplicaba sin errores pero no compilaba (`graph_mtp` no declarado).
- Rendimiento penalizado (~8 %) con ROCm 10.2 en prompt processing; el autor recomienda compilar con ROCm 7.13.
- La licencia qwen-community-1.0 es una licencia comunitaria con condiciones específicas; no se dispone del texto íntegro en la información proporcionada, por lo que conviene revisarla antes de uso comercial.
- Las velocidades con MTP publicadas corresponden a otro tier de la familia Flash-Next (Uncensored FAST imatrix), no a este repositorio; la velocidad propia con MTP no ha sido medida.
- La información sobre sesgos, alucinación, idiomas soportados y contexto máximo del modelo base no está disponible.
- No se han publicado resultados de benchmarks de calidad (razonamiento, código, matemáticas) en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF
- Modelo base: Qwen/Qwen3.8-Flash-Next (en Hugging Face)
- Fork de llama.cpp con ROCmFP4 y `qwen4exp`: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFP4 (charlie12345/ROCmFPX): https://github.com/charlie12345/ROCmFPX
- MTP heads para Flash-Next: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Release de preview para otras GPUs AMD (Super Roc AMD Preview 1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad con otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Vídeo de demostración de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
