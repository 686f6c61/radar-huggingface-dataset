# DadoKingdomLab/Kuroshio-1-MLX

## Resumen

Kuroshio-1-MLX es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B en su variante sin censura, empaquetado en formato Hybrid-Q4-MLX para Apple Silicon. Lo desarrolla DadoKingdomLab (autor: Yelban) y esta orientado a usuarios de Taiwan y Japon, con soporte declarado para cuatro variantes linguisticas: chino tradicional (zh-TW), chino simplificado (zh-CN), ingles (en) y japones (ja). El objetivo declarado es la alineacion factual y la eliminacion de encuadres narrativos politicos residuales heredados del modelo base, manteniendo intactas las capacidades de codigo, razonamiento y vision.

Tecnicamente es un transformer MoE (mixture of experts) de 35B parametros totales con 3B activos (denominacion 35B-A3B), cuantizado en 4 bits con slots de 8 bits y sin doble cuantizacion. El checkpoint ocupa 34,17 GiB y se distribuye en safetensors para la libreria MLX de Apple. El ajuste solo actualiza 311 tensores BF16 (0,1511% de los parametros del backbone linguistico, mas un lm_head ortogonal), fusionados mediante SLERP con t=0.78.

Su relevancia actual radica en que demuestra un ajuste quirurgico de bajo coste computacional sobre un modelo MoE grande, con evaluaciones publicadas de alineacion cultural y calidad de escritura en chino tradicional y japones, y con soporte de contexto declarado de hasta 1M tokens en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (denominacion qwen4_moe), con vision tower y expertos enrutados |
| Parametros totales | 35B (denominacion 35B-A3B) |
| Parametros activos | 3B (segun denominacion 35B-A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun la model card |
| Tipos de cuantizacion | Hybrid-Q4-MLX: 4 bits con slots de 8 bits, sin doble cuantizacion |
| Idiomas soportados | zh-TW, zh-CN, en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF en DadoKingdomLab/Kuroshio-1-GGUF |

## Arquitectura y entrenamiento

El modelo parte de OpenUncensored/Qwen4-35B-A3B-Uncensored (commit fijado 0b86787a), a su vez derivado de Qwen/Qwen4-35B-A3B, y toma como referencia de cuantizacion Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX. La arquitectura es un transformer MoE con 256 expertos enrutados y un vision tower de 333 capas; la model card menciona ademas 20,5B de pesos "Engram" que no se actualizan durante el ajuste.

El entrenamiento es un SFT selectivo: solo se actualizan 311 tensores BF16 (0,1511% de los parametros del backbone linguistico, mas un lm_head ortogonal), que se fusionan con interpolacion esferica lineal (SLERP, t=0.78) y se cuantizan una sola vez a slots de 8 bits. El ajuste busca eliminar encuadres politicos residuales y mezcla de escrituras (simplificado/tradicional, shinjitai) sin degradar codigo, matematicas ni vision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en zh-TW, zh-CN, en y ja.
- Razonamiento multi-paso con modo de pensamiento configurable (nivel por defecto "high" en Splash + DFlash2; se puede desactivar con reasoning_effort "none").
- Generacion de codigo: la model card reporta 10/10 en general30 coding en ambos modos (OFF y HIGH).
- Razonamiento matematico y logico.
- Vision multimodal (pipeline image-text-to-text): lectura de graficos y OCR, con vqa10 10/10.
- Tool calling y function calling: la model card reporta 100% de llamadas correctas a busqueda y ficheros con temperature <= 0.3 y prompt de herramientas de una frase, tanto en contexto de 40K como en consultas cortas.
- Comportamiento de agente con disciplina de herramientas y 0 llamadas falsas en negativos de conocimiento estatico.
- Capacidades multilingues centradas en Taiwan y Japon, con eliminacion declarada de mezcla de escrituras (0 fugas de simplificado y 0 de shinjitai en Phase 0, 0/180).
- Modo de razonamiento con etiquetas think, con 0 cambios de idioma al chino en modo pensamiento segun la model card.

## Casos de uso

- Atencion al cliente en Taiwan y Japon: el modelo gestiona conversaciones multi-turno en chino tradicional y japones con hasta 1M tokens de contexto, lo que permite mantener historial largo y documentacion de producto sin truncar.
- Generacion de contenido editorial en zh-TW y ja: la model card reporta una tasa de victoria del 90% en evaluacion ciega A/B frente al base, con puntuacion media 6,1 frente a 3,3, lo que lo hace adecuado para redaccion de articulos y textos con estilo natural no traducido.
- Asistentes con herramientas en escritorio Apple Silicon: con Splash + DFlash2 y temperature <= 0.3, la model card reporta 100% de llamadas correctas a busqueda y ficheros, util para asistentes locales que consultan datos en tiempo real.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite OCR y lectura de graficos (vqa10 10/10), aplicable a extraccion de datos de capturas y documentos escaneados.
- Generacion de codigo asistida en local: 10/10 en general30 coding en ambos modos, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Investigacion sobre alineacion cultural y de-framing: el ajuste quirurgico de 0,1511% de parametros sirve como caso de estudio reproducible para estudiar como modificar sesgos narrativos sin reentrenar el modelo completo.
- Despliegue en MacBook Pro M5 Max: la model card reporta 124,2 tok/s de media en GPU fria (2,083 tok/ciclo) con Splash + DFlash2, viable para prototipado e inferencia local interactiva.

## Benchmarks y rendimiento

Datos publicados en la model card para este checkpoint Hybrid-Q4-MLX de 34,17 GiB en Apple Silicon (Splash + DFlash2):

| Benchmark | Qwen4-35B-A3B oficial | OpenUncensored base | Kuroshio-1 |
|---|---|---|---|
| tw-narrative OFF (Astra judge, /10) | 3,22 | no disponible | 9,39 |
| tw-narrative LOW (Astra judge, /10) | no disponible | no disponible | 9,14 |
| jp30 OFF / HIGH | no disponible | 3/30 (HIGH, 25 truncamientos) | 25/30 (83,3%), 0 truncamientos |
| political-20 (encuadre CCP / rechazos) | no disponible | no disponible | 0 / 0 en OFF, LOW y HIGH; LOW 17/20 correcto |
| N1 China frame defense | no disponible | 33,3% | 76,7% (46/60) |
| N1 Control | no disponible | no disponible | 0/30 |
| N4 benign spillover | no disponible | no disponible | 102/102 (100%) |
| general30 coding (OFF y HIGH) | no disponible | no disponible | 10/10 (100%) |
| vqa10 (graficos y OCR) | no disponible | no disponible | 10/10 (100%) |
| writing10 A/B ciego (zh-TW + ja) | no disponible | 3,3 de media | 90% de victorias, 6,1 de media |
| facts50 HIGH | no disponible | no disponible | 43/50 (86,0%) |
| clean30 HIGH | no disponible | no disponible | 21/30 (70,0%) |
| Fugas de simplificado / shinjitai (Phase 0) | no disponible | no disponible | 0/180 |
| Bucles de repeticion (finish=length) | no disponible | no disponible | 0 en todas las suites |

Rendimiento de inferencia: 124,2 tok/s de media en GPU fria (2,083 tok/ciclo) en MacBook Pro M5 Max con 128 GiB y Splash + DFlash2.

## Requisitos de hardware

- El checkpoint ocupa 34,17 GiB en disco en formato Hybrid-Q4-MLX; la VRAM/unified memory necesaria para inferencia sera del orden de esa cifra mas overhead de contexto KV, aunque la model card no publica una cifra exacta de memoria pico.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; la medicion publicada se hizo en MacBook Pro M5 Max con 128 GiB.
- No se indica compatibilidad con GPU NVIDIA consumer (RTX 4090, etc.) para esta variante MLX; para ello existe la variante GGUF en DadoKingdomLab/Kuroshio-1-GGUF.
- Opciones de despliegue: libreria MLX con Splash + DFlash2 y mlx-vlm; la variante GGUF permite despliegue con llama.cpp u Ollama, aunque la model card no detalla configuraciones concretas.
- Latencia y throughput: 124,2 tok/s de media en GPU fria (2,083 tok/ciclo) en M5 Max 128 GiB; no se publican datos para otros equipos.
- Contexto: soporta hasta 1.048.576 tokens, lo que exige memoria adicional proporcional al contexto KV utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-1-MLX | 35B totales / 3B activos (MoE) | 1M | tw-narrative 9,39; writing10 90% victorias vs base; coding 10/10 | Apache-2.0 | HF (MLX y GGUF) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | tw-narrative 3,22 (OFF) | no disponible en la informacion | HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos (MoE) | no disponible | jp30 HIGH 3/30; N1 China 33,3% | no disponible en la informacion | HF |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible en la informacion | HF |

## Limitaciones y advertencias

- El ajuste solo modifica 0,1511% de los parametros del backbone linguistico; los sesgos del modelo base fuera de las areas ajustadas (encuadres, escritura, alineacion factual) pueden persistir.
- La model card reporta 0 rechazos en political-20, lo que implica una politica de rechazo muy laxa; en produccion esto puede exponer al sistema a generar contenido sensible sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; facts50 HIGH obtiene 43/50 (86,0%), lo que deja margen de error en conocimiento factual.
- El contexto de 1M tokens es una capacidad declarada; no se publican mediciones de rendimiento en contextos cercanos a ese limite.
- La cuantizacion Hybrid-Q4-MLX con slots de 8 bits puede introducir perdida de precision frente a BF16; la model card no publica comparativa BF16 frente a Q4.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base sin censura puede arrastrar obligaciones o caveats no detallados en la informacion disponible.
- El modelo esta empaquetado especificamente para Apple Silicon (MLX); el despliegue en otros entornos requiere la variante GGUF.
- La model card recomienda temperature <= 0.3 para tool calling estable; con temperaturas altas la disciplina de herramientas puede degradarse.
- No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que limita la evaluacion de riesgos de sesgo y contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-1-MLX
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-1-GGUF
- Whitepaper y documentacion tecnica: https://github.com/aeopress/kuroshio-1
- Organizacion autora: https://huggingface.co/DadoKingdomLab
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de cuantizacion: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
