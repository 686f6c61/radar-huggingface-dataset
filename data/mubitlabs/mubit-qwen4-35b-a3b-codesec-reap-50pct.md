# MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B publicado por MubitLabs, orientado a generacion de codigo y ciberseguridad. Se trata de una variante compacta de 128 expertos por capa (frente a los 256 del modelo base) obtenida mediante una tecnica de poda de expertos (REAP) que reduce el checkpoint de 113,65 GB a 79,7 GB en BF16 sin perder exactitud en las tareas objetivo. La model card reporta una retencion del 100 % de la precision del modelo base en el agregado de codigo y seguridad (85,42 % en ambos), superando en 12,50 puntos porcentuales a una linea base generica de 128 expertos.

El modelo conserva la compatibilidad multimodal nativa del base (pipeline image-text-to-text) y se distribuye como checkpoint estandar de transformers, sin adaptadores ni ficheros de modelado personalizados, con `trust_remote_code=False`. Su interes practico reside en que reduce el coste de despliegue: aproximadamente 39,8 GB en FP8 en una GPU de 48 GB, o unos 19,4 GB de VRAM en FP8 con offload a RAM del host en GPUs de 24 GB.

No obstante, la especializacion tiene un coste claro: el rendimiento cae de forma significativa en dominios generales y cientificos (GPQA STEM al 52,08 % frente al 77,08 % del base; MMLU general al 47,92 % frente al 64,58 %). Es, por tanto, un modelo para cargas de trabajo acotadas a codigo y seguridad, no un sustituto generalista del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 128 expertos por capa en 40 capas MoE |
| Parametros totales | 39.848.023.955 (~39,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (79,7 GB); FP8 estimado (~39,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que en su version original emplea 256 expertos por capa a lo largo de 40 capas MoE. La variante publicada por MubitLabs aplica una reduccion a 128 expertos por capa (poda tipo REAP, del 50 % de expertos) y posteriormente un ajuste fino especializado en codigo y ciberseguridad. El checkpoint resultante es un modelo estandar de transformers que conserva la torre multimodal del base, por lo que mantiene el pipeline image-text-to-text ademas de la generacion de texto.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se publica una metrica de divergencia: la media de KL frente al modelo base es de 0,5020, frente a 1,0304 de la linea base generica de 128 expertos, lo que indica que la poda guiada por especializacion preserva mejor la distribucion original que una poda generica. La evaluacion se realizo en BF16 sobre una NVIDIA H200 con `trust_remote_code=False`, sobre particiones disjuntas de n=48 por dominio.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion y razonamiento sobre codigo, con especial enfasis en tareas de programacion.
- Conocimiento especializado en ciberseguridad y CTI (cyber threat intelligence).
- Compatibilidad multimodal nativa heredada del base (image-text-to-text).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Carga directa con transformers >= 5.27 sin codigo remoto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y parches en busca de vulnerabilidades, dado su ajuste especifico en seguridad y su retencion del 100 % de la precision del base en el agregado de codigo y seguridad.
- Generacion de codigo en entornos con VRAM limitada: con cuantizacion FP8 y offload a RAM del host ocupa unos 19,4 GB, lo que permite desplegarlo en GPUs de 24 GB para autocompletado y generacion en IDE.
- Triaje de alertas de seguridad: clasificacion y resumen de eventos CTI y logs, aprovechando el entrenamiento especializado en ciberseguridad y CTI reportado en la model card.
- Analisis de informes de vulnerabilidades: extraccion de indicadores y explicacion de CVE a partir de texto tecnico, con un modelo que mantiene el rendimiento del base en el dominio de seguridad.
- Servicio de inferencia dedicado en una GPU de 48 GB: el checkpoint en FP8 (~39,8 GB) cabe en una sola GPU de 48 GB, lo que simplifica el despliegue en vLLM o TGI para cargas de codigo y seguridad.
- Explicacion de conceptos de seguridad a desarrolladores: generacion de documentacion y guias sobre practicas seguras, apoyandose en la faceta conversacional del modelo.
- Procesamiento de capturas o diagramas tecnicos: al conservar la compatibilidad image-text-to-text del base, puede recibir imagenes junto con texto en tareas de analisis tecnico, aunque la model card no detalla el rendimiento multimodal especifico.

## Benchmarks y rendimiento

Evaluacion en BF16 sobre 1x NVIDIA H200, con particiones disjuntas de n=48 por dominio, segun la model card:

| Modelo | Expertos/capa | BF16 (GB) | FP8 est. (GB) | FP8 con offload (GB) | Code & Security (n=48) | GPQA STEM (n=48) | MMLU general (n=48) | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base completo) | 256 | 113,65 | 56,82 | 36,34 | 85,42 % (1,000x) | 77,08 % (1,000x) | 64,58 % (1,000x) | 0,0000 |
| Linea base generica C4 compacta (128 expertos) | 128 | 79,7 | 39,8 | 19,4 | 72,92 % (0,854x) | 56,25 % (0,730x) | 62,50 % (0,968x) | 1,0304 |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct | 128 | 79,7 | 39,8 | 19,4 | 85,42 % (1,000x) | 52,08 % (0,676x) | 47,92 % (0,742x) | 0,5020 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a las particiones propias del autor.

## Requisitos de hardware

- VRAM estimada: 79,7 GB en BF16; ~39,8 GB en FP8; ~19,4 GB en FP8 con offload a RAM del host.
- GPU recomendadas: 1x H200 (usada en la evaluacion); 1x GPU de 48 GB para FP8; GPUs de 24 GB con offload para FP8.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (p. ej. RTX 3090/4090) con cuantizacion FP8 y offload a RAM del host, segun la model card. En BF16 no cabe en GPUs de consumo.
- Opciones de despliegue: transformers >= 5.27 (probado por el autor); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/capa | Contexto | Code & Security | MMLU general | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct | ~39,8 B | 128 | no disponible | 85,42 % | 47,92 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~39,8 B | 256 | no disponible | 85,42 % | 64,58 % | Apache 2.0 | Hugging Face |
| Linea base generica C4 compacta (128 expertos) | no disponible | 128 | no disponible | 72,92 % | 62,50 % | no disponible | no disponible |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion en dominios generales: MMLU general cae al 47,92 % (frente al 64,58 % del base) y GPQA STEM al 52,08 % (frente al 77,08 %), por lo que no es adecuado como modelo generalista.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad o tasa de alucinacion; en tareas de seguridad, una salida incorrecta puede tener consecuencias graves.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equivalente al del base.
- Longitud de contexto: no disponible, lo que impide planificar cargas con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Evaluacion limitada: los benchmarks proceden de particiones de n=48 por dominio, un tamano muestral reducido que aumenta la incertidumbre de las cifras.
- Despliegue: requiere transformers >= 5.27; el soporte en otros motores de inferencia no esta confirmado.
- Popularidad baja: 386 descargas y 1 like en el momento de la consulta, lo que reduce la validacion externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
