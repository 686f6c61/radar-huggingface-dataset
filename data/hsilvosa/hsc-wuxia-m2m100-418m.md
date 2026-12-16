# hsilvosa/hsc-wuxia-m2m100-418m

## Resumen

hsc-wuxia-m2m100-418m es un modelo de traduccion automatica chino-ingles especializado en literatura wuxia y xianxia, desarrollado por hsilvosa como parte de un Trabajo de Fin de Grado en Ingenieria de Datos (Universidade da Coruna). Se trata de un ajuste fino completo de la arquitectura seq2seq de facebook/m2m100_418M (483,9 millones de parametros), orientado a resolver un problema concreto: la traduccion de novelas web chinas de artes marciales y fantasia, un dominio con vocabulario y estructuras muy particulares que los modelos de traduccion genericos manejan con dificultad.

El modelo es relevante porque demuestra que un ajuste fino de dominio sobre un modelo multilingue de tamano moderado puede multiplicar la calidad de traduccion en un nicho especifico: en el conjunto de prueba de la tesis, SacreBLEU pasa de 5,10 a 33,09 y COMET de 56,17 a 78,52. Con licencia MIT y pesos en safetensors, es directamente desplegable con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100), ajuste fino completo |
| Parametros totales | 483.905.536 (~484 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; admite cuantizacion estandar via transformers) |
| Idiomas soportados | chino a ingles (traduccion; el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/m2m100_418M |
| Tamano del repositorio | 1,9 GB |
| Pipeline | translation (text2text-generation) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura M2M100 de Facebook: un transformer encoder-decoder con 12 capas de encoder y 12 de decoder, aproximadamente 484 millones de parametros, disenado originalmente para traduccion multilingue directa entre pares de idiomas sin pasar por ingles. El ajuste fino fue completo sobre toda la arquitectura (no se congelaron capas), lo que permite adaptar tanto el vocabulario de dominio como los patrones sintacticos del wuxia.

El entrenamiento se realizo sobre un corpus paralelo chino-ingles privado de novelas wuxia y xianxia, creado para la tesis y no distribuido publicamente por restricciones de derechos de autor literarios. Los hiperparametros documentados son: optimizador AdamW, learning rate 2e-5, weight decay 0,01, hasta 10 epocas con early stopping segun la perdida de validacion, batch size 16 por dispositivo, longitud maxima de secuencia de 128 tokens y semilla 42. No se documenta el numero total de tokens de entrenamiento ni si hubo tecnicas adicionales como RLHF o DPO.

## Capacidades

- Traduccion chino-ingles de texto literario, con especializacion en el dominio wuxia y xianxia.
- Traduccion de frases y parrafos cortos (hasta 128 tokens de entrada).
- Manejo de terminologia literaria y narrativa propia del genero: nombres de tecnicas marciales, titulos honorificos, descripciones de paisajes y acciones.
- Generacion seq2seq condicionada por idioma, con control del idioma destino mediante `forced_bos_token_id`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada a la direccion chino a ingles en la practica documentada.

## Casos de uso

- Traduccion de novelas web wuxia y xianxia: el modelo traduce capitulos o fragmentos del chino al ingles con calidad muy superior a la del modelo base en este dominio (SacreBLEU 33,09 frente a 5,10), lo que lo hace adecuado para editoriales digitales o plataformas de lectura que quieran ofrecer versiones en ingles de obras chinas.
- Localizacion de videojuegos de tematica marcial: los dialogos, nombres de habilidades y descripciones de objetos comparten el vocabulario del genero; el modelo puede integrarse en un pipeline de localizacion asistida con revision humana.
- Subtitulado de series y peliculas de artes marciales: traduccion de dialogos cortos (por debajo de 128 tokens) en un flujo semi-automatico donde un editor revisa la salida.
- Investigacion en traduccion automatica de dominio: el modelo y sus metricas sirven como referencia para experimentos de ajuste fino de modelos seq2seq en generos literarios con corpus limitados.
- Creacion de corpus paralelos asistida: traduccion automatica de novelas chinas para generar borradores que luego se corrigen y se usan como datos de entrenamiento de modelos mayores.
- Prototipado academico y docencia: por su tamano moderado (484 M de parametros) y licencia MIT, es un ejemplo reproducible de flujo completo de ajuste fino, evaluacion con SacreBLEU, chrF, ROUGE-L, METEOR y COMET, y publicacion en Hugging Face.
- Traduccion de documentacion o material de fansubs de tematica wuxia: comunidades de fans que traducen contenido chino pueden desplegar el modelo en local con recursos modestos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba paralelo wuxia de la tesis:

| Metrica | Modelo base (m2m100_418M) | Modelo ajustado (hsc-wuxia-m2m100-418m) | Delta |
|---|---|---|---|
| SacreBLEU | 5,10 | 33,09 | +27,99 |
| chrF | 25,19 | 53,24 | +28,05 |
| ROUGE-L | 27,27 | 60,07 | +32,80 |
| METEOR | 24,16 | 59,03 | +34,87 |
| COMET | 56,17 | 78,52 | +22,35 |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K, WMT, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,9 GB de pesos mas memoria de activaciones; en fp16/bf16 alrededor de 1 GB; en cuantizacion de 8 bits por debajo de 600 MB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para fp16 (GTX 1660, RTX 3050, RTX 4090, A100, H100); el modelo es pequeno y no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: transformers (metodo documentado en la model card), servidores de inferencia compatibles con transformers (por ejemplo TGI o vLLM si se exporta a un formato soportado), y despliegue en CPU via ONNX si se convierte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (484 M) se espera una latencia de decenas de milisegundos por frase corta en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsc-wuxia-m2m100-418m | ~484 M | 128 tokens | Wuxia/xianxia zh-en | MIT | Hugging Face |
| facebook/m2m100_418M | ~484 M | 128 tokens (configuracion base) | Traduccion multilingue general | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | ~77 M | ~512 tokens | Traduccion general zh-en | CC-BY-4.0 (segun variante) | Hugging Face |
| NLLB-200-distilled-600M | ~600 M | 512 tokens | Traduccion multilingue general | CC-BY-NC-4.0 | Hugging Face |

El modelo ajustado supera ampliamente al base en su dominio especifico (SacreBLEU 33,09 frente a 5,10), pero no hay datos publicados que permitan compararlo con opus-mt-zh-en o NLLB en el mismo conjunto de prueba wuxia. Para traduccion general fuera del dominio wuxia, los modelos multilingues generales probablemente sean mas robustos.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino esta orientado a wuxia/xianxia; el rendimiento fuera de ese genero no esta documentado y puede degradarse.
- Longitud de contexto limitada a 128 tokens, insuficiente para parrafos largos o capitulos completos sin dividir el texto en fragmentos.
- El corpus de entrenamiento es privado y no verificable publicamente, lo que dificulta reproducir el entrenamiento o auditar los datos.
- Riesgo de alucinacion y errores de traduccion en terminos inventados o nombres propios poco frecuentes, como ocurre en cualquier modelo seq2seq.
- Sesgos potenciales heredados del modelo base facebook/m2m100_418M y del corpus literario utilizado.
- Solo se documenta la direccion chino a ingles; no hay evidencia de calidad en otras direcciones.
- Licencia MIT permisiva para uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene revisar antes de un despliegue comercial.
- El modelo tiene muy pocas descargas (11) y ningun "like", por lo que no cuenta con validacion de la comunidad.
- No se han publicado evaluaciones con jueces humanos ni comparaciones con sistemas comerciales de traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-m2m100-418m
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Repositorio del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia
- Paper de M2M100: https://arxiv.org/abs/2010.11105
