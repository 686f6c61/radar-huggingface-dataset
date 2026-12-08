# abhinand/Qwen4-35B-A3B-RedShift-6bpw

## Resumen

Qwen4-35B-A3B-RedShift-6bpw es una cuantizacion hibrida de alta calidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario abhinand en Hugging Face. Se trata de un checkpoint de aproximadamente 6 bits por peso (bpw) disenado especificamente para GPUs con 32 GB de VRAM, un segmento donde las alternativas habituales obligan a bajar a 4 bits (con la consiguiente perdida de fidelidad) o directamente no caben. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen, con unos 34.860 millones de parametros totales y, por el nombre A3B, aproximadamente 3.000 millones de parametros activos por token.

La innovacion principal de esta release es la estrategia de particion: mantiene en BF16 sin tocar todo lo que no son los expertos enrutados (texto denso, atencion, expertos compartidos, `lm_head` y la torre de vision completa), anade el cabezal MTP especulativo en FP8 oficial, y comprime unicamente los expertos enrutados del MoE con EXL3 QTIP (`mul1`) a 5-6 bits. El resultado ocupa 26,03 GiB en GPU, dejando unos 5,8 GiB libres para contexto de 262K-512K en una unica tarjeta de 32 GB.

Es relevante ahora porque demuestra que una cuantizacion bien disenada puede superar en fidelidad de logits (KL divergence de 0,0198 frente a 0,0264) al FP8 oficial de 37 GiB, que ni siquiera cabe en 32 GB, y mantener capacidades de vision y tool calling practicamente identicas al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion densa, expertos compartidos, HyperConnection y cabezal MTP especulativo |
| Parametros totales | 34.856.643.219 (~34,86B) |
| Parametros activos | ~3B (por el sufijo A3B del modelo base) |
| Longitud de contexto | 262K-512K en una GPU de 32 GB (segun VRAM libre); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Hibrida: BF16 (texto denso, atencion, expertos compartidos, `lm_head`, vision), FP8 oficial (MTP y PLE offloaded), EXL3 QTIP `mul1` K=5/K=6 (expertos enrutados); ~6,15 bpw global en GPU, 5,09 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards `model-00001..00006` en GPU y `ple-00001..00011` offloaded) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que procesa entradas de imagen y texto. La variante RedShift no reentrena el modelo: es una cuantizacion post-entrenamiento que reorganiza la precision de cada componente. Los expertos enrutados (114 proyecciones `gate`/`up` con K=5 y 6 proyecciones `down_proj` con K=6 en las capas L22, L23, L26, L31, L38 y L39) se comprimen con EXL3 QTIP en formato trellis `mul1`, mientras que el resto de pesos permanece en BF16.

La particion resultante es: 6,09 GiB en BF16 (texto denso, atencion, expertos compartidos, `lm_head` y torre de vision), 0,85 GiB en FP8 oficial para el cabezal MTP especulativo, 17,95 GiB en EXL3 K=5 y 1,13 GiB en EXL3 K=6 para expertos enrutados, totalizando 26,03 GiB en GPU. Ademas, la tabla PLE (19,07 GiB) se descarga a disco en FP8. La calibracion se realizo sobre cinco dominios para preservar la fidelidad de logits, y el autor reporta que la decodificacion especulativa MTP mantiene una tasa de aceptacion `k=1` del 92,8% frente al 93,5% del BF16.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo thinking (etiquetas think) heredado del modelo base.
- Generacion de codigo: HumanEval 93,9% y MBPP 87,0% en esta cuantizacion.
- Razonamiento matematico: MATH-500 80,0% y AIME 80,0% en modo greedy.
- Vision: procesamiento image-text-to-text con DocVQA ANLS 97,50% y ChartQA 74,0%.
- Tool calling / function calling: BFCL v3 85,0%, con soporte de llamadas a funciones multi-turno.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el cabezal MTP especulativo para acelerar la decodificacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada (MTP `k=1` con 92,8% de aceptacion).

## Casos de uso

- Asistente de codigo en produccion: con 93,9% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y autocompletado en IDE, cabiendo en una sola RTX 5090 o similar de 32 GB.
- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones multi-turno con capturas de pantalla o documentos adjuntos, aprovechando la ventana de 262K-512K tokens para historiales largos.
- Analisis de documentos y facturas: con DocVQA ANLS de 97,50% identico al BF16, es adecuado para extraccion de campos en documentos escaneados en entornos con GPUs de 32 GB.
- Agente autonomo con herramientas: BFCL v3 de 85,0% permite construir agentes que encadenan busquedas, llamadas a API y ejecucion de codigo en un unico nodo de 32 GB.
- Razonamiento matematico y cientifico asistido: MATH-500 80,0% y GPQA Diamond 74,2% lo hacen util para tutoria o generacion de problemas en dominios STEM.
- Despliegue en estaciones de trabajo RDNA4 o Blackwell: los tags `rdna4`, `blackwell` y `sm_120` indican soporte para GPUs AMD RDNA4 y NVIDIA Blackwell, permitiendo inferencia local en hardware de consumo profesional.
- Analisis de graficos y tablas: ChartQA 74,0% habilita la lectura de dashboards e informes visuales en herramientas de business intelligence.

## Benchmarks y rendimiento

| Benchmark | BF16 (ref.) | RedShift-6bpw | EXL3 5.13bpw | Official FP8 |
|---|---:|---:|---:|---:|
| VRAM en GPU | ~70 GiB | 26,0 GiB | 20,7 GiB | 37,0 GiB |
| MTP `k=1` aceptacion | 93,5% | 92,8% | — | 92,8% |
| HumanEval / `+` | 92,7 / 87,2% | 93,9 / 85,4% | 95,7 / 89,0% | 92,7 / 88,4% |
| MBPP / `+` | 89,5 / 75,9% | 87,0 / 74,4% | 90,0 / 76,4% | 88,0 / 75,4% |
| MATH-500 | 77,0% | 80,0% | 76,5% | 79,5% |
| GPQA Diamond | 75,3% | 74,2% | 74,7% | 79,3% |
| AIME (greedy / 4-seed) | 76,7 / 75,8% | 80,0 / 72,9% | 78,3 / 77,9% | 78,3% / — |
| BFCL v3 (tool calling) | 84,5% | 85,0% | 81,5% | — |
| ChartQA (vision) | 72,0% | 74,0% | 71,0% | — |
| DocVQA ANLS (vision) | 97,50% | 97,50% | 95,89% | 97,21% |

Fidelidad de logits (KL divergence frente a BF16 sobre 16.378 tokens):

| Checkpoint | Tamano GPU | Cabe en 32 GB | KLD media (IC 95%) | Top-1 |
|---|---:|:---:|---|---:|
| RedShift-6bpw | 26,0 GiB | Si | 0,0198 (0,0174-0,0224) | 95,2% |
| EXL3 5.13bpw (turboderp) | 20,7 GiB | Si | 0,0230 (0,0203-0,0261) | 94,7% |
| Unsloth UD-Q6_K_XL | ~33 GiB | No | 0,0237 (0,0207-0,0272) | 94,9% |
| Official FP8 (W8A8) | 37,0 GiB | No | 0,0264 (0,0231-0,0300) | 94,5% |
| Unsloth UD-Q4_K_XL | ~24 GiB | Si | 0,0308 (0,0272-0,0349) | 93,9% |
| RadixArk NVFP4 | 23,8 GiB | Si | 0,0387 (0,0347-0,0429) | 93,4% |

## Requisitos de hardware

- VRAM en GPU: 26,03 GiB para todos los pesos en GPU, mas 19,07 GiB adicionales en disco para la tabla PLE en FP8. Se recomienda una GPU de 32 GB para dejar ~5,8 GiB libres de contexto.
- GPU recomendadas: NVIDIA RTX 5090 / RTX PRO de 32 GB (Blackwell, `sm_120`), AMD RDNA4 de 32 GB; tambien funciona en A100 40 GB, H100 y GPUs de mayor capacidad.
- Cabe en GPU de consumo: si, en tarjetas de 32 GB (por ejemplo RTX 5090). No cabe en GPUs de 24 GB sin reducir contexto o hacer offload adicional.
- Opciones de despliegue: vLLM (soportado explicitamente en los tags), backend EXL3; llama.cpp/Ollama no estan indicados para este formato EXL3.
- Latencia y throughput: no disponibles de forma absoluta; la tasa de aceptacion MTP `k=1` del 92,8% implica aceleracion de decodificacion especulativa cercana a la del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | VRAM GPU | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| RedShift-6bpw | 34,86B (MoE ~3B activos) | 262K-512K en 32 GB | 0,0198 | 26,0 GiB | apache-2.0 | Hugging Face |
| EXL3 5.13bpw | 34,86B (MoE) | limitado por VRAM | 0,0230 | 20,7 GiB | apache-2.0 | Hugging Face |
| Official FP8 | 34,86B (MoE) | no cabe en 32 GB | 0,0264 | 37,0 GiB | apache-2.0 | Hugging Face |
| Unsloth UD-Q6_K_XL | 34,86B (MoE) | no cabe en 32 GB | 0,0237 | ~33 GiB | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion independiente no oficial; el autor advierte que podria haber errores en pesos, evaluaciones o layout, y pide abrir issues si se detectan.
- La tabla PLE requiere 19,07 GiB en disco y offload, lo que anade latencia y dependencia de almacenamiento rapido.
- La ventana de contexto efectiva depende de la VRAM libre: con 5,8 GiB libres se alcanzan 262K-512K tokens, pero contextos mayores requeriran GPUs de mas capacidad.
- AIME avg@4 cae 2,92 pp frente a BF16 (72,9% vs 75,8%), dentro del intervalo de confianza pero detectable en tareas de razonamiento estocastico.
- ChartQA baja 1,00 pp en auditoria pareada frente a BF16.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de produccion.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.
- El formato EXL3 requiere backend especifico (vLLM con soporte EXL3); no es compatible con llama.cpp ni Ollama de forma directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluacion: `EVAL_REPORT.md` en el repositorio del modelo
- Grafico Pareto VRAM vs KL divergence: `assets/qwen4-redshift-6bpw-pareto-dark.png`
- Grafico de KL por dominio: `assets/qwen4-redshift-6bpw-domains-dark.png`
