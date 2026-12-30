# Mitzeee/Ornith-1.5-9B-Heretic-Dynamic6GB-MTP

## Resumen
Ornith-1.5-9B-Heretic-Dynamic6GB-MTP es una build GGUF de precisión mixta del modelo Ornith-1.5-9B-heretic (abliterado sobre Ornith-1.5-9B), publicada por Mitzeee en diciembre de 2026. El objetivo es permitir la ejecución en GPUs de gama doméstica con 6 GB de VRAM sin sacrificar en exceso calidad: el autor cifra el archivo en 4.926 GiB y 2 guantes de rendimiento medidos directamente en una RTX 4050 Laptop.

El modelo hereda la base conversacional de 9B parámetros de ornith-ai, conserva el proyector de visión (`mmproj`) del fork Heretic y le injerta la cabeza oficial de Multi-Token Prediction (MTP) del repositorio `ornith-ai/Ornith-1.5-9B-GGUF` para acelerar la decodificación mediante draft-mtp. Con cuantización en q4_0 de clave/valor y ventana de 60K tokens declarada por el autor en una tarjeta de 6 GB.

Es relevante para quienes quieren ejecutar un modelo de 9B multimodal con contexto mucho mayor que el habitual en hardware consumer, incluyendo thinking y llamadas a herramientas, sin necesidad de GPU profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen 3.5 (segmento `qwen35`, 33 bloques) con cabeza MTP (`qwen35.nextn_predict_layers = 1`) |
| Parametros totales | 9B (denominacion del modelo base; recuento oficial no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 60K tokens declarados por el autor en 6 GB VRAM (stress test real a 54,4K) |
| Tipos de cuantizacion | GGUF mixta: 184 F32, 148 IQ4_XS, 64 Q4_K, 36 Q5_K, 8 IQ3_S, 2 Q6_K (más 15 tensores del head MTP) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + No Claude License); pesos base bajo MIT |
| Formato de pesos | GGUF (`Ornith-1.5-9B-mx4900-MTP.gguf`, 4.926 GiB) y `mmproj-Ornith-1.5-9B-heretic-f16.gguf` para visión |

## Arquitectura y entrenamiento
Se trata de un transformer denso de la familia Qwen 3.5 de 9B parámetros, ajustado por `ornith-ai` como modelo conversacional y multimodal (pipeline `image-text-to-text`). Sobre esta base, el fork `Thunder13240/Ornith-1.5-9B-heretic-GGUF` aplica técnicas de abliteración ("heretic") para reducir rechazos, con `0/100` rechazos declarados y divergencia KL de `0.0376` frente al modelo base.

Esta build concreta de Mitzeee reconstruye el checkpoint en precisión mixta a partir del BF16 del fork, empleando una matriz de importancia (`llama-imatrix`) generada sobre un corpus mixto de 395.000 caracteres que cubre módulos de código, prosa, JSON, YAML, tablas Markdown, diffs unificados y trazas de tool-calls. La cuantización se hace con `llama-quantize --target-size 4900MiB --target-scoring estimated`, dejando margen para injertar 15 tensores `blk.32.*` (144 MiB) procedentes del MTP oficial de `ornith-ai`, restaurando así la cabeza de decodificación especulativa Multi-Token Prediction. No hay evidencia en la información proporcionada de RLHF/DPO adicional por parte del cuantizador.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (bloques "think").
- Comprensión de imágenes (image-text-to-text) mediante `mmproj` del fork Heretic.
- Generación y edición de código, incluidos diffs y edición literal sobre trazas de herramientas.
- Tool calling / function calling con validación de JSON en pruebas del autor.
- Agentes y razonamiento multi-paso con memoria de prompt y caché en disco.
- Decodificación especulativa MTP (`draft-mtp` + `ngram-mod`) con aceptación observada del 62% al 88%.
- Comportamiento "uncensored"/abliterado: menor tasa de rechazos en prompts sensibles (0/100 declarados).
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Asistentes de código en local: gracias al contexto de hasta 60K tokens y a la edición literal (DRY en 0,0), el modelo puede reescribir módulos completos o aplicar diffs sobre repositorios pequeños en un portátil con 6 GB de VRAM.
- Atención al cliente multimodal: el `mmproj` permite adjuntar capturas o fotos de productos y mantener conversaciones largas sin salir de la tarjeta.
- Agentes con tool-call en CI/CD: los `llama-server` con `--jinja` y JSON validado permiten orquestar llamadas a APIs en pipelines locales, como generación de changelogs o resúmenes de PRs.
- Depuración de prompts y trazas: la potente cobertura de calibración (JSON, YAML, diffs, tool-calls) favorece tareas de análisis de logs estructurados y generación de informes técnicos.
- Prototipado de asistentes de visión en periferia: escenarios como lectura de facturas o extracción de tablas en Edge sin GPU profesional, con el proyector cargado en CPU.
- Evaluación de técnicas de decodificación especulativa: al incorporar MTP oficial y un benchmark público de aceptación, sirve como base reproducible para investigar `draft-mtp` y `ngram-mod` en llama.cpp.
- Asistentes personales sin censura: el perfil abliterado (KL 0.0376 frente a base) es adecuado para dominios creativos o análisis sensible donde otros modelos rechazan por precaución excesiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en RTX 4050 Laptop 6 GB, 16 GB DDR5, `llama.cpp b13678`, con `-ngl 99 -np 1 --spec-type draft-mtp,ngram-mod --spec-draft-n-max 4 --no-reasoning-preserve -fa on -ctk q4_0 -ctv q4_0 -c 61440`, `mmproj` en CPU y DRY desactivado:

| Metrica | Resultado | Notas |
|---|---:|---|
| HumanEval completo (164 tareas) | 131 / 164 | Mejora a `Auto4500` (118/164), `Mixed4850` (126/164) y `pf4900` (126/164) |
| PPL held-out (código / prosa) | 2.7315 / 2.9460 | Calibración mixta evita degradación en prosa |
| Decode de código corto | 64,6–65,1 tok/s | Aceptación MTP 62,7%–64,4% |
| Thinking + herramientas multi-turno | 73–83 tok/s | Aceptación MTP 75%–88%, JSON de tool-calls válido |
| Prompt dual-needle 28,5K | 1.700 pp / 58,3–60,4 tg | 81,3% aceptación MTP, recall exacto, 5.829 MiB VRAM |
| Stress 54,4K | 1.511 pp / 38,0 tg | Recall dual-needle exacto, 5.841 MiB VRAM (79 MiB libres) |
| Reanudación de caché en disco (23,5K) | 0,72 s carga (1,92 s total) | Frente a 14,54 s de prefill en frío |

## Requisitos de hardware

- VRAM: ~4,93 GiB solo para pesos; el autor reporta 5,83–5,84 GiB pico con KV en q4_0 y 54,4K de contexto.
- GPU objetivo: RTX 4050 Laptop 6 GB (verificado por el autor); cabe también en RTX 3060 6 GB/12 GB, RTX 4060 8 GB, RTX 4070 y superiores. No se recomienda A100/H100 como objetivo principal, aunque puede ejecutarse.
- CPU: `mmproj` puede cargarse en CPU (`--no-mmproj-offload`) liberando VRAM; se recomienda ≥16 GB DDR5 como en el setup de referencia.
- Opciones de despliegue: `llama.cpp`/`llama-server` (comando recomendado en el README con `-fa on -ctk q4_0 -ctv q4_0 -c 61440 --cache-disk`), compatible con endpoints de tipo OpenAI; Ollama/vLLM no documentados en la información disponible.
- Throughput: 64–83 tok/s generación en 6 GB; 1.511–1.700 tok/s en prefill según longitud.

## Comparativa con modelos similares

| Modelo | Params | Contexto típico | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic-Dynamic6GB-MTP (esta build) | 9B | hasta 60K en 6 GB | HumanEval 131/164, 64–83 tok/s | MITNC-1.0 (pesos base MIT) | GGUF en HF, peso 4,93 GiB |
| `Auto4500` (variante auto-quant mencionada por el autor) | 9B | no disponible | HumanEval 118/164 | no disponible | GGUF |
| `Mixed4850` / `pf4900` (variantes auto-quant mencionadas) | 9B | no disponible | HumanEval 126/164 | no disponible | GGUF |
| Ornith-1.5-9B-heretic-GGUF (fuente) | 9B | depende de config llama.cpp | no disponible | MIT (según autor) | GGUF |
| Ornith-1.5-9B base (`ornith-ai`) | 9B | no disponible | no disponible | MIT | BF16/GGUF en HF |

## Limitaciones y advertencias

- Al ser una cuantización mixta a ~4,9 GiB, la degradación frente al BF16 es medible aunque acotada (KL 0.0376 frente al base según el autor); los benchmarks proceden del propio autor y no están reproducidos de forma independiente.
- La licencia MITNC-1.0 restringe el uso con herramientas de la familia Claude: revisar detenidamente el `LICENSE` antes de emplear este checkpoint en producción.
- Modelo "uncensored": la abliteración reduce rechazos, pero no elimina el riesgo de contenido inapropiado, sesgos o alucinaciones; no se debe usar sin moderación en aplicaciones expuestas al público.
- La ventana de 60K es una cifra declarada para 6 GB con KV en q4_0; en configuraciones distintas (fp16 KV, batch grande) será menor y la precisión decae con contexto muy largo aunque el recall con `needle` haya sido exacto.
- Riesgo de degradación en idiomas distintos del inglés y del chino: la información proporcionada no documenta idiomas soportados.
- El head MTP proviene del GGUF oficial, no del fork Heretic; pequeñas desviaciones estilísticas entre cabeza y modelo base son posibles.
- `DRY` debe permanecer a 0,0: el autor advierte que penalizar repeticiones rompe las ediciones literales y las trazas de herramientas.
- Con `--cache-disk`, cerrar `llama-server` limpiamente para volcar la caché; de lo contrario se pierde el ahorro de prefill.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Mitzeee/Ornith-1.5-9B-Heretic-Dynamic6GB-MTP
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial con MTP: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Fork Heretic y `mmproj`: https://huggingface.co/Thunder13240/Ornith-1.5-9B-heretic-GGUF
