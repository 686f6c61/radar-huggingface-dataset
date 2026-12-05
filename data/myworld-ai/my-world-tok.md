# MyWorld-AI/my-world-tok

## Resumen

`my-world-tok` es un tokenizador byte-level BPE desarrollado por MyWorld-AI para la familia de modelos de lenguaje pequeños (SLM) MyWorld. No se trata de un modelo generativo, sino del componente de tokenizacion que convierte texto en IDs para los modelos MyWorld. Al ser byte-level, garantiza que cualquier secuencia de bytes puede codificarse sin tokens desconocidos, lo que elimina el problema clasico de las palabras fuera de vocabulario.

El tokenizador se entrena desde cero sobre un corpus multilingue de 6.000 documentos en cinco idiomas (ingles, frances, espanol, arabe y chino), con un total de 7.936 merges BPE y un vocabulario final de 8.192 tokens. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero concreta: sirve como pieza de infraestructura para quien entrene o utilice los modelos MyWorld, y como ejemplo minimalista de tokenizador byte-level BPE multilingue de vocabulario reducido, adecuado para entornos con recursos limitados o para experimentacion educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador, no modelo neuronal) |
| Parametros totales | no disponible (no aplica; es un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, fr, es, ar, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`my_world_tok_multi.json`) + codigo Python (`byte_bpe.py`) |

## Arquitectura y entrenamiento

El tokenizador implementa byte-level BPE (Byte Pair Encoding a nivel de byte), una variante que opera sobre la representacion en bytes UTF-8 del texto en lugar de sobre caracteres Unicode. Esto garantiza cobertura total: cualquier cadena de bytes, incluidos caracteres de idiomas no vistos durante el entrenamiento, puede codificarse sin producir tokens de desconocido. El vocabulario final es de 8.192 tokens, construido a partir de 7.936 merges aprendidos sobre las secuencias de bytes del corpus.

El entrenamiento se realizo sobre 6.000 documentos con una distribucion desequilibrada: 2.000 en ingles y 1.000 en cada uno de frances, espanol, arabe y chino. El proceso se ejecuto en CPU en menos de una hora, con impacto ambiental negligible segun la model card. No se menciona el uso de normalizacion Unicode, pre-tokenizacion especifica ni tecnicas de regularizacion; la model card tampoco documenta vocabulario especial (tokens de control, de relleno o de chat), lo que limita su uso directo en pipelines conversacionales sin adaptacion.

## Capacidades

- Codificacion y decodificacion de texto sin tokens desconocidos en los cinco idiomas declarados, gracias al enfoque byte-level.
- Cobertura teorica de cualquier secuencia de bytes UTF-8, aunque con eficiencia reducida en idiomas no representados en el corpus.
- Vocabulario compacto de 8.192 tokens, adecuado para modelos pequenos con matrices de embedding reducidas.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un tokenizador, no un modelo generativo).
- No dispone de modo thinking, vision ni audio.
- No incluye manejo especial de codigo o texto estructurado, segun advierte la propia model card.

## Casos de uso

- Entrenamiento de modelos MyWorld: el tokenizador es la pieza de preprocesamiento oficial para la familia de SLM MyWorld; se usa para convertir corpus de texto en secuencias de IDs antes del entrenamiento y para decodificar las salidas en inferencia.
- Prototipado de tokenizadores multilingues: sirve como referencia didactica para experimentar con BPE byte-level en cinco idiomas con un coste computacional minimo (menos de una hora en CPU).
- Sistemas embebidos o con recursos muy limitados: un vocabulario de 8.192 tokens reduce el tamano de la capa de embedding y de la cabeza de salida, lo que encaja en dispositivos con poca memoria.
- Investigacion sobre cobertura de vocabulario: permite estudiar como un corpus pequeno y desequilibrado afecta a la eficiencia de tokenizacion por idioma (por ejemplo, comparando la longitud media en tokens de textos en arabe frente a ingles).
- Pipeline de preprocesamiento en notebooks o entornos sin GPU: al ejecutarse en CPU y con dependencias minimas (un JSON y un modulo Python), se integra facilmente en scripts de limpieza y tokenizacion de corpus.
- Evaluacion comparativa de estrategias de tokenizacion: util como linea base byte-level frente a tokenizadores BPE a nivel de caracter o SentencePiece en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el tokenizador se ejecuta en CPU.
- GPU recomendadas: no aplica; el entrenamiento documentado se realizo en CPU local en menos de una hora.
- Cabe en cualquier consumer GPU y en cualquier CPU convencional; el coste dominante es la memoria del proceso Python.
- Opciones de despliegue: uso directo mediante el modulo `byte_bpe.py` y `huggingface_hub` para descargar los ficheros; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (son frameworks de inferencia de modelos, no de tokenizadores).
- Latencia y throughput estimados: no disponibles; al ser un BPE de 7.936 merges sobre un vocabulario de 8.192 tokens, la codificacion es de orden lineal respecto a la longitud del texto, pero no se publican cifras.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyWorld-AI/my-world-tok | Byte-level BPE | 8.192 | en, fr, es, ar, zh | Apache 2.0 | Hugging Face |
| GPT-2 tokenizer | Byte-level BPE | 50.257 | Principalmente ingles | MIT | Hugging Face / OpenAI |
| Llama 2 tokenizer | BPE (SentencePiece) | 32.000 | Multilingue (limitado) | Llama 2 Community | Hugging Face / Meta |
| Mistral tokenizer | BPE (SentencePiece) | 32.000 | Multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a tokenizadores de referencia ampliamente usados, ya que no se han identificado tokenizadores byte-level BPE de vocabulario ~8K con los mismos cinco idiomas en la informacion disponible. Frente a GPT-2, Llama 2 y Mistral, `my-world-tok` ofrece un vocabulario mucho mas pequeno (8.192 frente a 32.000-50.257), lo que reduce el coste de embedding pero aumenta el numero de tokens por palabra y, por tanto, la longitud efectiva de las secuencias.

## Limitaciones y advertencias

- Entrenado sobre solo 6.000 documentos, por lo que la cobertura de palabras poco frecuentes es limitada y la tokenizacion de terminos raros sera ineficiente (mas tokens por palabra).
- Sin manejo especial de codigo o texto estructurado; la tokenizacion de codigo fuente, JSON o Markdown puede fragmentarse en exceso.
- Distribucion de entrenamiento desequilibrada (2.000 documentos en ingles frente a 1.000 por idioma en los demas), lo que probablemente penaliza la eficiencia en frances, espanol, arabe y chino.
- No se documentan tokens especiales (BOS, EOS, PAD, tokens de chat), lo que exige definirlos o adaptarlos si se usa en pipelines conversacionales.
- No se especifican normalizacion Unicode ni reglas de pre-tokenizacion, lo que puede introducir inconsistencias entre implementaciones.
- La licencia Apache 2.0 permite uso comercial, pero el tokenizador es un componente de infraestructura: su utilidad practica depende de los modelos MyWorld, cuya licencia y disponibilidad no se detallan en la informacion proporcionada.
- Proyecto con 0 descargas y 1 like en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/MyWorld-AI/my-world-tok
- Repositorio GitHub: https://github.com/bennasser-eng/MyWorld
- Demo en Spaces: https://huggingface.co/spaces/ahmedeza/MyWorldTok
