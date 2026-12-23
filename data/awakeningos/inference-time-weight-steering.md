# AwakeningOS/inference-time-weight-steering

## Resumen

`AwakeningOS/inference-time-weight-steering` es un paquete de checkpoints de investigación publicado por AwakeningOS que implementa la técnica de "modulación de pesos en tiempo de inferencia" (forward-only weight modulation) descrita en el artículo *Forward-Only Weight Modulation of a Frozen Transformer: Short-Horizon Utility, Static Distillation, and Spectral Collapse* (Yusuke Maeda, 2026). El repositorio combina un modelo anfitrión Llama congelado de 57,68 M de parámetros con un conjunto de controladores recurrentes externos de 117.096 parámetros (0,203 % del anfitrión) que modulan las 84 matrices lineales del transformer durante la generación, sin necesidad de backpropagation ni de actualizar los pesos base.

El objetivo del trabajo es la adaptación en tiempo de test (test-time adaptation) de bajo coste: en lugar de reentrenar el modelo o aplicar fine-tuning por consulta, los controladores externos generan desplazamientos de pesos que se aplican de forma determinista en cada paso hacia adelante. El repositorio incluye además un desplazamiento estático calibrado (`posthoc_rl_ep1`) que, tras una única fusión de 120,5 ms, ofrece adaptación con coste de 0 ms por consulta.

Es relevante ahora porque propone una alternativa ligera y verificable al fine-tuning tradicional y al prompting dinámico, con métricas reproducibles y artefactos auditables (SHA-256 por checkpoint). No obstante, el alcance está estrictamente limitado al modelo anfitrión empaquetado de 58 M: los checkpoints no son transferibles zero-shot a otros backbones (Qwen-9B, Llama-3 GQA, MoE, MLA o Mamba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Llama con atención multi-cabeza estándar (MHA), 12 capas, d=512, 8 cabezas |
| Parametros totales | 57.684.480 (anfitrión congelado) + 117.096 por controlador externo (0,203 % del anfitrión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en safetensors; el artículo menciona comparación en BF16 y una fusión FP32 en GPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); controladores en `controllers/*.safetensors` y `controllers/static_shifts/*.safetensors` |

## Arquitectura y entrenamiento

El anfitrión es un transformer causal estándar tipo Llama con atención multi-cabeza convencional (no GQA), 12 capas, dimensión de modelo 512, 8 cabezas y vocabulario BPE de 32.768 tokens, preentrenado con 500 M de tokens. Sobre ese anfitrión congelado se entrenan controladores recurrentes externos que modulan las 84 matrices lineales (420 bloques) mediante una regla local compartida de 288 parámetros; de los 117.096 parámetros del controlador, 116.226 están activos en la ruta de escritura determinista no gateada.

El entrenamiento de los controladores sigue dos fases: una etapa de imitación (15,15 M de tokens) y una etapa de RL con una semilla en la variante `posthoc_rl`, o bien un entrenamiento co-trainado junto al preentrenamiento de 500 M de tokens y una etapa de RL en las variantes `cotrained_rl_seed1..3`. El desplazamiento estático `posthoc_rl_ep1` se destila a partir de `posthoc_rl` como media de calibración sobre 16 cadenas (Set-1) con `default_scale=1.25`.

La innovación técnica principal es que la adaptación se realiza únicamente en el paso hacia adelante (forward-only), sin backpropagation ni actualización de los pesos base, mediante controladores recurrentes que escriben desplazamientos de pesos deterministas. El artículo reporta además un fenómeno de colapso espectral asociado a la modulación y compara el desplazamiento estático con el calentamiento en bucle cerrado.

## Capacidades

- Generación de texto autoregresiva en inglés con un transformer causal Llama de 58 M de parámetros.
- Adaptación en tiempo de test (test-time adaptation) mediante controladores externos que modulan los pesos durante la inferencia.
- Desplazamiento estático calibrado aplicable una sola vez (`apply_static_shift`) con coste de 0 ms por consulta posterior.
- Modo determinista (`deterministic=True`) con verificación de reversibilidad (`is_baseline_exact()` tras `reset()`).
- Soporte de inferencia en GPU (fusión FP32 en GPU residente de 1,41 ms) y en API local (120,5 ms verificados para la fusión estática).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en adaptación en tiempo de test: el paquete permite reproducir los experimentos del artículo con checkpoints auditables (SHA-256 por artefacto) y comparar desplazamiento estático frente a bucle cerrado en un anfitrión de 58 M, útil para validar hipótesis sobre modulación de pesos antes de escalar a modelos mayores.
- Experimentos de destilación de desplazamientos estáticos: `posthoc_rl_ep1` sirve como caso de estudio de cómo destilar una política de adaptación episódica en un único delta de pesos aplicable una vez, con coste de 0 ms por consulta.
- Evaluación de eficiencia de desplazamiento: el repositorio reporta métricas de utilidad `J` frente a desplazamiento `D` (por ejemplo, `J = +0,01277` con `D = 0,00100` en SGD online emparejado por utilidad), lo que permite usarlo como banco de pruebas de métodos de adaptación de bajo rango.
- Estudio de colapso espectral: el artículo documenta colapso espectral bajo modulación de pesos; el paquete permite reproducir y analizar ese fenómeno en un transformer pequeño con coste computacional reducido.
- Docencia y formación en técnicas de inferencia: al ser un anfitrión de 58 M con código de referencia (`weight_steering`), es adecuado para demostrar en aula cómo se aplican desplazamientos de pesos deterministas y cómo se revierten sin alterar el modelo base.
- Prototipado de mecanismos de adaptación antes de portar a otros backbones: el repositorio incluye `PORTING_GUIDE.md` y `PORTING_GUIDE_ja.md` para guiar la adaptación del mecanismo a otras arquitecturas, aunque los checkpoints actuales no son transferibles zero-shot.

## Benchmarks y rendimiento

Datos reportados en la model card para el anfitrión de 58 M:

| Modo | J secuencia completa (32 cadenas) / J respuesta exploratoria | Coste de adaptación en RTX 3090 | Exactitud MC etiqueta válida / greedy (Fixed-463) | Zero-shot 170.472 ítems (6-macro / micro / 4-macro) |
|---|---:|---|---:|---:|
| Base sin modificar (W_0) | +0,00000 / +0,00000 | 0 ms/consulta (0 fwd) | 57,45 % / 15,33 % | 50,61 % / 61,44 % / 51,23 % |
| Desplazamiento estático calibrado (scale=1,25) | +0,01126 (32/32) / +0,02151 | 0 ms/consulta tras fusión (120,5 ms API una vez) | 55,51 % / 14,69 % | +0,37 pt / +0,12 pt / +0,07 pt |
| `posthoc_rl` en bucle cerrado (reset 1-Set) | +0,01085 (32/32) / +0,02616 | 634,4 ms interno (681,8 ms API, 40 fwd) | 52,59 % / 14,85 % (Set 1) | +0,51 pt / +0,11 pt / +0,10 pt (Set 1) |
| `posthoc_rl` en bucle cerrado (carry-over 4-Set) | +0,01520 (-0,01009 Set-4 no-TT) / +0,04612 | 629,4 ms/set interno (695,4 ms API) | 37,74 % / 11,23 % (Set 4; 45,79 % agrupado) | +0,48 pt / +0,26 pt / -0,26 pt (Set 4) |

Comparaciones adicionales reportadas: en la comparación BF16 de secuencia completa preespecificada (32 cadenas, 1 semilla post-hoc, 16 cadenas de calibración RL disjuntas), el desplazamiento estático supera ligeramente al reset episódico (+0,01126 frente a +0,01085; 20/32 cadenas, p = 0,0358), sin diferencia detectada bajo enmascaramiento estricto no-story (p_Holm = 0,665). En tramos de respuesta exploratoria, el reset supera al estático de episodio 1 (+0,02616 frente a +0,02151), pero la trasplantación entre cadenas adyacentes retiene +0,02596 (29/32) y el estático de episodio 3 sin escalar alcanza +0,03793 (D 2,44 veces mayor). Los primeros tokens de respuesta favorecen al estático de episodio 1 (+0,03388 frente a +0,02539), y no se detecta ventaja del reset episódico tras excluir coincidencias exactas de prompt de 4 tokens (+0,01607 frente a +0,01744).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,4 GB, por lo que el anfitrión de 57,68 M de parámetros y los controladores de 117 K caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: el artículo verifica tiempos en RTX 3090; por tamaño, el modelo cabe en RTX 4090, RTX 3080, RTX 3060 y GPUs de gama media con 8 GB o menos.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: librería `transformers` (pipeline `text-generation`), `text-generation-inference` y `endpoints_compatible` según las etiquetas del Hub; el runtime propio `weight_steering` del repositorio de GitHub.
- Latencia y throughput: fusión estática verificada en 120,5 ms vía API local y 1,41 ms en fusión FP32 residente en GPU; adaptación en bucle cerrado de 634,4 ms internos (681,8 ms API, 40 pasos forward) por set en RTX 3090. No se reporta throughput de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AwakeningOS/inference-time-weight-steering` | 57,68 M + 117 K por controlador | no disponible | Modulación de pesos en inferencia sobre anfitrión Llama congelado | Apache 2.0 | Hugging Face + GitHub |
| Llama anfitrión base (W_0, incluido en el repo) | 57,68 M | no disponible | Transformer causal MHA estándar | Apache 2.0 | Incluido en el mismo repo |
| Alternativas de adaptación en tiempo de test (LoRA, prompts aprendidos) | no disponible | no disponible | Ajuste de bajo rango o prompts | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptación en tiempo de test mediante modulación de pesos sobre un transformer congelado) con datos públicos de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Alcance restringido: todos los checkpoints y desplazamientos estáticos están construidos específicamente para el anfitrión Llama de 58 M incluido; no pueden aplicarse zero-shot a otros backbones (Qwen-9B, Llama-3 GQA, MoE, MLA o Mamba).
- Recuerdo de pares ficticios país-capital: en la prueba de 24 pares noveles, el rendimiento se mantiene en azar (50,0 %, 0/48 cambios) tanto antes como después del RL.
- Beneficio de adaptación específico por entrada sin resolver: la card indica explícitamente que "los beneficios de adaptación específicos por entrada siguen sin resolverse".
- En carry-over de 4 sets, el rendimiento en Set-4 no-TT cae a -0,01009 en J de secuencia completa y la exactitud MC baja a 37,74 % (45,79 % agrupado), lo que sugiere degradación acumulada.
- El desplazamiento estático supera al reset en la comparación preespecificada solo con p = 0,0358 y sin diferencia bajo enmascaramiento estricto (p_Holm = 0,665); la evidencia es débil.
- El modelo solo soporta inglés y su ventana de contexto no está documentada.
- Riesgo de alucinación: no evaluado en la información disponible; el anfitrión es un modelo de 58 M preentrenado con 500 M de tokens, por lo que su calidad de generación es limitada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el valor práctico del paquete es de investigación y reproducción, no de producción.
- Los datos de benchmark son del propio autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AwakeningOS/inference-time-weight-steering
- GitHub (runtime y demo): https://github.com/AwakeningOS/inference-time-weight-steering
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2612.inference-time-weight-steering
- Archivo (Zenodo): https://doi.org/10.5281/zenodo.25553984
- Guía de portabilidad: `PORTING_GUIDE.md` y `PORTING_GUIDE_ja.md` en el repositorio de GitHub
