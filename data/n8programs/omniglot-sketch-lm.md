# N8Programs/omniglot-sketch-lm

## Resumen

omniglot-sketch-lm es un modelo de generación incondicional de imágenes desarrollado por N8Programs. No es un modelo de lenguaje convencional: es un transformer autorregresivo de 55 millones de parámetros que opera sobre tokens discretos de imagen en lugar de tokens de texto. Concretamente, genera dibujos de trazo de 32×32 píxeles (caracteres manuscritos, símbolos y garabatos) prediciendo códigos de un cuantizador FSQ sobre una rejilla de 8×8. El modelo se entrenó con unos 10.000 millones de tokens de imágenes de 32×32 y se evalúa en Omniglot, un conjunto que nunca vio durante el preentrenamiento.

La relevancia del proyecto es doble. Por un lado, demuestra que un transformer pequeño (16 capas, anchura 512) puede aprender una distribución rica sobre dibujos de trazo con un vocabulario de solo 4.444 tokens. Por otro, sirve como banco de pruebas para aprendizaje one-shot: la variante afinada sobre pares de dibujos de la misma clase alcanza un 3,0 % de error en las 400 pruebas oficiales de 20 vías de Lake et al. (2015), frente al 3,3 % del modelo BPL de referencia.

El repositorio incluye tanto los pesos en precisión completa (fp32) como una versión en formato `Qwen3ForCausalLM` estándar, además del autoencoder que convierte píxeles en tokens. Todo el código de entrenamiento, generación y evaluación está publicado en GitHub, y existe una demo en navegador con pesos de 8 bits que corre localmente sobre WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo decoder-only (formato `Qwen3ForCausalLM`) sobre tokens discretos de imagen; tokenizador convolucional con cuello de botella FSQ |
| Parametros totales | 54.903.296 (55M) en el modelo de lenguaje; el autoencoder no reporta recuento en la informacion disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.032 tokens por documento de preentrenamiento (BOS + 31 imagenes de 130 tokens + EOS); una imagen ocupa 130 tokens |
| Tipos de cuantizacion | pesos fp32 publicados; demo en navegador con pesos de 8 bits; no se detallan otros formatos |
| Idiomas soportados | no disponible (el modelo no procesa texto; trabaja con imagenes de trazo) |
| Licencia | MIT (los datasets de origen conservan sus propias licencias; CROHME es solo para uso academico/investigacion) |
| Formato de pesos | `model_final.pt` (state dict fp32 del entrenador) y `model.safetensors` (checkpoint compatible con `transformers`); `best.pt` para el autoencoder |

## Arquitectura y entrenamiento

El modelo de lenguaje es un transformer decoder-only de 16 capas y anchura 512, con 54.903.296 parámetros, entrenado con pérdida de entropía cruzada exclusivamente sobre los tokens de código (no sobre los tokens de posición). Cada imagen se serializa como 130 tokens: un token de inicio de imagen, 64 pares (posición, código) con las 64 posiciones en orden aleatorio, y un token de fin de imagen. Esta permutación aleatoria por imagen en cada paso de entrenamiento permite muestrear o puntuar una imagen en cualquier orden y condicionar sobre cualquier subconjunto de códigos. Un documento de preentrenamiento es BOS, 31 imágenes y EOS (4.032 tokens).

El tokenizador es un autoencoder convolucional con cuello de botella FSQ de niveles (7, 5, 5, 5, 5), lo que da 4.375 códigos sobre una rejilla de 8×8. Una imagen de 32×32 se representa con 64 códigos. El vocabulario total es de 4.444 tokens: 0–4374 para códigos FSQ, 4375–4438 para posiciones de la rejilla, 4439–4440 para inicio y fin de imagen, y 4441–4443 para BOS, EOS y PAD. El corpus de preentrenamiento son 1.960.634 imágenes de 13 fuentes públicas (EMNIST, HASYv2, Devanagari, Kannada-MNIST, Arabic Handwritten Characters, BanglaLekha-Isolated, Quick Draw!, KanjiVG, Make Me a Hanzi, CROHME, Detexify, UJI Pen Characters v2 y Pen-Based Recognition of Handwritten Digits). Ninguna imagen de Omniglot aparece en el preentrenamiento ni en el entrenamiento del autoencoder. La variante afinada se entrenó sobre el conjunto de fondo de Omniglot (30 alfabetos, 366.320 documentos de dos imágenes) en una sola pasada.

## Capacidades

- Generación incondicional de dibujos de trazo de 32×32 píxeles (caracteres manuscritos, símbolos, garabatos) mediante muestreo autorregresivo de códigos FSQ.
- Puntuación de verosimilitud de imágenes: el modelo puede calcular log-probabilidades de una imagen completa o de subconjuntos de códigos.
- Generación y puntuación en orden arbitrario: gracias a la permutación aleatoria de posiciones, cualquier subconjunto de códigos puede darse como contexto.
- Clasificación one-shot: la variante afinada sobre pares puntúa la similitud entre dos dibujos mediante log p(Q|R) + log p(R|Q) − log p(R), promediado sobre K órdenes aleatorios.
- Razonamiento sobre estructura de imagen: el modelo aprende dependencias globales entre posiciones pese a predecir código a código.
- No soporta tool calling, function calling, agentes, texto, visión natural ni audio; su dominio es exclusivamente el trazo binario de 32×32.

## Casos de uso

- Investigación en aprendizaje one-shot: reproducción de las 400 pruebas oficiales de 20 vías de Lake et al. (2015) para comparar meta-aprendizaje bayesiano (BPL) con modelos neuronales generativos, usando los scripts de evaluación del repositorio.
- Estudio de tokenización discreta de imágenes: análisis de cómo un cuantizador FSQ con 4.375 códigos sobre rejilla 8×8 afecta a la calidad de reconstrucción y a la modelización autorregresiva, sustituyendo el autoencoder por alternativas.
- Generación de datasets sintéticos de caracteres: producir dibujos de trazo sintéticos para aumentar corpus de reconocimiento de escritura a mano en dominios con pocos datos, dado que el modelo genera variaciones plausibles de glifos.
- Enseñanza y divulgación: la demo en navegador con pesos de 8 bits sobre WebGPU permite explicar generación autorregresiva y cuantización FSQ sin infraestructura de servidor.
- Prototipado de modelos generativos pequeños: con 55M de parámetros y pesos fp32 de ~1 GB, sirve como banco de pruebas para experimentar con órdenes de decodificación, temperaturas y esquemas de condicionamiento en hardware modesto.
- Investigación en representaciones no locales: estudiar el desajuste entre el campo receptivo del encoder (40 píxeles) y la celda de 4×4 píxeles de cada token, relevante para diseñar tokenizadores de imagen en modelos generativos mayores.
- Reproducibilidad de resultados publicados: el repositorio incluye logs de entrenamiento (`metrics.jsonl`), configuración completa y splits (`split.npz`), lo que permite replicar el 3,0 % de error con K=256.

## Benchmarks y rendimiento

Clasificación one-shot en las 400 pruebas oficiales de 20 vías de Omniglot (Lake et al., 2015). Cada prueba vale 0,25 %.

| Modelo | Omniglot en entrenamiento | K | Error |
|---|---|---|---|
| Pretrained | ninguno | 32 | 7,0 % – 8,0 % (tres ejecuciones con órdenes distintos) |
| Fine-tuned on pairs | conjunto de fondo | 32 | 3,75 % (15/400) |
| Fine-tuned on pairs | conjunto de fondo | 256 | 3,0 % (12/400) |
| BPL (Lake et al., 2015) | conjunto de fondo | — | 3,3 % (13/400) |

Pérdida de validación al final del preentrenamiento: 3,526 nats por token de código en el conjunto mixto (3,575 en documentos de imágenes no relacionadas, 3,414 en documentos con estructura de clase).

## Requisitos de hardware

- VRAM para inferencia: los pesos fp32 del modelo de lenguaje ocupan aproximadamente 220 MB (55M × 4 bytes); el autoencoder añade espacio adicional no detallado. En la práctica, menos de 1 GB en total para el pipeline completo en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; una RTX 3060 o superior es más que suficiente. Para la demo en navegador no se necesita GPU dedicada si el navegador soporta WebGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU para generación de una sola imagen.
- Opciones de despliegue: `transformers` (carga del checkpoint `Qwen3ForCausalLM` desde el subdirectorio `hf/`), scripts propios del repositorio de GitHub, y demo WebGPU con pesos de 8 bits. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de texto y requiere el autoencoder para decodificar píxeles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Error one-shot Omniglot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| omniglot-sketch-lm (fine-tuned) | 55M | 4.032 tokens | Generación y puntuación de trazos 32×32 | 3,0 % (K=256) | MIT | Hugging Face + GitHub + demo |
| BPL (Lake et al., 2015) | no aplica (modelo bayesiano) | no aplica | Clasificación one-shot | 3,3 % | no disponible | implementaciones de terceros |
| Pretrained omniglot-sketch-lm | 55M | 4.032 tokens | Generación incondicional y puntuación | 7,0 %–8,0 % (K=32) | MIT | Hugging Face + GitHub |

No se dispone de datos de otros modelos generativos de trazo de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo conoce dibujos de línea blancos sobre negro de 32×32 píxeles; no genera imágenes naturales, color, texto ni otros formatos.
- Token no local: el campo receptivo del encoder (40 píxeles) es mucho mayor que la celda de 4×4 píxeles de cada token, de modo que un token no representa una región local; esto complica la interpretación y el condicionamiento espacial fino.
- Riesgo de alucinación estructural: al ser un modelo generativo autorregresivo, puede producir trazos incoherentes o glifos inexistentes, especialmente fuera de la distribución de entrenamiento.
- Licencias de los datos de origen: aunque los pesos son MIT, uno de los corpus de preentrenamiento (CROHME) es solo para uso académico y de investigación, no comercial; conviene revisar la procedencia antes de usar el modelo en producción comercial.
- Sesgos de corpus: la distribución de 13 fuentes públicas puede sobrerrepresentar ciertos alfabetos o estilos de trazo (por ejemplo, dígitos manuscritos frente a caracteres CJK), lo que sesga la generación hacia esas clases.
- Sin soporte de texto ni multilingüismo: no procesa instrucciones en lenguaje natural; cualquier uso requiere código específico para serializar y decodificar tokens.
- Reproducibilidad de la demo: la demo en navegador usa pesos de 8 bits, por lo que los resultados pueden diferir de los pesos fp32 publicados.
- Fecha de creación del repositorio: 2026-12-08, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/N8Programs/omniglot-sketch-lm
- Repositorio de código, entrenamiento y evaluación: https://github.com/N8python/omniglot-sketch-lm
- Demo en navegador (pesos de 8 bits, WebGPU): https://n8programs.com/omniglot-sketch-lm-demo/
- Referencia del benchmark one-shot: Lake et al., 2015 (no se proporciona URL directa en la información disponible)
