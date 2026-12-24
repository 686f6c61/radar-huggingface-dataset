# ahmadsy/en-ar-distil-opus-mt

## Resumen

en-ar-distil-opus-mt es un modelo de traduccion automatica ingles-arabe desarrollado por el usuario ahmadsy, obtenido mediante destilacion a nivel de secuencia del modelo profesor Helsinki-NLP/opus-mt-tc-big-en-ar (241,17 M de parametros) sobre el estudiante base Helsinki-NLP/opus-mt-en-ar (76,8 M de parametros). El objetivo es ofrecer la huella y la velocidad de un modelo pequeno (84,3 MB en int8) con una calidad superior a la del estudiante original: +2,081 chrF++, +2,584 BLEU y +2,221 spBLEU sobre FLORES-200 devtest.

La arquitectura es Marian (transformer encoder-decoder de 6+6 capas, d_model 512, embeddings atados, vocabulario de 62.802 tokens). El modelo se publica en safetensors fp32 para transformers y como build int8 de CTranslate2 en el subdirectorio `ct2-int8/`. Esta pensado para traduccion ingles-arabe en CPU, con una latencia mediana de 124,8 ms por frase con 8 hilos.

Su relevancia radica en que mejora de forma medible al estudiante estandar sin aumentar el coste de inferencia, lo que lo hace util como pieza ligera de traduccion en pipelines de CPU. La licencia de publicacion es CC-BY-4.0, condicionada por la atribucion derivada del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), 6 capas encoder + 6 capas decoder, d_model 512, embeddings atados, vocabulario 62.802 |
| Parametros totales | 76,82 M (76.817.408 en el recuento Marian); 76.355.922 valores en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con frases de hasta 128 tokens; generacion con max_new_tokens) |
| Tipos de cuantizacion | fp32 (safetensors), int8 (CTranslate2) |
| Idiomas soportados | ingles (en) y arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian clasica: un encoder y un decoder de 6 capas cada uno, dimension de modelo 512, embeddings de entrada y salida atados y un vocabulario SentencePiece de 62.802 tokens. Los dos tablas de embeddings posicionales se reconstruyen al cargar y el sesgo de logits se almacena como buffer, de ahi la diferencia entre el recuento de parametros Marian (76.817.408) y los valores presentes en safetensors (76.355.922).

El entrenamiento consistio en destilacion a nivel de secuencia (texto), no de logits, porque el profesor y el estudiante usan vocabularios SentencePiece distintos (61.247 frente a 62.802 tokens) y sus espacios de logits no estan alineados. El profesor (opus-mt-tc-big-en-ar, 241,17 M) tradujo de forma greedy 119.991 frases en ingles extraidas de OPUS-100 (batch 64, 35,15 frases/s, 57 minutos en una Quadro RTX 3000), y el estudiante se ajusto sobre esas traducciones durante 2 epocas: 7.500 pasos de optimizador, batch efectivo 32 (16 x 2 de acumulacion), learning rate 3e-5 con coseno y warmup del 5 %, weight decay 0,01 y autocast fp16, en una sola GPU durante 73 minutos. El conjunto de partida se filtro de 1.000.000 a 939.353 pares de OPUS-100 y se muestrearon 120.000 con semilla 13, eliminando pares de mas de 128 tokens.

## Capacidades

- Traduccion automatica unidireccional de ingles a arabe (text2text-generation); requiere el prefijo de idioma destino `>>ara<<` en el texto fuente.
- Generacion de texto condicionada a la entrada con decodificacion greedy o beam search (`num_beams`, `max_new_tokens`).
- Inferencia en CPU mediante CTranslate2 int8 y via transformers en GPU o CPU.
- Soporte de procesamiento por lotes en CTranslate2 (`translate_batch`).
- Ventana de frases corta: entrenado con frases de hasta 128 tokens.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de contenido editorial en lote sobre CPU: el modelo procesa frases con un p50 de 124,8 ms en 8 hilos y un artefacto int8 de 84,3 MB, lo que permite ejecutar el pipeline en servidores sin GPU.
- Traduccion en tiempo real de mensajes o chats en una aplicacion backend: la latencia mediana inferior a 130 ms por frase es compatible con respuestas interactivas cuando se combina con un microservicio de CTranslate2.
- Preprocesado y localizacion de documentacion tecnica: al ser un build pequeno, puede desplegarse junto a otros servicios en contenedores con poca memoria.
- Traduccion embebida en aplicaciones de escritorio o moviles sin aceleracion: el formato int8 de CTranslate2 usa 78,4 MB de pesos, adecuado para entornos con recursos limitados.
- Generacion de corpus sinteticos o aumentacion de datos para entrenar otros sistemas: sirve como traductor economico de ingles a arabe en pipelines de datos.
- Traduccion de titulares o metadatos en un sistema de busqueda multilingue: su tamano reducido permite indexar muchas frases con un coste de computo bajo.
- Servicio de traduccion de respaldo en clústeres con GPU saturadas: al ejecutarse en CPU libera la GPU para otros modelos.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest (1.012 frases en ingles), build int8 de CTranslate2, CPU con 8 hilos y un proceso, ambas filas medidas en la misma sesion el 2026-11-16.

| Metrica | Base opus-mt-en-ar int8 | Este modelo int8 | Delta |
|---|---|---|---|
| chrF++ (word_order 2) | 51,221 | 53,302 | +2,081 |
| BLEU (13a) | 22,635 | 25,219 | +2,584 |
| spBLEU (tokenizer flores200) | 36,269 | 38,490 | +2,221 |
| Tamano del artefacto | 84,1 MB | 84,3 MB | +0,2 MB |
| Latencia p50, batch 1 | 130,2 ms | 124,8 ms | -5,4 ms |
| Latencia p90, batch 1 | 199,2 ms | 191,6 ms | -7,6 ms |

Seleccion de checkpoint evaluada sobre FLORES-200 dev (997 frases), fp16 greedy chrF++: 49,967 en el paso 0 y 52,552 en el mejor (paso 7.500), con intervalo de confianza del 95 % de +2,585 [2,020, 3,167] mediante bootstrap pareado de 1.000 remuestreos y p(delta > 0) = 1,000. Para comparar, el profesor int8 mide 57,128 chrF++ y 29,444 BLEU con 250,7 MB y p50 de 279,7 ms en la misma familia de arneses.

## Requisitos de hardware

- VRAM para el safetensors fp32: aproximadamente 0,3 GB de pesos mas memoria de activaciones; la inferencia en CPU es viable sin GPU.
- Artefacto int8 de CTranslate2: 78,4 MB de pesos (84,3 MB contando ficheros del tokenizador), ejecutable enteramente en CPU.
- GPU recomendadas: no se especifican en la informacion disponible; una GPU consumer como cualquier Quadro RTX 3000 fue suficiente para la generacion de etiquetas del profesor, y este modelo mas pequeno requiere mucho menos.
- Cabe holgadamente en cualquier GPU consumer y tambien en CPU de 8 hilos, donde ofrece p50 de 124,8 ms por frase.
- Opciones de despliegue: transformers (MarianMTModel), CTranslate2 en modo CPU con `compute_type="int8"` y `intra_threads=8`; no se documenta integracion con vLLM, Ollama ni TGI.
- Latencia estimada: p50 124,8 ms y p90 191,6 ms por frase, batch 1, en CPU con 8 hilos. El throughput del entrenamiento no aplica a inferencia; el profesor genero etiquetas a 35,15 frases/s en Quadro RTX 3000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/limites | Calidad FLORES-200 (chrF++ / BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en-ar-distil-opus-mt | 76,82 M | frases hasta 128 tokens en entrenamiento | 53,302 / 25,219 int8 | CC-BY-4.0 | Hub, safetensors y ct2-int8 |
| Helsinki-NLP/opus-mt-en-ar (base) | 76,82 M | igual | 51,221 / 22,635 int8 | apache-2.0 | Hub |
| Helsinki-NLP/opus-mt-tc-big-en-ar (profesor) | 241,17 M | no disponible | 57,128 / 29,444 int8 | cc-by-4.0 | Hub |

El modelo destilado aporta entre 2 y 2,6 puntos sobre el estudiante base sin incrementar apreciablemente el tamano, mientras que el profesor mantiene una ventaja de 3,8 chrF++ a 3,0 veces el tamano y aproximadamente 2,2 veces la latencia.

## Limitaciones y advertencias

- Solo traduce ingles a arabe; no soporta la direccion inversa ni otros pares.
- Exige el prefijo `>>ara<<` en el texto fuente; si se omite, la salida puede degradarse.
- Entrenado con frases de hasta 128 tokens, por lo que textos largos deben dividirse en segmentos.
- El profesor puntua 3,8 chrF++ por encima: para calidad maxima conviene recurrir a el.
- Riesgo de alucinacion o de omisiones en frases ambiguas, nombres propios y terminologia especializada, heredado de los datos OPUS-100 y del profesor.
- La licencia CC-BY-4.0 obliga a atribucion al profesor y a este modelo en usos derivados.
- Los objetivos de entrenamiento son salidas del profesor, por lo que el modelo hereda sus sesgos y errores.
- La licencia de OPUS-100 figura como desconocida en su model card y los corpus OPUS subyacentes tienen licencias mixtas; la redistribucion de pesos derivados es practica habitual en esta familia, pero no existe jurisprudencia establecida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/en-ar-distil-opus-mt
- Demo estatica: https://huggingface.co/spaces/ahmadsy/en-ar-translator
- Modelo base (estudiante): https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Profesor: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Paper SLKD (destilacion a nivel de secuencia): arXiv 1912.03334
- Paper Zipporah (ACL D17-1319): https://aclanthology.org/D17-1319/
- Paper Distil-Whisper: arXiv 2311.00430
