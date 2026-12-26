# mradermacher/Unnamed-Exp-70b-v0.7.A-GGUF

## Resumen
`mradermacher/Unnamed-Exp-70b-v0.7.A-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo base `TheSkullery/Unnamed-Exp-70b-v0.7.A`, un modelo de lenguaje conversacional de aproximadamente 70.553 millones de parametros y entrenado unicamente en ingles. La ficha que nos ocupa no es un modelo original, sino una distribucion derivada preparada por mradermacher, automatizador habitual de cuantizaciones GGUF en el ecosistema Hugging Face, pensada para ejecutar el modelo en hardware local mediante llama.cpp y herramientas compatibles.

Su relevancia practica radica en que el tamano de un modelo de 70B resulta inaccesible en precision completa para la mayoria de equipos de investigacion y desarrollo. Esta version ofrece rangos de cuantizacion desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite desplegar el modelo en configuraciones de memoria muy dispares, desde estaciones de trabajo con dos GPU de 24 GB hasta servidores con A100 o H100. El repositorio tiene 481,3 GB por contener todos los ficheros generados, y el modelo base apenas cuenta con traccion (157 descargas y 0 likes en el momento de la consulta).

No hay informacion publica en la model card sobre la arquitectura interna, la ventana de contexto, los datos de entrenamiento, los benchmarks ni la licencia del modelo original. Cualquier evaluacion en produccion deberia consultar el repositorio base `TheSkullery/Unnamed-Exp-70b-v0.7.A` antes de tomar decisiones, ya que los metadatos de esta cuantizacion no permiten validar esas propiedades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; no se detalla en la model card) |
| Parametros totales | 70.553.706.560 (~70,55 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (partido en 2 partes), Q8_0 (partido en 2 partes) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones locales); modelo base en formato Hugging Face/transformers |
| Modelo base | TheSkullery/Unnamed-Exp-70b-v0.7.A |
| Autor de la cuantizacion | mradermacher |
| Libreria | transformers (metadatos), ejecucion via llama.cpp |
| Tamano del repositorio | 481,3 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2025-04-08 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos del Hub solo confirman que se trata de un modelo de aproximadamente 70,55 mil millones de parametros, etiquetado como `transformers` y `conversational`, con una ventana de contexto no especificada. No hay indicios de que sea un modelo MoE, y no se proporciona informacion sobre numero de capas, dimension de atencion, cabezas, si usa atencion lineal o decodificacion especulativa, ni sobre el tokenizador o el vocabulario.

Tampoco se documenta el proceso de entrenamiento: no se indica el numero de tokens, la composicion del conjunto de datos, si hubo ajuste por instrucciones, RLHF o DPO, ni que tecnicas de alineacion se aplicaron. La unica innovacion documentada en esta ficha es el propio proceso de cuantizacion estatico realizado por mradermacher a partir del modelo base en formato Hugging Face, con version de cuantizacion 2 y cuantizacion de tensores de salida activada. El autor advierte en la model card que las cuantizaciones ponderadas con imatrix no estan disponibles en el momento de la publicacion y que podrian no llegar a ofrecerse.

## Capacidades
- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del Hub.
- Razonamiento y generacion de codigo: no hay confirmacion explicita en la model card, por lo que se considera no verificado.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse en infraestructuras compatibles con la API de Hugging Face.

## Casos de uso
- Inferencia local en estaciones de trabajo: las variantes Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB), marcadas por el autor como rapidas y recomendadas, permiten ejecutar un modelo de 70B en equipos con dos GPU de 24 GB o una unica GPU de 48 GB.
- Prototipado conversacional en ingles: el modelo esta etiquetado como conversacional y puede emplearse como base para chatbots de investigacion en entornos controlados, siempre que se validen previamente la calidad y la licencia del modelo original.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes entre Q2_K y Q8_0, lo que permite medir el degradado de perplejidad y calidad frente al modelo base en tareas de generacion abierta.
- Servidores modestos con modelo particionado: las variantes Q6_K y Q8_0 estan divididas en dos partes para facilitar su descarga y carga con `llama.cpp`, aunque ambos ficheros deben reunirse antes de la inferencia.
- Despliegue detras de una API compatible: al usar el formato GGUF, puede integrarse en herramientas como llama.cpp server, Ollama o interfaces compatibles con la API de OpenAI, siempre que el equipo disponga de suficientes recursos de memoria.
- Experimentacion con reducciones agresivas: Q2_K (26,5 GB) y IQ4_XS (38,4 GB) sirven para evaluar el punto de equilibrio entre memoria y calidad en hardware de consumo, recordando que el propio autor advierte de que Q3_K_M tiene calidad inferior.
- Generacion de texto asistida por lotes: para tareas de produccion en lote (resumen, reescritura, extraccion) en ingles, el modelo puede servir como motor de inferencia en una cola gestionada localmente, siempre que se haya verificado el comportamiento en dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion (tamano de fichero aproximado mas overhead de contexto y KV cache):
  - Q2_K: 26,5 GB.
  - Q3_K_S: 31,0 GB.
  - Q3_K_M: 34,4 GB (calidad inferior segun el autor).
  - Q3_K_L: 37,2 GB.
  - IQ4_XS: 38,4 GB.
  - Q4_K_S y Q4_K_M: 40,4 GB y 42,6 GB (recomendadas por el autor).
  - Q5_K_S y Q5_K_M: 48,8 GB y 50,0 GB.
  - Q6_K: 58,0 GB, en dos partes.
  - Q8_0: 75,1 GB, en dos partes.
- GPU recomendadas: configuraciones de 2x24 GB (RTX 4090, RTX 3090 o A6000) para Q4_K_S/Q4_K_M; A100 80 GB o H100 80 GB para Q6_K y Q8_0; para Q5_K_M se necesita al menos 1x48 GB o una particion de A100/H100 con mas de 60 GB libres tras reservar KV cache.
- GPU de consumo: las cuantizaciones Q2_K a Q3_K_S pueden caber en una RTX 4090 (24 GB) solo con offload parcial o reduciendo el contexto, dado que los ficheros superan los 26 GB; el modelo no cabe integro en una unica GPU de 24 GB en ninguna variante.
- Opciones de despliegue: llama.cpp (compatible con GGUF nativo), Ollama, interfaces basadas en llama.cpp con API compatible OpenAI, y endpoints compatibles con el Hub. El propio autor remite a los README de TheBloke para instrucciones de uso y union de ficheros multi-parte.
- Latencia y throughput: no disponibles; no se han publicado mediciones del autor ni del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| `mradermacher/Unnamed-Exp-70b-v0.7.A-GGUF` (este) | ~70,55 B | no disponible | no disponible | GGUF en Hugging Face | Unicamente ingles; 157 descargas |
| `TheSkullery/Unnamed-Exp-70b-v0.7.A` (modelo base) | ~70,55 B | no disponible | no disponible | Hugging Face/transformers | Fuente original de la cuantizacion |
| Otros modelos GGUF de 70B de mradermacher (p. ej. Llama 3.x 70B) | 70 B | no disponible en esta ficha | depende del modelo base | GGUF en Hugging Face | Categoria equivalente pero con base distinta; no se aportan datos comparativos verificados |

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a los dos registros disponibles.

## Limitaciones y advertencias
- Modelo solo en ingles: la model card declara `language: en` sin indicar capacidades multilingues adicionales.
- Licencia no disponible: no se puede asumir uso comercial sin consultar primero el repositorio base `TheSkullery/Unnamed-Exp-70b-v0.7.A`; la ausencia de licencia o de referencia en la ficha impide validar las condiciones de explotacion.
- Riesgo de alucinacion no documentado: la model card no aporta datos sobre tasas de alucinacion ni precauciones de uso, por lo que en produccion conviene validar las salidas.
- Contexto desconocido: al no indicarse la longitud de contexto, se desconoce el coste del KV cache y la idoneidad del modelo para tareas de contexto largo.
- Cuantizacion no ponderada: el autor advierte de que no existen imatrix/weighted quants en este momento; la calidad relativa frente al modelo base no esta medida ni documentada.
- Variantes de baja calidad: el autor etiqueta explicitamente Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas y seguras.
- Ficheros partidos: Q6_K y Q8_0 se distribuyen en dos partes que deben descargarse y unirse antes de la inferencia; el usuario debe consultar las instrucciones de concatenacion.
- Uso de memoria: aun con Q2_K (26,5 GB) no es posible cargar el modelo integro en una GPU de 24 GB sin offload parcial; las estimaciones de VRAM reales superan los tamanos de fichero al sumar el KV cache y contexto.
- Traccion baja: 157 descargas y 0 likes a la fecha de la ficha, sin garantia de soporte o mantenimiento activo por parte del autor de las cuantizaciones.
- Repositorio voluminoso: 481,3 GB por contener todas las cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces
- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Unnamed-Exp-70b-v0.7.A-GGUF
- Modelo base: https://huggingface.co/TheSkullery/Unnamed-Exp-70b-v0.7.A
- Pagina de descarga por modelo: https://hf.tst.eu/model#Unnamed-Exp-70b-v0.7.A-GGUF
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
