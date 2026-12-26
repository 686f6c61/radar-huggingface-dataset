# i-and-others/anj-1-quantum-phase-50m

## Resumen

ANJ-1 Quantum Phase es un modelo de 50 millones de parametros desarrollado por I&Others (Muhammet Arslan y Umut Yanik) para investigacion en turco. Se trata de un Block Diffusion Transformer que sustituye las proyecciones lineales convencionales por proyecciones complejas `ComplexLinear` con partes real e imaginaria pareadas en bf16, combinadas con una activacion `modReLU ComplexSwiGLU` que modela interferencia constructiva y destructiva. El modelo forma parte de una suite de cuatro modelos ANJ-1 de tamano identico (50.172.288 parametros) disenada para comparaciones arquitectonicas reproducibles.

Su interes radica en ser un banco de pruebas abierto para decodificacion tipo WFC (wave function collapse), estudios de calibracion y comparacion de arquitecturas alternativas frente a transformers clasicos, no en su uso como asistente conversacional. Entrena sobre algo menos de 1.000 millones de tokens de turco con un tokenizador BPE propio de 16.384 entradas y ventana de contexto de 512 tokens.

La relevancia actual es metodologica: publica resultados zero-shot verificados, verificacion de descontaminacion (0 de 9.030 sondas exactas de 16 tokens en los benchmarks usados) y todas las cifras de entrenamiento, lo que permite auditar la comparativa frente al modelo turco de referencia `ufakai/ufakzeka-1` (182,5M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block Diffusion Transformer con proyecciones complejas `ComplexLinear` (bf16, real/imaginaria pareadas) y activacion `modReLU ComplexSwiGLU` |
| Parametros totales | 50.172.288 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`seq_len=512` durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`) |
| Formato de pesos | Pesos PyTorch (repo de 0,6 GB; no se indica si es safetensors o binario .bin) |

## Arquitectura y entrenamiento

El modelo es un Block Diffusion Transformer: genera bloques de tokens mediante un proceso de difusion sobre texto, en lugar de la decodificacion autorregresiva token a token. Cada proyeccion lineal se sustituye por una `ComplexLinear` con dos matrices acopladas que representan la parte real y la imaginaria de un numero complejo, trabajando en bf16. La activacion `modReLU ComplexSwiGLU` aplica una modulacion de fase de tipo modReLU sobre una SwiGLU compleja, de forma que las contribuciones opuestas pueden anularse de forma constructiva o destructiva segun la fase, mecanismo que el autor denomina "phase-aware".

El entrenamiento usa 999.791.442 tokens de turco compuestos al 60% por `epfml/FineWeb2-HQ`, 25% `HuggingFaceFW/finepdfs-edu` y 15% `wikimedia/wikipedia`, con un tokenizador BPE byte-level propio de 16.384 entradas. Se ejecuto en una NVIDIA A100-SXM4-40GB en BF16, con longitud de secuencia 512, batch efectivo de 64 (32.768 tokens por paso) y semilla 42. No se documenta en la informacion disponible el uso de RLHF, DPO u otro ajuste posterior; el modelo se publica como base. La descontaminacion reporta 0 de 9.030 coincidencias exactas de sondas de 16 tokens frente a `ufakai/HakemBench` y los siete benchmarks de `tr-eval-harness`.

## Capacidades

- Generacion de texto en turco mediante decodificacion por bloques (block diffusion), no autorregresiva clasica.
- Modelo base para experimentos de arquitectura: comparacion directa con transformers estandar del mismo presupuesto de parametros.
- Evaluacion zero-shot en comprension lectora y razonamiento de sentido comun en turco (Belebele-TR, ARC-TR, HakemBench).
- Decodificacion tipo WFC (wave function collapse) como linea de investigacion abierta.
- Estudios de calibracion de probabilidades (se publican Brier y ECE).
- Capacidad de comparacion con modelos de mayor tamano de la misma familia turca (por ejemplo, `ufakai/ufakzeka-1`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Comparacion controlada de arquitecturas: al compartir exactamente 50.172.288 parametros con los otros tres modelos de la suite ANJ-1, permite aislar el efecto de las proyecciones complejas frente a un transformer denso equivalente entrenado con los mismos datos y semilla (42).
- Estudios de calibracion: los valores publicados de Brier (0,5177) y ECE (0,1364) en HakemBench lo hacen util como linea base para investigar la fiabilidad de las probabilidades emitidas por modelos pequenos en turco.
- Investigacion en decodificacion por difusion: su formulacion block-diffusion permite probar variantes de decodificacion (WFC, pasos de denoising, programadas de ruido) sobre un modelo entrenado y reproducible, sin coste de reentrenamiento.
- Evaluacion reproducible de benchmarks turcos: el modelo sirve para validar pipelines de `tr-eval-harness` y `ufakai/HakemBench` antes de escalar a modelos mas grandes.
- Analisis de datos de entrenamiento y descontaminacion: al publicar la mezcla exacta (FineWeb2-HQ, finepdfs-edu, Wikipedia) y el recuento de tokens, es un sujeto de estudio para medir sesgos de corpus en turco.
- Docencia y divulgacion de IA: con 50M de parametros y pesos de 0,6 GB, sirve para demostrar en aula o laboratorio un modelo entrenado desde cero con un presupuesto de computo modesto (una A100-40GB) y una mezcla de datos documentada.
- Pruebas de infraestructura de inferencia: como carga de trabajo pequena y de formato PyTorch puro, resulta adecuado para validar despliegues y scripts antes de pasar a checkpoints mayores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Mejor perdida de validacion (1B tokens) | 4,8031 (perplejidad 121,95) |
| Belebele-TR (n=900, `acc_norm`) | 28,89% |
| ARC-TR (n=1.172, `acc_norm`) | 22,35% |
| HakemBench v1.0 global (n=4.275, 0% entrenamiento) | 36,28% |
| HakemBench noul, Brier (menor mejor) | 0,5177 |
| HakemBench noul, ECE (menor mejor) | 0,1364 |
| HakemBench choice, exactitud (n=320) | 61,88% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo. La comparativa completa de 10 modelos frente a `ufakai/ufakzeka-1` (182,5M) se referencia en el informe del repositorio GitHub, pero sus cifras no figuran en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 50,17M de parametros en bf16 los pesos ocupan aproximadamente 100 MB; en fp32 unos 200 MB. El repo ocupa 0,6 GB, lo que sugiere la presencia de pesos y artefactos adicionales.
- GPU recomendadas: no se especifica; el propio entrenamiento se realizo en una NVIDIA A100-SXM4-40GB en BF16.
- GPU de consumo: por tamano de pesos, el modelo cabe con holgura en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090), aunque no hay pruebas publicadas de despliegue en esas tarjetas.
- Opciones de despliegue: no documentadas. El modelo se publica en PyTorch (`library_name: pytorch`) y no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser block-diffusion, la inferencia no es directamente compatible con los runtimes autorregresivos habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ANJ-1 Quantum Phase 50M | 50,17M | 512 | Block diffusion con proyecciones complejas | MITNC-1.0 | Hugging Face, PyTorch |
| Otros 3 modelos de la suite ANJ-1 | 50,17M | no disponible | Arquitecturas alternativas de comparacion | MITNC-1.0 | Hugging Face, PyTorch |
| `ufakai/ufakzeka-1` | 182,5M | no disponible | Modelo turco de referencia para comparacion | no disponible | Hugging Face |

El informe del autor (`reports/final_report.md`) incluye una comparativa de 10 modelos frente a `ufakai/ufakzeka-1`, pero no se dispone de las cifras concretas de esa tabla en la informacion proporcionada. No se identifican otros modelos comparables de diffusion por bloques en turco en la informacion disponible.

## Limitaciones y advertencias

- El propio autor lo califica como modelo base de 50M para investigacion reproducible, estudios de calibracion y decodificacion WFC; no esta pensado como chatbot turco de produccion.
- Calidad generativa baja esperable: Belebele-TR 28,89% y ARC-TR 22,35% estan cerca de umbrales de azar en tareas de eleccion, y la perplejidad de validacion es 121,95.
- Ventana de contexto muy corta (512 tokens), que limita conversaciones de varios turnos y documentos largos.
- Monolingue: entrenado solo con datos en turco; no hay evaluacion ni soporte en otros idiomas.
- Riesgo de alucinacion inherente a un modelo base pequeno sin ajuste por instrucciones (no se documentan RLHF ni DPO).
- Sesgos derivados del corpus: mezcla de FineWeb2-HQ, finepdfs-edu y Wikipedia, con los sesgos propios de fuentes web y enciclopedicas; no se publica analisis de sesgo.
- Licencia MITNC-1.0 (`LicenseRef-MITNC-1.0`) clasificada como "other": no es MIT estandar y no se detallan en la informacion disponible las restricciones contractuales para uso comercial; hay que leer el archivo `LICENSE` antes de cualquier despliegue.
- Ausencia de datos sobre cuantizacion, soporte en runtimes de inferencia y rendimiento en produccion; cualquier uso de decodificacion requiere implementar el esquema block-diffusion.
- Sin datos de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-and-others/anj-1-quantum-phase-50m
- Organizacion: https://huggingface.co/i-and-others
- Codigo en GitHub: https://github.com/I-and-Others/anj-1
- Informe final con comparativa: https://github.com/I-and-Others/anj-1/blob/master/reports/final_report.md
- Visualizador interactivo: https://i-and-others.github.io/anj-1/reports/anj1_interactive.html
- Modelo de referencia `ufakai/ufakzeka-1`: https://huggingface.co/ufakai/ufakzeka-1
- Benchmark `ufakai/HakemBench`: https://huggingface.co/datasets/ufakai/HakemBench
- Dataset `epfml/FineWeb2-HQ`: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset `HuggingFaceFW/finepdfs-edu`: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset `wikimedia/wikipedia`: https://huggingface.co/datasets/wikimedia/wikipedia
