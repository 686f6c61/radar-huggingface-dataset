# BASDFSD/vnli-sahlm-decoder_llama32_1b-vimednli-s42-smoke

## Resumen

El modelo `BASDFSD/vnli-sahlm-decoder_llama32_1b-vimednli-s42-smoke` es un ajuste fino del modelo `meta-llama/Llama-3.2-1B-Instruct` orientado a inferencia de lenguaje natural (NLI) en vietnamita. Lo publica el usuario BASDFSD en Hugging Face y su pipeline declarado es `text-classification`, con la etiqueta de idioma `vi`.

La model card lo describe explicitamente como una prueba de pipeline ("smoke test") sobre 48 ejemplos, y advierte de que las puntuaciones obtenidas no tienen significado real. El entrenamiento duro 0,1 minutos en una NVIDIA H200 con un pico de 18,1 GiB de memoria, y se entrenaron 22.550.531 parametros sobre un total de 1.258.364.931.

Su relevancia es limitada: no es un modelo listo para produccion, sino un artefacto de validacion tecnica del flujo de entrenamiento y evaluacion de un encoder/decoder adaptado a NLI vietnamita. Para cualquier uso real en clasificacion de pares de frases en vietnamita habria que reentrenar con el conjunto completo y validar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.2-1B-Instruct) |
| Parametros totales | 1.258.364.931 |
| Parametros activos | No aplica (no es MoE); 22.550.531 parametros entrenados en el ajuste |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decoder congelado en 4 bits (segun la model card); no se detallan otros formatos |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | No disponible en la ficha; la model card indica que aplican las licencias del modelo base (Llama 3.2) |
| Formato de pesos | PyTorch (`best.pt`); el decoder congelado en 4 bits proviene del modelo base |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.258 millones de parametros. El ajuste congela el decoder en precision de 4 bits y entrena 22.550.531 parametros (aproximadamente el 1,8 % del total), lo que sugiere un esquema de adaptacion ligera (posiblemente adaptadores o capas de clasificacion anadidas sobre el decoder congelado). El repositorio ocupa 0,1 GB, coherente con guardar solo los pesos ajustados y no una copia completa del decoder en precision completa.

El entrenamiento se realizo sobre el conjunto `vimednli` con semilla 42. La model card indica una duracion de 0,1 minutos en una NVIDIA H200 con un pico de 18,1 GiB, lo que confirma que fue una ejecucion minima de validacion. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de relaciones de inferencia (NLI) entre pares de frases en vietnamita, con salida de tres clases tipicas (entailment, contradiction, neutral).
- Generacion de texto basica heredada de Llama-3.2-1B-Instruct, aunque no es el objetivo del ajuste.
- Procesamiento de texto en vietnamita como unico idioma declarado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingue no disponible: la ficha solo declara `vi`.

## Casos de uso

- Validacion de pipelines de NLI vietnamita en fase de desarrollo: el modelo sirve para comprobar que el flujo de carga de datos, ajuste y evaluacion funciona de extremo a extremo antes de lanzar un entrenamiento completo.
- Prototipado de clasificacion de pares de frases: se puede integrar en un script de pruebas para verificar el formato de entrada/salida del pipeline `text-classification`.
- Pruebas de integracion en infraestructura de GPU: con un pico de 18,1 GiB en H200 y 2,33 ms por ejemplo en lotes de 32, es util para medir latencia y consumo en pipelines de inferencia.
- Tests de regresion de un framework de entrenamiento propio: los parametros entrenados (22,5 M) y la semilla fija (42) permiten comprobar reproducibilidad de un job de ajuste ligero.
- Referencia negativa en evaluaciones: los resultados de macro-F1 (0,2322 en dev y 0,2205 en test) y accuracy (0,3333 y 0,3125) sirven como linea base trivial para comparar con entrenamientos serios.
- Demostracion tecnica de cuantizacion en 4 bits de un decoder Llama-3.2-1B: el artefacto documenta que el decoder congelado en 4 bits funciona en el pipeline, aunque no como modelo final.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la propia model card, que advierte de que corresponden a un test de pipeline sobre 48 ejemplos y que las puntuaciones no tienen significado.

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0,2322 | 0,3333 |
| test | 0,2205 | 0,3125 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El pico de entrenamiento fue de 18,1 GiB en NVIDIA H200 con el decoder congelado en 4 bits; la inferencia en cuantizacion 4 bits deberia quedar por debajo de esa cifra, pero no se documenta.
- GPU recomendadas: la model card solo menciona NVIDIA H200 para entrenamiento. No se indica una GPU recomendada para inferencia.
- Cabe en GPU consumer: no confirmado. Con un modelo base de 1.258 M de parametros en 4 bits, el peso ronda 0,6-0,7 GB y probablemente cabe en GPUs de 8 GB o superiores, pero es una estimacion derivada del tamano y no un dato publicado.
- Opciones de despliegue: el repositorio esta en formato PyTorch (`best.pt`) con el decoder congelado en 4 bits; no se documentan exportaciones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: 2,33 ms por ejemplo con lote de 32 en NVIDIA H200, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NLI vietnamita | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BASDFSD/vnli-sahlm-decoder_llama32_1b-vimednli-s42-smoke | 1.258 M totales, 22,5 M entrenados | No disponible | Macro-F1 0,2322 (dev) / 0,2205 (test), 48 ejemplos de prueba | No disponible; aplica la del base Llama 3.2 | Repositorio publico en Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1.258 M | 128 K tokens (segun ficha publica de Llama 3.2) | No entrenado para NLI vietnamita | Llama 3.2 Community License | Publico en Hugging Face |
| Otros modelos NLI vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos especificos de NLI en vietnamita en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El propio autor advierte de que es una prueba de pipeline sobre 48 ejemplos y que las metricas no tienen significado; no debe usarse en produccion.
- Rendimiento muy bajo: macro-F1 de 0,2205 en test y accuracy de 0,3125, cerca de un clasificador aleatorio de tres clases.
- Sesgos conocidos: no disponibles; al derivar de Llama-3.2-1B-Instruct y entrenarse solo con `vimednli`, puede heredar los sesgos del base sin mitigacion.
- Riesgo de alucinacion: no aplica directamente a una tarea de clasificacion, pero el modelo base puede generar texto libre si se usa fuera del pipeline de clasificacion.
- Limitaciones de contexto e idioma: solo vietnamita; no se documenta longitud de contexto.
- Restricciones de licencia: la ficha indica licencia no disponible y que aplican las del modelo base. La Llama 3.2 Community License tiene condiciones de uso comercial y de atribucion que deben revisarse antes de cualquier despliegue.
- En produccion habria que reentrenar con el conjunto completo, evaluar en dev y test, documentar la licencia y proporcionar formatos de despliegue (GGUF, vLLM, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-decoder_llama32_1b-vimednli-s42-smoke
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
