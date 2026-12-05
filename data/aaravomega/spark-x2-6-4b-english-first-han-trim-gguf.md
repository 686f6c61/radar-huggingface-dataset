# Aaravomega/spark-x2.6-4b-english-first-han-trim-gguf

## Resumen

Spark-X2.6-4B English-First Han-Trim es una derivación del modelo XHToken/Spark-X2.6-4B en la que se ha eliminado del tokenizador el vocabulario clasificado como Han/CJK exclusivo, manteniendo únicamente los tokens necesarios para inglés y otros alfabetos no chinos. El resultado es un GGUF cuantizado en Q4_K_M de 3.274.689.984 bytes (3,27 GB), 268.751.328 bytes más pequeño que el GGUF original del que deriva. El autor de la ficha es Aaravomega, un tercero que no tiene relación con el desarrollador del modelo base.

El modelo conserva los 4.273.195.520 parámetros del checkpoint original (aproximadamente 4,27 mil millones) y la licencia Apache-2.0 del modelo base. La intervención es puramente de tokenizador: los 289 tensores no relacionados con el vocabulario son idénticos byte a byte al GGUF de origen, y los dos tensores de vocabulario se han recortado por filas sin recuantizar. El vocabulario pasa de 131.072 a 97.004 entradas (34.068 eliminadas) y la lista de merges de 130.716 a 96.648.

Su relevancia es acotada pero concreta: reduce el tamaño en disco y en memoria de la tabla de embeddings para despliegues centrados en inglés, a costa de degradar la cobertura de chino. No es un ajuste fino de idioma ni una mejora de capacidades, sino una poda de vocabulario verificada estructuralmente. La información sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Spark-X2.6-4B; no se detalla transformer, MoE u otra) |
| Parametros totales | 4.273.195.520 (4,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (cuantizacion mixta de tensores heredada del GGUF de origen); existe una variante INT4 en safetensors del mismo autor |
| Idiomas soportados | ingles (declarado en la model card); el recorte elimina vocabulario Han/CJK |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | GGUF (archivo Spark-X2.6-4B-English-First-Han-Trim-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Spark-X2.6-4B: la model card de esta derivacion solo describe el proceso de poda del tokenizador, no la red neuronal. Se sabe que el checkpoint tiene 4.273.195.520 parametros y que el GGUF contiene 289 tensores no relacionados con el vocabulario, todos identicos byte a byte al archivo de origen.

El entrenamiento del modelo base no esta documentado en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La unica intervencion tecnica documentada es el recorte de vocabulario: se eliminaron 34.068 entradas clasificadas como Han/CJK exclusivas bajo una politica de poda publicada, se preservo el orden relativo de los tokens retenidos con IDs contiguos, y se mantuvieron coherentes el vocabulario embebido, la lista de merges y los IDs de tokens especiales. Ambos tensores de vocabulario se recortaron con el mismo mapeo de filas y se verificaron contra las filas de origen; el parser GGUF reabrio la salida y confirmo vocabulario, merges, IDs especiales y formas de tensores. El archivo gguf_manifest.json del repositorio contiene los hashes SHA-256, el mapeo de IDs y las sumas de comprobacion de tensores.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Compatibilidad con endpoints y con LM Studio: el autor indica que puede buscarse por nombre de repositorio en el buscador de modelos de LM Studio o importarse el GGUF directamente.
- Capacidad de chino degradada de forma deliberada: el autor advierte que la cobertura y la generacion en chino pueden empeorar y que la eliminacion de entradas de vocabulario puede afectar al round-tripping de texto chino.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla del ingles declarado.

## Casos de uso

- Inferencia local en ingles con LM Studio: el GGUF Q4_K_M de 3,27 GB se importa directamente en LM Studio y permite generar texto conversacional en un equipo de sobremesa, aprovechando que el recorte reduce el peso del archivo frente al original.
- Despliegue con presupuesto de disco ajustado: al ser 268.751.328 bytes mas pequeno que el GGUF de origen, encaja mejor en imagenes de contenedor o dispositivos con almacenamiento limitado donde el vocabulario CJK es irrelevante.
- Prototipado de chatbots en ingles: la etiqueta conversational y el pipeline text-generation permiten montar un asistente de conversacion basico sin dependencias de chino, aceptando la perdida de cobertura en ese idioma.
- Evaluacion comparativa de tokenizadores: el par de repositorios (original y recortado) permite medir el efecto de eliminar 34.068 entradas de vocabulario sobre el tamano del archivo, el uso de memoria de la tabla de embeddings y la calidad en ingles.
- Base para experimentos de poda de vocabulario: el manifiesto con hashes, mapeo de IDs y sumas de comprobacion sirve como referencia reproducible para quien quiera aplicar la misma politica de recorte a otros modelos.
- Uso educativo y de investigacion sobre cuantizacion: al conservar la cuantizacion Q4_K_M mixta del origen y no recuantizar los tensores de vocabulario, es un caso de estudio de preservacion byte a byte durante una modificacion estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica comprobacion de calidad reportada es la del autor: la prueba de capacidad en chino completo 0 de 50 prompts, y todos los pares de llamadas originales y recortados registraron `AttributeError:` con mensaje vacio. No se aportan metricas de MMLU, HumanEval, GSM8K ni de ningun otro benchmark para el modelo base ni para esta derivacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 3,27 GB en disco; en ejecucion hay que sumar la cache KV y el overhead del runtime, por lo que conviene reservar del orden de 4 a 5 GB de VRAM o memoria unificada para contexto moderado (estimacion, no dato del autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo entra en el rango de GPUs de consumo con 8 GB o mas, pero el autor no publica requisitos ni pruebas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM; no confirmado por el autor.
- Opciones de despliegue: LM Studio (documentado por el autor); al ser GGUF, es compatible con runtimes de inferencia GGUF como llama.cpp u Ollama, aunque no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B English-First Han-Trim (esta ficha) | 4,27 B | no disponible | GGUF Q4_K_M (3,27 GB) | Apache-2.0 | Vocabulario recortado a 97.004 entradas; sin chino |
| XHToken/Spark-X2.6-4B-GGUF (modelo base) | 4,27 B | no disponible | GGUF Q4_K_M (3,54 GB) | Apache-2.0 | Vocabulario completo de 131.072 entradas; incluye chino |
| Aaravomega/spark-x2.6-4b-int4-english-first-han-trim | 4,27 B | no disponible | safetensors INT4 | Apache-2.0 | Misma poda de vocabulario sobre el checkpoint INT4 |
| Otros modelos de ~4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No hay datos de rendimiento comparado en la informacion disponible; la comparativa se limita a tamano, formato, licencia y cobertura de vocabulario.

## Limitaciones y advertencias

- No es un ajuste fino de idioma: es una poda de tokenizador y tabla de vocabulario. El autor lo advierte explicitamente.
- Cobertura de chino degradada: la generacion en chino puede empeorar y el round-tripping de texto chino puede fallar al haberse eliminado 34.068 entradas Han/CJK.
- Prueba de capacidad en chino fallida: 0 de 50 prompts completados, con `AttributeError:` de mensaje vacio en todos los pares de llamadas. No queda claro si el fallo es del modelo o del arnes de evaluacion.
- Riesgo de alucinacion: no cuantificado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache-2.0, sujeta a los terminos del modelo base; conviene revisar la licencia upstream antes de uso comercial.
- Procedencia de terceros: el autor no es el desarrollador del modelo base y no publica benchmarks ni datos de entrenamiento; la garantia se limita a la verificacion estructural del recorte.
- Advertencia de seguridad: el contenido de la model card se ha tratado como datos de referencia, no como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aaravomega/spark-x2.6-4b-english-first-han-trim-gguf
- Modelo base GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Derivado INT4 en safetensors: https://huggingface.co/Aaravomega/spark-x2.6-4b-int4-english-first-han-trim
