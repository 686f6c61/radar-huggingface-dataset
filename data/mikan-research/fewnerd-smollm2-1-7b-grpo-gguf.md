# mikan-research/fewnerd-smollm2-1.7b-grpo-gguf

## Resumen

fewnerd-smollm2-1.7b-grpo-gguf es un modelo de extraccion de entidades nombradas (NER) en ingles, publicado por mikan-research y derivado de HuggingFaceTB/SmolLM2-1.7B-Instruct mediante destilacion desde Qwen3-30B-A3B y un posterior ajuste con GRPO (Group Relative Policy Optimization). Su tarea es concreta: leer una frase en ingles y devolver un JSON con cada entidad nombrada citada literalmente y clasificada en uno de ocho tipos (persona, localizacion, organizacion, edificio, arte, producto, evento u otro). No es un modelo generalista, sino un especialista de proposito unico.

El modelo resuelve un problema de coste y privacidad: la extraccion de entidades con LLM grandes implica enviar texto de usuarios a servidores de terceros y asumir latencias y costes elevados. Esta version GGUF de 4 bits ocupa un unico fichero de 1,06 GB y responde en unos 3,7 segundos en una CPU de 2 nucleos sin GPU, lo que la hace viable en portatiles y entornos sin acelerador.

La relevancia actual reside en su metodologia de evaluacion: el autor fijo de antemano una regla de aceptacion (el modelo pequeno pasa si, con un 95% de confianza, no queda mas de 3 puntos por debajo del modelo grande) y la aplico sobre 3.000 frases de test anotadas por personas. El resultado declarado es 38,6% de coincidencia exacta frente al 31,9% de Qwen3-30B-A3B, por lo que el modelo supera el criterio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GGUF, fichero unico de 1,06 GB); el modelo original en 16 bits ocupa 3,42 GB |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros. Sobre esa base se aplico un ajuste LoRA (no se reentreno el modelo completo), lo que mantiene el coste de entrenamiento dentro de una sola GPU. El proceso de destilacion uso 12.000 frases de ejemplo respondidas por Qwen3-30B-A3B (modelo abierto de 30.000 millones de parametros, presumiblemente con arquitectura MoE segun su nomenclatura A3B), de modo que las etiquetas de entrenamiento se generaron de forma automatica sin anotacion humana.

Tras la destilacion, el modelo se entreno con GRPO: para cada item se generaron varias respuestas candidatas y se recompensaron las mas cercanas a las del modelo profesor, lo que refuerza la precision del formato JSON y de la clasificacion. Finalmente, los pesos se cuantizaron a 4 bits, reduciendo el tamano de 3,42 GB a 1,06 GB sin perdida de precision medible segun el autor. El conjunto de datos de destilacion se publica como mikan-research/fewnerd-distill y la evaluacion se realizo sobre el split supervised/test de DFKI-SLT/few-nerd.

## Capacidades

- Extraccion de entidades nombradas en ingles con salida JSON estructurada: cada entidad incluye el texto citado literalmente y su tipo.
- Clasificacion en ocho categorias: person, location, organization, building, art, product, event y other.
- Generacion de texto conversacional heredada de SmolLM2-1.7B-Instruct (pipeline text-generation, tag conversational), aunque el ajuste esta orientado a la tarea NER.
- Salida apta para postproceso automatico: al citar los nombres exactamente como aparecen, permite indexacion, enlazado (entity linking) y redaccion de datos sensibles.
- Capacidad multilingue: no disponible; el modelo declara unicamente ingles.
- Soporte de tool calling, agentes, vision o audio: no disponible; no se documenta ninguna de estas capacidades.
- Modo thinking: no disponible.

## Casos de uso

- Redaccion de datos personales (PII) en pipelines de texto: el modelo identifica nombres de personas y organizaciones en frases inglesas y devuelve el texto literal, lo que permite sustituirlos por marcadores antes de almacenar o enviar documentos a terceros, ejecutandose en local sin GPU.
- Construccion de indices de entidades para busqueda: procesar articulos o registros en lote con llama.cpp en CPU y volcar las entidades a un indice invertido que permita busquedas por persona, organizacion o lugar.
- Enriquecimiento de bases de datos de clientes o CRM: extraer organizaciones y localizaciones de notas libres en ingles para normalizar campos estructurados, con la ventaja de que el texto no sale de la infraestructura propia.
- Preprocesado para entity linking y knowledge graphs: la salida JSON con tipos y menciones literales encaja directamente como entrada de un resolutor de entidades contra Wikidata u otra base de conocimiento.
- Procesamiento por lotes en entornos sin GPU: al ocupar 1,06 GB y responder en unos 3,7 segundos por frase en 2 nucleos, es adecuado para trabajos nocturnos sobre volumenes moderados en servidores modestos o portatiles.
- Filtrado y anonimizacion en herramientas de cumplimiento: integrado en un pipeline previo al envio de textos a un LLM grande, reduce el riesgo de exponer nombres propios y disminuye el coste del modelo mayor.
- Prototipado y docencia: al ser un fichero GGUF unico con licencia cc-by-sa-4.0, sirve para demostrar destilacion y GRPO en entornos academicos con hardware limitado.

## Benchmarks y rendimiento

Datos declarados por el autor (metrica exact match sobre JSON completo; una entidad omitida, extra o mal tipada invalida toda la respuesta). Test de 3.000 frases de Few-NERD supervisado, anotadas por personas y no vistas en entrenamiento:

| Modelo | Coincidencia exacta JSON (%) |
|---|---|
| fewnerd-smollm2-1.7b-grpo-gguf (este modelo) | 38,6 |
| Qwen3-30B-A3B (modelo profesor) | 31,9 |
| fewnerd-smollm2-1.7b-grpo-lora | 38,1 |
| fewnerd-qwen3-0.6b-grpo-lora | 37,9 |
| fewnerd-qwen3-0.6b-grpo-w4a16 | 37,1 |
| fewnerd-qwen3-0.6b-grpo-gguf | 37,0 |
| fewnerd-smollm2-1.7b-grpo-w4a16 | 35,7 |

El autor senala que las puntuaciones absolutas son bajas porque las respuestas humanas siguen reglas de etiquetado detalladas que el modelo grande solo vio a traves de pocos ejemplos, y que los modelos pequenos superan al grande principalmente porque listan menos nombres dudosos. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la version GGUF; el fichero de 4 bits ocupa 1,06 GB y se ejecuta en RAM de CPU.
- GPU recomendadas: no disponibles; el autor posiciona esta version para CPU. Para GPU existe la variante w4a16 (1,23 GB) pensada para vLLM.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060 o inferiores) si se usa la variante w4a16, dado su tamano reducido.
- Despliegue: llama.cpp para la version GGUF; vLLM para la variante w4a16; transformers con el adaptador LoRA para la variante correspondiente.
- Latencia: aproximadamente 3,7 segundos por respuesta en una CPU de 2 nucleos sin GPU (dato del autor). Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (Few-NERD test) | Licencia | Formato |
|---|---|---|---|---|---|
| fewnerd-smollm2-1.7b-grpo-gguf | 1,71 B | no disponible | 38,6% | cc-by-sa-4.0 | GGUF 4 bits |
| fewnerd-qwen3-0.6b-grpo-gguf | 0,6 B (aprox.) | no disponible | 37,0% | no disponible | GGUF 4 bits |
| fewnerd-qwen3-0.6b-grpo-w4a16 | 0,6 B (aprox.) | no disponible | 37,1% | no disponible | w4a16 (vLLM) |
| Qwen3-30B-A3B (profesor) | 30 B (MoE) | no disponible | 31,9% | no disponible | no disponible |

La alternativa mas directa es la familia fewnerd-qwen3-0.6b del mismo autor, mas ligera (397 MB en GGUF) y pensada para portatiles; este modelo rinde ligeramente mejor a cambio de triplicar el tamano. No se dispone de datos de otros modelos NER comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se documenta soporte de otros idiomas, por lo que su uso en castellano no esta validado.
- Tarea estrecha: esta ajustado para NER con un esquema fijo de ocho tipos; no debe emplearse como modelo conversacional general ni para razonamiento abierto.
- Precision absoluta moderada: 38,6% de coincidencia exacta implica que mas de seis de cada diez frases del test no se reproducen de forma perfecta; en produccion conviene tolerar errores parciales o validar la salida.
- Sesgo hacia listas cortas: el autor indica que los modelos pequenos superan al grande en parte porque enumeran menos entidades dudosas, lo que puede traducirse en omisiones de menciones ambiguas.
- Riesgo de alucinacion: como modelo generativo, puede citar nombres que no aparecen literalmente en la frase o asignar tipos incorrectos; el postproceso debe verificar que cada mencion exista en el texto de entrada.
- Licencia cc-by-sa-4.0: permite uso comercial pero impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos propietarios.
- Longitud de contexto no documentada: no se especifica cuantas frases o tokens admite por peticion; el diseno apunta a una frase por consulta.
- Sin datos de sesgo demografico ni evaluaciones de robustez publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Proyecto Mikan (repositorio): https://github.com/mikan-research/mikan
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/fewnerd-distill
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Variante Qwen3-0.6B GGUF: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-gguf
- Variante Qwen3-0.6B w4a16: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
- Variante Qwen3-0.6B LoRA: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-lora
- Variante SmolLM2-1.7B w4a16: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Variante SmolLM2-1.7B LoRA: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
