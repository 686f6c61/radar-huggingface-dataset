# MATLOWAI/MiniMax-H3-Variable-Clock

## Resumen

MiniMax-H3-Variable-Clock es un conjunto de adaptadores LoRA de rango 16, flujos de trabajo para ComfyUI y documentación de ingeniería publicados por MATLOWAI para ejecutar el modelo de generación de vídeo MiniMax-H3 sobre un reloj temporal variable (denominado "H3 True Clock" / "H3Stage2Clock"). El objetivo es conseguir cámara lenta y cambios de velocidad temporal en vídeo generado por texto sin los artefactos típicos de estas técnicas: flashes blancos al inicio de cada fragmento, ghosting de fondo y vibración vertical de cámara de 8 fotogramas.

El paquete se compone de una pila de dos pasadas con `keep_fine_bands = 3` (K=3), un bucle RYS ("Repeat Your Self") amortiguado de bloque intermedio y cuatro LoRAs entrenados con 108 clips de 27 fuentes (acción real y anime). Es relevante ahora porque el propio autor ha publicado una corrección el 24 de diciembre de 2026 en la que retira su afirmación inicial: en una prueba más rigurosa (8 escenas fuera de entrenamiento, 3 semillas nuevas, 24 clips por versión, σ = 0.973) ninguno de los cuatro LoRA supera a ejecutar sin LoRA, y tres son peores. La página es, por tanto, más valiosa como registro de ingeniería reproducible y de resultados negativos que como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 16, alpha 16) sobre el modelo base de difusión de vídeo MiniMax-H3 (DiT, según las referencias a bloques y RoPE temporal) |
| Parametros totales | No disponible (el repo ocupa 2.0 GB; cada safetensors individual mide entre 235 MiB y 284 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los clips de entrenamiento son de 124 fotogramas a 864×480) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (la tarea es text-to-video; los prompts son texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA); flujos de trabajo en ComfyUI |

## Arquitectura y entrenamiento

El objeto técnico es un parche sobre el mecanismo de RoPE temporal de MiniMax-H3. La pila K=3 deja intactas las bandas temporales 0–2 en la rejilla nativa del modelo (periodos de 3.8, 6.7 y 11.9 fotogramas) y solo aplica el reloj variable a la banda 3 en adelante (periodo ≥ 21.2 fotogramas, más lento que el fragmento de 17 fotogramas del VAE de H3). Según el autor, esto elimina los flashes blancos en `t % 5 == 0`, el ghosting de fondo y la vibración vertical causada al deformar la banda 2 con la configuración anterior K=2.

Sobre esa base se añade un reparto en dos pasadas (`handoff_sigma = 0.65`): el reloj, el bucle RYS y el LoRA opcional solo actúan en la pasada 1 (σ ≥ 0.80) y la pasada 2 vuelve al muestreador nativo con `euler` y `DisableNoise` (σ ≤ 0.571). El bucle RYS adapta la técnica "Repeat Your Self" (David Noel Ng, 2024) a un bucle residual amortiguado (`h = h_save + 0.20 * (h_loop - h_save)`) replicando una rebanada de bloques intermedios (16–32 con `SelfRefiningSamplerPlus`, 20–36 sin él). Los LoRA se entrenaron con 108 clips de 27 fuentes, a 864×480 y 124 fotogramas, con hold sostenido de 4 y `anchor_weight = 30`. No se documenta número de tokens, composición del dataset ni uso de RLHF o DPO, lo que es coherente con el entrenamiento de adaptadores de difusión.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`) mediante el modelo base MiniMax-H3.
- Control de velocidad temporal: cámara lenta y reloj variable sobre la banda temporal de RoPE.
- Reparto en dos pasadas con punto de traspaso configurable (`handoff_sigma`).
- Bucle RYS amortiguado de bloque intermedio sin entrenamiento (α = 0.20), pensado para reducir el jitter de horizonte un factor de 3 a 4 respecto al clip original.
- Refinamiento opcional predict-and-perturb a σ fijo con `ComfyUI-SelfRefiningSamplerPlus` (curva Identity-Locked `[0, 2, 1]` en tomas de anime o personaje).
- Integración con ComfyUI: flujos de trabajo incluidos y nodo experimental `H3Stage2Clock` en la rama `exp-stage2-rys` de `ComfyUI-MAINodes`, con tres correcciones de errores en `motion.py` y pruebas unitarias.
- No se documentan capacidades de tool calling, agentes, multimodalidad de entrada (visión/audio) ni multilingüismo.

## Casos de uso

- Cámara lenta en vídeo generado: aplicar el reloj variable en la pasada 1 con K=3 para obtener remapeos temporales sin los flashes blancos en los bordes de fragmento del VAE.
- Postproducción de clips con cambios de velocidad: usar el mapa de hold (`hold = 4` en el entrenamiento) para sostener segmentos concretos y acelerar el resto sin reentrenar.
- Investigación sobre control temporal en modelos de difusión de vídeo: la página documenta 80+ ablaciones de DeRoPE de segunda etapa (`H3TimeSmear` → denoise parcial → `H3ExactRecover`), útil como base reproducible para validar hipótesis.
- Integración en pipelines ComfyUI: el repositorio incluye flujos de trabajo y el nodo `H3Stage2Clock` con el reparto de dos pasadas ya incorporado, lo que permite montar un flujo de trabajo reutilizable sin escribir nodos propios.
- Evaluación de técnicas de bucle tipo RYS en DiT: el bucle residual amortiguado sobre bloques intermedios es un punto de partida con parámetros concretos (α = 0.20, rebanadas 16–36) aplicable a otros DiT de vídeo.
- Auditoría de resultados negativos: la corrección del 24 de diciembre y el documento `STAGE2_CLOCK_JOURNEY.md` (8 callejones sin salida falsificados medida a medida) sirven como guía para evitar técnicas que consumen tiempo de GPU sin mejora demostrable.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del 2 y 3 de diciembre de 2026: 8 escenas no incluidas en entrenamiento, 3 semillas nuevas, 24 clips por versión y σ = 0.973. La métrica "likeness outside the slow part" es PSNR (más alto es mejor) y "sharpness error against the source" es un error (más bajo es mejor).

| Version (24 clips) | PSNR (dB) | Sharpness error |
|---|---:|---:|
| Sin LoRA | 12.21 | 0.767 |
| `k3_flow_step400` | 12.20 (p = 0.48) | 0.764 (p = 0.86) |
| `k3_hisigma_flow_step1000_lateattn` | 12.04 (peor, p < 0.001) | 0.978 (peor, p < 0.001) |
| `k3_hisigma_flow_step1000` | 12.01 (peor, p < 0.001) | 1.095 (peor, p < 0.001) |
| `k3_repeat_step1000` | 12.01 (peor, p < 0.001) | 1.045 (peor, p < 0.001) |

Un resultado adicional: sin LoRA y partiendo de σ = 0.923 se alcanzaron 15.56 dB y 0.430 de error de nitidez, sensiblemente mejores que cualquiera de las configuraciones evaluadas a σ = 0.973. Las cifras de "primera impresión" que aparecen en la tabla de LoRA del repositorio (una semilla por clip) están explícitamente desmentidas por el propio autor. No hay benchmarks de tipo MMLU, HumanEval o GSM8K porque la tarea no es de texto.

## Requisitos de hardware

- Los adaptadores LoRA en sí ocupan entre 235 MiB y 284 MiB cada uno, con un repositorio completo de 2.0 GB.
- La VRAM real la determina MiniMax-H3 como modelo base, no los LoRA; la model card no publica requisitos de VRAM del base.
- No se indica compatibilidad con GPU concretas (A100, H100, RTX 4090); el flujo está pensado para ComfyUI, lo que en la práctica implica tarjetas con capacidad para el modelo base.
- El repo no ofrece variantes cuantizadas (no hay GGUF) ni despliegue documentado con vLLM, llama.cpp, Ollama o TGI, al ser un modelo de vídeo de difusión.
- Los clips de referencia se generan a 864×480 y 124 fotogramas; los tiempos de generación por clip no están publicados.
- No se documentan latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATLOWAI/MiniMax-H3-Variable-Clock | LoRA de reloj temporal | No disponible (adaptador, repo 2.0 GB) | 124 fotogramas en entrenamiento | MIT | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo base (sin reloj variable) | No disponible | No disponible | No disponible | Hugging Face |
| Configuración K=2 legacy (`run f`) | Versión anterior con reloj variable | Adaptador | 124 fotogramas | No disponible | Incluida en el repo (legacy) |
| `ComfyUI-SelfRefiningSamplerPlus` | Nodo complementario, no modelo | No aplica | No aplica | No disponible | GitHub |

No se dispone de comparacions cuantitativas con otros paquetes de cámara lenta para modelos de vídeo abiertos en la información proporcionada.

## Limitaciones y advertencias

- Los cuatro LoRA K=3 no mejoran la ejecución sin LoRA; tres de ellos son estadísticamente peores (p < 0.001) en la evaluación de 24 clips. El autor recomienda usar la pila K=3 sin LoRA.
- Las cifras de la tabla de LoRA de la model card corresponden a una sola semilla por clip y no están confirmadas.
- La página se describe a sí misma como salida de investigación publicada "tal cual", y pide leer los documentos antes de llevar nada a producción.
- Reducir el σ inicial (de 0.973 a 0.923) tiene un efecto mayor que cualquier LoRA: 15.56 dB frente a 12.21 dB. Es fácil atribuir a los adaptadores una mejora que proviene de la configuración del muestreador.
- Toda la documentación de ablaciones se centra en 8 escenas y 3 semillas; el riesgo de sobreajuste de los hiperparámetros al conjunto de prueba es alto.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base, que no se documentan en esta página.
- La licencia MIT cubre el repositorio de adaptadores y código; la licencia del modelo base MiniMax-H3 no consta en la información disponible y debe comprobarse por separado antes de uso comercial.
- La rama `exp-stage2-rys` de `ComfyUI-MAINodes` es experimental, no una versión estable.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/MiniMax-H3-Variable-Clock
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Guía de la pila de segunda etapa: `docs/STAGE2_CLOCK_GUIDE.md` (dentro del repositorio)
- Diario de ingeniería: `docs/STAGE2_CLOCK_JOURNEY.md` (dentro del repositorio)
- Nodo y rama experimental: https://github.com/matlowai/ComfyUI-MAINodes/tree/exp-stage2-rys
- Nodo de refinamiento: https://github.com/Alex240z/ComfyUI-SelfRefiningSamplerPlus
