# Gnasherrr/DeepSeek-V4.1-Flash-1017-RE

## Resumen

DeepSeek-V4.1-Flash-1017-RE (abreviado 1017-RE) es un bundle de adaptadores LoRA post-entrenados por el usuario Gnasherrr sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. Su proposito es especializar al modelo base en tareas de ingenieria inversa agentica, analisis de binarios y protocolos, y ingenieria de sistemas, mediante un pipeline de SFT y Step-RPO documentado en un repositorio companion.

El bundle se diseno y sirvio de extremo a extremo en un unico nodo de 8 GPU NVIDIA CMP 170HX (sm_80, 640 GB de HBM2e) a 3.19 bits por peso (bpw), combinando expertos MoE enrutados en MXFP4 nativo (4.25 bpw) con cuantizacion FITQ 1.0 SyAv (3.00 bpw) y atencion/expertos compartidos en FP8/BF16 exacto. El repositorio contiene unicamente pesos de inferencia en F32 (unos 884 MB, 848 tensores, 231.62M parametros entrenables), sin estado de optimizador ni de entrenamiento.

Su relevancia actual radica en que, segun la model card, supera al modelo base sin modificar y a la variante nativa MXFP4 en los tres benchmarks agenticos evaluados (Cusp-52 RE-32, Frontier-RE-Agent-Bench y Terminal-Bench 2.0), manteniendo el rendimiento en razonamiento, codigo y contexto largo, y con un modo de despliegue T=1 que pliega los LoRA en BF16 al arrancar sin anadir latencia ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE (DeepSeek-V4.1-Flash-1017) con adaptadores LoRA rank-64 sobre atencion y expertos compartidos en capas L24-39 |
| Parametros totales | 231.62M parametros entrenables en el bundle (848 tensores); parametros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun configuracion de despliegue indicada) |
| Tipos de cuantizacion | MXFP4 nativo (4.25 bpw) en expertos enrutados; FITQ 1.0 SyAv (3.00 bpw); FP8/BF16 exacto en atencion y expertos compartidos; media global 3.19 bpw |
| Idiomas soportados | en, code |
| Licencia | MIT |
| Formato de pesos | safetensors (F32), con adapter_config.json y loop.json |

## Arquitectura y entrenamiento

El bundle se compone de varios artefactos LoRA que actuan sobre las proyecciones de atencion (wq_a, wq_b, wkv, wo_a con 8 grupos de cabezas, wo_b) y de expertos compartidos (shexp_w1, shexp_w2, shexp_w3) en las capas L24-39 del modelo base, con rank 64 y escala 1.0, dejando intactos los 384 expertos MoE enrutados por capa. Los artefactos son: core_p0 (L24-35, 94.18M parametros), coda (L36-39, 31.39M), core (pasada recurrente L24-35 para T=2..3, 94.18M) y entry (mezclador de entrada multi-head hyper-connection rank-384, 11.88M). El manifiesto loop.json define la topologia sushi-dsv41-loop-v1 con untied_p0 activado y 3 pasadas.

El entrenamiento combino SFT y Step-RPO, segun la receta publicada en el repositorio companion. El despliegue recomendado (modo T=1) pliega core_p0 y coda en pesos BF16 al arrancar (480 MB, 125.57M parametros), con PP=20,20 y Automatic Prefix Caching activado. Para decodificacion se emplea DSpark MTP especulativo de 3 capas, alcanzando 257.5 / 617.9 / 874.1 tok/s para concurrencias c = 1 / 4 / 8 a 200 W por tarjeta. El stack de servido usa vLLM sobre sm_80 y una implementacion de atencion/experimentos en FP8/BF16 exacto junto a cuantizacion FITQ y un cache SSD Engram de 188.8 GiB.

## Capacidades

- Generacion de texto y razonamiento en ingles y codigo.
- Ingenieria inversa agentica: analisis de binarios, protocolos y cruces de datos (cross-join) en tareas ciegas.
- Razonamiento multi-paso y uso de herramientas en entornos de terminal (evaluado en Terminal-Bench 2.0 con terminus-2).
- Capacidades de codigo: LiveCodeBench v6 (exact y all33) con rendimiento equivalente al modelo base.
- Matematicas: AIME 2025 con 90/90 segun la model card.
- Contexto largo: RULER 128K con 24/24.
- Modo de pensamiento con etiquetas think y escalado de esfuerzo monotono sin fugas de etiquetas.
- Soporte de decodificacion especulativa MTP (DSpark, 3 capas).
- Capacidades multilingues limitadas a ingles y codigo.

## Casos de uso

- Analisis de binarios y protocolos en pipelines de seguridad: el modelo puede examinar artefactos binarios y protocolos de red en modo agente, aprovechando su especializacion en ingenieria inversa y su ventana de 131.072 tokens para mantener contexto de multiples ficheros y trazas.
- Auditoria de sistemas embebidos y automocion: la model card reporta dominancia 6-0 frente a la variante 1214 en tareas de CAN/UDS/PE, lo que lo hace adecuado para analisis de tramas y firmware en entornos de diagnostico.
- Agentes autonomos de terminal: con soporte de terminus-2 y tool calling, puede ejecutar tareas multi-paso en un shell, con el menor numero de timeouts reportado en Terminal-Bench 2.0 (14 sobre 89 tareas).
- Asistencia a desarrolladores en tareas de sistemas: generacion y revision de codigo de bajo nivel, scripts de analisis y glue de librerias, con la salvedad del descenso de -6.1 pp en BigCodeBench-Hard.
- Despliegue en hardware de mineria reutilizado: el stack vLLM para 8x CMP 170HX (sm_80) permite servir el modelo en nodos de bajo coste con 640 GB de HBM2e agregada, a 3.19 bpw.
- Evaluacion de agentes de ingenieria inversa: el benchmark Frontier-RE-Agent-Bench v0.4 permite medir el rendimiento del modelo como agente en tareas ciegas de cross-join con N=120.
- Razonamiento y matematicas en produccion: con AIME 2025 al 100% y GPQA Diamond al 91.4%, es util en tareas de resolucion de problemas tecnicos que requieran cadena de pensamiento controlada.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparados con Stock 1017 a 3.19 bpw y DeepSeek-V4.1-Flash-1214 MXFP4 nativo a 4.25 bpw):

| Benchmark | 1017-RE | Stock 1017 | 1214 MXFP4 |
|---|---|---|---|
| Cusp-52 RE-32 (N=32) | 29/32 (90.6%) | 26/32 (81.2%) | no disponible |
| Frontier-RE-Agent-Bench v0.3 (N=120) | 78/120 (65.0%) | 75/120 (62.5%) | 77/120 (64.2%) |
| Terminal-Bench 2.0 (N=89) | 60/89 (67.4%) | 59/89 (66.3%) | 57/89 (64.0%) |
| AIME 2025 | 90/90 (100.0%) | igual | no disponible |
| LiveCodeBench v6 Full | 158/175 (90.3%) | empate exacto | no disponible |
| LiveCodeBench v6 all33 | 92/99 (92.9%) | empate exacto | no disponible |
| GPQA Diamond | 181/198 (91.4%) | no disponible | no disponible |
| IFEval | 89.65% strict / 92.24% loose | no disponible | no disponible |
| RULER 128K | 24/24 (100.0%) | no disponible | no disponible |
| BigCodeBench-Hard | -6.1 pp vs Stock 1017 (p=0.049) | referencia | no disponible |

En Cusp-52 RE-32 la model card afirma que 1017-RE empata con Claude Opus 5.5 (High) y Gemini 4 Hydrogen (High) al 90.6% y supera a Claude Sonnet 5.5 (High) (84.4%) en +6.2 pp. El throughput de DSpark MTP es 257.5 / 617.9 / 874.1 tok/s para c = 1 / 4 / 8 a 200 W por tarjeta.

## Requisitos de hardware

- VRAM: el bundle de adaptadores ocupa unos 884 MB en F32 (480 MB plegado en BF16 en modo T=1). La VRAM total depende del modelo base DeepSeek-V4.1-Flash-1017, cuyos parametros totales no se detallan en la informacion disponible.
- GPU recomendadas: el entrenamiento y servido se realizaron en 8x NVIDIA CMP 170HX (sm_80, 640 GB HBM2e) con PP=20,20; no se indican otras configuraciones.
- GPU consumer: no disponible.
- Despliegue: vLLM (libreria declarada), con Automatic Prefix Caching, DSpark MTP de 3 capas y cache SSD Engram de 188.8 GiB.
- Latencia y throughput: 257.5 tok/s (c=1), 617.9 tok/s (c=4) y 874.1 tok/s (c=8) a 200 W por tarjeta en el nodo de 8x CMP 170HX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-RE | 231.62M entrenables (bundle LoRA); base no disponible | 131.072 | Cusp-52 RE-32 90.6%; Frontier-RE 65.0%; TB2 67.4% | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1017 (Stock) | no disponible | no disponible | Cusp-52 RE-32 81.2%; Frontier-RE 62.5%; TB2 66.3% | no disponible | Modelo base referenciado |
| DeepSeek-V4.1-Flash-1214 (MXFP4) | no disponible | no disponible | Frontier-RE 64.2%; TB2 64.0% | no disponible | Variante nativa 4.25 bpw |
| Claude Opus 5.5 (High) | propietario | no disponible | Cusp-52 RE-32 90.6% | propietaria | API |
| Claude Sonnet 5.5 (High) | propietario | no disponible | Cusp-52 RE-32 84.4% | propietaria | API |

## Limitaciones y advertencias

- El bundle es un conjunto de adaptadores LoRA, no un modelo autonomo: requiere cargar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 y aplicar los adaptadores en vLLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La model card reporta una caida de -6.1 pp (p=0.049) en BigCodeBench-Hard frente al modelo base, por lo que puede degradar la generacion de glue de librerias y mocks en un solo intento.
- Los idiomas soportados son solo ingles y codigo; no hay soporte declarado de castellano.
- El despliegue de referencia depende de hardware CMP 170HX (sm_80) y de un stack vLLM especifico; no se documenta compatibilidad con otras GPU.
- La licencia MIT del bundle no necesariamente cubre el modelo base; debe verificarse la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1017 antes de uso comercial.
- Los resultados de benchmarks provienen del propio autor y no de evaluaciones independientes; los numeros de modelos propietarios (Claude Opus 5.5, Sonnet 5.5, Gemini 4 Hydrogen) se citan sin fuente verificable en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Gnasherrr/DeepSeek-V4.1-Flash-1017-RE
- Repositorio de receta SFT + Step-RPO y evaluacion: https://github.com/repeaterdroid/dsv41-flash-re (release v1.0-1017-re)
- Stack de servido vLLM para 8x CMP 170HX: https://github.com/repeaterdroid/dsv41-cmp170hx-serving (release v1.0.0)
- Benchmark Frontier-RE-Agent-Bench: https://github.com/repeaterdroid/frontier-re-agent-bench (release v0.4)
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
