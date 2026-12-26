# i-and-others/anj-1-tucker-3d-50m

## Resumen

ANJ-1 Tucker 3D (50M) es un modelo de investigación turco desarrollado por la organización I&Others. Se trata de un transformer de difusión por bloques (block diffusion) en el que la FFN del núcleo de interacción bilineal 3D se ha factorizado mediante descomposición de Tucker de rango 64. El objetivo de este modelo es servir como pieza reproducible en una comparativa experimental de arquitecturas de 50 millones de parámetros (la suite ANJ-1) para estudiar efectos de arquitectura, calibración y decodificación.

El modelo se ha entrenado desde cero sobre 999.791.442 tokens de turco procedentes de FineWeb2-HQ (60%), finepdfs-edu (25%) y Wikipedia (15%), con un tokenizador BPE byte-level propio de 16.384 entradas. Su tamaño y naturaleza base lo sitúan claramente en un caso de uso de investigación y experimentación más que de despliegue en producción.

Su relevancia actual reside en el interés creciente por arquitecturas de difusión para modelado de lenguaje y por comparativas abiertas de diseños alternativos efectuadas con presupuesto y corpus idénticos, lo que permite aislar el efecto de una innovación concreta (en este caso, la factorización Tucker de las interacciones bilineales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques (block diffusion) con core FFN de interacción bilineal 3D factorizado mediante descomposición de Tucker (rank=64) |
| Parametros totales | 50.362.701 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | seq_len de entrenamiento 512 tokens; longitud máxima soportada no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0), etiquetada como license: other con licencia propia en LICENSE |
| Formato de pesos | pesos PyTorch (library_name: pytorch); repo de 0,6 GB; no se menciona exportación a safetensors ni GGUF |

## Arquitectura y entrenamiento

ANJ-1 Tucker 3D es un transformer de difusión por bloques: en lugar de generar tokens autoregresivamente, el modelo produce bloques de tokens mediante un proceso de difusión, lo que abre la puerta a decodificación paralela y a técnicas como WFC (wave function collapse) en la fase de decoding. La innovación concreta de esta variante es el núcleo FFN basado en una interacción bilineal 3D que se factoriza con una descomposición de Tucker de rango 64, una restricción estructural que reduce el coste del bloque respecto a un MLP bilineal denso.

El entrenamiento se realizó sobre 999.791.442 tokens de turco, compuestos por un 60% de `epfml/FineWeb2-HQ`, un 25% de `HuggingFaceFW/finepdfs-edu` y un 15% de `wikimedia/wikipedia`, tokenizados con un BPE byte-level turco de 16.384 entradas. Se entrenó en BF16 sobre una NVIDIA A100-SXM4 de 40 GB con `seq_len=512`, batch efectivo de 64 (32.768 tokens por paso) y `seed=42`. El informe reporta un procedimiento de decontaminación con 0 de 9.030 coincidencias exactas en sondas de 16 tokens sobre `ufakai/HakemBench` y los 7 benchmarks del `tr-eval-harness`. No se menciona RLHF, DPO ni ningún ajuste posterior al preentrenamiento: es un modelo base.

## Capacidades

- Modelado de lenguaje en turco en modo base (no instruction-tuned).
- Generación de texto en difusión por bloques, apta para investigación en decodificación paralela y WFC.
- Evaluación de calibración mediante métricas como Brier y ECE (reportadas en el informe).
- Soporte de tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la práctica; no se ha ajustado para ello.
- Capacidades multilingües: únicamente turco; no se reporta cobertura de otros idiomas.
- Capacidades especiales: etiquetas think no presentes; sin visión ni audio.

## Casos de uso

- Investigación en decodificación de difusión: el modelo sirve como banco de pruebas para algoritmos de decodificación de bloques (paralela, WFC, etc.) con un presupuesto fijo de 50M de parámetros y corpus idéntico al resto de la suite ANJ-1.
- Estudios de calibración y predictibilidad: la disponibilidad de métricas como Brier y ECE sobre HakemBench permite analizar cómo la factorización Tucker afecta a la fiabilidad probabilística del modelo.
- Comparativa de arquitecturas con variables controladas: al estar emparejado con otros modelos de 50M de la misma suite, permite aislar el efecto del núcleo FFN Tucker frente a diseños alternativos.
- Experimentos de destilación o fine-tuning: un modelo base de 50M con tokenizador turco propio de 16.384 entradas puede servir como inicialización rápida para fine-tuning específico en dominios turcos.
- Prototipado académico de bajo coste: el tamaño (0,6 GB de repo, 50M de parámetros) permite experimentación en una única GPU consumer.
- Análisis de tokenizador y preprocesado turco: el `tokenizer.json` propio y los corpus declarados permiten reproducir pipelines de tokenización para comparativas en turco.
- Reproducción de pipelines de decontaminación: el informe detalla el protocolo de sondas de 16 tokens sobre HakemBench y tr-eval-harness, reutilizable como referencia metodológica.

## Benchmarks y rendimiento

Resultados verificados en zero-shot reportados por el autor:

| Metrica | Valor |
|---|---:|
| Best validation loss (1B tok) | 4,7808 (ppl=119,20) |
| Belebele-TR (n=900, acc_norm) | 29,11 % |
| ARC-TR (n=1.172, acc_norm) | 22,95 % |
| HakemBench v1.0 overall (n=4.275, 0% en training) | 33,43 % |
| HakemBench noul (Brier) | 0,5173 |
| HakemBench noul (ECE) | 0,1411 |
| HakemBench choice accuracy (n=320) | 49,38 % |

Comparativa contra `ufakai/ufakzeka-1` (182,5M parámetros) disponible en `reports/final_report.md` del repositorio de código; los valores concretos no se han reproducido en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 50M de parámetros, ~0,1 GB en BF16 (sin contar buffers de activación) y ~0,2 GB si se ejecuta en FP32.
- GPU recomendadas: no disponible; el entrenamiento se realizó en NVIDIA A100-SXM4-40GB en BF16.
- ¿Cabe en GPU de consumo? Sí, por el tamaño (50M de parámetros) cualquier GPU consumer moderna (desde una RTX 3060 en adelante) es suficiente; incluso en CPU es viable.
- Opciones de despliegue: no se reportan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un transformer de difusión por bloques y no un modelo autoregresivo estándar, estos motores pueden no ser compatibles directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento zero-shot reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANJ-1 Tucker 3D (50M) | 50.362.701 | 512 (entrenamiento) | HakemBench 33,43 %; Belebele-TR 29,11 %; ARC-TR 22,95 % | MITNC-1.0 | Hugging Face (i-and-others/anj-1-tucker-3d-50m) |
| ufakai/ufakzeka-1 | 182.500.000 | no disponible | Comparativa disponible en `reports/final_report.md` (valores no reproducidos aquí) | no disponible | Hugging Face |
| Otros miembros de la suite ANJ-1 (2 modelos no especificados) | 50.362.701 (emparejados) | 512 (entrenamiento) | no disponible en esta ficha | no disponible | GitHub I-AND-OTHERS/anj-1 |

## Limitaciones y advertencias

- Es un modelo base de 50M de parámetros: no está ajustado para instrucciones ni es un chatbot turco de producción, tal y como advierte el autor.
- El tamaño limita severamente la calidad del modelado: la loss de validación reportada es 4,7808 (ppl=119,20), lo que implica una probabilidad media baja por token.
- Sesgos conocidos: no documentados explícitamente; los corpus (FineWeb2-HQ, finepdfs-edu, Wikipedia) pueden introducir sesgos de dominio y de estilo documental.
- Riesgo de alucinación: alto por tamaño y naturaleza base.
- Cobertura de idioma: solo turco; no se han reportado capacidades en otros idiomas.
- Licencia MITNC-1.0: es una licencia propia (LicenseRef-MITNC-1.0) etiquetada como `other`, no MIT estándar; conviene revisar `LICENSE` antes de cualquier uso comercial.
- Arquitectura block diffusion: la integración con motores de servicio estándar (vLLM, TGI, llama.cpp) no está garantizada y no se documenta.
- No se han publicado resultados de benchmarks en inglés; todas las métricas reportadas son en turco.
- El modelo se actualizó el mismo día de su publicación (2026-12-26), lo que indica que se trata de una versión muy temprana de la suite.

## Enlaces

- Hugging Face: https://huggingface.co/i-and-others/anj-1-tucker-3d-50m
- Organización: https://huggingface.co/i-and-others
- Repositorio de código: https://github.com/I-and-Others/anj-1
- Informe final con detalles y comparativa: https://github.com/I-and-Others/anj-1/blob/master/reports/final_report.md
- Visualizador interactivo: https://i-and-others.github.io/anj-1/reports/anj1_interactive.html
- Corpus: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Corpus: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Corpus: https://huggingface.co/datasets/wikimedia/wikipedia
- Benchmark de comparación: https://huggingface.co/datasets/ufakai/HakemBench
- Modelo comparable citado: https://huggingface.co/ufakai/ufakzeka-1
