# MATLOWAI/MiniMax-H3-Variable-Clock

## Resumen
MiniMax-H3 Variable Clock es un conjunto de LoRAs de rango 16, workflows de ComfyUI y documentación técnica de ingeniería publicados por MATLOWAI para ejecutar el modelo base MiniMaxAI/MiniMax-H3 sobre un reloj temporal variable (los nodos `H3 True Clock` y `H3Stage2Clock`). El objetivo es conseguir cámara lenta y tramos con parada de movimiento ("holds") en generación de vídeo texto-a-vídeo sin provocar artefactos como flashes blancos al inicio de cada chunk, ghosting de fondo o vibración vertical de cámara.

El repositorio es una salida de investigación liberada tal cual, con 2.0 GB de pesos y documentación, 2324 descargas y 11 likes en el momento de la consulta. Su relevancia actual no reside en los LoRAs (que el propio autor ha desmentido como mejora) sino en la pila Stage-2 de dos pasadas con `keep_fine_bands = 3` y el bucle RYS amortiguado, que según las mediciones publicadas reduce el jitter de horizonte entre 3 y 4 veces respecto al clip fuente y elimina flash y ghosting, todo sin entrenamiento adicional.

La corrección del 24 de diciembre de 2026 es explícita: los cuatro LoRAs `K=3` no superan a ejecutar MiniMax-H3 sin LoRA, y tres son peores en pruebas con 24 clips por versión y `σ = 0.973`. La mejora real proviene de la configuración del reloj, no de los adaptadores.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre Difussion Transformer (DiT) de vídeo MiniMax-H3 |
| Parametros totales | No disponible (adaptadores LoRA de rango 16 / alpha 16; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (contexto temporal en frames: 124f a 864×480 en los datos de entrenamiento de los LoRAs) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (archivos `.safetensors` de 235 MiB y 284 MiB) |

## Arquitectura y entrenamiento
Los adaptadores son LoRAs de rango 16 con alpha 16 entrenados sobre 108 clips procedentes de 27 fuentes de imagen real y anime, a resolución 864×480 y 124 fotogramas, con mesetas de `hold = 4` que promedian 5.46 inicios de chunk dentro de los tramos retenidos, `keep_bands = 3` y `anchor_weight = 30`. Se entrenaron tres ejecuciones dedicadas de 1000 pasos (`run_g`, `run_h`, `run_i`) tras más de 80 ablaciones controladas de DeRoPE en Stage-2 (de `H3TimeSmear` a denoise parcial y `H3ExactRecover`).

La innovación técnica central no está en el LoRA sino en la pila de dos pasadas: `keep_fine_bands = 3` deja las bandas de RoPE temporal 0–2 en la rejilla nativa (periodos de 3.8, 6.7 y 11.9 frames) y solo relojea la banda 3 y superiores (periodo ≥ 21.2 frames, más lento que el chunk VAE de 17 frames de H3). Un split de dos pasadas con `handoff_sigma = 0.65` aplica el reloj, el bucle RYS y el LoRA opcional solo en la pasada 1 (`σ ≥ 0.80`) y entrega a stock nativo con `euler` y `DisableNoise` en la pasada 2 (`σ ≤ 0.571`). El bucle RYS amortiguado (`α = 0.20`) reejecuta un bloque intermedio (16–32 con `SelfRefiningSamplerPlus`, 20–36 sin él) y mezcla `h = h_save + 0.20 * (h_loop - h_save)`, adaptando a DiTs la técnica Repeat Your Self de LLMs.

## Capacidades
- Generación de vídeo texto-a-vídeo sobre el modelo base MiniMax-H3 con reloj temporal variable.
- Cámara lenta y tramos con movimiento retenido ("holds") mediante mesetas configurables.
- Control de bandas de RoPE temporal (`K=3`) para eliminar flashes blancos de inicio de chunk y ghosting.
- Bucle RYS amortiguado activable por presets durante la pasada de alto sigma.
- Refinamiento Predict-and-Perturb opcional con `ComfyUI-SelfRefiningSamplerPlus` y curva Identity-Locked.
- Compatibilidad con workflows de ComfyUI mediante el nodo `H3Stage2Clock` en la rama `exp-stage2-rys`.
- No disponible: capacidades de tool calling, agentes, razonamiento multilingüe, visión o audio (el repositorio es exclusivamente de adaptadores y documentación de vídeo).

## Casos de uso
- Producción de cámara lenta en vídeo generativo: configurando `keep_bands = 3` y el split de dos pasadas, el modelo mantiene la escena estable en los tramos lentos sin los flashes blancos que aparecen cuando se deforma la banda 2.
- Generación de tomas con horizonte calmado: el bucle RYS con `α = 0.20` reduce el jitter de horizonte entre 3 y 4 veces por debajo del clip fuente sin entrenamiento adicional, útil para planos de paisaje o interiores con líneas grandes.
- Efectos de tiempo bala o pausas dramáticas en publicidad: las mesetas `hold = 4` permiten sostener el movimiento de un personaje durante varios chunks con un promedio de 5.46 inicios de chunk dentro del hold.
- Integración en pipelines de ComfyUI: el nodo `H3Stage2Clock` expone presets de `K=3`, RYS y el divisor de dos pasadas, de modo que un usuario puede montar el flujo sin tocar código.
- Investigación sobre RoPE temporal en DiTs de vídeo: la rama `exp-stage2-rys` y las ocho hipótesis refutadas documentadas en `STAGE2_CLOCK_JOURNEY.md` sirven de punto de partida para experimentos de bandas temporales.
- Evaluación comparativa de adaptadores LoRA en vídeo: el repositorio incluye los protocolos de test (24 clips por versión, 8 escenas fuera de entrenamiento, 3 semillas, `σ = 0.973`) que el propio autor emplea para desmentir sus LoRAs, útil como plantilla metodológica.

## Benchmarks y rendimiento
Los únicos datos publicados son pruebas comparativas del propio autor con 24 clips por versión, 8 escenas no vistas en entrenamiento, 3 semillas nuevas y `σ = 0.973`. No hay resultados de benchmarks estándar como MMLU o HumanEval, que no aplican a un adaptador de vídeo.

| Version (24 clips cada una) | PSNR de similitud con la fuente fuera de la parte lenta (mayor es mejor) | Error de nitidez frente a la fuente (menor es mejor) |
|---|---:|---:|
| **Sin LoRA** | **12.21 dB** | **0.767** |
| `k3_flow_step400` | 12.20 dB (sin diferencia real, p = 0.48) | 0.764 (sin diferencia real, p = 0.86) |
| `k3_hisigma_flow_step1000_lateattn` | 12.04 dB (peor, p < 0.001) | 0.978 (peor, p < 0.001) |
| `k3_hisigma_flow_step1000` | 12.01 dB (peor, p < 0.001) | 1.095 (peor, p < 0.001) |
| `k3_repeat_step1000` | 12.01 dB (peor, p < 0.001) | 1.045 (peor, p < 0.001) |

Empezar por debajo (`σ = 0.923`) sin LoRA llevó a 15.56 dB y 0.430 en la misma prueba. Además, se publican métricas cualitativas de la primera lectura, una semilla por clip y no confirmadas: `dy_hf 0.113 px` de horizonte más calmado, `exSt 1.63` de tartamudeo al salir y `held_dy_hf 0.354` en hojas de bambú (2.7 veces más calmado que `run f`). Ninguna de estas últimas se ha validado con las pruebas posteriores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del LoRA es de 235 a 284 MiB y el repositorio completo ocupa 2.0 GB, pero no se indican requisitos del modelo base MiniMax-H3.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible. En los datos de entrenamiento se trabajó a 864×480 × 124 fotogramas, lo que sugiere una carga de vídeo moderada, pero no se especifica el hardware utilizado.
- Opciones de despliegue: los workflows se distribuyen para ComfyUI, con el nodo `H3Stage2Clock` disponible en la rama `exp-stage2-rys` del repositorio `ComfyUI-MAINodes`. vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Contexto temporal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-H3 (base) | DiT de vídeo texto-a-vídeo | Chunks VAE de 17 frames; bandas RoPE nativas con periodos 3.8, 6.7, 11.9 y 21.2 frames | No disponible en la información proporcionada | Modelo base sobre el que se aplica el LoRA | Funciona sin LoRA con mejores métricas que cualquiera de los cuatro adaptadores |
| MiniMax-H3 + `k3_flow_step400` | LoRA rango 16 | Mismo base con `keep_bands = 3` | MIT | 284 MiB en este repositorio | Estadísticamente equivalente a no usar LoRA (p = 0.48 y p = 0.86) |
| MiniMax-H3 + `k3_hisigma_flow_step1000_lateattn` | LoRA rango 16 con bloqueo de atención tardía (170/200 módulos) | Mismo base con `keep_bands = 3` | MIT | 235 MiB en este repositorio | Peor que sin LoRA en PSNR y nitidez (p < 0.001) |

No se han encontrado en la información proporcionada otros adaptadores comparables de reloj variable para modelos de vídeo.

## Limitaciones y advertencias
- Los cuatro LoRAs `K=3` no superan a ejecutar MiniMax-H3 sin LoRA, y tres son peores en pruebas con 24 clips por versión; el autor recomienda usar la pila sin LoRA.
- El repositorio es salida de investigación liberada tal cual, sin garantías de producción.
- Las métricas de la primera lectura (una semilla por clip, 4–6 escenas) no se confirmaron en las pruebas del 2 y 3 de diciembre.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en vídeo; no disponible.
- Limitaciones de contexto o idioma: no disponible.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo base MiniMax-H3 puede tener condiciones propias no especificadas en este repositorio.
- El requisito de `handoff_sigma = 0.65` implica obligatoriamente un flujo de dos pasadas; saltarse la segunda pasada reintroduce los artefactos de bajo sigma.
- El nodo `H3Stage2Clock` solo existe en una rama experimental (`exp-stage2-rys`), no en la rama principal de `ComfyUI-MAINodes`.
- No se especifican requisitos de hardware, latencias ni throughput, lo que impide planificar despliegues sin pruebas propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/MiniMax-H3-Variable-Clock
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Guía de configuración Stage-2: `docs/STAGE2_CLOCK_GUIDE.md` (dentro del repositorio)
- Bitácora de ingeniería Stage-2: `docs/STAGE2_CLOCK_JOURNEY.md` (dentro del repositorio)
- Rama experimental del nodo ComfyUI: https://github.com/matlowai/ComfyUI-MAINodes/tree/exp-stage2-rys
- Nodo de refinamiento opcional: https://github.com/Alex240z/ComfyUI-SelfRefiningSamplerPlus
- Referencia de la técnica RYS: Repeat Your Self (David Noel Ng, 2024), no se facilita URL en la información disponible.
