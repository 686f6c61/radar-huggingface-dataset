# mradermacher/QVan-30B-i1-GGUF

## Resumen

QVan-30B-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo imatrix (i1), del modelo QVan-30B desarrollado por el usuario vantbhp. Se trata de un modelo multimodal de ~27.000 millones de parametros orientado a la lengua vietnamita y a la escritura chu-nom/han-nom, con capacidades declaradas de vision-lenguaje, reconocimiento de voz a texto, sintesis de voz y redaccion academica. La cuantizacion la firma mradermacher, autor habitual de repositorios GGUF en Hugging Face, y el repositorio acumula unas 4.816 descargas desde su publicacion en diciembre de 2026.

El modelo base se apoya en la familia Qwen3 y emplea una tecnica de cuantizacion denominada "turboquant" (referenciada con el identificador arXiv 2612.20962). El pipeline declarado en el Hub es text-to-speech, aunque las etiquetas del modelo incluyen tambien vision-language y speech-to-text, lo que apunta a un modelo multimodal completo. Su relevancia actual radica en ser uno de los pocos modelos de gran tamano enfocados explicitamente en patrimonio cultural vietnamita (chu-nom y han-nom) y en ofrecer cuantizaciones GGUF listas para consumir en herramientas locales como llama.cpp u Ollama.

La licencia es CC BY-NC-SA 4.0, es decir, uso no comercial con atribucion y compartir igual, lo que restringe su aplicacion en produccion comercial sin autorizacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3, multimodal; transformador de vision-lenguaje y voz) |
| Parametros totales | 27.016.584.704 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; estaticas en repositorio separado |
| Idiomas soportados | vietnamita (vi), ingles (en), chino (zh) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas indican que se basa en la familia Qwen3 y que incorpora componentes multimodales (vision-lenguaje, speech-to-text y text-to-speech). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion tecnica mas destacable declarada es "turboquant", asociada al identificador arXiv 2612.20962, una tecnica de cuantizacion propia del modelo base. Las cuantizaciones de este repositorio se generaron con el metodo imatrix (i1) de mradermacher, que usa una matriz de importancia para reducir la perdida de calidad en cuantizaciones de baja precision (IQ1, IQ2, IQ3). El autor advierte que las variantes IQ suelen superar en calidad a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto en vietnamita, ingles y chino.
- Vision-lenguaje: comprension de imagenes (etiqueta multimodal/vision-language).
- Reconocimiento de voz a texto (speech-to-text).
- Sintesis de voz (text-to-speech, pipeline declarado en el Hub).
- Escritura academica y redaccion especializada.
- Trabajo con escritura chu-nom y han-nom (patrimonio cultural vietnamita).
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo razonamiento ("thinking"): no disponible en la informacion.

## Casos de uso

- Digitalizacion y transcripcion de documentos en chu-nom y han-nom: el modelo puede procesar imagenes de manuscritos y textos historicos vietnamitas para generar transcripciones o traducciones, aprovechando su especializacion en escritura nom y su capacidad vision-lenguaje.
- Redaccion academica en vietnamita: util para investigadores que necesitan generar o revisar articulos en vietnamita con registro formal, gracias a su etiqueta de academic-writing.
- Asistente conversacional multilingue (vi/en/zh): gestion de conversaciones multi-turno en entornos de atencion al ciudadano o educativos donde se mezclen vietnamita, ingles y chino.
- Accesibilidad mediante voz: uso del pipeline text-to-speech para leer contenido en vietnamita, o speech-to-text para transcribir audio, en aplicaciones de accesibilidad o archivo oral.
- Analisis de imagenes patrimoniales: clasificacion y descripcion de fotografias o ilustraciones de archivos culturales vietnamitas mediante la parte vision-lenguaje del modelo.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (~17 GB) o IQ4_XS (~15,5 GB) el modelo puede ejecutarse en equipos con 24 GB de VRAM, lo que permite prototipado offline sin depender de la nube.
- Investigacion sobre cuantizacion: el repositorio incluye el fichero imatrix (0,1 GB) y multiples niveles de cuantizacion, util para estudiar el impacto de IQ frente a Q_K en modelos multimodales de ~27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion en el repositorio):
  - IQ1_S / IQ1_M: ~8 GB (calidad muy degradada, "for the desperate" segun el autor).
  - IQ2_XXS a IQ2_M: ~9-11 GB.
  - IQ3_S / IQ3_M: ~13 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~15,5-17 GB (recomendado Q4_K_M, "fast, recommended").
  - Q5_K_M: ~19,6 GB.
  - Q6_K: ~22,3 GB.
- Ademas del peso del modelo hay que sumar la VRAM del fichero mmproj de vision, que se encuentra en el repositorio estatico (mradermacher/QVan-30B-GGUF).
- GPU recomendadas: no disponibles de forma explicita. Por tamano, Q4_K_M (~17 GB) cabe en RTX 4090 (24 GB) o RTX 3090 (24 GB); las cuantizaciones Q5/Q6 requieren 24 GB o mas; para versiones sin cuantizar (~27B en FP16, ~54 GB) se necesitarian A100 80GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB solo con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base usa transformers. El repositorio esta marcado como "endpoints_compatible".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. No se identifican en la informacion proporcionada modelos comparables directos en la misma categoria (multimodal vietnamita especializado en chu-nom/han-nom).

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| QVan-30B (base) | ~27B | no disponible | CC BY-NC-SA 4.0 | Multimodal vi/en/zh, chu-nom/han-nom |
| QVan-30B-i1-GGUF (este) | ~27B | no disponible | CC BY-NC-SA 4.0 | Cuantizaciones GGUF imatrix de QVan-30B |
| Alternativas comparables | no disponible | no disponible | no disponible | No se identifican en la informacion disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin permiso; obliga a atribucion y a compartir igual las obras derivadas.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el autor como de calidad muy baja ("for the desperate", "mostly desperate"); no son recomendables para produccion.
- El autor advierte que las variantes Q2_K_S son de "very low quality" y que algunas Q3_K pueden ser inferiores a IQ3 equivalentes.
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a otros modelos no esta verificado.
- No se especifica la longitud de contexto, dato critico para planificar aplicaciones de contexto largo.
- El pipeline declarado en el Hub (text-to-speech) puede no reflejar el uso principal del modelo, que es multimodal; conviene verificar la configuracion antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; como todo modelo generativo de ~27B, existe riesgo, pero no hay evaluaciones publicadas.
- El repositorio pesa 308,4 GB por incluir todas las cuantizaciones; hay que descargar solo el fichero deseado.
- Los ficheros mmproj (vision) no estan en este repositorio, sino en el estatico (mradermacher/QVan-30B-GGUF); sin ellos no funciona la parte de vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/QVan-30B-GGUF
- Modelo base: https://huggingface.co/vantbhp/QVan-30B
- Pagina de resumen de descargas: https://hf.tst.eu/model#QVan-30B-i1-GGUF
- Referencia arXiv de turboquant: arxiv:2612.20962 (enlace no disponible en la informacion)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
