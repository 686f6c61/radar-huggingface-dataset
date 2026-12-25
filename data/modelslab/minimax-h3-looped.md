# ModelsLab/MiniMax-H3-Looped

## Resumen

MiniMax-H3-Looped (Looped-H3 v2.1 Hero) es un checkpoint unificado de generación conjunta de vídeo y audio construido por ModelsLab y MStudio sobre la familia MiniMax-H3. Se distribuye como un único repositorio de 85,1 GB que agrupa el DiT base Singularity V3, el delta de refinamiento pi-H3 1.5, el adaptador recurrente `LoopedH3V2Adapter` (87 MB, 45,4 M de parámetros), los VAE de vídeo y de audio estéreo a 32 kHz, el codificador de texto Qwen3-VL y los schedulers, de modo que la inferencia se lanza con una sola llamada `from_pretrained`.

El modelo resuelve dos problemas concretos del pipeline destilado de 4 pasos `pi-H3 1.5`: la pérdida de detalle en pasos de alto ruido y el ruido residual de audio en los pasos finales. Para lo primero aplica profundidad recurrente (recurrent-depth looped DiT): ejecuta los bloques Core `[22..38)` tres veces en los pasos 0 y 1, alcanzando 82 capas efectivas sin VRAM adicional del modelo base, y vuelve a `R=1` en los pasos de detalle. Para lo segundo congela el vídeo ya resuelto, rebobina solo el audio al paso 1 y ejecuta 11 pasos de audio con caché KV de vídeo y texto.

Es relevante ahora porque acerca la fidelidad de un maestro de 28 pasos (90 s en B200) a unos 28 s de generación, con suelo de silencio de -47,3 dB en el conjunto público frente a -29,3 dB del modelo destilado de producción, y mejora la tasa de acierto de voz inteligible de 50% a 100% en las seis muestras públicas evaluadas con Whisper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con adaptador de profundidad recurrente (looped DiT) sobre MiniMax-H3; VAE de vídeo, VAE de audio estéreo 32 kHz y codificador de texto Qwen3-VL |
| Parámetros totales | no disponible (solo se declara el adaptador `LoopedH3V2Adapter`: 45,4 M en BF16, 87 MB) |
| Parámetros activos | no disponible (no es MoE; el bucle recalcula bloques `[22..38)` con R=3, 82 capas efectivas en pasos 0-1) |
| Longitud de contexto | no disponible (vídeo nativo 1344×768, 124 fotogramas, 5,17 s; audio 32 kHz estéreo; los pasos de audio manejan ~414 tokens) |
| Tipos de cuantización | el DiT base se distribuye en int8 (`Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`); `adaln_affine.safetensors` y el adaptador en BF16; no se declaran otras cuantizaciones |
| Idiomas soportados | no disponibles (el codificador de texto es Qwen3-VL; la evaluación de voz se hace con Whisper `small.en`) |
| Licencia | minimax-h3-community-license (`license: other`) |
| Formato de pesos | safetensors, con código de modelado y configuración compatibles con la librería `diffusers` |

## Arquitectura y entrenamiento

El núcleo es el DiT Singularity V3 de MiniMax-H3, con atención densa cuDNN SDPA en los pasos de planificación macro y atención tipo Sol-Attn en los pasos de detalle. El adaptador `LoopedH3V2Adapter` añade bucle recurrente sobre los bloques `[22..38)` con `R=3` en los pasos 0 y 1 (rango de sigma 1,0 a 0,90), Video-Only Gated XSA, un módulo de audio dedicado (Dedicated Audio RAM), LoRA Core de rango 16 y LoRA recurrente de rango 8, más un ancla de reentrada en distribución (AnchorMix). El delta `pih3_step23_aligned/` se aplica sobre los pasos 2 y 3 y puede conmutarse por separado. El repositorio incluye además los módulos `vae/`, `audio_vae/`, `text_encoder/`, `tokenizer/`, `processor/`, `scheduler/` y `audio_scheduler/`.

La etapa de audio nativo con caché KV congela el vídeo con `v_sigma=0.0`, rebobina únicamente el audio al paso 1 (`a_sigma=0.692`, 0% de audio de `pi-H3`), cachea una sola vez `(K_vt, V_vt)` de vídeo y texto en búferes preasignados y ejecuta 11 pasos de audio de Singularity. La opción `lock_first_frame=True` (early-blend) fija `@still` en los pasos 0 a 2 y desruidos el fotograma 0 desde `sigma=0.22` en el paso 3.

No se han publicado en la información disponible los datos de entrenamiento: no hay cifra de tokens, composición del dataset ni detalle de etapas de RLHF o DPO. Los modelos base declarados son `MiniMaxAI/MiniMax-H3`, `DataifyResearch/Minimax-h3_Singularity_V3` y `Lakonik/pi-H3`.

## Capacidades

- Generación conjunta de vídeo y audio en un solo checkpoint, con resolución nativa 1344×768 y 124 fotogramas (5,17 s).
- Audio estéreo a 32 kHz generado de forma nativa junto al vídeo, con supresión del ruido de fondo en la banda inferior a 300 Hz (suelo de -47,3 a -53,5 dB, según conjunto y modo).
- Control de la estabilidad del primer fotograma mediante `lock_first_frame=True`, con SSIM de fotograma 0 de 0,85 a 0,96 y reducción de 47× en el desplazamiento de cámara.
- Refinamiento de detalle con el delta `pi-H3 1.5` conmutable en caliente en los pasos de bajo ruido.
- Inferencia guiada por texto, con codificador Qwen3-VL y su tokenizador y procesador incluidos.
- Inferencia compatible con `diffusers` y con código de inferencia propio publicado en GitHub.
- No se documentan en la información disponible capacidades de tool calling, uso como agente, soporte multilingüe explícito ni modalidad de entrada de vídeo aparte de la generación.

## Casos de uso

- Generación de clips publicitarios con sonido: el modelo produce en una sola pasada 5,17 s de vídeo 1344×768 y audio estéreo 32 kHz, lo que evita un segundo pipeline de locución y sincronización.
- Postproducción con presupuesto de cómputo acotado: con 28 s por clip en un B200 y un suelo de ruido equivalente al maestro de 28 pasos, resulta viable generar varias tomas por plano y elegir la mejor.
- Contenido con personajes o productos estáticos en cámara: la opción `lock_first_frame=True` mantiene SSIM de 0,85-0,96 en el fotograma 0 y un flujo óptico de 0,92× respecto al maestro, lo que conserva el movimiento sin deriva de encuadre.
- Generación de material con voz: la evaluación con Whisper `small.en` da 100% de acierto en el conjunto público y 75% en el conjunto de fallos duros, frente a 50% y 37,5% de `pi-H3 1.5`, lo que reduce el número de regrabaciones en clips con diálogo.
- Prototipado de escenas para previsualización de proyectos: el coste de una pasada de 4 pasos (18 s) y el de la versión con bucle y audio (28 s) permiten iterar sobre el guion antes de un render final.
- Integración como servicio vía API: ModelsLab ofrece el modelo detrás de su API y MStudio permite probarlo en vivo, lo que permite servir generación desde una aplicación sin gestionar la VRAM.
- Evaluación y benchmarking interno: el repositorio incluye `samples/` con MP4 comparativos antes y después en 768p con audio estéreo, útil como referencia reproducible para medir cambios de configuración.

## Benchmarks y rendimiento

Evaluación nativa a 1344×768, 124 fotogramas (5,17 s) con audio estéreo a 32 kHz, medida en 1×B200 en modo eager:

| Modelo | Tiempo (1×B200 eager) | Suelo de silencio p10 (público) | Suelo de silencio p10 (duro) | Acierto de voz público | Acierto de voz duro | 0 palabras (silencio) | LPIPS | Cortes duros | SSIM F0 en `@still` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Teacher-28 (oráculo) | 90,0 s | -47,3 dB | no disponible | 100% (6/6) | 75% (6/8) | 50% | 0,0000 | 2 | no disponible |
| Prod `pi-H3 1.5` (4 pasos) | 18,0 s | -29,3 dB | -31,0 dB | 50% (3/6) | 37,5% (3/8) | 0% | 0,2271 | 5 | 0,589 |
| Looped-H3 v2.1 Hero (R=3, sin pin + KV Audio) | 27,9 s | -47,3 dB | -53,5 dB | 100% (6/6) | 75% (6/8) | 75% | 0,1590 | 2 | 0,688 |
| Looped-H3 v2.1 Hero (R=3, Early-Blend + KV Audio) | 28,1 s | -47,9 dB | -51,7 dB | 100% (6/6) | 75% (6/8) | 75% | 0,1710 | 5 | 0,853 (0,940 público) |

Otras métricas declaradas por el autor: reducción del 30% en LPIPS frente al Teacher-28, reducción de 2,5× en cortes duros, 0,75 palabras alucinadas de media frente a 4,75 del Teacher-28 (6,3× mejor) y 84% menos que `pi-H3 1.5`. La etapa de audio con caché KV ejecuta 11 pasos sobre ~414 tokens en aproximadamente 4,3 s.

## Requisitos de hardware

- El repositorio ocupa 85,1 GB, por lo que se necesita almacenamiento en disco por encima de esa cifra más el espacio de caché de la librería `diffusers`.
- La medición publicada de tiempo de generación se ha realizado en una única GPU B200 en modo eager; no se publican cifras de VRAM.
- VRAM estimada para inferencia: no disponible. El checkpoint base se distribuye en int8 con componentes BF16, pero no se detalla el pico de memoria del pipeline completo.
- GPU recomendadas: no disponible. Únicamente hay datos empíricos sobre B200; no se declara compatibilidad con A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible. El tamaño del repositorio y la ausencia de cuantizaciones alternativas publicadas (GGUF, NF4, etc.) hacen que no se pueda confirmar.
- Opciones de despliegue: librería `diffusers` con `from_pretrained`, más el código de inferencia en GitHub de ModelsLab y el acceso gestionado vía API de ModelsLab y MStudio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,9 a 28,1 s por clip de 5,17 s en 1×B200 eager para Looped-H3 v2.1 Hero; 18,0 s para `pi-H3 1.5`; 90,0 s para el maestro de 28 pasos.

## Comparativa con modelos similares

| Modelo | Relación con esta ficha | Tiempo por clip (B200 eager) | LPIPS | Voz pública | Suelo de silencio p10 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Teacher-28 (maestro de 28 pasos de la familia MiniMax-H3) | Oráculo de referencia | 90,0 s | 0,0000 | 100% | -47,3 dB | no disponible | no disponible |
| Prod `pi-H3 1.5` (4 pasos) | Predecesor destilado | 18,0 s | 0,2271 | 50% | -29,3 dB | no disponible | no disponible |
| Looped-H3 v2.1 Hero (este modelo) | Versión con bucle recurrente y audio KV | 27,9-28,1 s | 0,1590-0,1710 | 100% | -47,3 a -47,9 dB | minimax-h3-community-license | Hugging Face, API de ModelsLab, MStudio |
| MiniMax-H3 (modelo base) | Modelo base de MiniMaxAI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada para comparar con otros generadores vídeo-audio de la competencia (por ejemplo, familias Veo o Kling); los comparables documentados se limitan a la propia familia MiniMax-H3.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor sobre conjuntos de 6 y 8 clips; los tamaños de muestra son pequeños y no están disponibles los conjuntos ni las métricas por clip.
- El rendimiento se ha medido con Whisper `small.en` como evaluador del habla, lo que introduce el sesgo del evaluador; no se declara evaluación en idiomas distintos del inglés.
- Riesgo de alucinación no cuantificado en texto ni en audio fuera de la métrica de palabras alucinadas en voz (0,75 de media en el conjunto de fallos duros).
- Sesgos conocidos: no disponibles.
- La licencia es `minimax-h3-community-license` con etiqueta `license: other`; no se distribuye el texto de la licencia en la información disponible, por lo que hay que revisar sus condiciones antes de cualquier uso comercial o de redistribución.
- El repositorio hereda pesos de tres modelos base (`MiniMaxAI/MiniMax-H3`, `DataifyResearch/Minimax-h3_Singularity_V3`, `Lakonik/pi-H3`), con licencias no verificadas en esta ficha.
- El checkpoint tiene 85,1 GB y el modelo base se distribuye en int8; no hay cuantizaciones oficiales ni soporte declarado para GPU de consumo.
- La generación está fijada a 1344×768 y 124 fotogramas en las mediciones; no se documenta soporte de otras resoluciones, duraciones o relaciones de aspecto.
- El modo Early-Blend mejora el SSIM del fotograma 0 (0,853 frente a 0,688) pero empeora LPIPS (0,1710 frente a 0,1590) y aumenta los cortes duros de 2 a 5; hay que elegir el modo según el caso de uso.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta y una antigüedad de minutos, por lo que no hay evidencia de uso en producción ajena al autor.

## Enlaces

- Hugging Face: https://huggingface.co/ModelsLab/MiniMax-H3-Looped
- Código de inferencia (GitHub): https://github.com/ModelsLab/MiniMax-H3-Looped
- ModelsLab: https://modelslab.com
- MStudio: https://mstudio.ai
- Modelos base referenciados: `MiniMaxAI/MiniMax-H3`, `DataifyResearch/Minimax-h3_Singularity_V3`, `Lakonik/pi-H3`
- Muestras comparativas (incluidas en el repositorio): `samples/v2_show_01_silent_portrait_trap/`, `samples/v2_show_02_silent_chef_hands/`
- Artículo o paper técnico: no disponible
