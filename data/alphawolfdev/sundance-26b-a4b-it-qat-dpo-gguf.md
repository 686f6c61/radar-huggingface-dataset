# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es un modelo de generacion de texto afinado para escritura creativa y roleplay, desarrollado por el usuario alphawolfdev a partir de gemma-4-26B-A4B-it-qat (arquitectura MoE con 25.233.142.046 parametros totales y aproximadamente 4.000 millones activos, segun la nomenclatura A4B). El modelo esta especializado en narrativa de ambientacion fronteriza del siglo XIX, con voz de epoca, dialogo desgastado y ritmo narrativo pausado, y mantiene capacidades bilingues en ingles y espanol.

Su relevancia actual radica en que combina un ajuste fino sobre tres colecciones literarias de 4.000 muestras cada una (Timberline, Penny y Nifty) con un proceso posterior de DPO, y se distribuye ya cuantizado en formato GGUF en dos variantes (Q4_0 de unos 14,4 GB y Q4_0-Q8_0 de unos 15,4 GB) que caben en GPUs de 16 GB de VRAM. Incluye ademas una evaluacion publicada sobre IFEval y ajustes de muestreo recomendados por el autor.

El modelo esta etiquetado como no apto para todos los publicos (not-for-all-audiences) y orientado a audiencias adultas, ya que parte de su entrenamiento proviene de literatura para adultos y fuentes sin censura. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de gemma-4-26B-A4B-it-qat; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (inferido de la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_0 y Q4_0-Q8_0 (variantes publicadas) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base completo, no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo se construye sobre gemma-4-26B-A4B-it-qat, un modelo de arquitectura MoE con 25.233.142.046 parametros totales y del orden de 4.000 millones activos por token. La informacion disponible no detalla el numero de expertos, la dimension oculta ni la longitud de contexto nativa. El sufijo qat indica cuantizacion consciente del entrenamiento (quantization-aware training) en el modelo base, lo que explica la disponibilidad de variantes Q4_0 con calidad preservada.

El ajuste fino combina tres colecciones literarias de 4.000 muestras cada una: Timberline (libros fronterizos del siglo XIX en ingles y espanol), Penny (Irish Penny Journal del siglo XIX, con prosa de epoca, folclore e ingenio victoriano) y Nifty (literatura para adultos en ingles y espanol). Posteriormente se aplica un paso de DPO (Direct Preference Optimization), segun indica el nombre del modelo. El autor menciona que el modelo conserva su capacidad de razonamiento paso a paso (chain of thought), util para planificar motivaciones de personajes y mantener consistencia de escena. No se especifica el volumen total de tokens de entrenamiento ni la composicion exacta del dataset de DPO.

## Capacidades

- Generacion de texto narrativo y escritura creativa en prosa, con estilo de epoca del siglo XIX.
- Roleplay orientado a personajes, con seguimiento de motivaciones y consistencia de escena.
- Razonamiento paso a paso (chain of thought) para planificar respuestas antes de redactarlas.
- Escritura bilingue en ingles y espanol, con dialogo y narracion naturales en ambos idiomas.
- Generacion de formatos de epoca: cartas, entradas de diario, descripciones y voces de personaje.
- Tematica adulta y conflicto crudo sin rechazos rigidos (modelo sin censura).
- Adaptacion a otros generos narrativos: misterio, drama gotico, aventura, romance y ficcion contemporanea o especulativa.
- Seguimiento de instrucciones evaluado con IFEval (precision estricta a nivel de prompt del 90% en el model-index).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene voz de personaje y detalles de escena entre turnos, adecuado para sesiones interactivas con personajes de ambientacion fronteriza o victoriana.
- Escritura de ficcion historica: generacion de relatos, novelas por entregas o capitulos con prosa de epoca, gracias a su entrenamiento sobre literatura del siglo XIX en ingles y espanol.
- Generacion de contenido para juegos de rol de mesa: descripciones de escenarios, dialogos de PNJ y tramas secundarias con sabor de Oeste o epoca victoriana.
- Narrativa interactiva y ficcion ramificada: el razonamiento paso a paso ayuda a mantener coherencia de trama y motivaciones cuando se piden continuaciones o ramas alternativas.
- Escritura bilingue y traduccion creativa: redaccion de escenas y dialogos en ingles y espanol con registro literario consistente.
- Ficcion para adultos y drama sin filtros: generacion de romance, conflicto y tematica madura sin rechazos innecesarios, orientada a autores y plataformas de ficcion para adultos.
- Prototipado de asistentes narrativos en local: al distribuirse en GGUF Q4_0, puede ejecutarse en equipos de consumo con 16 GB de VRAM para pruebas de producto sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor (no verificados). La model card muestra ademas una tabla de evaluacion con cifras ligeramente distintas para algunas metricas; se indican ambas cuando difieren.

| Benchmark | Metrica | Valor (model-index) | Valor (tabla de la model card) |
|---|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 90,00 | 87,50% |
| IFEval | prompt_level_strict_acc_stderr | 6,88 | 5,30% |
| IFEval | Instruction-Level Strict Accuracy | 93,33 | 92,06% |
| IFEval | Prompt-Level Loose Accuracy | 85,00 | 85,00% |
| IFEval | prompt_level_loose_acc_stderr | 8,19 | 5,72% |
| IFEval | Instruction-Level Loose Accuracy | 90,00 | 88,89% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 14,4 GB para la variante Q4_0 y unos 15,4 GB para Q4_0-Q8_0, mas overhead de contexto KV.
- GPU de 16 GB: el autor recomienda anadir `--n-cpu-moe 3` (o `4`) en llama-server/llama.cpp para liberar aproximadamente 1,2-1,6 GB de VRAM y dejar margen para contextos largos y conversaciones multi-turno, con perdida de velocidad casi nula.
- GPU de 24 GB o superiores (RTX 4090, RTX 3090, A5000): ejecucion completa en GPU sin descarga de expertos a CPU.
- GPU de datacenter (A100, H100): sobradas para la variante GGUF; utiles para despliegues concurrentes o contextos extensos.
- Despliegue: llama.cpp y llama-server (soportan `--n-cpu-moe`), Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no estan documentados para este repo GGUF concreto.
- Latencia y throughput: no disponibles. El autor solo indica que la descarga parcial de expertos a CPU apenas reduce la velocidad.

Ajustes de muestreo recomendados por el autor: `--temp 1.0 --top-k 64 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.05 --repeat-last-n 64 --dry-multiplier 0.8 --dry-base 1.75 --dry-allowed-length 2 --dry-penalty-last-n 256`.

## Comparativa con modelos similares

La informacion disponible no incluye datos de modelos comparables de la misma categoria (escritura creativa y roleplay sin censura en tamano 26B). Se indica como referencia el modelo base del que deriva:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | 25.233.142.046 | No disponible | No disponible | GGUF (Q4_0, Q4_0-Q8_0) | Afinado para escritura creativa y roleplay, en/es, sin censura |
| gemma-4-26B-A4B-it-qat (base) | 26B (A4B) | No disponible | No disponible | No disponible | Modelo base con QAT; sin el ajuste literario ni el paso DPO |
| Sundance-26B-A4B-it-qat-DPO (completo) | 25.233.142.046 | No disponible | No disponible | Safetensors | Version completa del mismo modelo, no cuantizada |

No se dispone de comparativas con otros modelos de roleplay de la misma familia o tamano.

## Limitaciones y advertencias

- Contenido para adultos: el modelo se entreno parcialmente con literatura para adultos y fuentes sin censura; esta marcado como not-for-all-audiences y destinado a mayores de 18 anos.
- Riesgo de alucinacion: como modelo generativo de narrativa, puede inventar hechos historicos o detalles de epoca; no debe usarse como fuente factual sin verificacion.
- Sesgos: el corpus de epoca del siglo XIX puede arrastrar sesgos historicos de genero, raza y clase; no se documentan evaluaciones de sesgo.
- Idiomas limitados: solo ingles y espanol; el rendimiento en otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no esta declarada, lo que impide planificar escenarios de contexto largo sin pruebas propias.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene consultar al autor antes de desplegarlo en produccion.
- Calidad de evaluacion: los resultados de IFEval son declarados por el autor, no verificados, y las cifras difieren entre el model-index y la tabla de la model card.
- Ajustes de muestreo: el autor recomienda parametros concretos; con valores por defecto de otros runtimes la calidad puede degradarse o aparecer repeticiones.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran llamadas a funciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo completo: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-evals
- Informe de evaluacion y muestras (ruta relativa en el repo): evals/eval_results.md
