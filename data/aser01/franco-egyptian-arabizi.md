# Aser01/franco-egyptian-arabizi

## Resumen
Franco (Arabizi) → Egyptian Arabic, Team 14 final system es un sistema de transliteracion carácter a carácter desarrollado por el equipo 14 del curso de Procesamiento de Lenguaje Natural de la Universidad de El Cairo (otoño de 2026). Su funcion es convertir árabe egipcio escrito en caracteres latinos y digitos (arabizi o franco-árabe) a escritura árabe manteniendo el dialecto, tal como en `ana mesh fahm el mawdoo3 da, momken tshra7holy tany?` → `أنا مش فاهم الموضوع ده، ممكن تشرحهولي تاني؟`.

El sistema no es un unico modelo sino un ensamblado ponderado a nivel de carácter de 9 votantes: 4 transformers codificador-decodificador (46,7 a 65,6 millones de parametros) y 5 conformers CTC (47,1 millones de parametros). Los modelos se entrenaron desde inicializacion aleatoria, sin modelos preentrenados ni datos externos, solo con el corpus del curso, lo que da lugar a un sistema compacto (tamano de repositorio de 3,5 GB) con un CER de 0,02098 en la public leaderboard de Kaggle.

Es relevante porque el arabizi es una forma de escritura no estandarizada muy extendida en redes sociales y mensajeria en Egipto, y este tipo de sistemas de normalizacion son piezas previas habituales en pipelines de procesamiento de arabe dialectal. Ademas, el enfoque de ensamblado de modelos pequeños entrenados solo con datos de dominio resulta un caso practico reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado ponderado de 9 votantes: 4 transformers codificador-decodificador a nivel de carácter y 5 modelos Conformer-CTC (bloques de 10 capas, anchura 512) |
| Parametros totales | No disponible como sistema agregado. Por votante: 46,7M (transformers estandar), 65,6M (transformer con codificador de 12 capas) y 47,1M (cada Conformer-CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 caracteres en el votante ancla (`doc_transformer_2048`); el resto de transformers trabaja con ventana de 448 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe egipcio (`arz`) y arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best.pt`) en modelos por votante, mas `config.json` y `tokenizer.json` por carpeta; el pipeline se describe en `models/pipeline.json` |

## Arquitectura y entrenamiento
El sistema combina dos familias de arquitectura. Por un lado, cuatro transformers codificador-decodificador a nivel de carácter con decodificacion por haz (beam 4): dos de 6+6 capas con anchura 512 (46,7M de parametros), uno de ellos continuado sobre el "clean pool" de datos; uno con codificador de 12 capas (65,6M); y un transformer de documentos con contexto de 2.048 caracteres que actua como votante ancla con peso 3. Por otro lado, cinco modelados con Conformer-CTC de 10 bloques y anchura 512 (47,1M cada uno), decodificados con CTC beam (6 u 8) apoyados en modelos de lenguaje de caracteres n-grama (`char_6gram_lm.json` y `char_5gram_lm.json`) o de forma voraz.

El entrenamiento parte de inicializacion aleatoria y utiliza unicamente el conjunto de datos del curso, sin modelos preentrenados ni datos externos. La inferencia combina los votos a nivel de carácter con pesos por votante, aplica una revotacion de consenso y da formato de competicion a la salida (digitos indo-arabes y signo de porcentaje). El filtro de entrada elimina texto no latino y el filtro de salida conserva solo letras arabes, digitos y puntuacion. No se informa de uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades
- Transliteracion de árabe egipcio escrito en arabizi (caracteres latinos y digitos) a escritura árabe, preservando el dialecto del original.
- Normalizacion de salida al formato de competicion: digitos indo-arabes y signo de porcentaje.
- Filtrado de entrada: elimina caracteres no latinos antes de la transliteracion.
- Filtrado de salida: conserva exclusivamente letras arabes, digitos y puntuacion.
- Procesamiento a nivel de carácter, adecuado para texto informal, mensajes cortos y fuentes de redes sociales.
- Contexto de documentos de hasta 2.048 caracteres en el votante ancla, lo que permite manejar parrafos completos de una pasada.
- No se documentan capacidades de generacion libre, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso
- Normalizacion de corpus de redes sociales egipcias: unificando los mensajes en arabizi a escritura arabiga antes de entrenar modelos de clasificacion, analisis de sentimiento o topicos. El contexto de 2.048 caracteres del votante ancla permite procesar publicaciones largas sin fragmentar.
- Atencion al cliente sobre mensajes escritos en franco-árabe: los usuarios egipcios tienden a escribir en latin y digitos; el sistema convierte ese texto a escritura arabe para que sistemas posteriores (buscadores, clasificadores de intencion o respuestas plantilla) operen sobre texto normalizado.
- Limpieza de datos para proyectos de NLP en dialecto egipcio: el filtro de salida garantiza que solo queden caracteres arabes validos, lo que simplifica la etapa de saneamiento antes de la tokenizacion.
- Investigacion academica y reproduccion: al entrenarse solo con datos del curso y desde inicializacion aleatoria, es util para experimentos que requieren un baseline sin dependencias de modelos preentrenados.
- Preservacion documental de contenido informal: transcripcion automatizada de chat de grupos, comentarios y transcripciones para archivos culturales o periodisticos en dialecto egipcio.
- Integracion en apps de mensajeria o teclados: transliteracion automatica de texto escrito en franco a arabe para usuarios que prefieren escribir en el teclado latino pero leer en escritura arabe.
- Evaluacion comparativa sobre la tarea: puede usarse como referencia en competiciones o benchmarks de transliteracion arabe/arabizi dados su CER publico (0,02098) y su pipeline reproducible.

## Benchmarks y rendimiento
Los unicos datos de rendimiento publicados en la informacion disponible son:

| Metrica | Resultado | Ambito |
|---|---|---|
| CER | 0,02098 | Kaggle public leaderboard (ensamblado completo) |

No se han publicado resultados desglosados por votante ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como orientacion a partir de los tamanos (46,7M-65,6M de parametros por votante, 9 votantes), cada votante en precision completa ronda los 0,2-0,3 GB y el ensamblado completo en FP32 aproximadamente 2-3 GB de pesos, mas el coste del decodificador de haz y los LM de 5/6 grama.
- GPU recomendadas: no se indican. Cualquier GPU consumer con 4-8 GB de VRAM deberia poder ejecutar el ensamblado, aunque no hay cifras confirmadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido de los modelos; no hay confirmacion publicada.
- Opciones de despliegue: el codigo de inferencia (`code/predict_final.py`) es parte de la entrega del curso; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe un demo en navegador en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables documentados en la informacion disponible. Existen herramientas comerciales y demos de transliteracion arabizi-árabe y algunos modelos publicados en Hugging Face orientados a normalizacion de arabizi, pero no hay datos de parametros, contexto, licencia o benchmarks en la informacion proporcionada que permitan una comparativa rigurosa.

| Criterio | Este sistema | Alternativas |
|---|---|---|
| Parametros | 46,7M-65,6M por votante, 9 votantes en ensamblado | No disponible |
| Contexto | Hasta 2.048 caracteres | No disponible |
| Rendimiento | CER 0,02098 (Kaggle public leaderboard) | No disponible |
| Licencia | No disponible | No disponible |

## Limitaciones y advertencias
- La licencia no aparece en la model card ni en los metadatos, por lo que no puede asumirse la许可 para uso comercial; hay que contactar con el autor antes de un despliegue en producto.
- Es un sistema especifico de arabe egipcio: el rendimiento no esta verificado para otros dialectos (levantino, golfo, magrebi) aunque la etiqueta de idioma incluya `ar`.
- El arabizi no esta normalizado (variantes en la transcripcion de `ش`, `ج`, `7`, `7a`, vocales omitidas, etc.), lo que puede incrementar errores en entradas muy informales o inconsistentes.
- El filtro de entrada elimina todo texto no latino, lo que descarta documentos mixtos y puede perder informacion en mensajes que mezclen ambos alfabetos.
- Al estar entrenado solo con el corpus del curso y sin datos externos ni modelos preentrenados, la cobertura de vocabulario y jerga es limitada y puede degradarse fuera de dominio.
- Riesgo de alucinacion o sustitucion en palabras ambiguas, especialmente en nombres propios y prestamos del ingles, dado el enfoque carácter a carácter.
- El formato de salida fuerza digitos indo-arabes y signo de porcentaje; los sistemas consumidores deben esperar ese formato.
- El despliegue requiere ejecutar el pipeline completo de 9 votantes y la revotacion de consenso, lo que multiplica el coste computacional frente a un unico modelo (no hay atajos documentados).
- No se han publicado datos de sesgo, latencia ni evaluacion sobre idiomas distintos del egipcio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aser01/franco-egyptian-arabizi
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/Aser01/franco-egyptian-arabizi-demo
