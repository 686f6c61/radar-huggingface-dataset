# edsongr/lab-tiny-ptbr-9M

## Resumen

lab-tiny-ptbr-9M es un modelo de lenguaje de 8.392.960 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que abarca siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M); esta ficha corresponde a la variante de 9M. El objetivo del estudio es comprobar si un modelo diminuto puede producir texto gramaticalmente correcto y narrativamente coherente en portugués cuando se entrena exclusivamente con cuentos infantiles.

El repositorio incluye dos variantes: una base de preentrenamiento, que continúa un texto a partir de un inicio como "Era uma vez", y una variante ajustada con SFT que genera cuentos o textos divulgativos sobre historia a partir de una petición estructurada con campos opcionales (tipo, público, personajes, tono, final, etc.). La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens.

Su relevancia es fundamentalmente metodológica: sirve como banco de pruebas de bajo coste para estudiar el orden en que emergen las capacidades lingüísticas (gramática antes que coherencia) en modelos muy pequenos y en un idioma distinto del inglés. No es un modelo orientado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 8.392.960 (6.295.808 sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch, sin transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de dimension 256, 8 capas y 4 cabezas de atencion, con contexto de 1024 tokens y vocabulario BPE propio de 8192 tokens. Usa RoPE para la codificacion posicional, RMSNorm en las normalizaciones y un MLP con activacion GELU de factor de expansion 4x. Los embeddings de entrada y salida estan compartidos, lo que explica la diferencia entre los 8,39M de parametros totales y los 6,30M sin embeddings. El codigo del modelo vive en `model.py` y no depende de la libreria `transformers`.

El preentrenamiento consistio en 3 epocas (2,03 mil millones de tokens) sobre aproximadamente 3 GB de texto (676M tokens) procedente de tres fuentes a partes iguales: cuentos y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste SFT se realizo sobre 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y con la perdida calculada solo sobre la respuesta. Alrededor del 1,5% de los datos de preentrenamiento y el 1,4% de los de SFT proceden de Gemini Flash-Lite y no se redistribuyen. Los logs y la configuracion estan en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generacion de texto en portugues de Brasil: continuacion de texto (variante base) y generacion condicionada por peticion (variante SFT).
- Generacion de cuentos infantiles con control de atributos: tipo, publico (de 3 a 5, 6 a 8, 9 a 11 y 12 a 14 anos), palabras clave, personajes, escenario, tono, estilo, problema, caracteristicas, final y tamano.
- Generacion de textos divulgativos sobre historia con campos como tema, foco, publico, formato, analogia, palabra clave, tono y tamano.
- Gramatica basica del portugues: el estudio reporta que la gramatica emerge antes que la coherencia, siguiendo el patron del TinyStories original.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Sin capacidades multilingues: unicamente portugues de Brasil.

## Casos de uso

- Investigacion sobre emergencia de capacidades linguisticas: el modelo permite estudiar con recursos minimos en que punto de escala aparece la gramatica frente a la coherencia, comparando las siete variantes del estudio sobre los mismos datos y en el mismo orden.
- Banco de pruebas de tokenizadores BPE para portugues: su vocabulario propio de 8192 tokens sirve para evaluar el impacto del tokenizador en lenguas con morfologia rica en un regimen de datos muy limitado.
- Generacion de cuentos infantiles controlados con fines de investigacion: la variante SFT acepta campos de publico y tono, lo que permite generar corpus sinteticos etiquetados por franja de edad para experimentos de filtrado o clasificacion.
- Docencia y divulgacion: un modelo de 8,4M de parametros que se ejecuta en CPU es util para explicar en clase el ciclo completo de preentrenamiento, SFT y evaluacion sin infraestructura de GPU.
- Estudio de contaminacion y procedencia de datos: dado que parte del corpus procede de modelos generadores (Gemma 3, Gemini Flash-Lite), sirve como caso practico para analizar la herencia de sesgos y artefactos de datos sinteticos en modelos diminutos.
- Referencia para replicaciones en otras lenguas: el pipeline (datos, siete tamanos, evaluacion con juez LLM) es reutilizable como plantilla metodologica para lenguas de bajos recursos.
- Pruebas de herramientas de inferencia ligera: util para validar cargadores de safetensors y scripts de generacion propios en entornos con menos de 1 GB de RAM.

## Benchmarks y rendimiento

Los unicos datos publicados son las perdidas de validacion y una evaluacion con juez LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de 70 peticiones, con notas de 1 a 5.

| Metrica | lab-tiny-ptbr-9M (SFT) | Textos de referencia (generador) |
|---|---|---|
| Perdida de validacion (preentrenamiento) | 1,997 | No disponible |
| Perdida (SFT) | 1,873 | No disponible |
| Nota media | 2,61 | 4,51 |
| Coherencia | 2,01 | No disponible |
| Adecuacion al publico | 3,00 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala que ningun modelo del estudio escribe textos coherentes de forma consistente y que la coherencia queda muy por debajo de la del estudio TinyStories original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (8,4M de parametros); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente. Una RTX 4090 o A100 estarian enormemente sobredimensionadas.
- Cabe en cualquier GPU consumer y se ejecuta tambien en CPU sin problemas.
- Opciones de despliegue: al no usar `transformers`, el despliegue se realiza con el codigo propio del repositorio (`model.py` y `gerar.py`) sobre PyTorch, `tokenizers` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera generacion en tiempo real en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab-tiny-ptbr-9M | 8,39M | 1024 | pt-BR | Apache-2.0 | Hugging Face (pesos safetensors, codigo propio) |
| lab-tiny-ptbr-1M (mismo estudio) | 1M aprox. | 1024 | pt-BR | Apache-2.0 | Hugging Face |
| lab-tiny-ptbr-33M (mismo estudio) | 33M aprox. | 1024 | pt-BR | Apache-2.0 | Hugging Face |
| TinyStories original (Eldan y Li) | 1M-33M | No disponible | Ingles | No disponible | No disponible como pesos publicos unicos |

La comparacion mas directa es con las otras seis variantes del mismo estudio, que comparten datos, orden de entrenamiento y tokenizador, lo que permite aislar el efecto de la escala. Frente al TinyStories original en ingles, el autor reporta coherencia notablemente inferior. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y hechos historicos erroneos; la nota media de coherencia es 2,01 sobre 5.
- Dominio restringido: entrenado solo con cuentos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas), con el riesgo de reproducir estereotipos presentes en esos corpus.
- Riesgo alto de alucinacion, especialmente en los textos sobre historia, donde el autor reconoce errores factuales.
- Contexto limitado a 1024 tokens y vocabulario de solo 8192 tokens, lo que restringe la longitud y la riqueza lexica de las salidas.
- Unico idioma soportado: portugues de Brasil; no hay capacidades multilingues.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos generados en el estudio con Gemini Flash-Lite no se redistribuyen y los datasets de origen tienen sus propias licencias (TinyStories-pt-BR bajo CDLA-Sharing-1.0, Historinhas bajo Apache-2.0); conviene revisarlas antes de cualquier uso derivado.
- No usa `transformers`, por lo que no es compatible directamente con pipelines estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-9M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
