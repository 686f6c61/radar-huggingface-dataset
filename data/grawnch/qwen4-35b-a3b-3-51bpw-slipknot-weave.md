# Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave es una cuantización multimodal de tipo Mixture of Experts (MoE) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el formato propietario Weave (`WV-v8.2`, "Slip-Knot"). Emplea una precisión media de 3,51 bits por peso (bpw) en los expertos enrutados del MoE, con un esquema dual-slab (Slab A a 1,5 bits y Slab B a 2,0 bits) y una "espina dorsal" densa en SWZ8 para capas GDN, QSA, expertos compartidos y `lm_head`.

El checkpoint integra además el torre de visión (`vision_swz8.safetensors`), una tabla PLE (Per-Layer Embedding) de 20,5B parámetros mapeada en memoria cero-copia (`ple_q8_0`), un borrador especulativo DFlash2 SWZ4 y una compuerta aprendida ("Learned Cinch Gate") de 160 KB que permite regular dinámicamente cuánta Slab B se mantiene en VRAM. El resultado es un único checkpoint capaz de ejecutarse desde 8 GB hasta más de 24 GB de VRAM con ajuste de calidad y velocidad, alcanzando 377,5 tok/s en decodificación especulativa sobre RTX PRO 6000 Blackwell.

La ficha es relevante para desarrolladores que necesiten desplegar un MoE multimodal de ~56,82B parámetros totales (con 20,5B en la tabla PLE y torre de visión de 27 bloques) en GPUs de consumo o de gama profesional, con control explícito del equilibrio calidad/VRAM y paridad bit-exacta con decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base Qwen4-35B-A3B) con cuantización Weave WV-v8.2 Slip-Knot |
| Parametros totales | 56,82B (incluye 20,5B de tabla Per-Layer Embedding y torre de visión de 27 bloques) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 32.768 tokens (`--max-seq 32768` en las pruebas) |
| Tipos de cuantizacion | QTIP-V3 Dual-Slab: Slab A 1,5 bpw + Slab B 2,0 bpw (routed MoE, 3,51 bpw medio); SWZ8 en espina densa, torre de visión y `lm_head`; PLE en q8_0; DFlash2 borrador en SWZ4; mezcla global ~3,83 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 33,8 GB) más runtime propietario `wv_runtime` (pip) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un MoE multimodal con torre de visión (27 bloques) y una tabla Per-Layer Embedding (PLE) de 20,5B parámetros. La cuantización Weave `WV-v8.2` Slip-Knot reparte los expertos enrutados en dos slabs: Slab A a 1,5 bpw (precisión base) y Slab B a 2,0 bpw (refinamiento), con un total de 3,51 bpw medios en la parte MoE. Las capas densas críticas —GDN, QSA, expertos compartidos y `lm_head`— se mantienen en SWZ8, y la torre de visión también se cuantiza en SWZ8. La PLE se sirve mediante mapeo de memoria cero-copia en `q8_0` con una LUT de `amax` (`ple_amax_lut4`).

Se incluye además un borrador especulativo DFlash2 en SWZ4 que acelera la decodificación sin pérdida de paridad (greedy bit-exacto en `M=1`), y una "Learned Cinch Gate" de 160 KB (40 capas) que decide en tiempo de inferencia qué fracción de Slab B permanece en VRAM. No se detalla en la información disponible el dataset de entrenamiento del modelo base, si hubo RLHF/DPO ni la composición del mismo. Tampoco se especifica el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional y multimodal (`image-text-to-text`).
- Razonamiento, código y matemáticas (heredados del modelo base Qwen4-35B-A3B, no verificados individualmente en la model card).
- Capacidades de visión: se reporta "VQA nativo verificado" mediante `vision_swz8.safetensors`.
- Tool calling / function calling: se reporta "8/8 headless tool-calling + prefix-cache verificado".
- Razonamiento multi-paso y agentes: soportado por la arquitectura base, no detallado en la model card.
- Decodificación especulativa con borrador DFlash2 SWZ4, con paridad greedy bit-exacta frente a `M=1`.
- Ajuste dinámico de calidad/VRAM mediante `--vram-budget-gb` y Slip-Knot elástico.
- Cache de prefijo verificada.
- Multilingüismo: no disponible.

## Casos de uso

- Asistente multimodal conversacional en GPU de 24 GB: con `--vram-budget-gb 24` y `--ple-mmap on`, el modelo cabe en 22,33 GiB y ofrece 374,9 tok/s con calidad completa (τ=0,0), adecuado para chat con imágenes multi-turno.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens permite arrastrar historial extenso y documentación adjunta; el prefill a 4K ronda 20.733 tok/s en el perfil `cap24`.
- Despliegue en estación de trabajo con RTX 4090 / RTX PRO 6000: con VRAM entre 16 y 24 GB se obtienen entre 157 y 375 tok/s manteniendo calidad alta, útil para prototipado de aplicaciones de visión y texto.
- Inferencia en GPU de consumo de 8 GB: el perfil `cap8` (7,80 GiB) rinde 94,3 tok/s con aceptación 1,000, apto para demos o entornos de desarrollo con recursos limitados.
- Integración en pipelines con tool calling: verificado 8/8 con prefix-cache, permite encadenar llamadas a funciones en flujos automatizados (búsqueda, ejecución, APIs).
- Evaluación y benchmarking de cuantizaciones: la model card publica la curva KLD por dominio (ALL-10, Core-4, OOD-6) con la compuerta aprendida, útil para comparar políticas de Slab B en un mismo hardware.
- Inferencia especulativa de bajo coste: el borrador DFlash2 SWZ4 permite acelerar la decodificación (hasta 377,5 tok/s) manteniendo la salida greedy idéntica a `M=1`, adecuado para generación de código o resúmenes donde la latencia importa.

## Benchmarks y rendimiento

Calidad (10-Domain Blind + OOD-6, frente al profesor BF16 nativo):

| Modo | Tasa Slab B | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | ALL-10 p95 |
|---|---:|---:|---:|---:|---:|
| Full 3,51 bpw (τ=0,0) | 100,0% | 0,07146 | 0,06659 | 0,07876 | 0,2905 |
| Light Cinch (τ=0,3827) | 77,9% | 0,08600 | 0,07928 | 0,09606 | 0,3557 |
| Static Cinch (τ=0,7383) | 28,9% | 0,15820 | 0,14183 | 0,18222 | 0,6749 |
| Learned Cinch Gate (δ_b=-0,0625) | 29,2% | 0,14973 | 0,1370 | 0,16856 | 0,6258 |
| Learned Cinch Gate (δ_b=+0,50) | 42,9% | 0,12283 | 0,11428 | 0,13566 | 0,5167 |
| Learned Cinch Gate (δ_b=+1,00) | 60,1% | 0,09886 | 0,09219 | 0,10888 | 0,4093 |
| Slab A only (1,51 bpw, τ=1,01) | 0,0% | 0,34845 | 0,31351 | 0,40085 | 1,4712 |

Velocidad y VRAM (RTX PRO 6000 Blackwell, `max-seq 32768`):

| Perfil | VRAM pico | Decode (5-dom mean) | Prefill 4K | ms/ronda | Acept. media | Paridad M=1 |
|---|---:|---:|---:|---:|---:|---|
| full_tau0_spec | 35,38 GiB | 377,5 tok/s | 23.470 tok/s | 7,78 | 2,980 | Exacta |
| full_nospec (M=1) | 33,99 GiB | 254,2 tok/s | 23.517 tok/s | 3,93 | 1,000 | Exacta |
| cap24 | 22,33 GiB | 374,9 tok/s | 20.733 tok/s | 7,84 | 2,980 | Exacta |
| cap16 | 15,83 GiB | 157,6 tok/s | 6.459 tok/s | 17,97 | 2,817 | Exacta |
| cap12 | 12,06 GiB | 134,5 tok/s | 5.019 tok/s | 21,13 | 2,817 | Exacta |
| cap8 | 7,80 GiB | 94,3 tok/s | 1.085 tok/s | 10,61 | 1,000 | Exacta |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 7,80 GiB (perfil `cap8`) hasta 35,38 GiB (perfil `full_tau0_spec` completo con borrador especulativo en VRAM). El checkpoint funciona con presupuestos de 8, 12, 16 y 24 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada para las cifras publicadas); se menciona compatibilidad con SM120 Blackwell y CUDA.
- Cabe en GPU de consumo: sí, desde 8 GB (94,3 tok/s) hasta 24 GB (374,9 tok/s); se referencia además la variante NVFP4 con 102,6–126,5 tok/s en 8 GB.
- Opciones de despliegue: runtime propietario `wv-serve` (`wv_runtime >= 2.0.1`) instalado vía `pip install --no-cache-dir -U -r https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 377,5 tok/s con especulación y 254,2 tok/s en `M=1` crudo; 7,78–21,13 ms por ronda según perfil. Prefill 4K entre 1.085 y 23.517 tok/s.
- Requiere `--ple-mmap on` para la tabla PLE mapeada en memoria cero-copia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave | 56,82B (mejor texto: 3,51 bpw routed) | 32.768 | 377,5 tok/s spec / 94,3 tok/s en 8 GB | Apache 2.0 | HF, runtime `wv_runtime` |
| Qwen4-35B-A3B-3.51bpw-NVFP4-Weave (Grawnch) | Mismo base | 32.768 (no confirmado) | 102,6–126,5 tok/s en 8 GB; 182,2 tok/s en 16 GB | Apache 2.0 | HF |
| Qwen4-35B-A3B (modelo base BF16) | 56,82B (aprox.) | No disponible | Profesor de referencia (KLD 0) | Apache 2.0 | HF |
| Qwen4-35B-A3B-2.95bpw-Weave (mencionado) | Mismo base | No disponible | OOD-6 KLD 0,08295 frente a 0,07876 del modelo aquí ficha | Apache 2.0 | HF (según referencia en la model card) |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva en los expertos enrutados (3,51 bpw, con Slab A a 1,5 bpw): la calidad se degrada de forma no trivial (KLD 0,07146 en el mejor modo, hasta 0,34845 si se usa solo Slab A). Cualquier uso en producción debe evaluar la tolerancia de la tarea a la divergencia respecto al BF16.
- La compuerta "Learned Cinch Gate" y la Slip-Knot dependen de un runtime propietario (`wv_runtime >= 2.0.1`); no es portable a ecosistemas estándar como llama.cpp, vLLM u Ollama sin trabajo adicional.
- La cuantización SWZ8 y QTIP-V3 son formatos específicos del autor; no hay garantía de interoperabilidad con otros motores.
- Solo se ha verificado el funcionamiento en GPU Blackwell SM120 con CUDA; el comportamiento en arquitecturas anteriores (Ada, Ampere, Hopper) no se detalla.
- Los datos de velocidad y calidad proceden del autor en una única plataforma (RTX PRO 6000 Blackwell); no hay replicaciones independientes reportadas.
- El modelo base es un MoE multimodal con tabla PLE de 20,5B parámetros; la carga requiere `--ple-mmap on` para no exceder la VRAM prevista.
- Riesgo de alucinación y sesgos: no hay evaluación específica publicada; aplíquense las salvaguardas habituales del modelo base.
- Idiomas soportados no disponibles; la cobertura multilingüe no se ha verificado en la model card (se referencia una puerta "OOD-6 Multilingual / Polyglot Code" en el conjunto de evaluación, sin detalle de idiomas).
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribución y el aviso de la licencia.
- El número de descargas (33) y likes (1) es bajo: ecosistema pequeño, menor probabilidad de soporte comunitario o corrección de errores.
- La model card indica "100% Slab A + Slab B" en 22,33 GiB con `--vram-budget-gb 24`; configuraciones por debajo de 8 GB no se han documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del mismo autor: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-NVFP4-Weave
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
