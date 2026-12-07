# moujar/lm-tinystories

## Resumen

`moujar/lm-tinystories` es un repositorio educativo publicado en Hugging Face que contiene varios modelos de lenguaje a nivel de palabra entrenados desde cero sobre el corpus TinyStories. No se trata de un modelo generativo de proposito general, sino del material practico de un laboratorio universitario de modelado del lenguaje (DL4NLP 2026) en el que se comparan dos familias de arquitecturas bajo los mismos datos, vocabulario y protocolo de evaluacion: un modelo n-grama neuronal (un MLP que predice la siguiente palabra a partir de las ultimas k palabras, con k=2 y k=4) y un LSTM autorregresivo de una sola capa.

El objetivo del autor es didactico: medir de forma controlada como afectan la longitud del contexto (k en el n-grama) y distintas tecnicas de regularizacion (word dropout y variational dropout) a la perplejidad de test. Los modelos tienen entre 31,4 y 39,1 millones de parametros y operan sobre un vocabulario cerrado de 48.772 entradas construido a partir de TinyStories, por lo que solo son utiles dentro de ese dominio linguistico simplificado.

Es relevante ahora como referencia reproducible para quien quiera estudiar el efecto del dropout en RNNs o comparar empiricamente modelos n-grama neuronales frente a recurrentes, con pesos, curvas de entrenamiento y cuadernos completos publicados bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP n-grama neuronal (k=2, k=4) y LSTM autorregresivo de 1 capa |
| Parametros totales | 31,4M (n-grama k=2), 31,5M (n-grama k=4), 32,6M (LSTM E=128), 39,1M (LSTM E=256) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | k palabras en el n-grama (2 o 4); prefijo completo de la historia en el LSTM (hasta 8.000 tokens por lote) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dict de PyTorch con `model`, `config`, `epoch`, `valid_ppl`) |

## Arquitectura y entrenamiento

El repositorio incluye dos disenos. El modelo n-grama neuronal es un MLP que recibe la concatenacion de los embeddings (E=128) de las ultimas k palabras y predice la siguiente; se entreno con dropout 0.2, lotes de 1.024 ventanas, optimizador Adam a 1e-3 y 5 epocas, con una variante adicional que aplica decaimiento de learning rate en meseta. El LSTM autorregresivo usa una capa con embedding E=256 y estado oculto H=512, lotes de hasta 32 historias y 8.000 tokens, Adam 1e-3 y recorte de gradiente a 1.0; se entrenaron tres variantes (sin dropout adicional, con word dropout 0.1 y con variational dropout 0.3 segun Gal y Ghahramani, 2016), algunas extendidas hasta 15 epocas.

Los datos provienen de TinyStories (Eldan y Li, 2023): 100.000 historias de entrenamiento, 5.000 de validacion y 5.000 de test extraidas del split original de entrenamiento y barajadas con semilla 42. El vocabulario incluye las palabras que aparecen al menos dos veces en entrenamiento mas los tokens especiales `<PAD>`, `<UNK>`, `<BOS>` y `<EOS>`, totalizando 48.772 entradas. La tokenizacion es por espacios en blanco, de modo que la puntuacion queda pegada a la palabra. Todo el cuaderno se ejecuto en aproximadamente 6,5 horas sobre una unica GPU NVIDIA RTX 4000 Ada para portatiles.

## Capacidades

- Generacion de texto a nivel de palabra en ingles sencillo, limitada al dominio de TinyStories.
- Prediccion de la siguiente palabra con contexto corto (n-grama) o con el prefijo completo de la historia (LSTM).
- Decodificacion greedy de hasta 50 palabras mediante la funcion `generate` de `models.py`.
- Carga de pesos sin necesidad del cuaderno, a traves de `load_model` y `generate`.
- Reproduccion completa del experimento con el cuaderno `neural_lm_revised.ipynb` (opciones `FORCE_RETRAIN` y `DEBUG`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Docencia de modelado del lenguaje: el repositorio sirve como practica guiada para explicar la diferencia entre un modelo n-grama neuronal y un LSTM autorregresivo con los mismos datos y metrica.
- Estudio del efecto del dropout en RNNs: las variantes `lstm_base`, `lstm_word_dropout` y `lstm_var_dropout` permiten reproducir la comparacion entre dropout estandar y variational dropout con perplejidades medidas y curvas por epoca.
- Analisis del tamano de contexto: comparar `ngram_k2` y `ngram_k4` cuantifica cuanto aporta ampliar la ventana de contexto en un modelo sin memoria recurrente.
- Practicas de evaluacion estadistica: los intervalos de confianza al 95% obtenidos por bootstrap a nivel de historia sobre 883.088 objetivos de test sirven de ejemplo de evaluacion rigurosa con incertidumbre.
- Generacion de cuentos infantiles sinteticos muy simples para pruebas de pipelines o demos, aceptando que la calidad es limitada y repetitiva.
- Punto de partida para experimentos propios: reutilizar `models.py` y el vocabulario para entrenar variantes con otros hiperparametros sobre TinyStories.
- Reproducibilidad en hardware modesto: el entrenamiento completo cabe en una GPU de portatil en unas 6,5 horas, lo que lo hace viable en aulas sin clústeres.

## Benchmarks y rendimiento

Resultados de perplejidad de test publicados en la model card (menor es mejor; todos los modelos predicen los mismos 883.088 objetivos de test; una prediccion uniforme daria 48.772):

| Modelo | Carpeta | Parametros | PPL test (5 epocas) | PPL test (hasta 15 epocas) |
|---|---|---|---|---|
| n-grama, k=2 | `ngram_k2` | 31,4M | 48,48 [47,82; 49,15] | — |
| n-grama, k=4 | `ngram_k4` | 31,5M | 42,34 [41,69; 42,99] | — |
| n-grama, k=4 + LR decay | `ngram_k4_plateau` | 31,5M | 39,91 | — |
| LSTM baseline | `lstm_base` | 39,1M | 15,53 [15,32; 15,75] | 14,81 (mejor epoca 10) |
| LSTM + word dropout (0,1) | `lstm_word_dropout` | 39,1M | 16,03 | 14,28 (mejor epoca 13) |
| LSTM + variational dropout (0,3) | `lstm_var_dropout` | 39,1M | 16,05 | 13,01 (mejor epoca 15) |
| LSTM, E=128 (igualado en tamano al n-grama k=4) | `lstm_matched_e128` | 32,6M | 16,81 | — |

## Requisitos de hardware

- Inferencia en CPU perfectamente viable: los modelos tienen entre 31 y 39 millones de parametros, por lo que caben en memoria RAM convencional (del orden de cientos de MB en float32).
- Entrenamiento completo realizado en una unica NVIDIA RTX 4000 Ada para portatiles en unas 6,5 horas; cualquier GPU consumer reciente (RTX 3060 o superior) deberia bastar.
- VRAM estimada para inferencia: inferior a 1 GB en float32 para cualquiera de las variantes.
- Despliegue mediante PyTorch directamente, cargando los `.pt` con `models.py`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en GGUF ni safetensors.
- Latencia y throughput no disponibles; al ser un LSTM de una capa y un MLP pequeno, la generacion greedy de 50 palabras es practicamente instantanea en CPU.
- Dependencias: `torch`, `datasets`, `numpy`, `pandas`, `matplotlib`, `jupyter` para reproducir el cuaderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `moujar/lm-tinystories` (LSTM var. dropout) | 39,1M | prefijo completo | 13,01 | MIT | Hugging Face |
| `moujar/lm-tinystories` (n-grama k=4) | 31,5M | 4 palabras | 39,91 | MIT | Hugging Face |
| Modelos del paper TinyStories (Eldan y Li, 2023) | 1M–33M | variable | no disponible en esta ficha | no disponible | paper arXiv |
| GPT-2 small | 124M | 1.024 tokens | no comparable (otro corpus) | MIT | Hugging Face |

La comparacion directa con modelos de proposito general no es significativa: la perplejidad de este repositorio se mide sobre el vocabulario cerrado de TinyStories y no es trasladable a otros corpus.

## Limitaciones y advertencias

- Vocabulario a nivel de palabra construido solo con TinyStories: los modelos fallan con texto ordinario y cualquier palabra fuera del vocabulario se mapea a `<UNK>`.
- Un unico seed de entrenamiento; los intervalos de confianza solo reflejan el muestreo del conjunto de test, no la variabilidad entre ejecuciones.
- La generacion greedy se repite, especialmente en los modelos n-grama.
- No son generadores de proposito general: el propio autor los describe como modelos didacticos.
- Tokenizacion por espacios: la puntuacion queda adherida a la palabra, lo que limita el postprocesado.
- Solo ingles; sin capacidades multilingues.
- Licencia MIT, por lo que el uso comercial esta permitido, pero la calidad y el dominio tan restringido hacen inviable su uso en produccion mas alla de demos o pruebas.
- Riesgo alto de alucinacion y de incoherencia fuera del estilo de TinyStories.
- No se publican pesos en formatos de inferencia optimizados (GGUF, safetensors, ONNX), lo que complica el despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moujar/lm-tinystories
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper de variational dropout (Gal y Ghahramani, NeurIPS 2016): no disponible como enlace directo en la informacion proporcionada
