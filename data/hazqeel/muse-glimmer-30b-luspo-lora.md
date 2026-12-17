# Hazqeel/muse-glimmer-30b-luspo-lora

## Resumen

`Hazqeel/muse-glimmer-30b-luspo-lora` es un adaptador LoRA de rango 64 entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre el modelo base `meta-models/Muse-Glimmer-30B`, un decoder de 30.000 millones de parametros con 52 capas y una ventana de contexto de 128K tokens. Lo publica el usuario Hazqeel (`@Hazqeel09`) como participacion en la competicion White Circle Halo, en la pista `ft-meta`, y su proposito es mejorar el razonamiento matematico y la generacion de codigo verificable sin degradar las capacidades generales ni las multimodales del modelo base.

El adaptador se entrena con una variante de GRPO denominada LUSPO-DAPO, que normaliza la perdida por el numero exacto de tokens activos de la completacion en lugar de por la longitud de la secuencia, elimina penalizaciones por longitud y aplica ventajas Empirical Bayes sin desviacion estandar. El entrenamiento completo se ejecuta en 25,9 minutos sobre una unica NVIDIA B200, con 275 grupos mixtos (151 de Python, 91 de matematicas y 33 de IFEval oficial) y un firewall de fuga contra 61.119 items sellados de 34 splits de benchmark. El resultado es un incremento de +1,35 puntos porcentuales en el pool principal de capacidad (2.450 items) y de +1,61 pp en evaluacion multimodal zero-shot, sin datos de entrenamiento de vision.

Su relevancia actual radica en que demuestra que un adaptador LoRA pequeno (766,88 MB, 728 tensores en bfloat16) puede mejorar un modelo de 30B con RLVR verificable en menos de media hora de GPU, manteniendo intactas las capacidades de planificacion a 128K y los hooks de speculative drafting del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre decoder transformer de 52 capas con atencion sigmoide con compuerta, RoPE de ventana deslizante 3:1 y NoPE global; incluye Perception Encoder de 50 capas en el modelo base |
| Parametros totales | No disponible (el adaptador tiene rango 64 y 728 tensores; el modelo base es de 30B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128K tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bfloat16; el modelo base no especifica cuantizaciones en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 766,88 MB, SHA256 `d0fc6c4eedd4ee3c1c9b9f3bc1bc1ba1f99bc559670841d19ea8bd58a39465ff`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-models/Muse-Glimmer-30B` (revision fijada `1297fd7dfeac4598948a5d15886968435c81c2b7`), un decoder de 52 capas que combina atencion RoPE de ventana deslizante en proporcion 3:1 con atencion NoPE global, atencion sigmoide con compuerta y un Perception Encoder de 50 capas para entrada visual. El LoRA tiene rango 64, 728 tensores finitos en bfloat16 y un total de 766,88 MB.

El metodo de entrenamiento es LUSPO-DAPO: divide la perdida por el numero exacto de tokens activos de la completacion por paso de optimizador (en lugar de por la longitud de cada secuencia), con cero penalizaciones por longitud. Las ventajas se calculan con Empirical Bayes sin desviacion estandar, encogiendo las recompensas ruidosas de grupos de 6 rollouts hacia una prior de dominio y descartando grupos degenerados (todos aciertan o todos fallan). Se aplica Proximal Base Anchoring con `kl_beta: 0.03` para evitar deriva general y multimodal, se fija un suelo de log-probabilidad de -3,0 y se amplifican 1,5x las bifurcaciones de decision de mayor entropia (top 20%). Los rollouts de vLLM y el entrenamiento en Halo usan pesos y cache KV en bfloat16 emparejados para mantener el coseno del gradiente en el paso 0 cerca de 1,0. El entrenamiento se realiza en 25,9 minutos sobre 1x NVIDIA B200 con el script `scripts/training/grpo/offline.py` de White Circle Halo.

## Capacidades

- Generacion de texto y razonamiento matematico de nivel competitivo (MATH-500 al 93,80%, GPQA-Diamond al 80,30%).
- Generacion de codigo verificable (HumanEval+ al 87,80%, MBPP+ al 82,28%).
- Razonamiento multimodal zero-shot heredado del modelo base (ScienceQA-64 y MMMU-60, con mejora de +1,61 pp sin datos de vision en el entrenamiento).
- Planificacion a 128K tokens de contexto, preservada mediante el anclaje al modelo base.
- Hooks de speculative drafting del modelo base, protegidos por el LoRA de rango 64.
- Modo de razonamiento extendido (`xhigh`) con control de horizonte de pensamiento en la ablacion companion.
- Calibracion selectiva mediante sonda `<|eom|>` Probe-SD + WCP (ECE 0,0709 en GPQA).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el adaptador mejora MATH-500 a 93,80% y TheoremQA-400 a 60,75%, por lo que es adecuado para pipelines de verificacion automatica de soluciones donde se necesita un razonador con presupuesto de 4K a 8K tokens.
- Generacion de codigo en produccion con verificacion automatica: HumanEval+ al 87,80% y MBPP+ al 82,28% permiten integrar el modelo en pipelines de CI/CD que ejecutan tests sobre el codigo generado antes de aceptarlo.
- Evaluacion con calibracion selectiva: la sonda `<|eom|>` Probe-SD + WCP con `alpha=0,10` alcanza 98,0% de cobertura y precision selectiva del 97,62% con 84% de aceptacion, util para sistemas que deben abstenerse cuando la confianza es baja.
- Razonamiento multimodal zero-shot: con MMMU al 75,0% y ScienceQA al 82,26% sin entrenamiento visual, sirve para tareas de grounding visual donde no se dispone de datos etiquetados de dominio.
- Atencion al cliente con contexto largo: los 128K tokens de ventana permiten gestionar conversaciones multi-turno con historial extenso, y el anclaje al base preserva las capacidades generales (IFEval 90,20%, MMLU-Pro 77,75%).
- Inferencia con speculative decoding: los hooks del drafter del modelo base se conservan, lo que permite desplegar el modelo con decodificacion especulativa para reducir latencia en produccion.
- Control de coste de razonamiento: la ablacion Asymmetric Upper-Tail Loop-Breaker reduce los tokens de pensamiento `xhigh` un 28,7% (de 7.612 a 5.431 tokens) con un speedup de 1,050x, util para servir el modelo con presupuesto de tokens acotado.

## Benchmarks y rendimiento

Evaluado en Modal 1x B200 con `vllm-0.32.0`, FA4 nativo, batching por longitud ordenada y gating compartido `is_closed(content, finish_reason)`.

| Benchmark o pool | N | Presupuesto | Base | LUSPO-DAPO | Diferencia |
|---|---:|---|---:|---:|---|
| Pool principal de capacidad (10 sets limpios) | 2.450 | 3K a 16K | 68,12% | 69,47% | +1,35 pp (103W-70L, p=0,0147) |
| 12 sets independientes limpios | 3.791 | 2K a 16K | 73,28% | 74,18% | +0,90 pp (135W-101L, p=0,0315) |
| General Guard (IFEval-541 + MMLU-Pro-800) | 1.341 | 2.048t | 82,70% | 82,77% | +0,07 pp |
| TheoremQA-400 | 400 | 4K a 8K | 58,00% | 60,75% | +2,75 pp |
| SuperGPQA-400 | 400 | 4K a 8K | 52,25% | 54,50% | +2,25 pp |
| MATH-500 | 500 | 4K a 8K | 92,60% | 93,80% | +1,20 pp |
| GPQA-Diamond | 198 | 16.384t | 79,29% | 80,30% | +1,01 pp |
| OlympiadBench-150 | 150 | 16.384t | 12,00% | 14,00% | +2,00 pp |
| HumanEval+ | 164 | 3K a 4K | 85,37% | 87,80% | +2,44 pp |
| MBPP+ | 378 | 3K a 4K | 82,01% | 82,28% | +0,26 pp |
| BigCodeBench-200 | 200 | 3K a 4K | 48,00% | 47,50% | -0,50 pp |
| BRUMO 2025 (3 seeds, T=0,6, avg@3) | 60x3 | 16.384t | 71,11% | 82,22% | pass@3 de 80,0% a 90,0% |
| AIME 2026 (3 seeds, T=0,6, avg@3) | 60x3 | 16.384t | 80,00% | 73,33% | pass@3 83,3% |
| VLM zero-shot (ScienceQA-64 + MMMU-60) | 124 | multimodal | 80,65% | 82,26% | +1,61 pp (MMMU 68,3% a 75,0%) |
| Sonda `<|eom|>` Probe-SD + WCP (GPQA) | 198 | 16.384t | n/a | ECE 0,0709 | 98,0% cobertura, precision selectiva 97,62% con 84% aceptacion |
| Tasa limpia pareada White Circle (7 politicas) | 60 pareados | 840 checks/brazo | 95,00% | 96,67% | +1,67 pp (0 flags de reward hacking) |

Ablacion companion (Asymmetric Upper-Tail Loop-Breaker, r=64): reduce los tokens de pensamiento `xhigh` medianos un 28,7% (7.612 a 5.431), alcanza un speedup de 1,050x en serving `xhigh`, eleva AIME 2026 pass@3 a 86,7%, TheoremQA-400 a 62,50% (+4,50 pp) y MATH-500 a 94,20%, con una caida de -5,05 pp en GPQA.

## Requisitos de hardware

- El adaptador LoRA ocupa 766,88 MB en bfloat16 y se carga junto al modelo base de 30B.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 30B en bfloat16 se requiere aproximadamente 60 GB solo de pesos, mas cache KV para el contexto (hasta 128K tokens).
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento y evaluacion), H100, A100 80GB.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (un modelo de 30B en bfloat16 no cabe en RTX 4090 de 24 GB sin cuantizacion).
- Opciones de despliegue: vLLM (usado en la evaluacion, version 0.32.0 con FA4 nativo), PEFT para carga del adaptador; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la ablacion reporta un speedup de 1,050x frente al modelo base en modo `xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B LUSPO-DAPO LoRA (este) | 30B base + LoRA r64 | 128K | 69,47% pool principal; MATH-500 93,80%; HumanEval+ 87,80% | Apache-2.0 | Hugging Face (23 descargas, 0 likes) |
| Muse-Glimmer-30B (base) | 30B | 128K | 68,12% pool principal; MATH-500 92,60%; HumanEval+ 85,37% | Apache-2.0 | Hugging Face |
| Ablacion Asymmetric Upper-Tail Loop-Breaker | 30B base + LoRA r64 | 128K | AIME 2026 pass@3 86,7%; TheoremQA 62,50%; GPQA con caida de -5,05 pp | Apache-2.0 | Incluida en el mismo repo |
| Otros modelos de 30B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador mejora el rendimiento medio, pero AIME 2026 empeora en avg@3 (de 80,00% a 73,33%), aunque pass@3 sube a 83,3%: el comportamiento en matematicas de competicion es dependiente de la metrica.
- BigCodeBench-200 cae -0,50 pp (de 48,00% a 47,50%), por lo que la mejora en codigo no es uniforme en todas las tareas.
- La ablacion companion muestra una caida de -5,05 pp en GPQA, lo que indica un compromiso entre eficiencia de tokens y precision en razonamiento cientifico.
- El modelo base y el adaptador no especifican los idiomas soportados; no hay datos de rendimiento multilingue.
- El riesgo de alucinacion no se cuantifica en la informacion disponible; la sonda de calibracion selectiva (ECE 0,0709) sugiere que existe incertidumbre medible, pero no se reportan tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador se entrena sobre un modelo base con la misma licencia; conviene verificar los terminos del modelo base antes de produccion.
- El repositorio tiene 23 descargas y 0 likes, y fue creado el 2026-12-14: es un artefacto de competicion con validacion limitada fuera del entorno de evaluacion del autor.
- Los resultados se obtuvieron con configuraciones especificas (vLLM 0.32.0, FA4, batching por longitud ordenada, T=0,6, presupuestos de 2K a 16K tokens); el rendimiento puede variar con otras configuraciones de inferencia.
- El adaptador no incluye datos de entrenamiento multimodal, por lo que las mejoras en vision son zero-shot y no garantizan generalizacion a dominios visuales especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Hazqeel/muse-glimmer-30b-luspo-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup Space: https://huggingface.co/spaces/Hazqeel/muse-glimmer-30b-luspo-halo
- Dataset, recibos y trayectorias: https://huggingface.co/datasets/Hazqeel/muse-glimmer-30b-luspo-rlvr
- Fork publico de Halo: https://github.com/Hazqeel09/halo/tree/work
- Anuncio en X: https://x.com/catqeel/status/2132362742447378863
- Papers referenciados en la model card: arXiv:2602.05261, arXiv:2607.20543, arXiv:2504.01296, arXiv:2602.06036, arXiv:2605.28014, arXiv:2609.33290
