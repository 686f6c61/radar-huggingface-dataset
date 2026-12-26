# i-and-others/anj-1-classic-ar-50m

## Resumen

ANJ-1 Classic AR (50M, Turco) es un modelo de lenguaje pequeno de investigacion desarrollado por la organizacion I&Others (Muhammet Arslan y Umut Yanik). Se trata de un transformer causal estandar con atencion bidireccional causal, RMSNorm, RoPE y SwiGLU, con embeddings atados, entrenado desde cero sobre un corpus de 999.791.442 tokens en turco. Forma parte de una suite de cuatro modelos de tamano identico (50.148.864 parametros) del proyecto ANJ-1, disenada para comparar arquitecturas (incluida block-diffusion) en condiciones controladas.

El modelo emplea un tokenizador BPE byte-level en turco de 16.384 tokens y fue entrenado en una A100-SXM4-40GB en BF16 con seq_len=512. Su proposito es la investigacion reproducible: comparacion de arquitecturas, estudios de calibracion y desarrollo de decodificacion WFC, no el despliegue como chatbot de produccion en turco.

Es relevante en el contexto de la investigacion abierta en lenguas de bajos recursos, donde el turco cuenta con pocos modelos base pequenos y reproducibles. La suite ANJ-1 publica datos de decontaminacion verificados (0 de 9.030 sondas de 16 tokens en HakemBench y 7 benchmarks de tr-eval-harness) y comparaciones con ufakzeka-1 (182,5M parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estandar (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 50.148.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq_len=512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MITNC-1.0 (license_name: mitnc-1.0; license: other) |
| Formato de pesos | PyTorch (libreria pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal clasico de tipo decoder-only con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE) y capas feed-forward SwiGLU, con pesos de embedding compartidos entre entrada y salida. Cuenta con 50.148.864 parametros, exactamente los mismos que el resto de modelos de la suite ANJ-1, lo que permite comparaciones arquitectonicas controladas.

El entrenamiento se realizo sobre 999.791.442 tokens en turco, compuestos por un 60% de epfml/FineWeb2-HQ, un 25% de HuggingFaceFW/finepdfs-edu y un 15% de wikimedia/wikipedia. Se ejecuto en una NVIDIA A100-SXM4-40GB en BF16, con seq_len=512, batch efectivo de 64 (32.768 tokens por paso) y semilla 42. No se indica el uso de RLHF o DPO. La decontaminacion verificada arrojo 0 de 9.030 coincidencias exactas de sondas de 16 tokens en ufakai/HakemBench y los 7 benchmarks de tr-eval-harness. El tokenizador es un BPE byte-level turco personalizado de 16.384 tokens.

## Capacidades

- Generacion de texto autoregresiva en turco (modelo base causal).
- Razonamiento de eleccion multiple evaluado en tareas turcas (Belebele-TR, ARC-TR, HakemBench).
- Capacidad de puntuar y calibrar predicciones (metricas Brier y ECE reportadas).
- Base para investigacion de decodificacion WFC y comparacion de arquitecturas.
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- No se reporta capacidad multicapa ni modo thinking explicito.
- No se reporta vision ni audio.

## Casos de uso

- Comparacion controlada de arquitecturas: al compartir tamano exacto (50.148.864 parametros) con el resto de la suite ANJ-1, sirve como linea base causal para medir el efecto de block-diffusion y otras variantes en igualdad de condiciones.
- Estudios de calibracion: el modelo proporciona metricas Brier (0,6151) y ECE (0,2008) en HakemBench noul, utiles para analizar la fiabilidad de puntuaciones en modelos pequenos.
- Investigacion de decodificacion WFC: es el modelo de referencia para desarrollar y evaluar algoritmos de decodificacion sobre un transformer causal pequeno en turco.
- Benchmarking reproducible en turco: los resultados zero-shot (Belebele-TR 26,89%, ARC-TR 21,25%) sirven para validar harness de evaluacion (tr-eval-harness) y comparar con ufakzeka-1 (182,5M).
- Prototipado de tokenizadores y pipelines de datos en turco: su tokenizador BPE de 16.384 tokens sobre corpus documentado (FineWeb2-HQ, finepdfs-edu, wikipedia) permite reproducir experimentos de preentrenamiento.
- Analisis de decontaminacion: con 0 de 9.030 sondas exactas, actua como referencia para metodologias de deteccion de fuga de datos en benchmark.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Mejor perdida de validacion (1B tok) | 3,3257 (ppl=27,83) |
| Belebele-TR (n=900, acc_norm) | 26,89% |
| ARC-TR (n=1.172, acc_norm) | 21,25% |
| HakemBench v1.0 overall (n=4.275, 0% en training) | 38,71% |
| HakemBench noul Brier | 0,6151 |
| HakemBench noul ECE | 0,2008 |
| HakemBench choice Acc (n=320) | 12,50% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,2 GB solo para pesos (50M parametros), mas activaciones y KV-cache; en BF16 aproximadamente 0,1 GB.
- GPU recomendadas de referencia: el modelo se entreno en NVIDIA A100-SXM4-40GB (BF16, seq_len=512, batch efectivo 64); para inferencia bastan GPU consumer.
- Cabe en GPU consumer: practicamente cualquier GPU con 4-8 GB de VRAM.
- Opciones de despliegue: no disponibles explicitamente; al ser PyTorch, se puede cargar con la libreria estándar, y convertir a GGUF/llama.cpp o subir a Ollama es factible, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| ANJ-1 Classic AR (50M, TR) | 50.148.864 | no disponible (entreno seq_len=512) | MITNC-1.0 | Belebele-TR 26,89%; HakemBench 38,71% | Hugging Face |
| ufakai/ufakzeka-1 (TR) | 182,5M | no disponible | no disponible | Comparado en reporte final de ANJ-1; valores no disponibles | Hugging Face |
| Otros modelos pequenos en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de investigacion de 50M parametros; no es un chatbot de produccion en turco, segun la propia model card.
- Riesgo alto de alucinacion y respuestas incoherentes por el tamano reducido.
- Solo soporta turco (tr); no hay capacidades multilingues documentadas.
- Licencia MITNC-1.0, no MIT estandar; el autor la marca como "license: other" con license_name "mitnc-1.0". Revisar LICENSE antes de uso comercial.
- No se documenta cuantizacion ni formatos GGUF; el despliegue requiere conversion manual.
- No se documenta tool calling, agentes, modo thinking ni capacidades avanzadas.
- Metricas de benchmark bajas en razonamiento (Belebele-TR 26,89%, ARC-TR 21,25%), lo que refleja su uso principal en investigacion y no en aplicaciones productivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-and-others/anj-1-classic-ar-50m
- Organizacion: https://huggingface.co/i-and-others
- Repositorio de codigo (GitHub): https://github.com/I-and-Others/anj-1
- Visualizador interactivo: https://i-and-others.github.io/anj-1/reports/anj1_interactive.html
- Reporte final: https://github.com/I-and-Others/anj-1/blob/master/reports/final_report.md
- Apoyo al proyecto: https://buymeacoffee.com/iandothers
