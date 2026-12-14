# LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-math

## Resumen

El modelo `LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-math` es un ajuste fino de Qwen2.5-1.5B-Instruct realizado mediante GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR) sobre un dataset de matematicas. Lo publica el usuario LucyShashank como checkpoint derivado de su herramienta GRPO-Composer, que a su vez se apoya en la libreria verl. No es un modelo de nueva generacion ni un lanzamiento oficial de Alibaba: es un experimento de entrenamiento por refuerzo orientado a mejorar el razonamiento matematico de un modelo pequeno.

Arquitectonicamente hereda intacta la estructura de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1.777 millones de parametros (1.5B nominales) con atencion causal estandar, RoPE, GQA y ventana de contexto de 32.768 tokens. El entrenamiento no modifica la arquitectura, solo los pesos, por lo que el checkpoint se carga directamente con `AutoModelForCausalLM` o vLLM en bfloat16.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline GRPO/RLVR completo (metricas por paso incluidas en `training_metrics.csv`) y como caso de estudio de hasta donde llega el RL sobre un modelo de 1.5B en matematicas. El resultado reportado no es espectacular: la recompensa media en MATH es 0.2799 (mean@1), lo que indica que el ajuste mejora parcialmente pero no convierte al modelo en un resolutor de matematicas competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), atencion causal con RoPE y GQA |
| Parametros totales | 1.777.088.000 (1.5B nominales) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | El repo solo publica pesos en bfloat16; no se distribuyen variantes GGUF/AWQ/GPTQ oficiales. Cuantizacion posible a posteriori con herramientas externas (llama.cpp, AutoAWQ), no validada por el autor |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multitud de idiomas, pero el ajuste GRPO se ha realizado solo con datos matematicos |
| Licencia | no disponible (el modelo base Qwen2.5-1.5B-Instruct usa Apache 2.0, pero el autor no declara licencia para este derivado) |
| Formato de pesos | safetensors (bfloat16), config.json y tokenizer.json; incluye `training_metrics.csv` y `_composer_resume/` |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct sin cambios: 28 capas, atencion con 12 cabezas de consulta y 2 de clave/valor (GQA), dimension oculta de 1536, FFN con SwiGLU y tokenizer BPE de aproximadamente 151.000 entradas. No hay innovaciones arquitectonicas: el interes esta en el proceso de alineamiento.

El entrenamiento usa GRPO con recompensas verificables (RLVR) sobre el preset `math` de GRPO-Composer, orquestado con verl. Se completaron 35 de 35 pasos (epocas), con un `response_length/mean` de 755,7 tokens por respuesta y una entropia del actor de 0,232, lo que sugiere una politica ya bastante concentrada al final del entrenamiento. La `kl_loss` final es muy baja (0,0047) y el `pg_loss` practicamente nulo (1,9e-05), senales de que la actualizacion de politica se estabilizo o se saturo. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases previas de SFT o DPO; solo consta el ajuste RLVR sobre el modelo base ya instruct.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento matematico de nivel basico-intermedio, reforzado mediante RLVR (el objetivo declarado del ajuste).
- Generacion de codigo y respuesta a instrucciones generales, aunque no reforzadas especificamente en este checkpoint.
- Soporte de tool calling / function calling heredado del modelo base (Qwen2.5-Instruct lo soporta), no re-validado tras el ajuste.
- Capacidad de seguir cadenas de razonamiento paso a paso en el dominio matematico.
- Multilingueismo teorico heredado del base; el ajuste se ha hecho solo con datos de matematicas y sin control de idioma.
- No incluye vision, audio ni modo thinking explicito con etiquetas think en la model card.

## Casos de uso

- Investigacion reproducible de RLVR: el repo incluye `training_metrics.csv` con metricas paso a paso y `_composer_resume/` con estado de dataloader y scheduler, lo que permite reproducir o continuar el entrenamiento desde el punto exacto.
- Evaluacion de GRPO como tecnica: util como linea base para comparar el efecto del RL sobre un modelo de 1.5B frente a su version instruct original.
- Generacion de soluciones matematicas asistidas: puede emplearse en entornos educativos para proponer pasos intermedios en problemas de nivel escolar, siempre con verificacion humana dada la recompensa media@1 de 0.28.
- Prototipado de pipelines de razonamiento en hardware modesto: al ser un modelo de 1.5B en bfloat16, cabe en GPUs de consumo y permite iterar rapidamente sobre prompts y formatos de respuesta.
- Fine-tuning posterior: sirve como punto de partida para experimentos de RL adicionales o para SFT sobre dominios especificos, dado que los pesos son un checkpoint Hugging Face estandar.
- Servicio de inferencia ligero con vLLM o TGI: el autor indica compatibilidad con vLLM y endpoints, adecuado para demos de bajo coste y pruebas de latencia.
- Analisis de saturacion de politicas RL: los valores finales de `pg_loss` y `kl_loss` permiten estudiar cuando un entrenamiento GRPO deja de aportar senal util.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| MATH (lighteval) | reward mean@1 | 0,279879 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de validacion reportada es la recompensa media en MATH tras 35 pasos de entrenamiento.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,6 GB solo para pesos (1.777 M parametros x 2 bytes), mas activaciones y cache KV; en la practica, 6-8 GB para contexto corto y mas de 12 GB para contexto largo.
- Cuantizacion a 8 bits: unos 1,8 GB de pesos; a 4 bits: unos 0,9 GB, aunque no hay variantes oficiales publicadas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G, L4 o superiores. Cabe en GPUs de consumo con 8 GB o mas si se usa cuantizacion.
- Despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (mencionado por el autor), TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversion manual a GGUF.
- Latencia y throughput: no disponibles. Para un modelo de 1.5B en una RTX 4090 se puede esperar un throughput del orden de miles de tokens por segundo en batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO math) | 1.5B | 32.768 | RLVR sobre matematicas | no disponible | Hugging Face, 71 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1.5B | 32.768 | SFT/RL especifico de matematicas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 (aprox.) | Destilacion de razonamiento | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados para este checkpoint frente a las alternativas; la unica cifra es la recompensa MATH mean@1 de 0,2799, que no es directamente comparable con las metricas estandar de los otros modelos sin reevaluacion.

## Limitaciones y advertencias

- Rendimiento matematico modesto: la recompensa media@1 en MATH es 0,2799, insuficiente para uso autonomo en produccion sin verificacion.
- Posible saturacion del entrenamiento: `pg_loss` de 1,9e-05 y `kl_loss` de 0,0047 sugieren que la politica apenas se actualiza al final; el ajuste puede haber aportado poco mas alla de los primeros pasos.
- Licencia no declarada: el autor no especifica licencia para el derivado, lo que impide asumir automaticamente los terminos Apache 2.0 del modelo base. Antes de uso comercial hay que contactar con el autor o tratar el modelo como no licenciado.
- Idiomas no documentados: el ajuste se ha hecho solo con datos de matematicas y sin control linguistico; el comportamiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: como todo modelo de 1.5B, puede producir pasos de razonamiento plausibles pero incorrectos, especialmente en problemas de varias etapas.
- Sesgos: no se documenta ninguna evaluacion de sesgos; los hereda del modelo base y de la distribucion del dataset de matematicas.
- Sin garantias de tool calling tras el ajuste: aunque el base lo soporta, el RLVR puede haber degradado el formato de llamadas a herramientas.
- Repo de 14,2 GB: incluye estados de reanudacion (`_composer_resume/`) y metricas, lo que aumenta el coste de descarga frente a un checkpoint limpio.
- Proyecto de autor individual con 71 descargas y 0 likes: no hay mantenimiento ni soporte comunitario garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-math
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria verl (usada para el entrenamiento): https://github.com/volcengine/verl
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de DeepSeek-R1 (RLVR): https://arxiv.org/abs/2501.12948
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
