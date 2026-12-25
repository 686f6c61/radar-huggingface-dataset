# billingsmoore/tibetan-ocr-all4-easter2

## Resumen

tibetan-ocr-all4-easter2 es un modelo de reconocimiento optico de caracteres (OCR) para tibetano a nivel de linea, publicado por billingsmoore. Se basa en la arquitectura Easter2.0 (convoluciones 1D con squeeze-and-excitation y decodificacion CTC) y se ha entrenado desde inicializacion aleatoria, sin modelo base previo.

El modelo resuelve un problema de nicho: la digitalizacion de texto tibetano en tres registros graficos distintos (tipografia moderna, xilografia y escritura manuscrita cursiva y semicursiva). Para ello se entrena de forma conjunta sobre cuatro corpus (KhyentseWangpo, Karmapa8, Drutsa y Betsug), con 89.249 lineas de entrenamiento y 9.929 de test. Con 6,2 millones de parametros y licencia Apache 2.0, es relevante porque ofrece una linea base reproducible para un idioma de bajos recursos, con evaluacion a nivel de caracter, silaba y palabra (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER).

Las imagenes de linea se redimensionan a 64x2048 px y la salida se decodifica de forma voraz (greedy) sobre la matriz CTC. El repositorio publica el estado del modelo en `safetensors`, el vocabulario CTC y la definicion del modelo en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con squeeze-and-excitation (Easter2.0) y decodificacion CTC |
| Parametros totales | 6.205.973 (6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR de imagen a texto; entrada 64x2048 px) |
| Tipos de cuantizacion | no disponible (pesos `safetensors` en precision del estado del modelo) |
| Idiomas soportados | tibetano (bo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `ctc_vocab.json` y `easter2.py` |

## Arquitectura y entrenamiento

Easter2.0 es una red de convoluciones 1D con bloques de squeeze-and-excitation y una cabeza CTC (trabajo original de Chaudhary & Bali, 2022). Esta implementacion se reimplemento sin aumento de datos TACo y sin CTC ponderado, para compartir procedimiento de entrenamiento con el otro modelo CTC del estudio. La entrada es una imagen de linea de 64x2048 px y la salida es una secuencia de caracteres mediante decodificacion greedy sobre la matriz CTC.

El entrenamiento parte de inicializacion aleatoria (sin modelo base) y combina cuatro corpus de registros distintos: KhyentseWangpo (tipografia moderna), Karmapa8 (xilografia), OCR-Drutsa (cursiva manuscrita) y OCR-Betsug (semicursiva manuscrita). Cada conjunto se divide 90/10 agrupando por pagina de origen, de forma que ninguna pagina aporta lineas a ambos splits. El total es de 89.249 lineas de entrenamiento y 9.929 lineas de test. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo. El protocolo: 16.000 pasos, warmup del 12,5 % (2.000 pasos), learning rate 1e-3, batch size efectivo de 128 (16 x 8 de acumulacion) y semilla 42. No se informa de uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto tibetano a nivel de linea a partir de imagenes (image-to-text).
- Soporte de tres registros graficos: tipografia moderna, xilografia y escritura manual cursiva y semicursiva.
- Decodificacion CTC greedy con vocabulario de caracteres publicado (`ctc_vocab.json`, blank = 0).
- Entrada fija de 64x2048 px, adecuada para lineas de texto escaneadas o fotografiadass.
- Inferencia en PyTorch, con script de referencia (`inference.py`) que reproduce el preprocesado y la decodificacion greedy del articulo.
- No dispone de soporte de tool calling, agentes, vision general, audio ni modo de razonamiento (es una CNN de OCR, no un modelo generativo).

## Casos de uso

- Digitalizacion de acervos budistas: procesar lineas escaneadas de text tipeado, xilografia y manuscritos, usando el mismo checkpoint para los tres registros.
- Pipelines de archivo documental: integrar el modelo en un flujo de corte de lineas + OCR + correccion posterior para colecciones en tibetano.
- Evaluacion comparativa de OCR: usar el conjunto de test publicado (`billingsmoore/tibetan-ocr-eval-outputs`, split `all4`, columna `easter2`) como referencia reproducible frente a otros OCR tibetanos.
- Investigacion en idiomas de bajos recursos: servir de linea base para estudiar efectos de aumento de datos, CTC ponderado o segmentacion de palabras.
- Recuperacion de texto en bibliotecas digitales: generar transcripciones buscables para catalogos y repositorios de textos tibetanos.
- Investigacion linguistica y filologica: obtener texto a nivel de silaba o palabra y aplicar segmentacion con `botok` o `tibetan-bert-base-upos` para analisis posterior.
- Despliegue en entornos con pocos recursos: los 6,2 M de parametros permiten inferencia en CPU o en GPU consumer para lotes pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados, `verified: false`). Test split de 9.929 lineas, promediados por linea tras eliminar espacios al inicio y al final; intervalos bootstrap del 95 % (10.000 remuestreos). SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER tras segmentacion con `botok` y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas. Metricas con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 (tibetan-ocr-all4-easter2) | 0.0320 [0.0305, 0.0338] | 0.0546 [0.0524, 0.0569] | 0.0768 [0.0740, 0.0796] | 0.1305 [0.1268, 0.1343] | 0.4103 [0.3449, 0.4841] |

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 6,2 M de parametros, los pesos ocupan decenas de MB; la demanda dominante es la memoria de activaciones de una entrada de 64x2048 px. No se publican cifras de VRAM medidas.
- GPU recomendadas: no disponible; por tamano, puede ejecutarse en GPU consumer sin problemas, pero no hay requisitos declarados.
- GPU consumer: si, cabe en cualquier GPU consumer actual (no se especifica modelo concreto).
- Opciones de despliegue: inferencia directa en PyTorch con `easter2.py` y `inference.py`; el modelo usa `safetensors`, por lo que no se indica soporte de GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-all4-easter2 | 6,2 M | imagen de linea 64x2048 px | CER 0.032, SER 0.0546, BoTok-SWER 0.0768 | apache-2.0 | Hugging Face (`billingsmoore/tibetan-ocr-all4-easter2`) |
| Otros modelos de la coleccion Tibetan OCR de billingsmoore | no disponible | no disponible | no disponible en esta informacion | no disponible | Coleccion Tibetan OCR en Hugging Face |
| Alternativas comerciales o research de OCR tibetano | no disponible | no disponible | no disponible en esta informacion | no disponible | no disponible |

La comparativa con alternativas de la misma tarea o tamano no es posible con los datos disponibles; el articulo asociado (arXiv:2611.21303) evalua modelos CTC entre si, pero sus cifras para otros modelos no se han incluido en esta ficha.

## Limitaciones y advertencias

- Ambito restringido al tibetano (codigo `bo`); no soporta otros idiomas.
- Entrada fija de 64x2048 px: lineas mas largas requieren redimensionado o troceado y pueden degradar la precision.
- El modelo es una CNN + CTC, no un modelo de lenguaje: no corrige errores semanticos ni contextuales, y puede producir transcripciones mal formadas en imagenes atipicas o ruidosas.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index y provienen del propio autor.
- El Gem-SWER tiene un intervalo de confianza amplio (0.3449 a 0.4841) y solo se calcula sobre 500 lineas; interpretarlo con cautela.
- Riesgo de sesgo de dominio: el entrenamiento procede de cuatro corpus concretos (BDRC y OpenPecha), con un presupuesto de pasos fijo; el rendimiento fuera de esos registros no esta medido.
- Riesgo de alucinacion en sentido amplio: la decodificacion CTC puede emitir secuencias incorrectas cuando la imagen esta muy degradada, sin capacidad de abstenerse.
- Licencia Apache 2.0 del modelo, pero los datasets de entrenamiento tienen licencias distintas: KhyentseWangpo, OCR-Drutsa y OCR-Betsug son ODC-By v1.0 y la pagina de Karmapa8 no declara licencia. Comprobar la atribucion y las condiciones de uso en produccion.
- Tamano del repositorio indicado como 0.0 GB y 0 descargas/me gusta: el modelo es reciente y no cuenta con historial de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-easter2
- Articulo: "Syllable- and Word-Level Evaluation of Tibetan OCR", J. Moore y P. Lauren (2026): https://arxiv.org/abs/2611.21303
- Articulo de referencia de Easter2.0 (Chaudhary & Bali, 2022): https://arxiv.org/abs/2205.14879
- Salidas de evaluacion: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Cambio y script de inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de metricas: https://pypi.org/project/tibetan-wer/
- Modelo de segmentacion: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
