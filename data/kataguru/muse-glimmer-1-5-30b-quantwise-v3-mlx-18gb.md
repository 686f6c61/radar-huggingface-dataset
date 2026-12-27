# kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB

## Resumen

Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB es una cuantizacion de 6 bits del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario kataguru y optimizada para Apple Silicon mediante la libreria MLX. El modelo original es un transformer denso de 52 capas con arquitectura SwiGLU y vision multimodal, y esta version aplica la tecnica QuantWise v3 junto con la llamada SOMA Selective Uncensoring para reducir el peso total a 18,22 GiB sin podar ningun tensor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B parametros con vision en Macs de 24-36 GB de memoria unificada, con una degradacion de calidad medida frente a BF16 de aproximadamente el 9% en Top-1 y una reduccion del 38,3% en divergencia KL respecto a la cuantizacion RTN estandar de mlx-lm al mismo tamano. El modelo esta bajo licencia Apache 2.0 y soporta ingles, fines y otros idiomas multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso SwiGLU de 52 capas con torre de vision ViT |
| Parametros totales | 30B (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit en atencion, embedding y head; 3-bit gate/up y 4-bit down en las 52 capas MLP; vision en BF16 sin cuantizar |
| Idiomas soportados | en, fi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 6-bit empaquetado en uint32 con group_size=64) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con bloques MLP SwiGLU y una torre de vision ViT multimodal. La cuantizacion QuantWise v3 aplica GPTQ con factorizacion de Cholesky en bloques de 104 y 312 elementos, junto con una solucion en forma cerrada de ridge para el bloque SwiGLU `W_dn*`. La receta mantiene el 100% de los tensores (0% de pruning) y deja intactos los 809 tensores de vision (`vision_tower.*`, `vision_adapter.*`, `vision_projection.*`) en BF16.

El autor reporta que la cuantizacion es compatible con mlx-lm y mlx-vlm sin modificaciones, con 2.272 de 2.272 claves coincidiendo con `mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit`. La tecnica SOMA Selective Uncensoring aplica proyeccion ortogonal de Gram-Schmidt en las capas L18-L46 para eliminar rechazos excesivos y censura politica, manteniendo los limites de seguridad frente a dano severo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text.
- Razonamiento y generacion de codigo (la evaluacion incluye un corpus especifico de Code con PPL y KLD).
- Soporte multilingue, con evaluacion especifica en fines e ingles.
- Capacidades de vision completas, ya que la torre ViT permanece en BF16 sin degradacion.
- Compatibilidad con tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal en local para Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon de 24-36 GB, con la torre de vision en BF16 para mantener la calidad de percepcion visual.
- Generacion de codigo en estaciones de trabajo: la evaluacion sobre corpus de codigo muestra una Top-1 del 91,46% frente a BF16, adecuada para autocompletado y generacion asistida en entornos locales.
- Atencion al cliente multilingue: soporta fines e ingles, y la uncensoring SOMA reduce rechazos innecesarios en conversaciones sensibles manteniendo limites de seguridad.
- Analisis de documentos con imagenes: al conservar la vision en BF16, es adecuado para extraccion de informacion de capturas, diagramas y documentos escaneados.
- Prototipado de agentes conversacionales en LM Studio: la integracion directa con LM Studio (motor MLX) permite desplegar el modelo sin configuracion adicional.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para comparar QuantWise v3 frente a RTN de mlx-lm al mismo presupuesto de bytes (18,22 GiB).
- Traduccion y generacion en fines: la reduccion de KLD del 48,9% en fines respecto a RTN lo hace especialmente adecuado para tareas en ese idioma.

## Benchmarks y rendimiento

El autor publica una comparativa a identico presupuesto de 18,22 GiB frente a RTN de mlx-lm y BF16 de referencia:

| Metodo (18,22 GiB) | FI PPL | FI KLD | FI Top-1 | EN PPL | EN KLD | EN Top-1 | Code PPL | Code KLD | Code Top-1 | KLD medio 3 idiomas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial (referencia) | 3,3390 | 0,0000 | 100,00% | 2,7209 | 0,0000 | 100,00% | 2,7836 | 0,0000 | 100,00% | 0,0000 |
| RTN stock mlx-lm | 3,6692 | 0,1074 | 88,26% | 2,9758 | 0,0998 | 88,38% | 3,0373 | 0,0953 | 89,11% | 0,1008 |
| QuantWise v3 MLX + SOMA | 3,5154 | 0,0549 | 90,95% | 2,8896 | 0,0716 | 91,05% | 2,8999 | 0,0602 | 91,46% | 0,0622 |

Las mediciones se realizaron con desquantizacion exacta verificada en MLX 0.32.5 (0 NaN, 0 Inf), sobre corpus held-out de 12.288 tokens (3 x 8 x 512) con decodificacion teacher-forced y T=0.0. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 18,22 GiB de pesos, por lo que requiere al menos 24 GB de memoria unificada en Apple Silicon para inferencia comoda.
- GPU recomendadas: Apple Silicon con 24-36 GB o mas (M-series). No esta disenado para GPU NVIDIA; el autor menciona verificacion en RTX 5090 solo para el proceso de evaluacion, no para despliegue.
- Cabe en GPU consumer: si, en Macs Apple Silicon de 24 GB o superiores.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio (motor MLX) y oMLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB | 30B | no disponible | apache-2.0 | Hugging Face (MLX) | 18,22 GiB, vision BF16, SOMA |
| mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit | 30B | no disponible | apache-2.0 | Hugging Face (MLX) | Cuantizacion 4-bit estandar, ~20,3 GiB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | apache-2.0 | Hugging Face | Modelo base sin cuantizar |
| kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI | 30B | no disponible | apache-2.0 | Hugging Face | Drafter lossless para fines |

## Limitaciones y advertencias

- La uncensoring SOMA elimina rechazos excesivos y censura politica en L18-L46; aunque el autor afirma preservar limites de seguridad frente a dano severo, su comportamiento en produccion debe validarse.
- La cuantizacion introduce una degradacion medible: Top-1 del 90,95-91,46% frente a BF16, con KLD medio de 0,0622.
- El modelo esta orientado exclusivamente a Apple Silicon via MLX; no es directamente ejecutable en CUDA sin conversion.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Los datos de parametros totales provienen del nombre del modelo y no estan verificados; el autor advierte explicitamente que no se infieran tamanos de pesos ni VRAM a partir del recuento de parametros.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria independiente.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter fines: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI
- Preprint QuantWise v3: https://doi.org/10.5281/zenodo.25645040
- Preprint QuantWise v1.0.0: https://doi.org/10.5281/zenodo.25586970
