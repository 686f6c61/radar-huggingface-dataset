# MATLOWAI/MiniMax-H3-Variable-Clock

## Resumen

MiniMax-H3-Variable-Clock es un conjunto de LoRAs de rango 16, flujos de trabajo para ComfyUI y documentación técnica publicados por MATLOWAI para el modelo de generación de vídeo MiniMax-H3 de MiniMaxAI. No es un modelo fundacional nuevo, sino un adaptador experimental que permite ejecutar MiniMax-H3 sobre un reloj temporal variable (denominado H3 True Clock / H3Stage2Clock), modificando la forma en que el modelo maneja el tiempo durante el proceso de difusión para producir movimiento más suave, sin parpadeos ni artefactos de ghosting en los límites de los chunks del VAE.

El trabajo se centra en una pila de dos pasadas (Stage-2 K=3) que combina ablaciones DeRoPE controladas, un bucle RYS (Repeat Your Self) con amortiguación y cuatro LoRAs dedicadas entrenadas sobre 108 clips de 27 fuentes de acción real y anime. La propuesta resuelve problemas concretos de generación de vídeo con MiniMax-H3: flashes blancos al inicio de chunk, ghosting de fondo, vibración vertical de cámara de 8 fotogramas y jitter de horizonte en planos con paneo.

El repositorio ocupa 2,0 GB, se distribuye bajo licencia MIT y acumula 866 descargas y 9 likes desde su creación a finales de noviembre de 2026. Es material de investigación publicado tal cual, con resultados de benchmark obtenidos de una sola semilla por clip de prueba, por lo que el propio autor advierte que debe leerse la documentación antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3, un transformer de difusión para text-to-video |
| Parámetros totales | No disponible (el adaptador es de rango 16 / alpha 16; el modelo base no reporta cifra en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; los clips de entrenamiento son de 124 fotogramas a 864×480) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (archivos LoRA de 235–284 MiB) |

## Arquitectura y entrenamiento

El adaptador se apoya en MiniMax-H3, un modelo de difusión text-to-video cuya arquitectura interna concreta no se detalla en la información disponible. La innovación principal reside en la manipulación del reloj temporal: en lugar de aplicar RoPE temporal de forma uniforme, el stack K=3 mantiene los Band 0–2 (periodos 3,8, 6,7 y 11,9 fotogramas) en la rejilla nativa del modelo y aplica reloj variable solo al Band 3 en adelante (periodo ≥ 21,2 fotogramas, más lento que el chunk VAE de 17 fotogramas de H3). Esto elimina flashes blancos en los inicios de chunk (t % 5 == 0), ghosting de fondo y la vibración vertical de cámara de 8 fotogramas que provocaba deformar el Band 2 bajo el esquema K=2 anterior.

El entrenamiento se realizó sobre 108 clips procedentes de 27 fuentes de acción real y anime, a resolución 864×480 y 124 fotogramas, con mesetas sostenidas de hold = 4 que promedian 5,46 inicios de chunk dentro de las mesetas, keep_bands = 3 y anchor_weight = 30. Se ejecutaron tres runs dedicados de 1.000 pasos (run_g, run_h, run_i) y más de 80 ablaciones DeRoPE controladas de Stage-2. La pila incorpora además una división en dos pasadas con handoff_sigma = 0,65: el reloj, el bucle RYS opcional y el LoRA K=3 se aplican solo en la Pass 1 (σ ≥ 0,80), mientras que la Pass 2 (σ ≤ 0,571) usa el modelo nativo puro con euler y DisableNoise. El bucle RYS, adaptado de la técnica de duplicación de capas medias popularizada en LLMs por David Noel Ng (2024), se convierte en un bucle residual amortiguado con α = 0,20 que reduce el jitter de horizonte entre 3 y 4 veces por debajo del clip fuente sin entrenamiento adicional.

## Capacidades

- Generación de vídeo text-to-video sobre MiniMax-H3 con control temporal fino mediante reloj variable.
- Movimiento suave y estabilizado: reducción de jitter de horizonte (dy_hf de 0,110–0,113 px frente a 0,75 px del clip fuente en planos con paneo).
- Eliminación de artefactos de chunk: sin flashes blancos al inicio de chunk, sin ghosting de fondo y sin vibración vertical de cámara de 8 fotogramas.
- Nitidez mejorada en contenido anime (sharpness de 2,323 en el clip pier, 2,7× más calmado que el antiguo run f en bamboo).
- Control de la nitidez y del salto entre chunks mediante cuatro LoRAs especializadas con distintos regímenes de entrenamiento.
- Refinamiento Predict-and-Perturb opcional mediante el nodo ComfyUI-SelfRefiningSamplerPlus con curva Identity-Locked para no re-rolar identidad ni ángulo de cámara en el paso 0.
- Integración con ComfyUI tanto en modo UI (arrastrar y soltar) como headless mediante flujos _api.json.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; es un adaptador específico de generación de vídeo.

## Casos de uso

- Producción de vídeo con paneo estabilizado: el LoRA k3_repeat_step1000_r16 mantiene el horizonte bloqueado (dy_hf 0,111 px, dy_mx 0,23 px) en planos de acción real con movimiento de cámara, útil para tomas de paisaje o travelling que de otro modo mostrarían deriva vertical.
- Animación anime con detalle fino: el LoRA k3_hisigma_flow_step1000_lateattn_r16 preserva bordes de espadas y chispas (bamboo held_dy_hf 0,354) en Pass 1, adecuado para planos de acción con elementos finos en movimiento rápido.
- Corrección de artefactos en pipelines existentes de MiniMax-H3: la pila K=3 con keep_fine_bands = 3 elimina flashes blancos en t % 5 == 0 y ghosting de fondo sin necesidad de reentrenar el modelo base, por lo que se puede insertar como etapa de post-proceso en flujos ya operativos.
- Generación de clips de 124 fotogramas a 864×480 para previsualización de storyboard: la combinación de dos pasadas con handoff_sigma = 0,65 permite obtener movimiento limpio en pocos pasos, con la Pass 2 en modelo nativo puro para evitar ghost boots a sigma bajo.
- Experimentación en ComfyUI con flujos listos para usar: los workflows stage2_derope_k3_rys_twopass.json (UI y _api.json) permiten a un equipo de I+D reproducir las recetas sin construir el grafo desde cero, solo con ComfyUI-MAINodes en la rama exp-stage2-rys.
- Investigación sobre control temporal en modelos de difusión de vídeo: las 80+ ablaciones DeRoPE documentadas en STAGE2_CLOCK_JOURNEY.md, incluidas las ocho hipótesis falsadas (sesgo de atención, máscaras de movimiento, DC-stripping, smear por flujo óptico, etc.), sirven como base metodológica para quienes estudian relojes temporales variables.
- Refinamiento de identidad en planos de personaje: con el nodo SelfRefiningSamplerPlus a sigma 0,973 y la curva Identity-Locked [[0.0, 0.0], [0.5, 1.0], [1.0, 0.5]] se evita re-rolar la identidad o el ángulo de cámara en el paso 0, útil en secuencias con personajes recurrentes.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor sobre clips de prueba, con una sola semilla por clip y 4–6 escenas. No son comparables con benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de generación de vídeo.

| Métrica / clip | LoRA destacado | Resultado | Referencia |
|---|---|---|---|
| dy_hf (pier, paneo) | k3_repeat_step1000_r16 | 0,111 px | 0,75 px del clip fuente |
| dy_mx (pier, paneo) | k3_repeat_step1000_r16 | 0,23 px | No disponible |
| dy_hf (pier, RYS) | k3_flow_step400_r16 | 0,110 px | No disponible |
| dy_hf (horizonte, all-around) | k3_hisigma_flow_step1000_lateattn_r16 | 0,113 px | No disponible |
| exSt (salida de stutter) | k3_hisigma_flow_step1000_lateattn_r16 | 1,63 | No disponible |
| midSt (pier) | k3_flow_step400_r16 | 1,48 | 1,51 del clip fuente |
| sharp (pier) | k3_hisigma_flow_step1000_r16 | 2,323 | No disponible |
| sharp (rooftop) | k3_repeat_step1000_r16 | 2,265 | No disponible |
| chunk jump (pier) | k3_hisigma_flow_step1000_r16 | 0,41 | No disponible |
| chunk jump (panrun) | k3_hisigma_flow_step1000_r16 | 1,12 | No disponible |
| held_dy_hf (bamboo, anime) | k3_hisigma_flow_step1000_lateattn_r16 | 0,354 | run f (2,7× más alto) |
| stutter a sigma 0,973 (panrun) | k3_flow_step400_r16 | 3,30 | No disponible |
| f147pk | k3_flow_step400_r16 | 2,15× | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base MiniMax-H3, cuyos requisitos no se detallan; los LoRA en sí pesan entre 235 y 284 MiB cada uno.
- GPU recomendadas: no disponible. El autor no especifica hardware de referencia para los flujos de ComfyUI.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del modelo base es el factor determinante y no se documenta aquí.
- Opciones de despliegue: ComfyUI (flujos UI .json y headless _api.json) con el nodo H3Stage2Clock del repositorio ComfyUI-MAINodes, rama exp-stage2-rys. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vídeo de este tipo.
- Latencia y throughput: no disponibles. El autor solo indica que la división en dos pasadas no añade pasos extra, pero no publica tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Variable-Clock (MATLOWAI) | LoRA + stack de inferencia sobre MiniMax-H3 | Rango 16 / alpha 16 (adaptador) | No disponible | MIT | Hugging Face, 866 descargas |
| MiniMax-H3 (MiniMaxAI) | Modelo base text-to-video | No disponible | No disponible | No disponible | Modelo base referenciado |
| Run f (legacy K=2, mismo autor) | Configuración previa del reloj variable | No aplica | No aplica | MIT (presumible) | Incluida en la documentación del repo |
| Otros modelos text-to-video de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye comparaciones con modelos de vídeo de terceros (por ejemplo, de otros laboratorios), por lo que la comparativa se limita al ecosistema MiniMax-H3 y a la versión legacy del propio autor.

## Limitaciones y advertencias

- Material de investigación publicado tal cual: los benchmarks provienen de una sola semilla por clip de prueba sobre 4–6 escenas, sin validación estadística; el autor recomienda leer la documentación antes de usar en producción.
- No es un modelo autónomo: requiere MiniMax-H3 como base y el nodo H3Stage2Clock de la rama experimental exp-stage2-rys de ComfyUI-MAINodes; sin esa dependencia los flujos no funcionan.
- Los LoRA K=3 deben cargarse solo en la Pass 1 (fuerza 1,0) y mantener la Pass 2 con el modelo nativo puro; usarlos en ambas pasadas puede reintroducir ghosting y desenfoque de extremidades.
- El bucle RYS amortiguado está pensado solo para Pass 1 (σ ≥ 0,80); aplicarlo en sigma bajo produce artefactos.
- El nodo SelfRefiningSamplerPlus es opcional y externo (repositorio de Alex240z); su disponibilidad y mantenimiento no dependen del autor.
- Riesgo de alucinación visual: como todo modelo de difusión de vídeo, puede generar contenido incoherente con el prompt, especialmente en escenas complejas o con muchos objetos; no se documentan sesgos específicos.
- Idiomas soportados no disponibles: no se especifica qué idiomas acepta el prompt de texto.
- Restricciones de licencia: el adaptador es MIT, pero el uso comercial depende también de la licencia del modelo base MiniMax-H3, que no se detalla en la información disponible.
- Ocho hipótesis documentadas como falsadas (sesgo de atención, máscaras de movimiento, DC-stripping, smear por flujo óptico, scale > 1,0, singletons alineados a token, ripple Nyquist del VAE de 4 fotogramas y trampas de anclaje de ventana progresiva) indican que el espacio de configuración es delicado y propenso a resultados engañosos si no se mide con cuidado.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/MiniMax-H3-Variable-Clock
- Guía Stage-2: docs/STAGE2_CLOCK_GUIDE.md (dentro del repositorio)
- Bitácora de ingeniería: docs/STAGE2_CLOCK_JOURNEY.md (dentro del repositorio)
- Repositorio de nodos ComfyUI-MAINodes (rama exp-stage2-rys): https://github.com/matlowai/ComfyUI-MAINodes/tree/exp-stage2-rys
- Nodo SelfRefiningSamplerPlus: https://github.com/Alex240z/ComfyUI-SelfRefiningSamplerPlus
- Modelo base: MiniMaxAI/MiniMax-H3 (referenciado en la model card; URL no proporcionada en la información disponible)
