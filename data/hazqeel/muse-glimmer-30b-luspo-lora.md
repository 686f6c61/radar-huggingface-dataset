# Hazqeel/muse-glimmer-30b-luspo-lora

## Resumen

Muse-Glimmer-30B LUSPO-DAPO LoRA es un adaptador PEFT de rango 64 entrenado sobre el modelo multimodal `meta-models/Muse-Glimmer-30B` (revision fijada `1297fd7dfeac4598948a5d15886968435c81c2b7`, licencia Apache-2.0). Lo desarrolla el usuario Hazqeel en el marco de la competicion White Circle Halo, pista `ft-meta`, y su objetivo es mejorar el razonamiento de la base mediante aprendizaje por refuerzo con verificacion (RLVR) sin degradar las capacidades generales de instruccion, percepcion multimodal ni uso de herramientas.

El adaptador aplica una variante de DAPO denominada LUSPO Token-Equal, que elimina la dilucion por longitud `1/|tau|` caracteristica de GRPO manteniendo la escala del gradiente invariante respecto al presupuesto de completion (12.288 tokens). Se complementa con shrinkage empirico de Bayes beta-binomial sin desviacion tipica, anclaje KL a la base (PBA, `kl_beta: 0.03`), un suelo de log-probabilidad negativo (`min_log_prob: -3.0`) y credito por entropia de bifurcacion.

El entrenamiento se realizo en 25,9 minutos sobre una unica NVIDIA B200 a partir de 275 grupos on-policy estrictamente mixtos (1.650 completions, aproximadamente 3,49 millones de tokens) del dataset `Hazqeel/muse-glimmer-30b-luspo-rlvr`. El adaptador ocupa 766,88 MB en 728 tensores bf16 finitos y reporta una mejora de +1,35 pp en el pool principal de capacidad (p=0,0147) frente a la base fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `Muse-Glimmer-30B`; rango r=64 |
| Parametros totales | No disponible (adaptador de 766,88 MB en 728 tensores bf16); la base se denomina 30B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluaciones realizadas con presupuestos de 1K a 16.384 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16; la base admite las cuantizaciones de su ecosistema) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 sobre el modelo base multimodal Muse-Glimmer-30B, que se carga con `AutoModelForImageTextToText`, lo que confirma que la base procesa imagen y texto. El entrenamiento usa PEFT estandar sobre la revision fijada de la base, sin modificaciones de arquitectura. La innovacion esta en la funcion de perdida: LUSPO Token-Equal DAPO (referencia arXiv:2602.05261) sustituye la normalizacion por longitud de GRPO por un esquema de igualacion de tokens que mantiene la escala del gradiente independiente del presupuesto de completion fijado en 12.288 tokens.

Sobre esa base se anaden tres mecanismos: shrinkage empirico de Bayes beta-binomial para estabilizar las ventajas relativas al grupo sin distorsion por desviacion tipica; anclaje KL PBA a la base con `kl_beta: 0.03` (arXiv:2607.20543) combinado con un suelo de log-probabilidad de -3,0 y credito por entropia de bifurcacion, orientado a concentrar las actualizaciones en los puntos de alta entropia del razonamiento; y ausencia total de penalizaciones por longitud. El dataset de entrenamiento son 275 grupos on-policy mixtos (1.650 completions, unos 3,49 millones de tokens) verificados sin fugas contra 61.119 items de evaluacion sellados en 34 splits de benchmark. Se incluye ademas un adaptador de ablacion, Asymmetric Upper-Tail Loop-Breaker, que reporta una reduccion del 28,7% en la mediana de tokens de pensamiento `xhigh` y una aceleracion de servicio de 1,050x en bf16 fusionado.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento extendido (presupuestos de hasta 16.384 tokens en evaluacion).
- Razonamiento matematico y cientifico: mejoras reportadas en TheoremQA, SuperGPQA, MATH, GPQA-Diamond y OlympiadBench.
- Generacion de codigo: evaluado en HumanEval+, MBPP+ y BigCodeBench.
- Percepcion visual zero-shot: evaluado en ScienceQA-IMG y MMMU-Val sin datos VLM de entrenamiento.
- Uso de herramientas (tool calling): el autor indica que el anclaje KL preserva el uso de herramientas de la base.
- Seguimiento de instrucciones: mantenido segun IFEval-541 en el conjunto General Guard.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de agentes: no se documenta de forma explicita; el modo de razonamiento extendido es compatible con flujos multi-paso.

## Casos de uso

- Razonamiento cientifico asistido: el adaptador mejora un +2,75 pp en TheoremQA-400 y +2,25 pp en SuperGPQA-400 con presupuestos de 4K-8K tokens, por lo que encaja en asistentes de analisis tecnico donde se requiere derivar y verificar pasos intermedios.
- Tutoria matematica: con +1,20 pp en MATH-500 y +2,00 pp en OlympiadBench-150, es adecuado para generar soluciones paso a paso en plataformas educativas con verificacion automatica de la respuesta final.
- Generacion de codigo en pipelines: HumanEval+ sube a 87,8% y MBPP+ a 82,3%, lo que permite integrarlo como generador de parches o tests en CI/CD con validacion posterior; conviene monitorizar BigCodeBench, donde baja 0,50 pp.
- Analisis de documentos con imagen: la mejora zero-shot en MMMU-Val (68,3% a 75,0%) y ScienceQA-IMG lo hace util para extraccion y razonamiento sobre figuras, diagramas y capturas sin necesidad de fine-tuning visual adicional.
- Agentes con razonamiento extendido: el modo de pensamiento con presupuesto de hasta 16K tokens y la mejora en BRUMO 2025 (avg@3 de 71,1% a 82,2%) lo hacen apto para tareas de planificacion y resolucion de problemas abiertos donde se tolera latencia alta.
- Asistencia general con salvaguardas: el General Guard (IFEval-541 + MMLU-Pro-800) se mantiene en 82,77%, por lo que puede desplegarse en atencion al cliente o asistentes internos sin perder adherencia a instrucciones.
- Investigacion en RL para LLM: el repositorio incluye recetas, dataset y recibos de auditoria reproducibles, lo que permite reutilizar la configuracion LUSPO-DAPO como linea base en experimentos de RLVR.

## Benchmarks y rendimiento

Resultados certificados sin restricciones a 16K frente a la base fijada, con `vllm-0.32.0` y FA4 nativo en Blackwell:

| Suite limpia independiente | N | Presupuesto | Base | LUSPO-DAPO | Delta |
|---|---:|---|---:|---:|---|
| Pool principal de capacidad (10 sets) | 2.450 | 3K-16K | 68,12% | 69,47% | +1,35 pp (p=0,0147) |
| Los 12 sets limpios independientes | 3.791 | 2K-16K | 73,28% | 74,18% | +0,90 pp (p=0,0315) |
| General Guard (IFEval-541 + MMLU-Pro-800) | 1.341 | 2.048t | 82,70% | 82,77% | +0,07 pp |
| TheoremQA-400 | 400 | 4K-8K | 58,0% | 60,8% | +2,75 pp |
| SuperGPQA-400 | 400 | 4K-8K | 52,3% | 54,5% | +2,25 pp |
| MATH-500 | 500 | 4K-8K | 92,6% | 93,8% | +1,20 pp |
| GPQA-Diamond | 198 | 16.384t | 79,3% | 80,3% | +1,01 pp |
| OlympiadBench-150 | 150 | 16.384t | 12,0% | 14,0% | +2,00 pp |
| HumanEval+ | no disponible | 3K-4K | 85,4% | 87,8% | +2,44 pp |
| MBPP+ | no disponible | 3K-4K | 82,0% | 82,3% | +0,26 pp |
| BigCodeBench-200 | 200 | 3K-4K | 48,0% | 47,5% | -0,50 pp |
| BRUMO 2025 (avg@3 / pass@3, T=0,6) | 30x3 | 16.384t | 71,1% / 80,0% | 82,2% / 90,0% | +11,11 / +10,00 pp |
| VLM zero-shot (ScienceQA-IMG 64 + MMMU-Val 60) | 124 | 1K-1,5K | 80,65% | 82,26% | +1,61 pp |

## Requisitos de hardware

- VRAM estimada: el adaptador requiere 766,88 MB adicionales sobre la base de 30B. En bf16 la base necesita del orden de 60 GB de VRAM; en cuantizacion de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: el autor entreno en 1x NVIDIA B200. Para inferencia en bf16 se recomienda A100 80GB, H100 80GB o B200; con cuantizacion agresiva podria caber en RTX 4090 (24 GB) o RTX 5090.
- Cabe en GPU de consumo: probablemente si en RTX 4090/5090 con cuantizacion de 4 bits; no confirmado.
- Despliegue: PEFT + Transformers segun el ejemplo de la model card; el autor evaluo con vLLM 0.32.0 con FA4 nativo en Blackwell. Soportado por el ecosistema llama.cpp/Ollama solo si se fusionan los pesos y se convierten a GGUF, lo que no se documenta.
- Latencia y throughput: no disponibles. Se reporta una aceleracion de 1,050x en bf16 fusionado para el adaptador de ablacion Loop-Breaker, no para el adaptador principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B (base) | 30B (nominal) | No disponible | 68,12% pool principal; 82,70% General Guard | Apache-2.0 | Hugging Face |
| Muse-Glimmer-30B LUSPO-DAPO LoRA | Adaptador r=64 sobre 30B | No disponible | 69,47% pool principal; 82,77% General Guard | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion en los datos proporcionados.

## Limitaciones y advertencias

- No alcanzo el objetivo pre-registrado de +2,00 pp en capacidad primaria, aunque la mejora de +1,35 pp es estadisticamente significativa.
- El intervalo de confianza al 95% del General Guard tiene un limite inferior de -1,04 pp (estimacion puntual +0,07 pp), por lo que no puede descartarse un deterioro leve en instrucciones generales.
- La repetibilidad greedy con FA4 nativo cambia el 4,78% de los items sobre N=1.403, lo que introduce ruido en comparaciones finas.
- En AIME 2026 a 3 semillas conserva los bucles circulares no cerrados a 16K de la base: avg@3 baja de 80,0% a 73,3%, aunque acierta el 98,5% (66/67) cuando la respuesta se cierra.
- BigCodeBench-200 empeora 0,50 pp, por lo que el rendimiento en codigo de mayor complejidad no mejora de forma uniforme.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los de la base.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de la base.
- Uso comercial: permitido por Apache-2.0, pero conviene verificar las condiciones de la base y de los datos de entrenamiento antes de produccion.
- El adaptador depende de la revision exacta de la base (`1297fd7dfeac4598948a5d15886968435c81c2b7`); usar otra revision puede romper la compatibilidad de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hazqeel/muse-glimmer-30b-luspo-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento y auditoria: https://huggingface.co/datasets/Hazqeel/muse-glimmer-30b-luspo-rlvr
- Codigo y reproduccion: https://github.com/Hazqeel09/halo/tree/work
- Writeup Space: https://huggingface.co/spaces/Hazqeel/muse-glimmer-30b-luspo-halo
- Anuncio en X: https://x.com/catqeel/status/2132362742447378863
- Paper LUSPO / DAPO: arXiv:2602.05261
- Paper PBA KL Anchoring: arXiv:2607.20543
