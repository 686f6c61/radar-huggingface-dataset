# mryouegor/RuLogic-1.4

## Resumen

RuLogic 1.4 es un modelo de lenguaje en ruso de 29,94 millones de parametros desarrollado por el usuario mryouegor, entrenado desde cero y orientado a razonamiento matematico y logico. Se trata de la cuarta generacion de la familia RuLogic, una linea de modelos pequenos (del orden de 30M de parametros) disenada para demostrar que es posible obtener capacidades de razonamiento en un modelo de menos de 60 MB en BF16 mediante tecnicas de entrenamiento por etapas con refuerzo.

El modelo emplea una arquitectura transformer con profundidad recurrente: 1 capa de preludio, 6 capas centrales repetidas 3 ciclos y 1 capa de coda, lo que da 20 capas efectivas con una anchura d_model de 512. Incorpora mecanismos como Gated Attention, Zero-Centered RMSNorm, Canan Layers con convolucion 1D de kernel 4, Value Residual y una mezcla 3:1 de RoPE y NoPE. El entrenamiento se realizo integramente en una unica GPU domestica RTX 5070 de 12 GB.

Su relevancia radica en el coste minimo de despliegue (apto para CPU, movil o entornos embebidos) y en que, pese a su tamano reducido, supera en la media de ocho benchmarks rusos a modelos mucho mayores como ruGPT2-125M (36,1% frente a 32,5%), con una mejora de 4,5 veces en GSM8K-RU respecto a la version 1.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (1 Prelude + 6 Core x 3 ciclos + 1 Coda = 20 capas efectivas), GQA 8Q/2KV, Gated Attention, RoPE/NoPE 3:1, Canan Layers Conv1d k=4 |
| Parametros totales | 29.937.697 (~29,94M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~59,9 MB), Q8 INT8 (~29,9 MB); otras no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RuLogic 1.4 usa un transformer de 20 capas efectivas construido con profundidad recurrente: una capa de preludio, seis capas centrales que se ejecutan tres veces en bucle y una capa de coda. La anchura es d_model=512 (un 33% mayor que en la version 1.3), con d_ff=1152 y atencion agrupada de 8 cabezas de consulta y 2 de clave/valor con head_dim=64. Sobre esta base se anaden Gated Attention, Zero-Centered RMSNorm, Canan Layers con convolucion 1D de kernel 4, Value Residual y una alternancia 3:1 entre RoPE y NoPE para la codificacion posicional.

El entrenamiento se organizo en cinco etapas: preentrenamiento con 900 millones de tokens usando Muon, AdamW y prediccion multi-token MTP t+2 (alcanzando val_ppl=6,15, mejor que la version 1.3 con 1,2B de tokens); SFT en modo dual; destilacion on-policy mediante RFT; DPO con 100% de precision en preferencias; y una fase final de RL con GSPO a tasas 3e-4/4e-4, Clip-Higher y Dr. GRPO. Todo el proceso se ejecuto en una RTX 5070 de 12 GB sin generacion de codigo por parte del autor (0% code).

## Capacidades

- Generacion de texto en ruso con enfasis en razonamiento logico y matematico.
- Resolucion de problemas aritmeticos y de logica (entrenado con GSM8K-RU y MERA MathLogicQA).
- Comprension lectora y respuesta a preguntas en ruso (MERA PARus, BoolQ-RU, RuWorldTree).
- Razonamiento de sentido comun en ruso (HellaSwag-RU, MERA RWSD).
- Modo de razonamiento reforzado mediante las etapas de DPO y GSPO RL.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al ruso; no se declaran otros idiomas.

## Casos de uso

- Tutoria de matematicas en ruso para niveles escolares: el modelo puede resolver problemas aritmeticos paso a paso, aprovechando su entrenamiento especifico en GSM8K-RU (11,2% de acierto, el mejor de su familia), y desplegarse en un servidor modesto o incluso en CPU.
- Clasificacion y respuesta a preguntas de comprension lectora en ruso: util en pipelines de extraccion de informacion donde se necesita un modelo ligero que quepa en memoria reducida y no requiera GPU dedicada.
- Prototipado rapido de asistentes conversacionales en ruso: al pesar menos de 60 MB en BF16 y 30 MB en INT8, permite iterar en local sin coste de infraestructura.
- Evaluacion comparativa de tecnicas de RL para modelos pequenos: el modelo sirve como referencia reproducible para investigar DPO, GSPO y destilacion on-policy en entornos de un solo GPU.
- Filtrado y moderacion de contenido en ruso en entornos con recursos limitados: su baja huella de memoria permite integrarlo en servicios embebidos o edge donde un modelo de 125M o superior no cabria.
- Educacion e investigacion en PLN ruso: como modelo from-scratch con licencia MIT, es adecuado para experimentos academicos sobre arquitecturas recurrentes en profundidad y entrenamiento con presupuesto minimo.

## Benchmarks y rendimiento

| Benchmark | ruGPT2-125M (125,2M) | RuLogic 1.2 (30,3M) | RuLogic 1.3 (30,3M) | RuLogic 1.4 (29,94M) |
|---|---:|---:|---:|---:|
| GSM8K-RU (test) | 3,8% | 3,8% | 2,5% | 11,2% |
| MERA SimpleAr | 0,0% | 1,7% | 40,8% | 30,0% |
| MERA MathLogicQA | 24,0% | 29,0% | 27,0% | 28,0% |
| MERA RuWorldTree | 27,8% | 26,1% | 26,1% | 27,8% |
| MERA PARus | 57,0% | 52,0% | 51,0% | 53,0% |
| HellaSwag-RU | 39,0% | 33,5% | 29,5% | 31,0% |
| BoolQ-RU | 63,5% | 63,5% | 63,5% | 63,5% |
| MERA RWSD | 44,6% | 44,6% | 44,6% | 44,6% |
| Media (8 tests) | 32,5% | 31,8% | 35,6% | 36,1% |

Los datos proceden de mediciones locales del autor. La media de 8 benchmarks es de 36,1%, superior a ruGPT2-125M (32,5%) pese a tener 4,2 veces menos parametros. En GSM8K-RU la mejora respecto a la version 1.3 es de 4,5 veces, aunque en SimpleAr cae de 40,8% a 30,0% respecto a 1.3.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (pesos de ~60 MB) y menos de 0,5 GB en Q8 INT8 (~30 MB), incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU consumer, incluida la RTX 5070 usada para entrenar; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en moviles o Raspberry Pi si se dispone de runtime compatible con safetensors.
- Opciones de despliegue: al ser un modelo from-scratch con arquitectura no estandar (profundidad recurrente, Gated Attention, Canan Layers), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin portar la arquitectura. El autor proporciona demo web y repositorio GitHub propios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media MERA (8 tests) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RuLogic 1.4 | 29,94M | no disponible | 36,1% | MIT | Hugging Face y demo web |
| RuLogic 1.3 | 30,3M | no disponible | 35,6% | MIT | Hugging Face |
| RuLogic 1.2 | 30,3M | no disponible | 31,8% | MIT | Hugging Face |
| ruGPT2-125M | 125,2M | no disponible | 32,5% | no disponible | Hugging Face |

RuLogic 1.4 es el mejor de la familia en la media y en GSM8K-RU, pero pierde frente a 1.3 en SimpleAr y frente a ruGPT2-125M en HellaSwag-RU y PARus. La comparativa con otros modelos rusos pequenos como ruGPT-3 Small o modelos de la familia GPT-2 rusa no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: con 29,94M de parametros y 900M de tokens de preentrenamiento, el conocimiento factual es muy limitado.
- Rendimiento bajo en tareas de sentido comun y comprension: HellaSwag-RU 31,0%, por debajo de ruGPT2-125M (39,0%).
- Capacidad multilingue practicamente nula: solo se declara ruso, y no hay evaluacion en otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que dificulta planificar usos con documentos largos.
- Arquitectura no estandar: la profundidad recurrente y las Canan Layers complican el soporte en runtimes de inferencia populares (vLLM, llama.cpp, Ollama, TGI).
- Licencia MIT permite uso comercial sin restricciones, pero el modelo no incluye clausulas de uso responsable ni filtros de seguridad documentados.
- Los benchmarks son mediciones locales del autor sin verificacion independiente; conviene reproducirlos antes de usarlos en decisiones de produccion.
- El modelo esta entrenado sin generacion de codigo (0% code), por lo que no es adecuado para tareas de programacion.

## Enlaces

- Hugging Face: https://huggingface.co/mryouegor/RuLogic-1.4
- GitHub: https://github.com/JaverHEyGG/RuLogic-30M
- Demo web: https://92-5-76-71.sslip.io
