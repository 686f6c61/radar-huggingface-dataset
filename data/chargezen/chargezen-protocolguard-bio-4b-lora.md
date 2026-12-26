# Chargezen/Chargezen-ProtocolGuard-Bio-4B-LoRA

## Resumen

Chargezen-ProtocolGuard-Bio-4B-LoRA es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Chargezen y orientado a la revision de protocolos de laboratorio humedo, comprobacion de diluciones volumetricas y preparacion de auditorias cGMP previas a inspecciones de la FDA. El problema que aborda es concreto: los modelos generalistas de 4B aprueban con frecuencia errores de dilucion de stock de 10x entre mM y uM, o confunden campos ausentes recuperables (como un numero de catalogo) con desviaciones de lote que exigen retencion en un Formulario 483. El adaptador se entrena con senales deterministicas de dilucion en unidades SI y de trazabilidad regulatoria.

El modelo tiene 4B parametros heredados del base, con un adaptador LoRA de rango 24 y alpha 48 (5,70 MB en safetensors) aplicado sobre las dos ultimas capas. La mejora reportada por el autor es sustancial: la precision exacta multi-campo en QA sobre protocolos held-out pasa del 31,67% (Qwen3.5-4B sin adaptar con prompt crudo) al 98,33% cuando se combina el adaptador con un hook deterministico de hechos computados. Es relevante ahora porque permite mantener protocolos de ensayo propietarios 100% en local, sin salida de datos a la nube, y con paridad verificada entre PyTorch/PEFT y pesos MLX para Apple Silicon.

La ficha se publica el 26 de diciembre de 2026, con 0 descargas y 0 likes en Hugging Face, licencia Apache 2.0 y tamano de repositorio de 0,0 GB (solo contiene los pesos del adaptador, no el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer decoder-only del base) |
| Parametros totales | 4B en el modelo base; adaptador LoRA rango 24, alpha 48 (5,70 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible en el adaptador; existe sibling GGUF y sibling MLX-4bit publicados por el mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT); carpeta mlx/ con pesos equivalentes verificados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rank 24, alpha 48) aplicado sobre dos capas superiores de Qwen/Qwen3.5-4B. El entrenamiento se realizo sobre el dataset Chargezen/AssayProtocolBench-2027 durante 140 iteraciones en un Apple M5 Pro, con un tiempo de 11,12 minutos y un pico de 27,84 GB de RAM Metal. El objetivo de entrenamiento combina la generacion de cuatro campos estructurados por protocolo: protocol_class, qa_verdict, dilution_math_valid y missing_or_faulty_fields. La perdida de validacion paso de 0,998041 a 0,027255.

La innovacion tecnica destacable no es la arquitectura en si, sino el acoplamiento con un hook deterministico de calculo C1 * V1 == C2 * V2 y de trazabilidad regulatoria, que inyecta en el prompt un bloque [COMPUTED_WETLAB_PROTOCOL_FACTS]. El propio autor demuestra en la ablacion de tres brazos que el hook aporta +33,33 puntos sobre el base sin adaptar, y que el LoRA encima del hook aporta otros +33,33 puntos. La paridad entre los pesos PEFT en bfloat16 y los pesos MLX se verifico en deltas lineales de 0,00e+00 (por debajo del umbral de 1e-5). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion de protocolos de laboratorio en campos estructurados (protocol_class, qa_verdict, dilution_math_valid, missing_or_faulty_fields).
- Deteccion de errores de dilucion de stock entre mM y uM mediante el hook deterministico C1 * V1 == C2 * V2.
- Distincion entre carencias recuperables de documentacion (numeros de catalogo ausentes) y desviaciones de lote de nivel retencion en Formularios 483 de la FDA.
- Deteccion de disenos experimentales debiles: controles de vehiculo omitidos, replicas unicas n=1 con unidades SI validas.
- Razonamiento contextual sobre recalls de openFDA (particulas, impurezas) sin acronimo literal "OOS".
- Salida conforme a JSON schema verificada al 100% en el brazo con adaptador.
- Generacion de texto en ingles (unico idioma declarado).
- No se declara soporte de tool calling generico, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Revision pre-ejecucion de protocolos en I+D biotecnologica: antes de lanzar un ensayo, el modelo evalua el protocolo junto con el hook de calculo SI y marca errores de dilucion de stock, campos ausentes y controles omitidos. El hook evita que el modelo tenga que hacer aritmetica de unidades y el LoRA aporta el juicio de clasificacion.
- Auditoria interna previa a inspecciones FDA 483: el modelo clasifica los hallazgos del protocolo en categorias de retencion o de subsanacion documental, lo que permite a los equipos de QA priorizar antes de una inspeccion. El criterio gmp y fda-483 aparece explicitamente en los tags del autor.
- Analisis de recalls de openFDA: el modelo identifica Incidentes de particulas o impurezas aunque la documentacion no use el acronimo "OOS", combinando razonamiento contextual con el hook de hechos computados.
- Revision de diseno experimental en fase de escritura: detecta disenos con n=1 donde las unidades SI son validas pero la replicacion es insuficiente, o ausencia de control de vehiculo en protocolos de vehiculo.
- Procesamiento local sin egreso de datos: al ser un adaptador ejecutable en Mac con MLX y en PyTorch/PEFT, los protocolos propietarios no salen del dispositivo, lo que es adecuado para entornos farmaceuticos con restricciones de confidencialidad.
- Prediccion estructurada para pipelines de QA automatizados: la salida JSON schema con cuatro campos permite integrar el modelo en un flujo CI/CD de validacion documental, aunque el autor advierte que no sustituye la firma de QA/RA bajo 21 CFR Part 211.
- Deteccion de deriva de ensayos: el autor publica el modelo relacionado Chargezen-AssayDrift-10M-ONNX, sugerente de un flujo de control de deriva, aunque el uso concreto de este adaptador en ese escenario no se describe en la ficha.

## Benchmarks y rendimiento

Ablacion de tres brazos sobre 60 protocolos held-out disjuntos en pmid y recall_number, greedy (temp = 0.0):

| Brazo de evaluacion | JSON schema valido | Precision exacta multi-campo QA | Lift paired vs Arm C (IC 95% bootstrap) | McNemar exacto (dos colas) |
|---|---:|---:|---:|---:|
| Arm A: Qwen/Qwen3.5-4B sin adaptar (prompt crudo) | 96,67% | 31,67% | +66,67% ([+53,33%, +78,33%]) | 1,819e-12 |
| Arm B: Qwen/Qwen3.5-4B sin adaptar + hook de hechos computados | 100,00% | 65,00% | +33,33% ([+21,67%, +45,00%]) | 1,907e-06 |
| Arm C: ProtocolGuard-Bio-4B-LoRA + hook de hechos computados | 100,00% | 98,33% | Referencia (val loss 0,998041 -> 0,027255) | — |

No se han publicado en la informacion disponible resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); el autor solo reporta el benchmark propio AssayProtocolBench-2027 y la ablacion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: no disponible en la ficha; el adaptador ocupa 5,70 MB y el modelo base de 4B requiere aproximadamente 8-9 GB en bfloat16, pero no se especifica en la informacion disponible.
- GPU recomendadas: no se listan GPU CUDA concretas en la ficha; el unico hardware reportado es Apple M5 Pro con 27,84 GB de pico de RAM Metal durante el entrenamiento.
- Cabe en Apple Silicon: si, con pesos MLX verificados; el pico de RAM durante entrenamiento fue de 27,84 GB Metal.
- Cabe en GPU consumer CUDA: no disponible la confirmacion en la ficha, aunque un 4B en bfloat16 suele caber en GPUs de 12-16 GB, dato no reportado por el autor.
- Opciones de despliegue: PyTorch/PEFT (transformers + peft), Apple mlx_lm, y siblings publicados GGUF (Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF) y MLX-4bit (Chargezen/Chargezen-ProtocolGuard-Bio-4B-MLX-4bit).
- Latencia y throughput estimados: no disponibles; solo se reporta tiempo de entrenamiento (11,12 min para 140 iteraciones en M5 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtocolGuard-Bio-4B-LoRA + hook | 4B (base) + LoRA r24 | No disponible | 98,33% QA multi-campo exacto | Apache 2.0 | HF, PEFT, MLX, GGUF |
| Qwen/Qwen3.5-4B (base, prompt crudo) | 4B | No disponible | 31,67% QA multi-campo exacto | No disponible | HF |
| Qwen/Qwen3.5-4B + hook sin adaptar | 4B | No disponible | 65,00% QA multi-campo exacto | No disponible | HF |

No se dispone de otros modelos comparables de la misma categoria (auditoria de protocolos de laboratorio con QA regulatoria) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el unico idioma soportado es ingles, lo que limita su uso con protocolos en castellano.
- Riesgo de alucinacion: no se reporta explicitamente, pero la arquitectura base es un modelo generativo de 4B y el propio autor recomienda acompanarlo del hook deterministico de hechos computados para tareas criticas.
- Limitaciones de contexto: no se especifica la longitud de contexto del base Qwen3.5-4B; protocolos muy extensos pueden no entrar en ventana.
- Restricciones de licencia: Apache 2.0 sin restricciones comerciales declaradas; el modelo base Qwen3.5-4B tiene su propia licencia, no detallada en la ficha.
- Aviso regulatorio explicito del autor: el modelo no sustituye la firma cualificada de QA/RA para liberacion de lote bajo 21 CFR Part 211 ni ICH Q2/Q7.
- El modelo esta disenado como soporte de decisiones, no como autoridad final en revision de preparacion de ensayos ni en evaluacion volumetrica.
- El tamano de repositorio de 0,0 GB descrito en los metadatos es consistente con un adaptador de 5,70 MB, pero el autor declara 5,70 MB en el cuerpo de la ficha; hay ligera discrepancia entre el metadato de "0.0 GB" y el tamano real.
- Estado del repositorio: creado y actualizado el mismo dia (26/12/2026), 0 descargas y 0 likes; puede tratarse de una publicacion recien liberada sin validacion comunitaria todavia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-LoRA
- Sibling MLX-4bit: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-MLX-4bit
- Sibling GGUF: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF
- Modelo relacionado AssayDrift: https://huggingface.co/Chargezen/Chargezen-AssayDrift-10M-ONNX
- Walkthrough de ingenieria: https://chargezen.com/blog/wet-lab-protocol-reproducibility-fda-483-macbook-mlx
- Workspace de I+D de Chargezen: https://chargezen.com/one
