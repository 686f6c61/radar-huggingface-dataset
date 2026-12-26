# gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16

## Resumen

`gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16` es una cuantización mixta en precisión FP16 y afín optimizada para Apple Silicon (M1 y M2), derivada de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` (revisión `f007c8c8`), que a su vez procede de `Qwen/Qwen4-35B-A3B` bajo licencia Apache-2.0. La ha cuantizado y verificado Gaston Morixe y está pensada para ejecutarse con el motor MTPLX, un runtime de inferencia para macOS que aprovecha la decodificación especulativa mediante un cabezal MTP nativo y borradores de bloques externos.

El modelo conserva la arquitectura MoE de Qwen4 con 35B de parámetros totales y 3B activos (según el identificador `35B-A3B`), e incluye una torre de visión de 333 tensores y un cabezal MTP de una capa en FP16 que habilita la decodificación especulativa. La receta de cuantización combina pesos de expertos MoE en 4 bits (g32), pesos densos de atención y proyección en 8 bits (g64) y parámetros no cuantizados en FP16, sin tensores BF16, lo que acelera el preprocesado de prompt y la decodificación en chips Apple que carecen de hardware BF16 nativo.

Su relevancia radica en que demuestra empíricamente que la combinación de MTP nativo a profundidad 3 con un ajuste de cuantización específico para M1 Ultra puede casi duplicar el rendimiento autorregresivo en un MoE de 35B en una máquina de escritorio: 42,16 tok/s en modo autorregresivo frente a 81,13 tok/s con MTP a profundidad 3 en la batería de referencia. Se trata de un proyecto paralelo del autor y la propia model card advierte de que no emite ninguna reclamación de velocidad más allá de la tabla publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador `qwen4_moe`) con torre de visión y cabezal MTP de 1 capa |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar de acuerdo con la model card) |
| Parametros activos | 3B (según el nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (g32) en expertos MoE, 8 bits (g64) en atención y proyecciones densas, FP16 en parámetros no cuantizados, 0 tensores BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.913 tensores F16, 536 U32, 3 I64), `mtp.safetensors` (553 MiB), tabla n-gram de 11,9 GiB en SSD |
| Tamano del repositorio | 37,4 GB (tamano de pack declarado: 34,9 GiB) |
| Libreria | mtplx |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 |

## Arquitectura y entrenamiento

La base es un transformer MoE con 35B de parámetros totales y 3B activos por token, una configuración que concentra el coste computacional en una fracción pequeña de expertos. La model card no documenta la arquitectura del modelo original ni los datos de entrenamiento: no indica número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. Tampoco está disponible la longitud de contexto. La información disponible se centra en la receta de cuantización aplicada por el autor, denominada `qwen4-optimized-speed` con modo `--body-mode affine` y `--dtype fp16`.

Los componentes técnicos destacables son tres. Primero, la receta de precisión mixta: 4 bits con grupo 32 en los expertos MoE, que son la parte del modelo de la que se lee un subconjunto por token, y 8 bits con grupo 64 en las capas densas de atención y proyección, que el modelo atraviesa completas en cada paso. La model card indica que los 44 de 44 tensores densos modificados por Heretic-v3 se verifican a 8 bits (g64) tanto en `config.json` como en las cabeceras safetensors, de modo que la edición «Heretic» (orientada a reducir el rechazo del modelo) se preserva intacta en la cuantización. Segundo, la ausencia total de BF16: los 1.913 tensores F16 y los 536 U32 sustituyen por completo cualquier almacenamiento BF16, algo crítico porque los chips M1 y M2 no tienen hardware BF16 nativo y la conversión implicaría coste adicional. Tercero, el cabezal MTP de una capa en FP16 (`mtp.safetensors`, 553 MiB, SHA-256 `d5463b38348a9c4dcff24500ea64d18d3c42204652c973872f2aeeaf582b2b91`) y la tabla n-gram de 11,9 GiB servida desde SSD, que habilitan decodificación especulativa tanto con MTP nativo como con borradores externos tipo DFlash2. La torre de visión tiene 333 tensores.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text`, con soporte de entrada de imágenes mediante la torre de visión.
- Razonamiento estructura de MoE con 3B de parámetros activos, adecuado para tareas de conocimiento general y generación.
- Tool calling y function calling: la tabla de benchmarks registra `tool_ok=True` en las celdas evaluadas, y la model card menciona `tool_choice="required"` (con la variable `MTPLX_TOOL_CALL_STRICT` desactivada en la mejor celda).
- Decodificación especulativa: MTP nativo a profundidad 3 y borradores de bloques externos (DFlash2) mediante el motor MTPLX.
- Multilingüismo: no disponible (los idiomas no están listados en la información proporcionada).
- Modo «uncensored» / «heretic»: el ajuste Heretic-v3 modifica 44 tensores densos para reducir el rechazo de peticiones; no se documentan detalles adicionales sobre las capacidades resultantes.
- Ejecución nativa en Apple Silicon (macOS) con el runtime MTPLX.

## Casos de uso

- **Asistente local en un Mac Studio o MacBook con M1 Ultra: el modelo corre íntegramente en hardware Apple con un pico de RSS de 11,86–13,17 GiB según la variante de especulación, y entrega 42 tok/s en modo autorregresivo y hasta 81 tok/s con MTP a profundidad 3, lo que permite usarlo como asistente interactivo sin servidores externos.
- **Generación de código asistida por un agente: la celda de coding alcanza 85,03 tok/s con el borrador DFlash2 (98,62 % de rondas nativas) y 71,97 tok/s con MTP a profundidad 3, con `tool_ok=True`, lo que lo hace viable para editar código o invocar herramientas desde un cliente de desarrollo local.
- **Pipeline multimodal sencillo: el modelo está marcado como `image-text-to-text` y mantiene la torre de visión de 333 tensores, por lo que puede procesar capturas de pantalla, diagramas o imágenes acompañadas de una pregunta, siempre que el runtime al que sirva soporte la entrada visual.
- **Evaluación de umbrales de rechazo en modelos cuantizados: al conservar las 44 modificaciones Heretic-v3 a 8 bits, funciona como referencia para medir cómo la cuantización mixta afecta al comportamiento de seguridad frente al modelo completo.
- **Servidor de inferencia en red local: la model card muestra `mtplx serve` escuchando en `127.0.0.1:18470` sin autenticación, un patrón habitual para un backend que atiende a un cliente local (IDE, aplicación de chat, script) en la misma máquina.
- **Pruebas de decodificación especulativa en hardware Apple: el modelo es un banco de pruebas reproducible para comparar MTP nativo a profundidad 3 (fork de gastonmorixe) frente a DFlash2 con MTPLX v3.0.1, con métricas publicadas de throughput y RSS para cada configuración.
- **Preprocesado de prompts largos: la celda `Long` reporta 65,25 tok/s con 1.273,6 tokens de prompt procesados (MTP) y 55,05 tok/s con 1.256,2 tokens (DFlash2), útil para casos con contexto inicial largo siempre que el modelo base admita esa longitud.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, Apple M1 Ultra de 64 GB, macOS 26.7.3. Cada celda corresponde a un único lanzamiento del servidor; la desviación estándar de un lanzamiento a otro es de aproximadamente 0,7 % en autorregresivo, 4 % en DFlash2 y 8 % en MTP. Battery A Mean (8 prompts greedy) es la métrica principal; Coding, Long, Sensitive y Penalty son peticiones únicas y deben leerse como valores de una sola petición.

| Celda | Runtime | Especulación | Battery A (tok/s) | Battery B (tok/s) | Coding (tok/s) | Long (tok/s / pp) | Sensitive (tok/s) | Penalty (tok/s) | RSS (GiB) |
|---|---|---|---:|---:|---:|---|---:|---:|---:|
| `P4_heretic_fork_exp_ar` | MTPLX-exp | Autorregresivo (`--no-mtp`) | 42,16 | 41,08 | 41,45 | 40,73 con 1.138,9 pp | 41,06 | 42,15 | 11,86 |
| `P4_heretic_fork_exp_mtp3_opt` | MTPLX-exp (R05/R09/R10) | MTP profundidad 3 | 81,13 | 63,98 | 71,97 | 65,25 con 1.273,6 pp | 54,73 | 69,87 | 13,17 |
| `P4_heretic_v3_dflash2` | MTPLX v3.0.1 | DFlash2 (`auto`) | 79,28 | 64,44 | 85,03 | 55,05 con 1.256,2 pp | 53,24 | 66,24 | 12,88 |

Notas de la model card: la tabla de comparación contra baselines está truncada en la información disponible (se corta en «The l»), y los resultados de velocidad de referencia de 2026-12-15 se midieron sobre el pack estándar (`gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16`), no sobre este pack Heretic. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria unificada**: la model card no publica requisitos de memoria, pero sí el RSS medido en inferencia: 11,86 GiB (autorregresivo), 13,17 GiB (MTP profundidad 3) y 12,88 GiB (DFlash2) sobre un M1 Ultra de 64 GB. El tamaño del repositorio es de 37,4 GB y el tamaño del pack declarado es de 34,9 GiB, a lo que se suma la tabla n-gram de 11,9 GiB servida desde SSD.
- **GPU recomendadas**: el modelo está diseñado específicamente para Apple Silicon de gama M1 y M2; los benchmarks publicados usan un Apple M1 Ultra con 64 GB de memoria unificada. No hay datos para GPUs NVIDIA o AMD.
- **Cabe en GPU de consumo**: sí, en equipos Apple Silicon, aunque el espacio en disco necesario para el plan de pesos (34,9 GiB) y la tabla n-gram (11,9 GiB) es considerable; el RSS durante la inferencia ronda los 12–13 GiB.
- **Opciones de despliegue**: MTPLX, concretamente `gastonmorixe/MTPLX` (fork basado en MTPLX v2.13.3, commit probado `4a868c66`) con MTP nativo a profundidad 3 y las variables `MTPLX_R05_ATTN_SPLIT`, `MTPLX_R09_HC` y `MTPLX_R10_VERIFY`, o bien `youssofal/MTPLX` v3.0.1 (commit `3657ab9c`) con `MTPLX_NATIVE_ENGINE=1`, `MTPLX_REQUIRE_NATIVE=1` y el borrador `RadixArk/Qwen4-35B-A3B-Dflash2`. El servidor se lanza con `mtplx serve --host 127.0.0.1 --port 18470`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: entre 41 y 42 tok/s en autorregresivo y entre 79 y 81 tok/s con especulación en la batería de referencia sobre M1 Ultra. La variabilidad entre lanzamientos es alta en MTP (8 %, bimodal).
- **Requisitos de compilación**: `uv sync` compila el motor nativo y necesita las herramientas de línea de comandos de Xcode y cmake; si la compilación falla, la instalación funciona pero sin motor nativo, lo que reduce la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16` | 35B totales / 3B activos | no disponible | 42,16 tok/s AR y 81,13 tok/s con MTP en M1 Ultra (Battery A) | Apache-2.0 | Hugging Face, runtime MTPLX en Apple Silicon |
| `gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16` (pack estándar) | 35B totales / 3B activos | no disponible | Resultados de referencia de 2026-12-15 publicados en su propia ficha; no se detallan aquí | Apache-2.0 | Hugging Face |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` (borrador de bloques) | componente auxiliar, no es un MoE comparable | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores para esta categoría en la información proporcionada.

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: la model card advierte explícitamente de que el tamaño de 35B totales y 3B activos procede del nombre del modelo y no está verificado, y pide no inferir VRAM ni tamaño de pesos a partir de esas cifras.
- **Ajuste «uncensored»**: el modelo es una variante Heretic-v3 con 44 tensores densos modificados para reducir el rechazo. No se documenta la metodología de esa edición, ni sus efectos sobre la calidad, ni la cobertura de políticas de seguridad, lo que supone un riesgo relevante en entornos de producción con requisitos de moderación.
- **Riesgo de alucinación**: no hay evaluación publicada de calidad (MMLU, HumanEval, GSM8K u otra) en la información disponible, por lo que no puede estimarse la tasa de alucinación frente al modelo original.
- **Longitud de contexto e idiomas desconocidos**: no se documenta la ventana de contexto ni los idiomas soportados; la celda `Long` solo valida prompts de aproximadamente 1.256–1.274 tokens.
- **Volatilidad de las mediciones**: cada celda de la tabla es un único lanzamiento; la desviación estándar entre lanzamientos es de 0,7 % (AR), 4 % (DFlash2) y 8 % (MTP, bimodal), y las filas comparadas se midieron en sesiones distintas, con un error añadido de aproximadamente 3 %. La métrica `Penalty` es la más ruidosa.
- **Cobertura limitada del ecosistema**: el modelo depende de un fork personal (`gastonmorixe/MTPLX`) para las optimizaciones R05/R09/R10; no está validado con MTPLX v3.1.0 ni posterior, ni con otros runtimes de inferencia.
- **Configuración de servidor sin autenticación**: los ejemplos de la model card arrancan el servidor con `--no-auth` escuchando en `127.0.0.1`, lo que debe considerarse solo para uso local.
- **Licencia**: Apache-2.0, que permite uso comercial, pero el pack hereda las condiciones del modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, cuya licencia no está detallada en la información proporcionada; conviene verificarla antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16
- Modelo base (Heretic-v3): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack estándar de referencia: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Borrador de bloques DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fork del motor MTPLX: https://github.com/gastonmorixe/MTPLX
- Motor MTPLX upstream: https://github.com/youssofal/MTPLX
- Resultados medidos en M1 Ultra (2026-12-15): https://gist.github.com/gastonmorixe/f47406a1222738156745f4d71f6ec980
