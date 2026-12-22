# coldblood1/lfm3-1.7b-multilingual-intent-router

## Resumen

El modelo `coldblood1/lfm3-1.7b-multilingual-intent-router` es un conjunto de adaptadores LoRA (PEFT) sobre el modelo base `LiquidAI/LFM3-1.7B`, desarrollado por el usuario coldblood1. Su propósito es realizar enrutamiento dinámico de intenciones (intent routing) en una sola pasada, clasificando hasta 60 intenciones definidas en tiempo de ejecución más una categoría `none_of_the_above` en 11 idiomas y scripts con cambio de código (code-switching), incluyendo hindi en devanagari, hinglish, inglés, español, francés, alemán, portugués, chino simplificado, árabe, japonés y ruso.

La innovación principal es evitar la generación autorregresiva de JSON: las intenciones se mapean biyectivamente a 62 tokens ASCII de un solo carácter (`A..Z`, `a..z`, `0..9`) que se evalúan en un único forward pass tras las etiquetas think. El modelo aplica escalado de temperatura post-hoc y una compuerta de aceptación basada en `(min_confidence, min_margin)`, lo que permite clasificación calibrada con abstención ante entradas fuera de dominio.

El repositorio incluye dos etapas de adaptadores (Stage-2 multilingüe y Stage-3 WiSE-FT `km5-v2`), artefactos de calibración y informes de benchmarks verificables. Es relevante ahora porque propone una alternativa de baja latencia (48,83 ms p50 en GPU L4 en BF16) y bajo coste computacional frente a routers basados en generación de texto, con métricas de calibración explícitas y un modo de abstención para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Base: LFM3-1.7B (24 capas, Tri-Hybrid LIV Conv + GQA); adaptadores LoRA sobre el modelo base |
| Parametros totales | 1.7B en el modelo base; adaptadores LoRA de 62 MB (Stage-2) y 123 MB (Stage-3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, 4-bit NF4 (PTQ fusionado), GGUF `Q5_K_M` (estándar y con `--imatrix`) |
| Idiomas soportados | en, hi, es, fr, de, pt, zh, ar, ja, ru (más hinglish y code-switching) |
| Licencia | Apache-2.0 (adaptadores y artefactos); modelo base sujeto a la licencia de Liquid AI |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM3-1.7B` emplea una arquitectura Tri-Hybrid LIV Conv con 24 capas y atención GQA (Grouped Query Attention). Sobre él se entrenaron dos etapas de adaptadores LoRA: Stage-2 multilingüe con `r=16` y `lora_alpha=32`, y Stage-3 WiSE-FT (`km5-v2`, `lambda=0.7`) con `r=32` y `lora_alpha=44.8`, entrenada con HardNeg y GRPO/Margin RL sobre el modelo Stage-2 fusionado. El conjunto de entrenamiento y validación previo comprende 30.530 episodios, con benchmarks evaluados sobre 4.800 episodios no vistos y 2.200 de holdout ciego bloqueado, verificados sin solapamiento.

La técnica destacable es el enrutamiento en una sola pasada: hasta 60 intenciones dinámicas más `none_of_the_above` se asignan a 62 tokens ASCII de un solo carácter tras las etiquetas think, y el modelo lee los logits sobre los IDs candidatos activos en un único forward pass. Se aplica escalado de temperatura post-hoc (`T=1.13983`) y una compuerta `(min_confidence, min_margin)` para aceptar o abstenerse. Existe además un modo de bucle anclado de 4 pasadas congeladas (media de 1,13 pasadas) que mejora ligeramente la precisión.

## Capacidades

- Clasificación de intenciones en una sola pasada con hasta 60 intenciones dinámicas definidas en tiempo de ejecución.
- Abstención calibrada ante entradas fuera de dominio (`none_of_the_above`) con compuerta de confianza y margen.
- Soporte multilingüe en 10 idiomas declarados más hinglish y scripts con code-switching.
- Manejo de trampas de negación, entradas OOS y errores de ASR (evaluado en un conjunto de estrés de 100 episodios).
- Calibración post-hoc con temperatura y artefactos de calibración incluidos.
- Modo de inferencia adaptativo: 1 pasada o bucle anclado de 4 pasadas congeladas.
- No es un modelo generativo de texto libre: su salida es una clasificación de intención.

## Casos de uso

- Enrutamiento de consultas en asistentes conversacionales: el modelo clasifica la intención del usuario en una sola pasada (48,83 ms p50 en L4 BF16) y dirige la petición al agente o herramienta correspondiente, con abstención cuando la confianza es baja.
- Atención al cliente multilingüe en India: el soporte de hinglish, hindi en devanagari e inglés indio (96,58% Top-1 en el subconjunto índico) permite enrutar consultas de usuarios que mezclan idiomas en un mismo mensaje.
- Enrutamiento de comandos de voz tras ASR: el modelo está evaluado frente a errores de transcripción (conjunto de estrés con trampas de ASR), por lo que es adecuado para pipelines donde la entrada proviene de reconocimiento de voz con ruido.
- Clasificación de tickets de soporte en producción: con 62 slots y abstención calibrada, puede separar hasta 60 categorías de incidencia más una categoría residual, integrado en un servidor FastAPI (código disponible en el repositorio del autor).
- Despliegue en CPU sin GPU: la variante GGUF `Q5_K_M` con `llama.cpp` (8 hilos, prefijo cacheado) ocupa 1,20 GB y ofrece 334,9 ms p50 en una pasada, adecuada para entornos de borde o servidores sin acelerador.
- Filtrado previo en pipelines de agentes: como router de primera etapa que decide qué agente o herramienta activar antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Detección de consultas fuera de dominio: la tasa de falsa acción local del 8,38% en el mejor modo permite descartar peticiones no soportadas antes de ejecutar acciones.

## Benchmarks y rendimiento

Evaluación sobre 7.000 episodios no vistos (4.800 no vistos + 2.200 holdout ciego bloqueado), verificados sin solapamiento con los 30.530 episodios de entrenamiento/validación:

| Variante / modo de inferencia | Episodios | Top-1 (IC 95%) | Top-3 | Recall abstención OOS | Tasa falsa acción local OOS |
|---|---:|---:|---:|---:|---:|
| Stage-2 `km5-v1` (1 pasada) | 7.000 | 90,94% (90,25–91,59%) | 98,17% | 86,10% | 11,23% |
| Stage-3 WiSE-FT `Q5_K_M` (1 pasada) | 7.000 | 91,21% (90,53–91,86%) | 98,50% | 85,75% | 11,14% |
| Stage-3 `km5-v2` `--imatrix Q5_K_M` (1 pasada) | 7.000 | 91,16% (90,47–91,80%) | 98,54% | 87,05% | 8,38% |
| Stage-3 `km5-v2` + bucle anclado 4 pasadas (media 1,13 pasadas) | 7.000 | 91,47% (90,79–92,10%) | 98,57% | 87,48% | 9,15% |

Validación por idioma de Stage-2 (855 episodios) y estrés no visto (100 episodios):

- Global validación (855): 90,99% Top-1 / 98,25% Top-3 (ECE = 0,0653, T = 1,13983).
- Índico y hinglish (117): 96,58% Top-1 / 100,00% Top-3 (precisión local aceptada 99,05%; hinglish 100,00%, hindi devanagari 96,20%, inglés indio 93,33%).
- Estrés no visto (100 trampas de negación/OOS/ASR): 92,00% Top-1 / 100,00% Top-3 (precisión aceptada 96,51%).

Precisión y runtime:

| Precisión / runtime | Tamaño / VRAM | Concordancia vs F16/BF16 | Latencia (p50) |
|---|---:|---:|---:|
| NVIDIA L4 BF16 (LoRA fusionado) | 3,22 GB | 100,00% | 48,83 ms |
| NVIDIA L4 4-bit NF4 (PTQ fusionado) | 1,21 GB (-62,4%) | 97,78% | 68,78 ms |
| CPU pura `llama.cpp` `Q5_K_M` (8 hilos, prefijo cacheado) | 1,20 GB (-63,7%) | 99,18% | 334,9 ms (1 pasada) / 363,0 ms (adaptativo 4 pasadas) |

## Requisitos de hardware

- VRAM estimada: 3,22 GB en BF16 con LoRA fusionado; 1,21 GB en 4-bit NF4 (reducción del 62,4%).
- GPU recomendadas: NVIDIA L4 es la plataforma de referencia medida (48,83 ms p50 en BF16, 68,78 ms en NF4). No se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo base de 1,7B en BF16 (3,22 GB) y en NF4 (1,21 GB) cabe en GPUs de consumo con al menos 4 GB de VRAM, aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: `transformers` + `peft` (recomendado fusionar LoRA con `merge_and_unload`), `llama.cpp` con GGUF `Q5_K_M` (y variante `--imatrix`), servidor FastAPI incluido en el repositorio del autor. No se mencionan soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: p50 de 48,83 ms (L4 BF16), 68,78 ms (L4 NF4) y 334,9 ms (CPU 8 hilos, prefijo cacheado). No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de enrutamiento de intenciones comparables en la información disponible. Como referencia estructural, el modelo se apoya en `LiquidAI/LFM3-1.7B` como base, pero no se ofrecen datos de otros routers para contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Top-1 (7.000 episodios) | Licencia |
|---|---|---|---|---|
| `coldblood1/lfm3-1.7b-multilingual-intent-router` (Stage-3 `km5-v2`) | 1,7B base + LoRA | no disponible | 91,16–91,47% | Apache-2.0 (adaptadores) |
| Alternativas de enrutamiento de intenciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es generativo: solo produce una clasificación de intención sobre los 62 slots activos; no debe usarse para generar texto, código ni razonamiento libre.
- Tasa de falsa acción local OOS del 8,38% en el mejor modo (11,23% en Stage-2): en producción conviene ajustar `(min_confidence, min_margin)` según el coste de las acciones erróneas.
- Precisión Top-1 en torno al 91% en episodios no vistos: un 9% de errores de clasificación requiere mecanismos de recuperación o revisión.
- El conjunto de evaluación es propio del autor (episodios sintéticos o curados); no hay validación independiente publicada.
- El modelo base `LiquidAI/LFM3-1.7B` está sujeto a la licencia de Liquid AI, distinta de la Apache-2.0 de los adaptadores; es necesario revisar ambas para uso comercial.
- La carga de Stage-3 requiere aplicar primero Stage-2, fusionarlo y después aplicar `stage3_wiseft` (fusión en dos pasos); una carga incorrecta produce resultados inconsistentes.
- No se dispone de datos sobre sesgos, longitud de contexto efectiva ni comportamiento fuera de los 11 idiomas declarados.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/coldblood1/lfm3-1.7b-multilingual-intent-router
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Código fuente, servidor FastAPI y scripts reproducibles: https://github.com/satyapalsharma/lfm3-jev-intent-router
