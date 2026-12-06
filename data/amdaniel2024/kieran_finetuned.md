# amDANIEL2024/kieran_finetuned

## Resumen

`kieran_finetuned` es un modelo de traduccion automatica neuronal de 89,4 millones de parametros desarrollado por el usuario amDANIEL2024. Se trata de un transformer encoder-decoder (6+6 capas, d_model 640, 8 cabezas) especializado en traduccion directa entre dos lenguas bantu de Uganda: luganda (codigo ISO `lg`) y runyankole (codigo ISO `nyn`). Lo relevante del modelo es que traduce directamente entre ambas lenguas sin pasar por el ingles, un pivot que domina la mayoria de sistemas de traduccion disponibles para lenguas de bajos recursos.

El modelo parte de `kieran_base`, un checkpoint preentrenado sobre pares generados por traduccion automatica, y se afina sobre los pares de traduccion humana del conjunto SALT. Se distribuye bajo licencia MIT, con pesos en safetensors (float32) y un tokenizador SentencePiece compartido de 32.000 piezas. No es un modelo `transformers` estandar: requiere el codigo propio incluido en el repositorio (`kieran.py`) para cargarse.

Con 107 descargas y creado en noviembre de 2026, es un modelo de nicho orientado a investigacion y aplicaciones de traduccion para comunidades de habla luganda y runyankole. Su ventana de contexto es de solo 256 posiciones y los pares de entrenamiento se limitaron a 128 piezas por lado, lo que acota su uso a frases y parrafos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder pre-LN, 6+6 capas, d_model 640, 8 cabezas, FFN 2560, activacion GELU |
| Parametros totales | 89.418.240 (89M); embeddings de entrada, de decoder y proyeccion de salida atados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 posiciones (posicional sinusoidal); pares de entrenamiento limitados a 128 piezas por lado |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | luganda (`lg`), runyankole (`nyn`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (float32); tokenizador `spm.model` (SentencePiece unigram, 32.000 piezas) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico con normalizacion pre-LN, 6 capas en encoder y 6 en decoder, dimension de modelo 640, 8 cabezas de atencion y FFN de 2560 unidades con activacion GELU. Los embeddings de entrada, los del decoder y la proyeccion de salida estan atados, lo que reduce el recuento de parametros a 89M. La direccion de traduccion se controla mediante un token de prefijo en la fuente (`<2nyn>` o `<2lug>`, donde la etiqueta nombra el idioma destino). El tokenizador es un SentencePiece unigram compartido de 32.000 piezas, entrenado solo con texto en luganda y runyankole, que preserva mayusculas y separa digitos.

El entrenamiento se realizo en dos fases. Primero, `kieran_base` se preentreno durante 5 epocas (19.305 pasos de optimizador) sobre los pares luganda-runyankole del dataset `tulati`, en ambas direcciones; en ese dataset cada columna no inglesa es una traduccion automatica de una unica columna en ingles. Despues, `kieran_finetuned` se entreno sobre los pares de traduccion humana del conjunto de entrenamiento SALT. La model card no detalla el uso de RLHF ni DPO, ni especifica el numero total de tokens de entrenamiento.

## Capacidades

- Traduccion directa luganda a runyankole y runyankole a luganda sin pivotar por el ingles.
- Seleccion de direccion mediante token de prefijo en la fuente (`<2nyn>` / `<2lug>`).
- Decodificacion por beam search configurable (beam 4 por defecto) a traves de la API `translate`.
- Procesamiento por lotes: `translate` acepta una cadena o una lista de cadenas.
- Preservacion de mayusculas y separacion de digitos gracias al tokenizador SentencePiece.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- Capacidades multilingues limitadas estrictamente a los dos idiomas bantu indicados.

## Casos de uso

- Traduccion de documentacion comunitaria: traduccion de materiales de salud, educacion o administracion local entre luganda y runyankole para regiones donde ambas lenguas conviven, sin depender de un pivot por el ingles que introduce errores acumulados.
- Localizacion de contenido digital: adaptar articulos, publicaciones y avisos de plataformas para audiencias de habla luganda y runyankole, procesando frases y parrafos cortos que encajen en la ventana de 256 posiciones.
- Preservacion linguistica y corpus paralelos: generacion de borradores de traduccion que linguistas humanos revisan y corrigen, aprovechando la licencia MIT para uso en proyectos de documentacion de lenguas de bajos recursos.
- Investigacion en traduccion de bajos recursos: modelo de referencia y linea base para experimentos sobre traduccion directa entre lenguas bantu, con resultados BLEU y chrF publicados sobre SALT.
- Herramientas de mensajeria y atencion ciudadana: integracion en chatbots o formularios bilingues para servicios publicos que atienden a hablantes de ambas lenguas, traduciendo mensajes cortos de usuario.
- Subtitulado y transcripcion de contenido audiovisual: traduccion de subtitulos frase a frase entre ambas lenguas, dado que el modelo trabaja bien con segmentos cortos y preserva mayusculas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto SALT completo, beam 4, sacreBLEU 2.5.1. El test es la cifra principal; el dev se uso para parar el entrenamiento y elegir el checkpoint, por lo que sus puntuaciones son ligeramente optimistas.

| Split | Direccion | Sistema | n | BLEU | chrF | chrF++ |
|---|---|---|---|---|---|---|
| test | lug→nyn | modelo | 500 | 14,05 | 50,47 | 45,45 |
| test | lug→nyn | linea base copia | 500 | 0,96 | 26,74 | 22,45 |
| test | nyn→lug | modelo | 500 | 19,51 | 52,77 | 48,97 |
| test | nyn→lug | linea base copia | 500 | 0,96 | 27,55 | 23,02 |
| dev | lug→nyn | modelo | 500 | 12,71 | 51,33 | 46,16 |
| dev | nyn→lug | modelo | 500 | 18,51 | 52,49 | 48,50 |

Firmas: BLEU `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.5.1`; chrF `nrefs:1|case:mixed|eff:yes|nc:6|nw:0|space:no|version:2.5.1`; chrF++ `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.5.1`. No se ejecuto una linea base con pivot por ingles. La model card advierte que diferencias de 1 a 2 BLEU sobre unos cientos de frases estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 89M de parametros en float32 los pesos ocupan aproximadamente 0,36 GB, por lo que caben en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo. Para lotes grandes se recomienda una GPU con 8 GB o mas.
- Cabe en GPU consumer: si, practicamente en todas, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: el modelo no es compatible con `transformers`, `AutoModel`, vLLM, TGI ni llama.cpp por su formato y codigo propio. Se carga con el modulo `kieran.py` incluido en el repositorio, que usa PyTorch, SentencePiece y safetensors y aprovecha la GPU si esta disponible. No se documenta una ruta de exportacion a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Los modelos de traduccion multilingues genericos (por ejemplo, NLLB-200 o M2M-100) cubren luganda y potencialmente otras lenguas bantu, pero no se han facilitado sus resultados sobre SALT ni sus especificaciones en esta ficha, por lo que no se ofrece una comparacion numerica.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kieran_finetuned | 89M | 256 | lg, nyn | MIT | safetensors (float32) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto muy corta (256 posiciones) y pares de entrenamiento limitados a 128 piezas por lado: no es adecuado para documentos largos sin segmentacion previa.
- Solo cubre luganda y runyankole; no traduce desde o hacia el ingles ni otras lenguas.
- Riesgo de alucinacion y de deriva semantica: los ejemplos de la model card muestran salidas que se alejan del contenido de la fuente en algunos casos.
- El modelo base se preentreno con datos de traduccion automatica generados a partir de una unica columna en ingles, lo que puede arrastrar sesgos y errores del sistema de traduccion original.
- El conjunto de evaluacion es pequeno (500 frases por direccion) y las diferencias de 1 a 2 BLEU estan dentro del ruido; las cifras de dev son optimistas por seleccion de checkpoint.
- No es compatible con el ecosistema `transformers` ni con herramientas de inferencia estandar como vLLM o llama.cpp, lo que complica su integracion en produccion.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni evaluaciones de sesgo, toxicidad o fidelidad en dominios sensibles.
- No se han publicado datos sobre cuantizacion, por lo que el despliegue en entornos con restricciones de memoria mas alla de float32 requeriria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amDANIEL2024/kieran_finetuned
- Modelo base: https://huggingface.co/amDANIEL2024/kieran_base
- Dataset de preentrenamiento: https://huggingface.co/datasets/amDANIEL2024/tulati
