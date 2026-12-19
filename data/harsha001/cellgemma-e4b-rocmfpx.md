# Harsha001/cellgemma-e4b-ROCmFPX

## Resumen

CellGemma E4B ROCmFPX es una cuantización en formato GGUF del modelo google/cellgemma-e4b de Google DeepMind, publicada por el usuario Harsha001. El modelo original es un modelo de lenguaje especializado en biología computacional: predice cómo cambia la expresión génica de una célula individual tras una perturbación (un fármaco, un knockdown génico o una citoquina). No es un modelo conversacional; recibe un prompt con la perturbación y la lista de genes de la célula, y devuelve una lista ordenada de genes que suben (`+GENE`) o bajan (`-GENE`).

Esta variante concreta usa tipos de pesos ROCmFPX, pensados para hardware AMD (en particular Strix Halo), y requiere el fork HV3002/ROCmFPX de llama.cpp, por lo que no carga en llama.cpp estándar. Incluye dos correcciones técnicas relevantes respecto a una conversión GGUF convencional: la tokenización de los 20.256 símbolos génicos añadidos al vocabulario de Gemma 4 (marcados como tokens definidos por el usuario para que no se fragmenten) y el mantenimiento en F32 de `blk.1.ffn_down.weight`, cuyas activaciones de entrada superan los 8 millones y desbordan el rango de un float16 usado como escala en Q8_0.

El repo ocupa 8,2 GB y los metadatos del Hub indican 7.730.531.883 parámetros de pesos completos. La cuantización se evaluó solo en CPU, no en hardware AMD, y el autor advierte de que no es una release oficial de Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 7.730.531.883 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`; prompts de 1.000 genes ocupan unos 4.100 tokens) |
| Tipos de cuantizacion | Q8_0 con tipos ROCmFPX; `blk.1.ffn_down.weight` en F32; imatrix de 42 prompts |
| Idiomas soportados | no disponible (modelo especializado en prompts de biología; no entrenado para texto general) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base google/cellgemma-e4b en la información proporcionada. La model card indica que CellGemma añade 20.256 símbolos génicos al vocabulario de Gemma 4, lo que sugiere una adaptación del vocabulario del modelo base a nomenclatura de genes. El modelo está entrenado exclusivamente con prompts de genes: el autor señala que ni siquiera la referencia en F32 produce probabilidades coherentes sobre texto en inglés ordinario.

La cuantización se realizó con una importance matrix calculada a partir de 42 prompts adicionales en el mismo formato (células distintas a los 28 prompts de test), usando el GGUF F32 de referencia. La evaluación se hizo con 28 prompts construidos a partir de `controls_sample.json`, `decoders/*/mean_delta_global.json` y `kg_sentences.json` del repo original: 4 células del conjunto Tahoe con 3 fármacos (Panobinostat, Vorinostat, Imatinib) y 4 células del conjunto K562 con 4 knockdowns génicos (MYC, TP53, GATA1, CEBPA con KLF1). La referencia fue la respuesta greedy del modelo (512 tokens) desde un GGUF F32 copia exacta de los pesos BF16 de Google; los primeros 64 tokens coincidieron con el modelo original en transformers salvo dos genes con puntuaciones casi iguales que intercambiaron posición.

## Capacidades

- Predicción de cambios de expresión génica en células individuales tras una perturbación (fármaco, knockdown génico o citoquina).
- Salida en formato de lista ordenada de genes con signo (`+GENE` para genes que suben, `-GENE` para genes que bajan).
- Manejo de prompts con listas de hasta 1.000 genes (aproximadamente 4.100 tokens por prompt).
- Tokenización correcta de nombres de genes gracias a la marca de tokens definidos por el usuario (los 20.256 símbolos génicos se emparejan completos, como en el tokenizador original; los ids se verificaron idénticos en 70 prompts).
- No es un modelo de chat ni de propósito general: no se ha evaluado en texto general y el autor indica que no produce resultados coherentes fuera del dominio de genes.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Predicción de respuesta a fármacos en líneas celulares: dado un fármaco y el perfil de expresión de una célula, el modelo devuelve los genes que suben o bajan, útil para priorizar hipótesis en cribados farmacológicos.
- Análisis de knockdowns génicos: para experimentos de pérdida de función (por ejemplo, MYC o TP53), el modelo genera una lista ordenada de genes afectados que puede contrastarse con datos de RNA-seq.
- Priorización de genes en transcriptómica de célula única: con listas de hasta 1.000 genes por prompt, el modelo puede servir para generar hipótesis antes de validación experimental.
- Integración en pipelines bioinformáticos: el formato de salida con signo (`+GENE`/`-GENE`) permite parsear resultados de forma automática y compararlos con perfiles diferenciales observados.
- Evaluación en hardware AMD: el repo está orientado a Strix Halo y ROCmFPX, por lo que es un caso de prueba para inferencia local de modelos biológicos en GPUs AMD.
- Estudio de cuantización: el repo documenta métricas de fidelidad (KL, solapamiento top-50) que sirven como referencia para evaluar cuantizaciones de modelos especializados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del archivo | 8,21 GB (`cellgemma-e4b-Q8_0_ROCMFPX.gguf`) |
| KL (divergencia frente a F32, 24 chunks de 2.048 tokens) | 0,0007 |
| Mismo token top-1 | 97,8 % |
| Genes top-50 compartidos | 92,4 % (mínimo 70 %) |
| Genes iniciales idénticos | 27,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son específicas de esta cuantización frente a la referencia F32 del propio modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 8,21 GB, por lo que se necesita al menos ese espacio más overhead de contexto (el ejemplo usa `-c 8192`).
- GPU recomendadas: el repo está orientado a AMD Strix Halo con ROCmFPX; no se han probado en hardware AMD según el autor ("Tested on CPU only, not on AMD hardware yet").
- Cabe en GPU de consumo: no hay datos de pruebas en GPU de consumo; el tamaño de 8,21 GB es compatible con GPUs con 12 GB o más, pero no está verificado.
- Opciones de despliegue: requiere el fork HV3002/ROCmFPX de llama.cpp (llama.cpp estándar no carga los tipos ROCmFPX). Ejemplo de ejecución: `llama-completion -m cellgemma-e4b-Q8_0_ROCMFPX.gguf -f prompt.txt -no-cnv --temp 0 -c 8192 -n 512`.
- Latencia y throughput: no disponible; solo se ha probado en CPU y no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Harsha001/cellgemma-e4b-ROCmFPX | 7.730.531.883 | no disponible | Apache-2.0 | GGUF (ROCmFPX) | Cuantización Q8_0; requiere llama.cpp ROCmFPX |
| google/cellgemma-e4b | 7.730.531.883 (metadatos) | no disponible | Apache-2.0 | no disponible | Modelo original de Google DeepMind |
| CellGemma E4B en F32 GGUF (referencia del autor) | 7.730.531.883 (metadatos) | no disponible | Apache-2.0 | GGUF F32 | Copia exacta de los pesos BF16; referencia de evaluación |

No se dispone de otros modelos comparables de la misma categoría (predicción de expresión génica) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de propósito general: solo está entrenado para prompts de genes; en texto ordinario produce probabilidades sin sentido.
- Requiere el fork HV3002/ROCmFPX de llama.cpp; no carga en llama.cpp estándar.
- Solo probado en CPU; no hay validación en hardware AMD (Strix Halo) ni cifras de rendimiento.
- No es una release oficial de Google DeepMind; los créditos del modelo corresponden a Google DeepMind.
- Riesgo de alucinación en el dominio biológico no cuantificado; las métricas de fidelidad (KL 0,0007, top-50 compartido 92,4 %) se midieron frente a la propia referencia del modelo, no frente a datos experimentales reales.
- El formato de prompt es estricto: debe terminar con un salto de línea tras `<|turn>model` y, con `llama-completion -f`, el archivo debe terminar con una línea vacía adicional.
- Los decodificadores, muestras de control y frases del grafo de conocimiento necesarios para convertir la lista de genes en valores de expresión no están en este repo; hay que tomarlos de google/cellgemma-e4b.
- Licencia Apache-2.0; no se documentan restricciones adicionales para uso comercial en la información proporcionada.
- Idiomas soportados no disponibles; el modelo no está orientado a generación de texto multilingüe.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Harsha001/cellgemma-e4b-ROCmFPX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- ROCmFPX (fork de llama.cpp): https://github.com/HV3002/ROCmFPX
- Licencia: https://ai.google.dev/gemma/apache_2
- Repo relacionado del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
