# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF es una cuantización en 4 bits (ftype 104, `Q4_0_ROCMFP4_FAST_COHERENT`) del modelo multimodal `ornith-ai/Ornith-1.5-35B-A3B`, publicada por el usuario kingjones777. Se trata de un MoE de 35.505.251.456 parámetros totales empaquetado en un único archivo GGUF de 17,93 GiB (4,34 BPW) que conserva los embeddings de tokens y la cabeza de salida en Q6_K, con un diseño de escala única.

La ficha es relevante porque el artefacto está optimizado específicamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada), usando tipos tensoriales FP4/FP8 nativos de AMD que no existen en llama.cpp mainline. Requiere el fork ROCmFPX de llama.cpp o el motor Super Roc; no carga en Ollama, LM Studio ni llama.cpp estándar.

El modelo base soporta entrada de imagen y texto (`image-text-to-text`), ventana de contexto de 131.072 tokens y un modo de razonamiento con etiquetas think desactivable por petición. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen3.5-MoE, segun el metadato `qwen35moe.nextn_predict_layers`); multimodal imagen-texto |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | A3B (aproximadamente 3 B activos, segun la nomenclatura del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF ftype 104 `Q4_0_ROCMFP4_FAST_COHERENT` (4,34 BPW); embeddings de tokens y `output.weight` en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere build ROCmFPX-capable de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 35,5 B de parámetros totales y unos 3 B activos por token, lo que explica el rendimiento de generación en hardware de memoria unificada. La cabecera GGUF expone `qwen35moe.nextn_predict_layers = 1` con tensores `blk.40.nextn.*`, es decir, incluye una cabeza de borrador (draft head) para decodificación especulativa MTP dentro de los propios pesos base, sin necesidad de un modelo borrador separado. `tie_word_embeddings` es `false`, por lo que `output.weight` es un tensor independiente y la protección de cabeza aplicada durante la cuantización es efectiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La contribución técnica destacable de esta publicación es la cuantización: tipos tensoriales FP4/FP8 nativos de AMD (ROCmFP4/ROCmFPX) con layout de escala única, embeddings y cabeza en Q6_K, y verificación por lectura de cabecera tras la cuantización. También se documenta que la decodificación especulativa MTP resultó una pérdida neta en todas las configuraciones medidas (0,89-0,94x).

## Capacidades

- Generación de texto conversacional multirrondo.
- Comprensión de imágenes y texto combinados (`image-text-to-text`), con un proyector multimodal `mmproj-Ornith-1.5-35B-BF16.gguf`.
- Razonamiento en modo thinking, activable o desactivable por petición mediante `chat_template_kwargs.enable_thinking`.
- Tool calling / function calling: la model card reporta 7/8 en el modo required y 7/8 en el modo auto.
- Generación de código, con 75,3 tok/s medidos en dos prompts de código.
- Ventana de contexto larga (131.072 tokens) con caché de prompt: 6.962 de 6.986 tokens reutilizados en el segundo turno.
- Decodificación especulativa MTP opcional mediante la cabeza de borrador integrada (`--spec-type draft-mtp --spec-draft-ngl 999`, sin `--model-draft`).
- Idiomas: no disponible.

## Casos de uso

- Asistente local multimodal en Strix Halo: el modelo procesa imágenes y texto en una máquina con 128 GB de memoria unificada, con 131.072 tokens de contexto y unos 75 tok/s de generación, suficiente para uso interactivo de un solo usuario.
- Atención al cliente automatizada: conversaciones multirrondo con contexto largo, aprovechando la caché de prompt (6.962 de 6.986 tokens reutilizados en el turno 2) para reducir el coste de preprocesado en diálogos extensos.
- Generación de código en producción: soporta tool calling (7/8 en los modos required y auto) y puede integrarse en pipelines que invoquen herramientas o funciones externas; el rendimiento de código medido es de 75,3 tok/s.
- Análisis de documentos con imágenes: capturas, diagramas o páginas escaneadas combinadas con texto, gracias al pipeline `image-text-to-text` y al proyector mmproj en BF16.
- Evaluación e investigación de cuantizaciones FP4 en AMD: el artefacto sirve como referencia reproducible para comparar ftypes ROCmFP4 (104 frente a 106) y verificar la protección de cabeza en los archivos.
- Inferencia local sin GPU dedicada: al caber en memoria unificada de un Ryzen AI Max+ 395, permite desplegar un MoE de 35 B en un equipo de escritorio sin tarjeta gráfica independiente.
- Servidor compatible con endpoints: la etiqueta `endpoints_compatible` y el servidor `superroc serve` permiten exponer el modelo en localhost en el puerto 8080 con nombre de modelo servido configurable.

## Benchmarks y rendimiento

Mediciones realizadas en AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), 128 GB de memoria unificada, ROCm 7.2.4, Super Roc 0.20.0, una petición a la vez, 2 calentamientos descartados, mediana de 5 ejecuciones, 300 tokens.

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1893,3 |
| Prompt tok/s (p8k) | 1899,5 |
| Generacion tok/s (p1k) | 75,46 |
| Generacion tok/s (p8k) | 68,38 |
| Generacion de codigo tok/s | 75,3 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Medición de decodificación sin drafter (mediana de 5, mismas condiciones):

| Cuantizacion | run 1 | run 2 | run 3 | run 4 | run 5 | Mediana |
|---|---|---|---|---|---|---|
| 104 | 62,79 | 62,76 | 62,71 | 62,71 | 62,70 | 62,71 t/s |

Con decodificación especulativa MTP activada, el rendimiento cae a 55,59 t/s (0,89x), por lo que MTP supone una pérdida neta en todas las configuraciones medidas (0,89-0,94x).

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 17,93 GiB (4,34 BPW); el repositorio completo suma 20,2 GB. Se necesita memoria unificada o VRAM suficiente para el archivo más el proyector mmproj BF16 y la caché de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada y ROCm 7.2.4.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1. No hay velocidades publicadas para estos chips.
- GPU con menos memoria que el modelo: puede mantener algunas capas en memoria del sistema, a menor velocidad.
- GPU consumer: no hay datos de compatibilidad ni rendimiento en tarjetas NVIDIA consumer; el artefacto depende de tipos tensoriales ROCmFP4/ROCmFPX no presentes en llama.cpp mainline.
- Despliegue: Super Roc (`superroc serve`), builds ROCmFPX de llama.cpp, Lemonade (`lemonade pull Ornith-1.5-35B-A3B-ROCmFP4-FAST`) y toolboxes de Strix Halo de kyuz0. No carga en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: 62,71 t/s de generación sin drafter y 75,46 t/s con el comando documentado; 1893,3-1899,5 tok/s de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF (esta ficha) | 35,5 B (A3B) | 131.072 | 62,71 t/s sin drafter; 75,46 t/s segun comando | Apache 2.0 | GGUF, requiere ROCmFPX/Super Roc |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (ftype 106) | 35,5 B (A3B) | no disponible | no disponible | Apache 2.0 | GGUF ROCmFP4; embeddings Q5_K y `output.weight` en 4 bits |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,5 B (A3B) | no disponible | no disponible | Apache 2.0 | Pesos originales y GGUF del autor |
| mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF | 35,5 B (A3B) | no disponible | no disponible | no disponible | GGUF; mismos 753 tensores con 32 bytes extra de metadatos, no debe usarse como drafter |

## Limitaciones y advertencias

- Requiere un build de llama.cpp compatible con ROCmFPX o el motor Super Roc; los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en mainline. No carga en llama.cpp estándar, Ollama ni LM Studio.
- La decodificación especulativa MTP medida supone una pérdida neta (0,89-0,94x) en todas las configuraciones probadas.
- No se debe pasar `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como modelo borrador: carga un segundo modelo completo de 35 B.
- Solo hay velocidades medidas en Strix Halo (gfx1151); para el resto de GPU AMD en vista previa no hay datos publicados.
- En GPU con menos memoria que el modelo, parte de las capas se queda en memoria del sistema y el rendimiento baja.
- La protección de cabeza (Q6_K en `token_embd` y `output.weight`) debe solicitarse y verificarse en el archivo; no se deduce del nombre del ftype. Otro build público (ftype 106) usa embeddings Q5_K y `output.weight` en 4 bits pese a declarar preservación FP16.
- Idiomas soportados: no disponible.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de terceros (llama.cpp/ggml, MIT; ROCmFPX) tienen sus propias condiciones que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Build ROCmFP4 alternativo (ftype 106): https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
- Repo APEX-MTP-GGUF (no usar como drafter): https://huggingface.co/mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF
