# nasrellahkharroubi/DarijaDZ_Encoder

## Resumen

DarijaDZ Encoder es un modelo de lenguaje con arquitectura de encoder bidireccional ModernBERT desarrollado por nasrellahkharroubi, orientado especificamente al darija argelino (codigo de idioma `arq`). Con aproximadamente 101 millones de parametros, se entrena desde cero sobre comentarios de redes sociales y transcripciones de video en argelino, y procesa texto en escritura arabe, en arabizi (darija escrita con letras latinas y digitos) y en texto que mezcla darija con frances (code-switching).

El modelo se publica bajo licencia CC-BY-4.0 junto con el ecosistema DarijaDZ (corpus, datasets etiquetados, tokenizers y embeddings), y su proposito principal es servir de base para tareas de comprension de texto en darija, como analisis de sentimiento, identificacion de dialecto o clasificacion tematica. No es un modelo generativo: es una pieza de infraestructura para fine-tuning y extraccion de caracteristicas.

Su relevancia actual radica en cubrir un idioma de bajos recursos con un modelo relativamente pequeno (101M parametros), entrenado con datos reales de habla argelina en multiple grafia, y publicado abiertamente bajo licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional estilo ModernBERT (ModernBertForMaskedLM): 12 capas, hidden size 768, 12 cabezas de atencion, RoPE, GeGLU, pre-layer norm |
| Parametros totales | 100.998.272 (~101M) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible de forma explicita; ventana de entrenamiento de 512 tokens |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (compatible con cuantizacion posterior) |
| Idiomas soportados | arq (darija argelino), incluyendo arabizi y code-switching con frances |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (transformers) + tokenizer SentencePiece propio (`tokenization_darijadz.py`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de ModernBERT (`ModernBertForMaskedLM`): transformer encoder bidireccional de 12 capas, dimension oculta de 768, 12 cabezas de atencion, embeddings posicionales rotatorios (RoPE), capas feed-forward GeGLU y normalizacion previa a cada capa. La eleccion de tamano se baso en experimentos de escalado tipo Chinchilla sobre modelos pequenos de darija, donde la perdida seguia mejorando con datos y parametros, fijandose el tamano final segun disponibilidad de datos y computo.

El entrenamiento utiliza unos 92,08 millones de tokens por epoca tras seleccion, distribuidos en 195.996 ventanas de 512 tokens. Las fuentes incluyen comentarios de YouTube y TikTok (3.000.000 comentarios usados de 22,5M recogidos), transcripciones automaticas de videos de YouTube argelinos y arabizi sintetico generado por un modelo de transliteracion propio. El preprocesado aplica limpieza basada en reglas, limitacion a dos copias por texto y deduplicacion casi exacta con MinHash. Se emple Campo de relleno de mascaras (`[MASK]`) como objetivo de masked language modeling. No se especifica uso de RLHF o DPO, algo coherente con un encoder. El tokenizador es un modelo SentencePiece con wrapper Python propio; los IDs 0-19999 corresponden a piezas SentencePiece.

## Capacidades

- Modelado de lenguaje enmascarado (masked language modeling) sobre texto en darija argelino: predicion de piezas enmascaradas en frases de entrada.
- Comprension de darija escrita en script arabe, en arabizi (letras latinas y digitos) y con mezcla de frances.
- Base para fine-tuning en tareas de clasificacion a nivel de secuencia (sentimiento, identificacion de dialecto, topicos).
- Base para fine-tuning en tareas a nivel de token (NER, etiquetado de secuencias).
- Extraccion de representaciones/features de texto en darija tras fine-tuning.
- Investigacion sobre arabizi, code-switching y ortografia no estandar.
- No soporta generacion de texto, chat, tool calling ni razonamiento multi-paso: es un encoder, no un decodificador.

## Casos de uso

- Analisis de sentimiento en comentarios de redes sociales argelinas: el modelo puede fine-tunearse con datasets etiquetados de comentarios de YouTube/TikTok; su exposicion a arabizi y code-switching con frances permite manejar el registro real de esos usuarios.
- Identificacion de dialecto y deteccion de darija frente a arabe formal: sirve como clasificador a nivel de secuencia tras fine-tuning, util en sistemas que enrutan textos hacia el modelo o el pipeline adecuado segun el idioma real.
- Clasificacion tematica de contenido de video: clasificar transcripciones o comentarios en categorias (deporte, politica, humor) para sistemas de moderacion o recomendacion.
- Extraccion de entidades y etiquetado de tokens: fine-tuning para NER en comentarios en darija, explotando la representacion bidireccional y la normalizacion de grafias del tokenizador.
- Investigacion sobre arabizi y ortografia no estandar: el modelo y su tokenizador sirven de base para estudiar como representar grafias informales y realizar transliteracion arabe/arabizi.
- Filtrado y limpieza previa de corpus: usar variantes fine-tuneadas para clasificar si un texto es darija argelino o ruido, apoyando la construccion de datasets mayores.
- Sistemas de busqueda o re-ranking sobre contenido en darija: extraer representaciones y aplicar una capa ligera de fine-tuning para similitud semantica supervisada (no sin entrenamiento adicional).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa (fp32): ~0,4 GB de pesos; VRAM estimada entre 1 y 2 GB incluyendo overhead de activaciones, suficiente para GPUs consumer.
- En fp16/bf16: ~0,2 GB de pesos; cabe sobradamente en GPUs consumer (GTX 1660, RTX 3060, RTX 4090, etc.) y en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para fine-tuning, se recomienda al menos 8-12 GB (RTX 3060 Ti, RTX 4080, A100/H100 si se entrena sobre lotes grandes).
- Despliegue: transformers (con soporte ModernBERT a partir de 4.48), y exportaciones a ONNX/TorchScript o GGUF mediante herramientas externas (no documentadas por el autor). No hay pipeline `fill-mask` directo con `AutoTokenizer`; requiere el wrapper `tokenization_darijadz.py`.
- Latencia y throughput estimados: no disponibles. Por tamano (101M) se espera inferencia en decenas de milisegundos por secuencia de 512 tokens en GPU modernas, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarijaDZ Encoder | ~101M | 512 (entrenamiento) | Darija argelino (arq) | CC-BY-4.0 | Hugging Face |
| BERT base multilingual (`bert-base-multilingual-cased`) | 179M | 512 | 104 idiomas, no especifico de darija | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | 125M | 512 | 100 idiomas, no especifico de darija | MIT | Hugging Face |
| ModernBERT base (`answerdotai/ModernBERT-base`) | 149M | 8192 | Ingles | Apache 2.0 | Hugging Face |

Nota: la comparativa con modelos multilingues genericos se ofrece a nivel de familia y licencia; no hay benchmarks publicados que permitan comparar rendimiento en darija. Los modelos ModernBERT base no estan entrenados para darija. No se dispone de resultados de evaluacion comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para chat, completar texto libre ni agentes.
- No entrenado ni evaluado en otros dialectos arabes ni en arabe formal; su uso fuera de darija argelino no esta validado.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de predicciones erroneas en masked LM y clasificaciones tras fine-tuning, especialmente con textos fuera de distribucion.
- Sesgos: puede heredar sesgos de los comentarios de YouTube/TikTok usados en entrenamiento (registro informal, topicos de redes sociales).
- El dataset esta parcialmente limpiado: se eliminan usuarios, IDs, URLs y comentarios con secuencias de 9+ digitos, pero no se garantiza la eliminacion especifica de nombres, correos y telefonos escritos con espacios.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; revisar condiciones de atribucion en productos derivados.
- Requiere transformers >= 4.48 para ModernBERT y un tokenizador propio; `pipeline("fill-mask")` no funciona directamente.
- La salida de `fill_mask` se limita a los IDs 0-19999 (piezas SentencePiece) y puede incluir subpalabras, no solo palabras completas.
- La ventana de contexto no se documenta formalmente; el entrenamiento usa 512 tokens, por lo que secuencias mas largas no estan garantizadas.
- Es un proyecto de investigacion reciente con 0 descargas y 0 likes; no ha sido validado ampliamente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_Encoder
- Dataset DarijaDz: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper Chinchilla (Hoffmann et al., 2022): https://arxiv.org/abs/2203.15556
- Referencia adicional citada en la model card: https://arxiv.org/abs/2407.21783
