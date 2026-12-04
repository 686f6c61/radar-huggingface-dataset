# mradermacher/Vedic-Astrology-v3.0-GGUF

## Resumen

Vedic-Astrology-v3.0 es un modelo de lenguaje de aproximadamente 3.086 millones de parametros (3,08 mil millones) afinado para conversacion en ingles, presuntamente orientado a tematica de astrologia vedica. El modelo original fue publicado por el usuario GodX777 en Hugging Face; la ficha que nos ocupa es la cuantizacion GGUF realizada por mradermacher, un conocido generador de cuantizaciones estaticas para la comunidad de inferencia local.

La relevancia de esta publicacion es practica: ofrece el modelo en formatos GGUF de entre 1,4 GB (Q2_K) y 6,3 GB (f16), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama. Al tratarse de una cuantizacion, no aporta informacion nueva sobre arquitectura, entrenamiento o datos; la model card se limita a listar los ficheros generados y a remitir a la model card del modelo base.

La informacion tecnica disponible es escasa: no se detallan arquitectura, longitud de contexto, licencia ni composicion del dataset de entrenamiento. Cualquier evaluacion rigurosa del modelo deberia remitirse al repositorio base GodX777/Vedic-Astrology-v3.0, cuya documentacion no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: GodX777/Vedic-Astrology-v3.0; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 3.085.938.688 (3,08 mil millones) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 27,9 GB |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-10-06 |
| Ultima actualizacion | 2026-12-01 |
| Descargas | 1590 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El recuento de parametros (3,08 mil millones) y la etiqueta `transformers` sugieren un transformer decoder-only de escala pequena, pero no se confirma si emplea atencion completa, atencion lineal, arquitectura hibrida SSM o alguna variante MoE. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT.

La unica innovacion tecnica documentada en esta ficha es la propia cuantizacion: mradermacher ha generado cuantizaciones estaticas (no ponderadas ni con imatrix) en doce variantes, desde Q2_K hasta f16. La model card indica explicitamente que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Especializacion tematica presunta en astrologia vedica, derivada del nombre del modelo base; no se documentan capacidades concretas adicionales.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: en`.
- No consta soporte de vision, audio ni modo thinking.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).

## Casos de uso

- Consultas conversacionales sobre astrologia vedica: el modelo puede mantener dialogos multi-turno en ingles sobre terminologia, cartas astrales y conceptos vedicos, aunque no se ha verificado la calidad ni la exactitud de las respuestas.
- Prototipado de chatbots tematicos: por su tamano reducido (3,08 mil millones de parametros) y sus cuantizaciones de 1,4 a 3,4 GB, es adecuado para probar rapidamente asistentes especializados en entornos de desarrollo sin infraestructura dedicada.
- Inferencia local en portatiles: las variantes Q4_K_S y Q4_K_M (1,9 y 2,0 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, util para demos offline.
- Experimentacion educativa: sirve como ejemplo de pipeline de cuantizacion GGUF y de despliegue de modelos pequenos en hardware de consumo.
- Generacion de contenido divulgativo en ingles: puede redactar textos introductorios sobre astrologia vedica, siempre con revision humana por el riesgo de alucinacion en un dominio sin base cientifica.
- Base para fine-tuning posterior: al ser un modelo pequeno, puede servir como punto de partida para ajustes especificos en dominios esotericos o culturales, aunque la licencia no disponible impide confirmar si el uso comercial esta permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K), 2,0 GB (Q4_K_M), 3,4 GB (Q8_0) y 6,3 GB (f16), mas el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad. En entornos profesionales, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vedic-Astrology-v3.0 (esta ficha) | 3,08 B | no disponible | no disponible | GGUF, safetensors | Afinado tematico en astrologia vedica, solo ingles |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre alternativas equivalentes en la documentacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe consultarse el repositorio base antes de cualquier despliegue en produccion.
- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La tematica de astrologia vedica carece de base cientifica; el modelo puede generar afirmaciones plausibles pero no verificables, con riesgo elevado de alucinacion en un dominio sin ground truth objetivo.
- No se documentan sesgos conocidos, pero al no disponer de informacion sobre el dataset de entrenamiento no puede descartarse la presencia de sesgos culturales o religiosos.
- La longitud de contexto es desconocida, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_M presentan perdida de calidad documentada por el propio cuantizador; para produccion se recomienda Q4_K_M o superior.
- El modelo base tiene solo 3,08 mil millones de parametros, por lo que su capacidad de razonamiento complejo, codigo y matematicas es previsiblemente limitada en comparacion con modelos de mayor escala.
- No hay resultados de benchmarks publicados que permitan validar su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Vedic-Astrology-v3.0-GGUF
- Modelo base: https://huggingface.co/GodX777/Vedic-Astrology-v3.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Vedic-Astrology-v3.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
