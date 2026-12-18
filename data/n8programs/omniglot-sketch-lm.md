# N8Programs/omniglot-sketch-lm

## Resumen

omniglot-sketch-lm es un modelo de generación incondicional de imágenes desarrollado por N8Programs. Se compone de dos piezas: un transformer autorregresivo de 54,9 millones de parámetros que modela secuencias de tokens de imagen discretos, y un autoencoder convolucional con cuello de botella FSQ (niveles 7, 5, 5, 5, 5; 4.375 códigos) que convierte imágenes de 32×32 píxeles en 64 tokens sobre una rejilla de 8×8. El transformer se preentrenó con unos 10.000 millones de tokens procedentes de 1.960.634 bocetos de 13 fuentes públicas (EMNIST, Quick Draw!, KanjiVG, CROHME, entre otras) y se evaluó en Omniglot, un conjunto que nunca vio durante el preentrenamiento.

El interés del modelo radica en su formulación: cada imagen se representa como una secuencia de 130 tokens (inicio de imagen, 64 pares posición-código en orden arbitrario y fin de imagen). Como la posición se indica explícitamente antes de cada código, el modelo puede muestrear o puntuar una imagen en cualquier orden y condicionar sobre cualquier subconjunto de códigos ya conocidos. Esa propiedad permite usarlo como modelo de densidad para clasificación one-shot: la versión ajustada con pares de dibujos de un mismo carácter alcanza un 3,0 % de error en las 400 pruebas oficiales de 20 vías de Lake et al. (2015), frente al 3,3 % del modelo BPL de referencia.

Se distribuye con pesos en fp32 en formato PyTorch y también como checkpoint estándar de `Qwen3ForCausalLM` en safetensors, bajo licencia MIT, con código de entrenamiento, evaluación y una demo en navegador con pesos de 8 bits sobre WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo sobre tokens de imagen discretos (FSQ); autoencoder convolucional con cuello de botella FSQ como tokenizador |
| Parametros totales | 54.903.296 (transformer); parametros del autoencoder no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.032 tokens por documento de preentrenamiento (BOS + 31 imágenes + EOS); una imagen ocupa 130 tokens; ventana máxima del modelo no disponible |
| Tipos de cuantizacion | fp32 (pesos publicados); pesos de 8 bits en la demo web; no se documentan otros formatos |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_final.pt`, fp32) y safetensors (`model.safetensors` como checkpoint `Qwen3ForCausalLM`) |

## Arquitectura y entrenamiento

El transformer tiene 16 capas y anchura 512, con 54.903.296 parámetros. Opera sobre un vocabulario de 4.444 tokens: los identificadores 0 a 4374 son códigos FSQ; 4375 a 4438 son las 64 posiciones de la rejilla 8×8 en orden row-major (solo como entrada); 4439 y 4440 marcan inicio y fin de imagen; y 4441, 4442 y 4443 son BOS, EOS y PAD. Una imagen se codifica como token de inicio, 64 pares (posición, código) y token de fin. El modelo predice el código tras cada token de posición, de modo que la imagen puede generarse o puntuarse en cualquier orden. Durante el entrenamiento las posiciones se permutaron aleatoriamente para cada imagen y la pérdida se calculó únicamente sobre los tokens de código.

El preentrenamiento usó aproximadamente 10.000 millones de tokens de 1.960.634 imágenes de 32×32 procedentes de 13 fuentes públicas: EMNIST, HASYv2, Devanagari Handwritten Character Dataset, Kannada-MNIST, Arabic Handwritten Characters Dataset, BanglaLekha-Isolated, Quick Draw!, KanjiVG, Make Me a Hanzi, CROHME, Detexify, UJI Pen Characters v2 y Pen-Based Recognition of Handwritten Digits. Cada documento de preentrenamiento es BOS, 31 imágenes y EOS (4.032 tokens). El preentrenamiento terminó con una pérdida de validación de 3,526 nats por token de código (3,575 en documentos de imágenes no relacionadas y 3,414 en documentos con estructura de clase). Existe una segunda variante ajustada durante una pasada sobre 366.320 documentos de dos imágenes del mismo carácter del conjunto de fondo de Omniglot, con las dos imágenes compartiendo orden de posiciones. El autoencoder se afinó sobre imágenes deformadas (warped) respecto a su versión inicial. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación incondicional de imágenes de 32×32 píxeles (bocetos, caracteres manuscritos, símbolos) mediante muestreo autorregresivo de códigos FSQ.
- Muestreo y puntuación en orden arbitrario: la imagen puede generarse posición a posición en cualquier secuencia.
- Condicionamiento parcial: permite fijar un subconjunto de códigos y completar el resto, lo que habilita tareas de inpainting sobre la rejilla 8×8.
- Modelado de densidad utilizable para clasificación one-shot: la puntuación log p(Q|R) + log p(R|Q) − log p(R) sirve para comparar una consulta con un ejemplo de clase.
- Ajuste fino supervisado sobre pares de imágenes de un mismo carácter para mejorar la discriminación one-shot.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-turno ni capacidades multilingües de texto: es un modelo de imagen, no un modelo de lenguaje natural.
- No incluye modo de razonamiento (thinking) ni capacidades de visión sobre imágenes de entrada en sentido convencional; la entrada son tokens de imagen ya tokenizados por el autoencoder.

## Casos de uso

- Clasificación one-shot de caracteres y símbolos: la variante ajustada con pares alcanza un 3,0 % de error en las 400 pruebas de 20 vías de Omniglot, por lo que puede emplearse como clasificador de referencia para evaluación de modelos de aprendizaje one-shot.
- Generación de bocetos sintéticos para aumento de datos: el modelo muestrea imágenes nuevas de 32×32 a partir de la distribución aprendida, útil para ampliar corpus de caracteres manuscritos en dominios con pocos ejemplos.
- Investigación en modelos de densidad sobre imágenes discretas: la formulación posición-código con orden aleatorio permite estudiar el efecto del orden de generación y comparar con modelos autorregresivos row-major clásicos.
- Reconstrucción parcial de dibujos (inpainting sobre rejilla 8×8): fijando los códigos de las posiciones conocidas, el modelo completa las restantes, aplicable a restauración de trazos incompletos.
- Prototipado de interfaces de dibujo en navegador: la demo con pesos de 8 bits sobre WebGPU permite ejecutar el modelo localmente sin servidor, útil para validar ideas de interacción antes de desplegar en producción.
- Evaluación de tokenizadores de imagen: el autoencoder FSQ con 4.375 códigos en rejilla 8×8 sirve como banco de pruebas para medir fidelidad de reconstrucción y tasa de compresión (64 códigos por imagen de 32×32).
- Estudio de transferencia entre dominios de escritura: al no incluir Omniglot en el preentrenamiento, el modelo permite medir cuánto generaliza un transformer de tokens de imagen a un conjunto de caracteres no visto.

## Benchmarks y rendimiento

Clasificación one-shot en las 400 pruebas oficiales de 20 vías de Omniglot (Lake et al., 2015). La puntuación de una imagen de test Q frente a un ejemplo de clase R es log p(Q|R) + log p(R|Q) − log p(R), con cada log-probabilidad promediada sobre K órdenes aleatorios de las 64 posiciones.

| Modelo | Omniglot visto en entrenamiento | K | Error |
|---|---|---|---|
| Preentrenado | ninguno | 32 | 7,0 % a 8,0 % (tres ejecuciones con órdenes distintos) |
| Ajustado con pares | conjunto de fondo | 32 | 3,75 % (15/400) |
| Ajustado con pares | conjunto de fondo | 256 | 3,0 % (12/400) |
| BPL (Lake et al., 2015) | conjunto de fondo | no disponible | 3,3 % (13/400) |

Con 400 pruebas, una prueba equivale a 0,25 %. El preentrenamiento terminó con una pérdida de validación de 3,526 nats por token de código (3,575 en documentos de imágenes no relacionadas, 3,414 en documentos con estructura de clase). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en fp32 para el transformer (54,9 M de parámetros × 4 bytes); el autoencoder añade una cantidad no documentada. En la demo con pesos de 8 bits el consumo es inferior a 0,1 GB para el transformer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para el transformer en fp32; el autoencoder y el pipeline completo requieren más memoria, no cuantificada en la documentación.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU mediante WebGPU con pesos de 8 bits.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` cargando la subcarpeta `spark-gpt/checkpoints/sketch50m_10b/hf`; scripts propios del repositorio de código para generación y evaluación; demo en navegador con WebGPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño reducido del modelo (16 capas, anchura 512) sugiere inferencia rápida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / representacion | Rendimiento Omniglot one-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniglot-sketch-lm (ajustado con pares) | 54,9 M (transformer) + autoencoder FSQ | 4.032 tokens por documento; imagen = 130 tokens; 4.375 códigos FSQ | 3,0 % error (K=256) | MIT | Hugging Face y GitHub |
| omniglot-sketch-lm (preentrenado) | 54,9 M (transformer) + autoencoder FSQ | igual que arriba | 7,0 % a 8,0 % error (K=32) | MIT | Hugging Face y GitHub |
| BPL (Lake et al., 2015) | no disponible (modelo bayesiano de programas) | no aplica (no es red neuronal) | 3,3 % error | no disponible | implementaciones de terceros |
| Otros modelos autorregresivos de tokens de imagen (p. ej. enfoques VQ-GAN + transformer) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos autorregresivos de tokens de imagen en la información proporcionada; la única referencia cuantitativa es BPL de Lake et al. (2015).

## Limitaciones y advertencias

- Resolución fija de 32×32 píxeles y rejilla de 8×8: no admite imágenes de mayor tamaño sin rediseñar el tokenizador.
- El modelo es de imagen, no de texto: no tiene capacidades de comprensión o generación de lenguaje natural, tool calling ni agentes.
- Riesgo de artefactos en la generación: al ser un modelo autorregresivo sobre códigos discretos, los errores de predicción de códigos se traducen en trazos deformados o incompletos; no se documenta una métrica de fidelidad de reconstrucción del autoencoder.
- Sesgos de los datos: el corpus de preentrenamiento procede de 13 fuentes con distribuciones de escritura y símbolos desbalanceadas (predominio de caracteres latinos y dígitos frente a otras escrituras), lo que puede sesgar la generación hacia esos dominios.
- Restricción de licencia en los datos: aunque el modelo se publica bajo MIT, una de las fuentes del corpus (CROHME) se ofrece solo para uso académico y de investigación, no comercial; conviene revisar las licencias de las 13 fuentes antes de un uso comercial del modelo entrenado con ellas.
- El ajuste con pares utiliza el conjunto de fondo de Omniglot; los resultados one-shot no son comparables con modelos que no han visto Omniglot en ninguna fase.
- No se documenta el comportamiento del modelo fuera del dominio de bocetos y caracteres manuscritos; no hay evaluación en imágenes naturales ni en fotografías.
- La ventana máxima de contexto del transformer no está especificada más allá de los 4.032 tokens de los documentos de preentrenamiento, por lo que no se garantiza el comportamiento con secuencias más largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/N8Programs/omniglot-sketch-lm
- Corpus de preentrenamiento: https://huggingface.co/datasets/N8Programs/omniglot-sketch-lm-pretraining-corpus
- Repositorio de código, entrenamiento y evaluación: https://github.com/N8python/omniglot-sketch-lm
- Demo en navegador (WebGPU, pesos de 8 bits): https://n8programs.com/omniglot-sketch-lm-demo/
- Referencia del benchmark one-shot: Lake et al. (2015), "Human-level concept learning through probabilistic program induction" (no se proporciona URL en la información disponible)
