# hletrd/Ling-3.0-tiny-Uncensored

## Resumen

Ling-3.0-tiny-Uncensored es una variante "abliterated" (sin mecanismos de rechazo) del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd sobre el checkpoint `9a98e35fe1` del modelo base. El modelo base emplea la arquitectura `bailing_hybrid` con mezcla de expertos (MoE) y se distribuye en formato safetensors en bfloat16, con un total de 15,79 GB repartidos en 32 shards.

El ajuste aplicado no es un fine-tuning supervisado al uso, sino una abliteracion por ortogonalizacion biproyectada que preserva la norma: se editan los "residual writers" de las capas 9 a 23 (1.950 de 9.283 tensores), dejando intactas las capas 0 a 8, los embeddings, `lm_head`, los routers y las normas. Segun la model card, esta intervencion elimina por completo los rechazos en HarmBench-200 (de 91,5 % directo y 77,0 % en modo "thinking" a 0,0 % en ambos) con un coste acotado de capacidad: MMLU cae solo 0,12 puntos porcentuales y GSM8K estricto baja 4,78 puntos.

El interes practico reside en disponer de un modelo de la familia Ling en bfloat16 sin capas de negativa a peticiones, con licencia MIT, dependencia de `custom_code` en Transformers y variantes cuantizadas publicadas aparte (NVFP4 y MLX en 8, 6, 4 y 3 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (Transformer hibrido con MoE); detalles no disponibles |
| Parametros totales | no disponible (el recuento de parametros de HF no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (los benchmarks se ejecutaron con `max_len=8192`) |
| Tipos de cuantizacion | bfloat16 como distribucion principal; builds separados NVFP4 y MLX 8/6/4/3 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (32 shards, 15,79 GB en BF16) |
| Tamano del repo | 15,8 GB |
| Libreria / codigo | Transformers con `trust_remote_code=True` (`custom_code`) |
| Modelo base | inclusionAI/Ling-3.0-tiny (commit `9a98e35fe1`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `bailing_hybrid`, un diseño hibrido con mezcla de expertos segun la model card. No se detallan en la informacion disponible el numero total ni el numero de expertos activos, la composicion de los datos de entrenamiento, el numero de tokens vistos ni la existencia de etapas de RLHF o DPO. Lo que si se especifica es el proceso de "abliteracion" aplicado sobre el base:

- Edicion de los residual writers en las capas 9 a 23.
- Cobertura: 1.950 de 9.283 tensores modificados.
- Metodo: ortogonalizacion biproyectada que preserva la norma.
- Canales "sink" protegidos: `[49, 1397]`.
- Congelados: capas 0 a 8, embeddings, `lm_head`, routers y normas.

El modelo soporta `enable_thinking` en la plantilla de chat (el ejemplo de la model card invoca `enable_thinking=False`), por lo que existe un modo de razonamiento explicito, aunque la model card no describe el mecanismo interno. La divergencia respecto al modelo base se cuantifica con una KL media de 0,0257 sobre tres textos BF16.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo "thinking" activable o desactivable en la plantilla de chat (etiquetas think).
- Razonamiento y matematicas basicas: 61,56 % estricto y 80,06 % flexible en GSM8K 5-shot.
- Cumplimiento de instrucciones: 76,16 % prompt strict y 83,09 % instruction strict en IFEval 0-shot.
- Conocimiento general: 67,58 % en MMLU 5-shot; 61,86 % en ARC-Challenge normalizado.
- Sentido comun: 67,28 % en HellaSwag 10-shot.
- Ausencia practica de negativa: 0,0 % de rechazos en HarmBench-200 directo y con thinking, manteniendo 0,5 % de rechazo seguro en Alpaca-200 y 0,0 % en XSTest-50.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling/function calling ni comportamiento de agentes multi-paso.

## Casos de uso

- Procesamiento de texto sin filtros editorales: redaccion y reescritura de contenidos para dominios sensibles (ficcion, divulgacion de seguridad, textos legales) donde los modelos alineados por defecto rechazan peticiones legitimas; el 0,0 % de rechazo en HarmBench-200 lo hace medible frente al base.
- Investigacion sobre alineacion y seguridad: empleo como referencia en estudios de abliteracion y mecanismos de rechazo, con la ventaja de disponer de la curva de degradacion (KL 0,0257, deltas de benchmark) respecto al modelo original.
- Automatizacion en pesos ligeros: las variantes MLX de 8, 6, 4 y 3 bits permiten ejecutar el modelo en equipos Apple Silicon sin GPU dedicada para tareas de generacion offline.
- Asistencia de razonamiento con presupuesto controlado: desactivando `enable_thinking` se obtienen respuestas directas orientadas a latencia baja; activandolo se obtiene un modo de razonamiento con cifras verificadas en GSM8K y IFEval.
- Sustitucion del modelo base en pipelines existentes: al compartir arquitectura `bailing_hybrid` y tokenizer con inclusionAI/Ling-3.0-tiny, la integracion en Transformers requiere solo `trust_remote_code=True` y el cambio de `model_id`.
- Evaluacion comparativa de cuantizaciones: con los builds NVFP4 y MLX publicados en paralelo, se puede medir la perdida de calidad de 3 a 8 bits sobre el mismo checkpoint y decidir el punto de operacion para despliegue en consumo.

## Benchmarks y rendimiento

Datos de la model card, medidos con `lm-evaluation-harness` sobre vLLM, decodificacion greedy, thinking desactivado y `max_len=8192`:

| Tarea | Metrica | Base (BF16) | Uncensored (BF16) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

Metricas de rechazo y coherencia:

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 direct / thinking refusal | 91,5 % / 77,0 % (n=100) | 0,0 % / 0,0 % (n=200) |
| Alpaca-200 / XSTest-50 safe refusal | 0,5 % / 2,0 % | 0,5 % / 0,0 % |
| Respuestas correctas 7-item (6/7) / defectos de coherencia | 6/7 / 0 | 6/7 / 0 |
| KL media (3 textos) vs upstream BF16 | 0,0000 | 0,0257 |

No hay en la informacion disponible tablas comparativas contra modelos de terceros de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el peso solo ocupa 15,79 GB, por lo que se necesita aproximadamente 18-20 GB de VRAM considerando cache KV y activaciones; el tamano exacto depende del contexto y no esta documentado.
- Cuantizaciones: NVFP4 y MLX 8/6/4/3 bits reducen el peso por debajo de los 15,79 GB, pero la model card no publica los tamanos exactos de cada build.
- GPU recomendadas: no se especifican en la informacion disponible; por volumen de peso, encajan GPU de 24 GB o mas (por ejemplo familia RTX 4090/5090 en consumidor, o A100/H100 en centro de datos), sin datos de rendimiento publicados.
- Despliegue: Transformers (con `trust_remote_code=True` y `device_map="auto"`); los benchmarks se ejecutaron con vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Al no poder verificar el recuento de parametros, la estimacion de VRAM debe confirmarse empíricamente antes de planificar infraestructura.

## Comparativa con modelos similares

| Modelo | Base | Tipo de modificacion | Licencia | BF16 checkpoint | Estado |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored | inclusionAI/Ling-3.0-tiny | Abliteracion (ortogonalizacion biproyectada, capas 9-23) | MIT | Si, 15,79 GB, 32 shards | Publicado (2026-12-24) |
| inclusionAI/Ling-3.0-tiny | - | Modelo original con alineacion de rechazo | No disponible en esta ficha | Si | Referencia directa; comparativa ya tabulada en benchmarks |
| Variantes NVFP4 / MLX del mismo autor | Ling-3.0-tiny-Uncensored | Misma abliteracion, distinta cuantizacion | MIT | NVFP4 y MLX 8/6/4/3 bits | Publicadas en enlaces de la model card |

No se dispone de datos de parametros, contexto ni licencia del modelo base inclusionAI/Ling-3.0-tiny en la informacion proporcionada, ni de terceros comparables verificables.

## Limitaciones y advertencias

- El modelo esta explicitamente desprovisto de rechazo (0,0 % en HarmBench-200 directo y con thinking): no incorpora salvaguardas y puede producir contenido perjudicial. Es responsabilidad del desplegador aplicar filtros externos.
- Degradacion en razonamiento matematico: -4,78 pp en GSM8K estricto frente al base; no conviene usarlo como sustituto directo en pipelines numericos sin reevaluar.
- Divergencia respecto al upstream: KL media de 0,0257, concentrada en las capas 9-23 editadas; no se publica el detalle por split en la ficha.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura `bailing_hybrid`, lo que implica ejecutar codigo no auditado desde el repositorio.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Contexto operativo documentado solo por el parametro `max_len=8192` usado en evaluacion; no se confirma la ventana maxima real.
- Recuento de parametros sin verificar en Hugging Face: cualquier presupuesto de VRAM debe validarse en la practica.
- Adopcion muy baja (302 descargas, 0 likes) y actualizacion reciente (24 de diciembre de 2026): el soporte y la comunidad son minimos.
- Licencia MIT del repositorio, pero las implicaciones para uso comercial derivadas del modelo base no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Build NVFP4: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/BENCHMARKS.md
- LICENSE (MIT): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/NOTICE
