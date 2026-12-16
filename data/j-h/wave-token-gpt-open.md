# j-h/wave-token-gpt-open

## Resumen

WAVE-Token / WAVE-GPT Open Weights (`v8_open`) es un conjunto de cinco checkpoints de transformers causales con pesos abiertos bajo licencia Apache-2.0, publicados por el autor j-h, que operan sobre tokens de eventos bioacusticos extraidos mediante un front-end fisico determinista llamado WAVE-AUDIT. El modelo no procesa audio crudo: trabaja sobre tuplas discretas de eventos verificadas fisicamente (clase fisica, timing, duracion, frecuencia, contorno armonico, polifonia de hasta 4 voces y solapamiento temporal), lo que reduce el volumen de datos entre 100 y 1.000 veces respecto a tokenizar audio submarino a 50 Hz.

La propuesta resuelve un problema concreto de la bioacustica marina: los modelos que tokenizan audio crudo acaban aprendiendo la funcion de transferencia del hidrofono y el ruido ambiente del oceano en lugar de las vocalizaciones, con tasas de exito del 86-99% atribuibles a esa fuga de informacion. Al separar la fisica (sustraccion determinista de forma de onda) del modelado secuencial (transformer causal), WAVE-GPT modela la estructura temporal de llamadas de delfines, ballenas y aves sin contaminacion por canal.

Los checkpoints van de 2,7 a 14,4 millones de parametros, con contextos de 512 y 1024 tokens de evento, y se distribuyen con una segregacion estricta de procedencia: solo datos de dominio publico (NOAA SanctSound) y CC-BY-4.0 (DiNardo2023, OpenWhistle, DORI-SRKW, DOLPHINFREE), sin audio no comercial. Existe una variante de investigacion separada (`j-h/wave-token-gpt-research`) para pesos que incluyen datos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal factorizado con RoPE, RMSNorm y SwiGLU, con sesgo de atencion continuo `log(Δt)` entre llamadas (`dt_tau0_s = 0.05`) y cabezas de prediccion paralelas por factor |
| Parametros totales | 2.738.330 a 14.416.166 segun checkpoint (ver tabla de checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de evento (`compact_3m`), 1024 tokens de evento (`base_12m`) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (modelo de audio a audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con digests SHA-256 en `SHA256SUMS_v8.txt` |

Tabla de checkpoints incluidos:

| Checkpoint | Tamano | Modo de flujo | Parametros | Procedencia de entrenamiento | Rol recomendado |
|---|---:|---|---:|---|---|
| `wave_gpt_v8_open_poly_base_12m.pt` | 57,69 MB | `v2_poly` (13 factores) | 14.416.166 | Pass 4 (180.549 eventos abiertos) | Modelo secuencial Apache-2.0 principal; mejor NLL LOSO abierto (11,9458 nats, +1,8297 frente a HMM en `Garraf_2024`) |
| `wave_gpt_v8_open_poly_compact_3m.pt` | 11,01 MB | `v2_poly` (13 factores) | 2.746.778 | Pass 4 (180.549 eventos abiertos) | Modelo polifonico rapido para edge e interaccion; sintesis estereo CUDA de 4 voces en menos de 50 ms (media de 25,6 ms), +1,7766 frente a HMM (+2,9390 en cross-motif) |
| `wave_gpt_v8_open_poly_behavior_compact_3m.pt` | 11,45 MB | `v2_poly` + Beh/Turn | 2.854.895 | Pass 5 (`DOLPHINFREE` + `OpenWhistle`, CC-BY-4.0) | Modelo condicionado por comportamiento y turnos de habla; ajustado desde `v8_open_poly_compact_3m` para sintesis condicionada (`foraging`, `socialising`, `travelling`) |
| `wave_gpt_v8_open_compact_3m.pt` | 10,97 MB | `v2` (10 factores) | 2.738.330 | Pass 3 (56.163 eventos abiertos) | Baseline monofonico `v2`; reproduce la ablacion 4-way de Pass 3 Gate 2 (+0,5611 frente a HMM) |
| `wave_gpt_v8_open_base_12m.pt` | 57,62 MB | `v2` (10 factores) | 14.399.270 | Pass 3 (56.163 eventos abiertos) | Referencia de escalado de capacidad de Pass 3 (+0,5396 frente a HMM con 56k eventos) |

## Arquitectura y entrenamiento

El front-end de tokenizacion (`wave_audit/wave_token_v2.py`) extrae eventos mediante sustraccion determinista de forma de onda y los comprime en tuplas discretas auditables. El modo `v2` consta de 10 factores: `cls_phys` (TON, PLS, IMP, CLK, BZZ), `timing_bin` (Δt), `dur_bin`, `f_med_bin`, `f_span_bin`, `f_rep_bin` (enmascarado estrictamente en eventos tonales para evitar fuga de snapping shrimp) y cuatro nudos de contorno FSQ continuos (`S0..S3`). El modo `v2_poly` anade `harm_bin` (`H0..H3`), `voice_slot` (`V0..V3`, asignacion a 4 voces simultaneas) y `overlap_ms_bin` (`OM0..OM3`). Los tags heredados `GUILD` se eliminan por completo.

El backbone (`wave_audit/wave_gpt.py`) es un transformer causal compartido por todos los modelos, con RoPE, RMSNorm, SwiGLU, un sesgo de atencion continuo basado en `log(Δt)` entre llamadas con constante de decaimiento `dt_tau0_s = 0.05`, y cabezas de prediccion paralelas por factor. Dos presets: `compact_3m` (`d_model=192`, 4 capas, 6 cabezas, `d_ff=896`, `max_seq_len=512`, dropout 0,15) y `base_12m` (`d_model=384`, 6 capas, 6 cabezas, `d_ff=1536`, `max_seq_len=1024`, dropout 0,10).

El corpus abierto de entrenamiento (Pass 4) suma 180.549 eventos: NOAA SanctSound (dominio publico, 145.587 eventos de `GR01` y `FK01`), DiNardo et al. 2023 (CC-BY-4.0, 31.128 eventos de *Tursiops* salvajes), OpenWhistle (CC-BY-4.0, 2.400 eventos, limitado a un peso maximo del 15% en preentrenamiento) y DORI-SRKW (CC-BY-4.0, 1.434 eventos de orcas residentes del sur). El Pass 5 anade `DOLPHINFREE` y `OpenWhistle` para el ajuste condicionado por comportamiento. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion y modelado secuencial de eventos bioacusticos (audio a audio) sobre tokens discretos, no sobre texto.
- Clasificacion fisica de eventos en cinco clases (`TON`, `PLS`, `IMP`, `CLK`, `BZZ`) y prediccion de atributos temporales y frecuenciales.
- Modelado polifonico de hasta 4 voces simultaneas (`v2_poly`), con asignacion de slot de voz y multiplicidad de solapamiento temporal.
- Modelado de riqueza armonica (`H0..H3`) y contorno espectral mediante nudos FSQ continuos.
- Condicionamiento por comportamiento (`foraging`, `socialising`, `travelling`) y sondas de turn-taking en el checkpoint `behavior_compact_3m`.
- Sintesis estereo de 4 voces en CUDA con latencia media de 25,6 ms (menos de 50 ms) en `compact_3m`.
- Evaluacion LOSO (leave-one-site-out) con NLL en nats frente a baselines HMM, incluida generalizacion a `Garraf_2024`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio general ni multilingue.

## Casos de uso

- Monitorizacion pasiva de cetaceos en tiempo real: el checkpoint `compact_3m` (11 MB, 25,6 ms de sintesis) puede desplegarse en nodos edge junto a un hidrofono para detectar y clasificar llamadas de delfines y ballenas en el propio dispositivo, sin transmitir audio crudo a tierra.
- Analisis de grabaciones oceanicas historicas: el modelo `base_12m` con 1024 tokens de evento y NLL LOSO de 11,9458 nats permite modelar la estructura temporal de llamadas en archivos largos de SanctSound y cuantificar desviaciones respecto a patrones aprendidos.
- Investigacion en comunicacion de *Tursiops*: el checkpoint `behavior_compact_3m` condicionado por comportamiento (`foraging`, `socialising`, `travelling`) permite generar y comparar secuencias de llamadas bajo distintos contextos conductuales y sondear turnos de habla.
- Deteccion de solapamiento y coros: el modo `v2_poly` con 4 slots de voz y `overlap_ms_bin` sirve para estudiar interacciones simultaneas entre individuos, algo imposible con tokenizadores monofonicos.
- Validacion de pipelines de bioacustica: los cinco checkpoints y sus digests SHA-256 permiten reproducir ablaciones (monofonico frente a polifonico, 3M frente a 12M, Pass 3 frente a Pass 4) como referencia en articulos y revisiones.
- Filtrado de ruido antropogenico y snapping shrimp: el enmascarado de `f_rep_bin` en eventos tonales y la sustraccion fisica previa hacen al modelo adecuado para entornos con ruido impulsivo donde los clasificadores de audio crudo fallan.
- Generacion de datos sinteticos auditables para aumentacion: las tuplas de evento generadas son humanamente auditables y trazables a fisica verificada, lo que facilita construir datasets etiquetados con bajo coste de revision.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / contexto |
|---|---|---|
| NLL LOSO abierto (`v8_open_poly_base_12m`) | 11,9458 nats | +1,8297 frente a HMM en `Garraf_2024` (no visto) |
| NLL (`v8_open_poly_compact_3m`) | No disponible en cifras absolutas | +1,7766 frente a HMM; +2,9390 en cross-motif |
| NLL (`v8_open_compact_3m`, `v2` monofonico) | No disponible en cifras absolutas | +0,5611 frente a HMM (ablacion 4-way Pass 3 Gate 2) |
| NLL (`v8_open_base_12m`, `v2` monofonico) | No disponible en cifras absolutas | +0,5396 frente a HMM con 56k eventos |
| Latencia de sintesis estereo 4 voces (`compact_3m`, CUDA) | 25,6 ms de media (menos de 50 ms) | No se especifica la GPU empleada |
| Compresion de eventos | 100-1.000x | Frente a tokenizacion de audio submarino a 50 Hz (aprox. 10^5 frames/hora) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas reportadas son NLL en nats frente a baselines HMM y latencias de sintesis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, los checkpoints `compact_3m` (10,97-11,45 MB) caben en cualquier GPU, CPU o incluso memoria de microcontrolador con margen amplio; los `base_12m` (57,62-57,69 MB) caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta sintesis estereo de 4 voces en CUDA con latencia media de 25,6 ms para `compact_3m`, sin indicar la GPU usada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (y en CPU), dado el tamano de los pesos.
- Opciones de despliegue: PyTorch (libreria declarada en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el pipeline declarado es `audio-to-audio` sobre tokens de evento, no texto.
- Latencia y throughput estimados: 25,6 ms de media y menos de 50 ms para sintesis estereo de 4 voces en `compact_3m` sobre CUDA; no se reporta throughput para `base_12m`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAVE-GPT `v8_open` (`compact_3m` / `base_12m`) | 2,7M-14,4M | 512-1024 tokens de evento | Transformer causal sobre tokens de evento fisicos (polifonia 4 voces) | Apache-2.0 | Hugging Face (`j-h/wave-token-gpt-open`) |
| WAVE-GPT `v8_research` | No disponible | No disponible | Mismos modelos con datos adicionales no comerciales (NOAA DCLDE 2011) | No comercial (segun descripcion) | Hugging Face (`j-h/wave-token-gpt-research`) |
| Baselines HMM del autor | No disponible | No disponible | Modelos ocultos de Markov sobre eventos | No disponible | Referenciados en el preprint |
| Clasificadores de audio crudo a 50 Hz (mencionados como contraste) | No disponible | No disponible | Tokenizacion de audio crudo | No disponible | No disponible |

No se identifican en la informacion disponible otros modelos bioacusticos comparables con pesos abiertos y arquitectura transformer sobre tokens de evento; la comparativa se limita a las variantes del propio autor y a los baselines HMM citados en el preprint.

## Limitaciones y advertencias

- El modelo no procesa audio crudo: requiere el front-end WAVE-AUDIT (`j-h/wave-audit-open`) para extraer los tokens de evento; sin el, los pesos no son directamente utilizables sobre forma de onda.
- Los pesos `v8_open` excluyen deliberadamente audio no comercial (NOAA DCLDE, WHOI Watkins, Orcasound CC-BY-NC-SA, grabaciones selladas de Ambracian Gulf y `Garraf_2024`); quien necesite esos datos debe usar la variante de investigacion con licencia no comercial.
- La evaluacion se reporta como NLL en nats frente a HMM y en generalizacion LOSO; no hay benchmarks estandar ni comparaciones con otros modelos publicos, lo que limita la comparabilidad externa.
- El checkpoint `behavior_compact_3m` se ajusta con `OpenWhistle` (delfines en semicautividad) y `DOLPHINFREE`; su rendimiento en poblaciones salvajes fuera de esas condiciones no esta documentado.
- El modo `v2_poly` asume un maximo de 4 voces simultaneas; coros con mas de 4 individuos solapados quedan fuera del espacio de representacion.
- El enmascarado de `f_rep_bin` en eventos tonales es una salvaguarda contra fuga de snapping shrimp, pero puede reducir la informacion disponible para eventos tonales con estructura de repeticion relevante.
- No se documentan sesgos conocidos, tasas de alucinacion en sentido textual (el modelo no genera texto) ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los checkpoints se publicaron en noviembre de 2026; se trata de un trabajo muy reciente sin validacion independiente conocida.
- No se especifica la GPU empleada para las cifras de latencia, por lo que los 25,6 ms no son directamente extrapolables a otro hardware.

## Enlaces

- Hugging Face (pesos Apache-2.0): https://huggingface.co/j-h/wave-token-gpt-open
- Hugging Face (variante de investigacion, no comercial): https://huggingface.co/j-h/wave-token-gpt-research
- Hugging Face (front-end fisico WAVE-AUDIT): https://huggingface.co/j-h/wave-audit-open
- Preprint Paper 3 (Zenodo DOI): https://doi.org/10.5281/zenodo.24582866
- Preprint Paper 2, front-end fisico (Zenodo DOI): https://doi.org/10.5281/zenodo.24582677
- Codigo fuente: https://github.com/j-hoeppner/wave-token-gpt
- Codigo fuente del front-end: https://github.com/j-hoeppner/wave-audit
- Web del proyecto: https://j-hoeppner.github.io/wave-token-gpt/
