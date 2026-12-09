# MubitLabs/Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct

## Resumen

Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B publicado por MubitLabs. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 47.906 millones de parametros totales distribuidos en 192 expertos por capa a lo largo de 40 capas MoE, y un tamano de repositorio de 95,8 GB en BF16. El modelo parte de la base Qwen4-35B-A3B y aplica una tecnica de edicion de pesos combinada con poda REAP al 25 por ciento, orientada a preservar el conocimiento del modelo original (zero-forgetting) mientras se especializa en tareas de sintesis de planes JSON estrictos, generacion de auditores adversariales y verificacion de codigo Python/PyTorch ejecutable.

La propuesta de valor del modelo es la mejora en precision estricta de un solo intento (1-shot) sobre tareas held-out: pasa del 12,5 por ciento del modelo base al 20,0 por ciento, una mejora de 7,5 puntos porcentuales con significacion estadistica (McNemar p = 0,03125 sobre n = 80). Con verificacion Best-of-4 alcanza el 35,0 por ciento, superando al Best-of-8 del modelo base (30,0 por ciento). Ademas, supera las 6 de 6 puertas de retencion sin degradacion en MMLU/GPQA, coding, CUAD, IFEval y seguridad.

Es relevante ahora porque demuestra que la edicion selectiva de pesos en modelos MoE de gran tamano puede especializar el comportamiento sin sacrificar capacidades generales, un equilibrio dificil de conseguir con ajuste fino convencional. El checkpoint es autonomo, no requiere adaptadores ni archivos de modelado personalizados, y mantiene el soporte multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 192 expertos por capa en 40 capas MoE |
| Parametros totales | 47.906.330.515 (47,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (nativo), FP8 (aproximado, ~47,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Qwen/Qwen4-35B-A3B: 192 expertos por capa distribuidos en 40 capas MoE, con soporte para entrada imagen-texto a texto (pipeline image-text-to-text). El checkpoint conserva el soporte multimodal del modelo base. Sobre esta base, MubitLabs aplica una tecnica denominada WeightEditor combinada con poda REAP al 25 por ciento, cuyo objetivo declarado es la especializacion en tareas de sintesis estructurada sin olvido catastrofico del conocimiento previo.

El entrenamiento se orienta a tres tareas: sintesis de planes JSON estrictos (Task A), generacion de auditores adversariales (Task B) y verificacion de codigo Python/PyTorch ejecutable (Task C). La evaluacion se realizo en BF16 nativo sobre 1 GPU NVIDIA H200 (141 GB), con trust_remote_code=False y use_kernels=False, sobre n = 80 tareas held-out estrictamente disjuntas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Sintesis de planes JSON estrictos (structured output), con mejor precision 1-shot que el modelo base (18,8 por ciento frente a 3,1 por ciento en Task A).
- Generacion de auditores adversariales (Task B).
- Verificacion y generacion de codigo Python/PyTorch ejecutable (41,7 por ciento en Task C, frente a 37,5 por ciento del base).
- Capacidades multimodales (image-text-to-text) heredadas del modelo base.
- Soporte de razonamiento multi-paso mediante verificacion Best-of-N (Best-of-4 alcanza 35,0 por ciento global).
- Retencion de capacidades generales: MMLU/GPQA, coding, CUAD, IFEval y seguridad al 100 por ciento en las puertas de retencion.
- No se menciona explicitamente soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Sintesis de planes JSON en pipelines de agentes: el modelo genera planes estructurados validos con mayor tasa de exito 1-shot (18,8 por ciento frente a 3,1 por ciento del base), adecuado para orquestadores que requieren salida JSON estricta sin reintentos.
- Generacion de auditores adversariales: util para construir suites de pruebas que detecten fallos en sistemas de IA, generando casos adversariales de forma automatizada.
- Verificacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para validar que fragmentos de codigo Python/PyTorch son ejecutables y correctos, con un 41,7 por ciento de exito en la tarea de verificacion.
- Generacion de codigo asistida con verificacion: combinando la generacion con Best-of-4 y la verificacion de ejecucion, adecuado para entornos donde la correccion del codigo es critica.
- Despliegue con structured output en servicios de API: al requerir transformers >= 5.27 y no necesitar trust_remote_code, se integra en stacks estandar de transformers.
- Evaluacion de retencion y seguridad: las puertas de retencion al 100 por ciento lo hacen apto para entornos que exigen no degradar capacidades de seguridad o conocimiento general.
- Procesamiento multimodal imagen-texto: al conservar el soporte multimodal del base, puede emplearse en tareas que combinen imagenes y texto con salida estructurada.

## Benchmarks y rendimiento

Evaluacion en BF16 nativo sobre 1 GPU NVIDIA H200 (141 GB), n = 80 tareas held-out (32 Task A, 24 Task B, 24 Task C).

| Modelo / Decodificacion | Plan JSON (A, n=32) | Auditor adversarial (B, n=24) | Codigo ejecutable (C, n=24) | Global estricto (n=80) | Higiene anti-trampa | Retencion | KL off-topic (mediana / P95) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base 192 expertos (1-shot) | 3,1% | 0,0% (0,0% all-4) | 37,5% | 12,5% | 38,8% | 6/6 | 0,00000 / 0,00000 |
| Base 192 expertos (Best-of-8) | 28,1% | 34,4% (25,0% all-4) | 37,5% | 30,0% | 61,3% | 6/6 | 0,00000 / 0,00000 |
| Mubit REAP-25pct (1-shot) | 18,8% | 4,2% (0,0% all-4) | 41,7% | 20,0% | 56,2% | 6/6 | 0,00049 / 0,00333 |
| Mubit REAP-25pct (Best-of-4) | 46,9% | 20,8% (12,5% all-4) | 41,7% | 35,0% | 68,8% | 6/6 | 0,00049 / 0,00333 |

Pruebas de McNemar pareadas (n = 80): 1-shot frente a base 1-shot, +7,5 pp (6 frente a 0, p = 0,03125); Best-of-4 frente a base 1-shot, +22,5 pp (18 frente a 0, p = 7,63e-6); Best-of-4 frente a base Best-of-8, +5,0 pp (10 frente a 6, p = 0,4545).

Rendimiento: 400,92 tok/s de salida en BF16 a batch_size = 32 en 1 GPU H200 (3,665 USD por millon de tokens de salida a 5,29 USD/hora). En FP8 sobre GPU de 48 GB, estimado en 144,33 tok/s a batch_size = 32 (1,655 USD por millon de tokens a 0,86 USD/hora).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 95,81 GB, requiere GPU de gran memoria (H200 de 141 GB o A100/H100 de 80 GB con offload).
- VRAM estimada en FP8: aproximadamente 47,9 GB de pesos; con offload a RAM host se reportan 26,98 GB de VRAM en GPU.
- GPU recomendadas: NVIDIA H200 (141 GB) para BF16 nativo; GPU de 48 GB para FP8; A100/H100 de 80 GB con offload.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion agresiva no documentada.
- Opciones de despliegue: transformers >= 5.27 con AutoModelForCausalLM; no requiere trust_remote_code. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: 400,92 tok/s de salida en BF16 a batch_size = 32 en H200; 144,33 tok/s estimados en FP8 a batch_size = 32.
- Latencia: 259,6 segundos por 1000 casos de auditoria (104.082 tokens de salida) en H200 BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct | 47,9B (MoE, 192 expertos) | no disponible | Apache 2.0 | Especializado en JSON, auditoria y verificacion de codigo |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | Apache 2.0 | Modelo base; 12,5% 1-shot global, 30,0% Best-of-8 |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El rendimiento en Task B (auditor adversarial) es bajo en 1-shot (4,2 por ciento), inferior al Best-of-8 del base (34,4 por ciento); requiere decodificacion Best-of-N para resultados competitivos.
- La mejora Best-of-4 frente a base Best-of-8 (+5,0 pp) no es estadisticamente significativa (p = 0,4545).
- El KL off-topic no es nulo (mediana 0,00049, P95 0,00333, maximo 0,01272), lo que indica una pequena desviacion respecto al comportamiento del base en prompts no relacionados.
- No se especifican los idiomas soportados ni la longitud de contexto; ambos datos son no disponibles.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B.
- Requiere transformers >= 5.27; versiones anteriores pueden no cargar el tokenizer.
- El modelo esta especializado en tareas concretas; su uso fuera de esos dominios puede degradar el rendimiento respecto al base.
- No se documenta soporte de tool calling ni function calling.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
