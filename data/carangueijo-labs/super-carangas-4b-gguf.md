# Carangueijo-Labs/Super-Carangas-4B-GGUF

## Resumen

Super-Carangas-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Super-Carangas-4B, desarrollado por Carangueijo-Labs. Se trata de un modelo conversacional de aproximadamente 4.200 millones de parametros (4.205.751.296 segun los metadatos del Hub) orientado al portugues de Brasil y al ingles, derivado de una base denominada Carangas-4B v3 sobre la que se aplico una tecnica que el autor describe como "Weight-Space Programming" quirurgico sobre 6 capas MLP.

Su relevancia practica radica en que ofrece una version lista para ejecucion local con llama.cpp, con cuantizaciones Q4_K_M (2741,2 MB) y q8_0 (4482,4 MB), lo que permite desplegar un modelo de ~4B en hardware de consumo. La cuantizacion Q4_K_M incorpora una imatrix calibrada especificamente con texto en portugues de Brasil (80 chunks), un detalle poco habitual que busca preservar el rendimiento en ese idioma tras la compresion. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2741,2 MB) y q8_0 (4482,4 MB) |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 esta en Carangueijo-Labs/Super-Carangas-4B |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Carangas-4B v3, sobre el que se aplico una modificacion descrita como "surgical 6-MLP Weight-Space Programming", es decir, una intervencion directa en los pesos de seis capas MLP. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de esta distribucion GGUF es la imatrix de calibracion en portugues de Brasil usada para la variante Q4_K_M (80 chunks), mientras que la variante q8_0 no emplea imatrix por ser de 8 bits. El autor advierte explicitamente que las puntuaciones del modelo en BF16 no representan el rendimiento de la version cuantizada a 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno (el tag `conversational` y el ejemplo `llama-cli -cnv` confirman uso de chat).
- Soporte principal de portugues de Brasil, con ingles como idioma secundario.
- Ejecucion local en llama.cpp, incluida la descarga directa desde el Hub con `llama-cli -hf`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistentes conversacionales en portugues de Brasil: el modelo esta calibrado con imatrix en pt-BR y su tag `conversational` lo orienta a dialogo; puede ejecutarse localmente con llama.cpp para prototipos de chatbot en ese idioma.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante Q4_K_M de 2,7 GB permite inferencia en CPU con llama.cpp, adecuada para entornos de desarrollo con RAM moderada.
- Aplicaciones de privacidad local: al ejecutarse en local, permite procesar texto en portugues sin enviar datos a servicios externos, util en escenarios con requisitos de confidencialidad.
- Generacion de texto en ingles como idioma secundario: aunque el foco es pt-BR, el modelo declara soporte de ingles para tareas basicas de redaccion o resumen.
- Integracion en pipelines de servidor via endpoints compatibles: el tag `endpoints_compatible` sugiere uso detras de servidores de inferencia tipo llama.cpp server.
- Experimentacion e investigacion sobre cuantizacion con imatrix por idioma: la variante Q4_K_M con imatrix pt-BR sirve como caso de estudio reproducible para evaluar el impacto de la calibracion linguistica en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card del modelo base (Carangueijo-Labs/Super-Carangas-4B) para metodologia y puntuaciones en BF16, y advierte que esos resultados no equivalen al rendimiento de la cuantizacion a 4 bits.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 2,7 GB para Q4_K_M y 4,5 GB para q8_0, mas el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs de consumo con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque el autor no publica recomendaciones especificas.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~3-5 GB libres segun cuantizacion.
- Opciones de despliegue: llama.cpp (documentado con `llama-cli -hf`), y por el formato GGUF y el tag `endpoints_compatible`, servidores compatibles con llama.cpp. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de ~4B.

## Limitaciones y advertencias

- El autor advierte que las puntuaciones en BF16 del modelo base no representan el rendimiento de la version cuantizada a 4 bits; la calidad de Q4_K_M puede degradarse respecto al modelo original.
- Cobertura linguistica limitada a portugues (pt-BR) e ingles; no se declara soporte para otros idiomas.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no conviene asumirlas en produccion.
- No se publican benchmarks, contexto maximo ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en tareas criticas.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no documentadas aqui.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
