# EuroVis2027-1181/InternVL-3.5-14B-SciVisCap

## Resumen

InternVL-3.5-14B-SciVisCap es un adaptador LoRA sobre el modelo multimodal InternVL3_5-14B de OpenGVLab, especializado en la generacion de pies de figura (captioning) para visualizaciones cientificas (SciVis). Lo publica el usuario EuroVis2027-1181 y esta entrenado sobre el dataset SciVisCap, tambien del mismo autor. Su proposito es mejorar la descripcion automatica de graficos, diagramas y representaciones de datos cientificos, una tarea donde los modelos generalistas suelen producir descripciones genericas o imprecisas.

El adaptador es de rango bajo (rank 8, alpha 32) y se entreno durante 3 epocas con una longitud maxima de secuencia de 8.192 tokens, lo que permite procesar figuras complejas acompanadas de contexto textual extenso. Al ser un adaptador PEFT, no modifica los pesos del modelo base: se carga sobre InternVL3_5-14B y anade capacidades especificas del dominio sin reentrenar los 14.000 millones de parametros del modelo original.

Es relevante para investigadores y desarrolladores que necesiten automatizar la documentacion de figuras cientificas, la accesibilidad de publicaciones o la indexacion semantica de graficos en repositorios academicos. El repositorio es muy reciente (diciembre de 2026) y no registra descargas ni likes, por lo que debe considerarse un artefacto de investigacion en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal InternVL3_5-14B |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 8 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3_5-14B, un modelo image-text-to-text de tipo transformer multimodal que combina un codificador visual con un modelo de lenguaje de 14.000 millones de parametros. La adaptacion se realiza mediante LoRA con rango 8 y alpha 32, lo que introduce un numero reducido de parametros entrenables en las capas del modelo base. El entrenamiento uso 3 epocas sobre el dataset SciVisCap, con batch size 8, learning rate 1e-4 con schedule coseno y warmup ratio de 0.1, y una longitud maxima de 8.192 tokens.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset SciVisCap ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la especializacion en un dominio estrecho (captioning de figuras de visualizacion cientifica) mediante un adaptador ligero que preserva intactas las capacidades generales del modelo base.

## Capacidades

- Generacion de descripciones textuales de figuras cientificas: graficos, diagramas, mapas de calor y representaciones de datos.
- Procesamiento conjunto de imagen y texto (image-text-to-text) heredado del modelo base InternVL3_5-14B.
- Manejo de contexto textual largo (hasta 8.192 tokens), util para figuras acompanadas de leyendas o articulos extensos.
- Capacidades generales del modelo base: razonamiento, codigo y matematicas (no evaluadas especificamente en este adaptador).
- Soporte de tool calling y function calling: no confirmado para el adaptador; depende del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Documentacion automatica de figuras en articulos cientificos: el adaptador genera pies de figura coherentes a partir de la imagen, reduciendo el trabajo manual en la preparacion de manuscritos.
- Accesibilidad de publicaciones academicas: producir texto alternativo para figuras complejas, mejorando la lectura con lectores de pantalla en repositorios y revistas.
- Indexacion semantica de graficos: generar descripciones que alimenten motores de busqueda o sistemas RAG sobre literatura cientifica, permitiendo recuperar figuras por contenido.
- Revision asistida de manuscritos: comprobar que la descripcion de una figura coincide con su contenido visual y detectar discrepancias.
- Generacion de material docente: crear explicaciones textuales de visualizaciones de datos para cursos de analisis de datos o estadistica.
- Catalogacion de repositorios de imagenes cientificas: etiquetar automaticamente grandes volumenes de figuras en archivos institucionales o bibliotecas digitales.
- Asistencia en la redaccion de informes tecnicos: describir graficos de resultados experimentales integrados en informes de laboratorio o industria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base de 14B requiere tipicamente entre 28 y 32 GB en precision FP16, y menos con cuantizacion, aunque no se confirman datos concretos para este adaptador.
- GPU recomendadas: no disponible; por el tamano del modelo base, se situaria en el rango de A100 40 GB, H100 o RTX 4090 (24 GB) con cuantizacion.
- Cabe en GPU de consumo: no confirmado; probablemente solo con cuantizacion agresiva en GPUs de 24 GB o superiores.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL-3.5-14B-SciVisCap | 14B (base) + LoRA r8 | 8.192 tokens (entrenamiento) | Captioning de figuras SciVis | Apache 2.0 | Hugging Face |
| OpenGVLab/InternVL3_5-14B | 14B | no disponible | Multimodal general | no disponible | Hugging Face |
| Modelos de captioning generalistas (p. ej., BLIP-2, LLaVA) | variable | variable | Captioning general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado solo para captioning de figuras de visualizacion cientifica; su rendimiento fuera de ese dominio no esta evaluado.
- Sesgos conocidos: no documentados; al depender del dataset SciVisCap, podria heredar sesgos de composicion o estilo de ese corpus.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; puede describir elementos inexistentes en figuras ambiguas o de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto usada en entrenamiento es de 8.192 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base InternVL3_5-14B, que no se detalla en la informacion disponible.
- Madurez: repositorio sin descargas ni likes, creado en diciembre de 2026; no hay evidencia de validacion externa ni de evaluacion en produccion.
- Dependencia del modelo base: requiere cargar InternVL3_5-14B ademas del adaptador, con el coste de hardware asociado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/EuroVis2027-1181/InternVL-3.5-14B-SciVisCap
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-14B
- Dataset SciVisCap: https://huggingface.co/datasets/EuroVis2027-1181/SciVisCap
