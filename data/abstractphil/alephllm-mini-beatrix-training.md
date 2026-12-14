# AbstractPhil/alephllm-mini-beatrix-training

## Resumen

AlephLLM Mini-Beatrix es un modelo de lenguaje de investigación desarrollado por AbstractPhil (AbstractEyes) dentro del proyecto AlephLLM, una familia de modelos basados en "direcciones firmadas" (aleph). Se trata de un transformer de aproximadamente 376M parámetros con arquitectura híbrida que combina atención lineal (CausalSplatHUB) con una capa MoE de tres expertos por bloque, y que opera sobre vocabulario a nivel de byte con embedding de trigramas. El repositorio documenta el entrenamiento completo de la variante mini-beatrix-3, finalizado el 5 de octubre de 2026 tras procesar 64.400 millones de tokens.

El modelo destaca por su enfoque experimental: introduce un "aleph head" de 256×256, bancos de expertos anclados con puertas inicializadas en σ(−3), y adaptadores de etapa ("stage arms") de 13,7M parámetros que se acoplan y desacoplan por currículo. El entrenamiento se realizó sobre dos RTX 5090 en paralelo de datos, con precisión bf16 y maestros fp32, usando Muon para matrices de transporte y Adam para el resto.

Este repositorio no es un modelo listo para producción, sino un registro de investigación (research-log) con checkpoints, estados de reanudación, eventos de TensorBoard y lecturas de frontera. Su relevancia radica en documentar de forma exhaustiva una receta de entrenamiento poco convencional y sus resultados medidos en bits por byte (bpb) sobre fineweb-edu.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (CausalSplatHUB) y MoE anclado por bloque |
| Parámetros totales | ~376M (trunk); adaptadores de etapa de 13,7M cada uno |
| Parámetros activos | 3 expertos despachados por bloque (ff 1024) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | bf16 (entrenamiento), fp8-e4m3 (variante de envío, solo inferencia) |
| Idiomas soportados | en |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (bf16 y fp8), .pt para estado de reanudación |

## Arquitectura y entrenamiento

El modelo consta de 32 bloques con dimensión d=1024, 16 cabezas y contexto de 4096. Cada bloque incorpora un CausalSplatHUB con cuatro constelaciones de direcciones (K 64 a D 128, escaneo fragmentado exacto en chunks de 256) y un banco anclado con tres expertos despachados (ff 1024), salidas de experto inicializadas a cero y puertas en σ(−3). La cabeza aleph (256×256) se inicializa por revivificación en el paso 0, ajustándose al primer lote (de 8,26 a 5,45 bpb al nacer). El vocabulario es a nivel de byte con embedding de trigramas.

El entrenamiento usó Muon sobre las matrices de transporte y Adam puro en el resto, con LR plano, autocast bf16 sobre maestros fp32 y 262.144 tokens por paso (micro-lote 2 × 16 chunks × dos RTX 5090, paralelismo de datos), sobre torch 2.8. El plan total fue de 64.400M tokens en 245.670 pasos: calentamiento con wikitext (0,3B), fineweb-edu (20,9B), nueve etapas de currículo (s0–s8, con 2,8/2,8/4,0/4,8/4,8/4,0/3,2/5,6/3,2B) y dos dietas de anneal de 4,0B. Desde la etapa s1 se acopla un adaptador relay de 13,7M parámetros por bloque (proyección a 128, dirección firmada sobre 16 slots × 16 átomos, MLP 128-256-1024, puerta sigmoide en −3, cabeza inicializada a cero), entrenado junto al tronco bajo un término KL silencioso a peso 2.

## Capacidades

- Generación de texto a nivel de byte en inglés, sin tokenizador BPE.
- Razonamiento sobre cadenas de reglas mediante las etapas de currículo s0–s8 (lexicón acuñado de 216 palabras, tasa de pares 0,5).
- Capacidades de chat en la fase de anneal con mezcla (chat frame documentado en reports).
- Adaptadores de etapa desacoplables que modifican el comportamiento por dominio sin alterar el tronco.
- Modo de inferencia con pesos fp8-e4m3 para pruebas de despliegue.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas de atención lineal: el CausalSplatHUB con escaneo fragmentado exacto permite estudiar alternativas a la atención cuadrática con contexto de 4096 y medir su coste en bpb mediante el toggle ledger.
- Estudio de MoE con enrutamiento anclado: los tres expertos despachados por bloque con puertas σ(−3) y el registro de entropía de despacho ofrecen un banco de pruebas para analizar colapso de expertos y balanceo.
- Currículo por etapas con adaptadores desacoplables: los stage arms de 13,7M permiten experimentar con especialización por dominio y verificar que cada adaptador permanece silencioso fuera de su etapa (diferencias de bpb de +0,0001 o menos).
- Reproducción de recetas de entrenamiento a gran escala: el repositorio incluye estados de reanudación completos (modelo fp32, optimizadores Muon+Adam, posición del flujo de datos, RNG) para replicar o bifurcar el run desde cualquier checkpoint.
- Análisis de estabilidad en entrenamiento largo: con cero picos de pérdida, clip nunca alcanzado y un único falso positivo del watch de entropía en los primeros 3.000 pasos, sirve como referencia de robustez en 64,4B tokens.
- Evaluación de cuantización fp8 para inferencia: la variante fp8-e4m3 de envío permite medir degradación de bpb frente a bf16 en un modelo de 376M.
- Docencia y divulgación técnica: los reports de frontera (bpb held-out, toggle ledger, chat frame, probes, perfil de rango) constituyen material detallado para explicar el ciclo de vida de un entrenamiento.

## Benchmarks y rendimiento

Los datos disponibles son bits por byte (bpb) sobre held-out de fineweb-edu en las fronteras de fase, junto con el coste en bpb de desactivar cada mecanismo aleph (bank / head / hub).

| Frontera | Paso (tokens) | bpb held-out | Toggles bank / head / hub |
|---|---|---|---|
| warmup → fineweb | 1.145 | 2,3875 | no disponible |
| fineweb → s0 | 80.873 (21,2B) | 0,9838 | +3,20 / +2,30 / +2,57 |
| s0 → s1 | 91.555 (24,0B) | 1,1178 | +3,02 / +2,06 / +3,13 |
| s1 → s2 | 102.237 (26,8B) | 1,1273 | +3,17 / +1,99 / +3,26 |
| s2 → s3 | 117.496 (30,8B) | 1,1000 | +2,89 / +2,14 / +3,68 |
| s3 → s4 | 135.807 (35,6B) | 1,1084 | +2,98 / +2,08 / +4,16 |
| s4 → s5 | 154.118 (40,4B) | 1,1273 | +3,08 / +1,96 / +4,42 |
| s5 → s6 | 169.377 (44,4B) | 1,1236 | +3,05 / +1,92 / +4,72 |
| s6 → s7 | 181.585 (47,6B) | 1,1498 | +3,26 / +1,87 / +5,10 |
| s7 → s8 | 202.948 (53,2B) | 1,0482 | +3,24 / +1,94 / +6,06 |
| s8 → anneal | 215.156 (56,4B) | 1,0780 | +3,34 / +1,96 / +6,42 |
| anneal (no chat) → anneal (mix) | 230.415 (60,4B) | 0,9951 | +3,40 / +1,94 / +5,86 |
| fin | 245.674 (64,4B) | 0,9861 | +6,13 / +1,90 / +6,41 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para 376M parámetros, bf16 requiere aproximadamente 0,75 GB de pesos y fp8 aproximadamente 0,38 GB, más overhead de activaciones y KV cache.
- GPU de entrenamiento: dos RTX 5090 (32 GB cada una) en paralelo de datos, con 6,8 s por paso a dos brazos.
- GPU recomendadas para inferencia: no especificadas; por tamaño, cualquier GPU consumer con 8 GB o más debería alojar los pesos en bf16 o fp8.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060/4090 y similares, aunque no hay validación publicada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio incluye código propio de entrenamiento en github.com/AbstractEyes/alephllm.
- Latencia y throughput: no disponibles para inferencia; el dato de 6,8 s/paso corresponde a entrenamiento.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos en la información proporcionada. Por tamaño (~376M) y naturaleza experimental, sería comparable a modelos pequeños de investigación, pero no hay datos de rendimiento cruzados que permitan una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlephLLM Mini-Beatrix | ~376M | 4096 | cc-by-nc-sa-4.0 | Hugging Face (research-log) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe uso comercial y exige compartir bajo la misma licencia; además impone atribución.
- Modelo exclusivamente en inglés; sin soporte multilingüe declarado.
- Es un registro de investigación, no un modelo afinado para producción: no hay pipeline declarado ni evaluación estándar de tareas.
- Los pesos fp8-e4m3 son solo para pruebas de inferencia y nunca deben usarse para reentrenar.
- El bpb held-out se mide sobre fineweb-edu; el rendimiento en otros dominios no está caracterizado y las etapas de currículo degradan ligeramente el holdout web (+0,134 bpb tras s1).
- Riesgo de alucinación inherente a un modelo de 376M con vocabulario a nivel de byte; no hay evaluaciones de factualidad.
- Sesgos: no documentados en la información disponible; el corpus fineweb-edu y wikitext puede introducir sesgos propios de la web filtrada.
- El repositorio ocupa 1.366 GB, lo que dificulta su descarga y réplica completa.
- No hay soporte documentado de tool calling ni de agentes; no asumir capacidades de ese tipo.
- El entrenamiento requirió ajustes específicos (recomputación de intermedios, torch.compile con emulación de precisión) para caber en 32 GB, lo que indica fragilidad del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/alephllm-mini-beatrix-training
- Repositorio fuente: https://github.com/AbstractEyes/alephllm
- Instalación: `pip install git+https://github.com/AbstractEyes/alephllm` (paquete `geolip.alephllm`)
