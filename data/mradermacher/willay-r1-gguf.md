# mradermacher/willay-r1-GGUF

## Resumen
`mradermacher/willay-r1-GGUF` es la version cuantizada en formato GGUF del modelo `SZLHOLDINGS/willay-r1`, publicada por el usuario mradermacher. El repositorio recoge doce variantes de cuantizacion (de Q2_K a f16) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y runtimes compatibles, sin necesidad de cargar los pesos completos en precision original.

El modelo base cuenta con 494.032.768 parametros segun los metadatos del Hub y esta etiquetado como adaptador (`szl-kind:adapter`), con una auditoria fechada el 21 de diciembre de 2026 (`szl-audit:2026-12-21`). La model card no documenta arquitectura, datos de entrenamiento ni ventana de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

Su relevancia practica radica en el tamano reducido (el repo completo ocupa 5,4 GB y los cuantizados Q4 rondan los 0,5 GB) y en la licencia Apache 2.0, que facilita su integracion en prototipos y despliegues locales. El modelo esta marcado como conversacional y orientado al idioma ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en transformers) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura del modelo base: la model card del repositorio GGUF solo indica que se trata de cuantizaciones estaticas de `SZLHOLDINGS/willay-r1` y que la conversion se realizo desde el formato de transformers (`convert_type: hf`). El numero de parametros (494.032.768) es el unico dato estructural publicado.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La etiqueta `szl-kind:adapter` sugiere que el modelo base podria ser un adaptador derivado de otro modelo, pero no se especifica sobre que modelo se aplica ni el metodo de adaptacion. El repositorio incluye ademas una variante con cuantizacion ponderada por imatrix (`mradermacher/willay-r1-i1-GGUF`), que suele ofrecer mejor calidad en cuantizaciones bajas.

## Capacidades
- Generacion de texto conversacional en ingles, segun las etiquetas `conversational` y el pipeline declarado.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que facilita su exposicion mediante APIs compatibles con OpenAI.
- No consta soporte documentado de tool calling, function calling ni agentes multi-paso.
- No consta soporte multilingue distinto del ingles.
- No consta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Prototipado local de chatbots: con cuantizaciones Q4_K_M de unos 0,5 GB, el modelo puede cargarse en un portatil para validar flujos conversacionales en ingles antes de pasar a modelos mayores.
- Generacion de texto en entornos sin GPU: la variante Q3_K_S o Q2_K (0,4 GB) permite inferencia en CPU via llama.cpp para tareas de generacion de texto breve.
- Integracion en aplicaciones de escritorio: al ser un GGUF ligero, se puede empaquetar con llama.cpp o Ollama dentro de un binario de aplicacion sin dependencias de servidor.
- Evaluacion de cadenas de cuantizacion: el repositorio ofrece doce variantes del mismo modelo, lo que permite comparar degradacion de calidad entre Q2_K y Q8_0 en un caso concreto.
- Base para fine-tuning de adaptadores: al estar etiquetado como adaptador y con 494 millones de parametros, puede servir como punto de partida para ajustes especificos de dominio en ingles.
- Servicio de completado en edge computing: el tamano reducido permite desplegar el modelo en dispositivos con 1-2 GB de memoria dedicada para tareas de autocompletado o respuesta corta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5 GB para Q4_K_M, 0,4 GB para Q2_K y Q3_K_S, 0,6 GB para Q8_0 y 1,1 GB para f16 (cifras de tamano de archivo, sin overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque resultan sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPUs con al menos 2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el modelo base admite despliegue con transformers y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/willay-r1-GGUF | 494 M | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del base |
| mradermacher/willay-r1-i1-GGUF | 494 M | no disponible | Apache 2.0 | GGUF | Variante con cuantizacion imatrix |
| SZLHOLDINGS/willay-r1 | 494 M | no disponible | Apache 2.0 | transformers | Modelo base original |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de la misma categoria; las unicas alternativas documentadas en la informacion proporcionada son las variantes del mismo modelo base.

## Limitaciones y advertencias
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- La ventana de contexto es desconocida, lo que impide planificar tareas de contexto largo.
- Aunque la licencia es Apache 2.0, la etiqueta `szl-kind:adapter` y la auditoria `szl-audit:2026-12-21` indican que es un adaptador; conviene verificar las condiciones del modelo base antes de uso comercial.
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- No consta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que dependan de esas capacidades.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/willay-r1-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/willay-r1
- Variante imatrix: https://huggingface.co/mradermacher/willay-r1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#willay-r1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
