# BorisTM/character-vectors

## Resumen

Character vectors es un repositorio de pesos de n-gramas de caracteres desarrollado por BorisTM, pensado para complementar codificadores de frases multilingues (multilingual sentence encoders) en tareas de similitud entre frases, recuperacion cross-lingual y mineria de bitextos. Cubre 43 pares de idiomas, con enfasis en lenguas de bajos recursos como udm, kpv, mhr, mrj, myv, mdf, awa, bho, mai, szl y ltg, junto con idiomas de mayor soporte como ru, it, hi, pl, cs, lt y lv.

No se trata de un modelo neuronal entrenado de extremo a extremo, sino de un conjunto de pesos de n-gramas de caracteres que se combinan con las representaciones de un codificador de frases preexistente para recuperar traducciones sin necesidad de ajuste fino (fine-tuning) ni de datos paralelos de entrenamiento. El codigo asociado esta publicado en un repositorio de GitHub del mismo autor y los datos de origen provienen de Wikimedia/Wikipedia.

Su relevancia actual radica en que permite realizar recuperacion cross-lingual en idiomas con escasos recursos paralelos aprovechando informacion superficial de caracteres, con un coste computacional muy bajo (el repositorio ocupa 0.1 GB) y resultados por consulta publicados para cinco codificadores multilingues distintos. La ficha se basa unicamente en la informacion disponible en Hugging Face y en el repositorio enlazado; los datos no proporcionados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | N-gramas de caracteres combinados con embeddings de frases de un codificador externo (no es un transformer propio) |
| Parametros totales | No disponible (repositorio de 0.1 GB de pesos de n-gramas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 22 codigos: udm, kpv, mhr, mrj, myv, mdf, ru, it, lmo, lij, scn, vec, hi, awa, bho, mai, pl, cs, szl, lt, lv, ltg (43 pares de idiomas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | No disponible (repositorio con pesos de n-gramas en la carpeta `weights`; no se especifica formato estandar como safetensors o GGUF) |

## Arquitectura y entrenamiento

El recurso no define una arquitectura neuronal propia. Consiste en pesos de n-gramas de caracteres que se combinan con las representaciones vectoriales de un codificador de frases multilingue para calcular similitud entre frases entre idiomas. El codigo publicado en GitHub implementa esta combinacion y permite recuperar traducciones sin ajustar el codificador ni disponer de corpus paralelos de entrenamiento.

Los datos de origen declarados corresponden al dataset `wikimedia/wikipedia`. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del corpus por idioma, ni si hubo etapas de entrenamiento con RLHF o DPO (no aplica en un recurso de este tipo). Tampoco se especifica el tamano (orden) de los n-gramas de caracteres ni los hiperparametros de combinacion. Se publican resultados por consulta para cinco codificadores multilingues en la carpeta `results`, pero no se enumeran sus nombres en la model card.

## Capacidades

- Similitud entre frases (pipeline `sentence-similarity`).
- Recuperacion cross-lingual entre los 43 pares de idiomas cubiertos.
- Mineria de bitextos (extraccion de pares de traduccion a partir de textos no alineados).
- Soporte de lenguas de bajos recursos mediante caracteristicas de n-gramas de caracteres.
- Combinacion con embeddings de frases sin fine-tuning del codificador.
- Resultados por consulta publicados para cinco codificadores multilingues.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Mineria de bitextos para lenguas de bajos recursos: el recurso permite extraer pares de frases candidatos a traduccion entre, por ejemplo, udm y ru, o mhr y ru, sin disponer de corpus paralelos previos, usando los pesos de n-gramas combinados con un codificador multilingue.
- Construccion de memorias de traduccion para idiomas con pocos datos: combinando la similitud cross-lingual con un corpus de Wikipedia en idiomas como awa, bho o mai, se pueden proponer alineaciones de frases para revisar manualmente.
- Recuperacion cross-lingual en motores de busqueda: un usuario consulta en italiano y se recuperan documentos en lmo, lij, scn o vec, explotando la similitud de caracteres y el codificador base.
- Evaluacion de codificadores multilingues: los resultados por consulta publicados para cinco codificadores permiten comparar su comportamiento en pares de idiomas concretos antes de decidir que codificador usar en produccion.
- Aumento de datos para entrenamiento de modelos de traduccion: generar pares de frases alineados en ltg, szl o kpv para ampliar corpus paralelos existentes.
- Sistemas de deduplicacion y alineacion de articulos de Wikipedia entre idiomas: identificar articulos equivalentes entre ediciones linguisticas mediante similitud de frases y caracteristicas de n-gramas.
- Prototipado de bajo coste: el repositorio completo ocupa 0.1 GB, por lo que puede integrarse en entornos con recursos limitados junto con un codificador multilingue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados por consulta para cinco codificadores multilingues en la carpeta `results` del repositorio, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del codificador de frases multilingue con el que se combine, no del repositorio de n-gramas (0.1 GB).
- GPU recomendadas: no disponible; la carga principal la determina el codificador base seleccionado.
- Ejecucion en GPU de consumo: viable si el codificador base cabe en la GPU; los pesos de n-gramas anaden una huella minima (0.1 GB).
- Opciones de despliegue: no disponible; el codigo esta en GitHub y puede combinarse con cualquier codificador de frases, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Recurso | Enfoque | Idiomas / cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| BorisTM/character-vectors | N-gramas de caracteres + embedding de frases | 22 idiomas, 43 pares, foco en bajos recursos | CC-BY-SA-4.0 | Hugging Face y GitHub |
| Codificadores multilingues (p. ej. familia LaBSE o similares) | Transformer de frases multilingue | Cobertura variable; no disponible el detalle | Variable | No disponible en la informacion |
| Alineadores estadisticos tipo ef-laser / Laser | Embeddings de frases | Cobertura variable | Variable | No disponible en la informacion |

No se dispone de datos comparativos numericos (parametros, contexto, rendimiento) en la informacion proporcionada para establecer una comparacion cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al usar Wikipedia como fuente, los sesgos del corpus (cobertura desigual por idioma) pueden trasladarse al recurso.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion de pares de frases puede devolver falsos positivos que requieren validacion humana.
- Limitaciones de idioma: la cobertura es de 43 pares de idiomas; si el par solicitado no esta en esa lista, el recurso no esta disenado para ese caso.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia; conviene revisar las obligaciones en uso comercial y en productos derivados.
- El recurso depende de un codificador de frases externo; no se especifica que codificadores estan soportados de forma oficial ni sus requisitos de version.
- No se documentan detalles sobre el tamano de n-gramas, hiperparametros ni proceso de construccion de los pesos, lo que limita la reproducibilidad sin inspeccionar el codigo del repositorio.
- La licencia derivada de Wikipedia (CC-BY-SA) impone condiciones compatibles con el uso asignado; cualquier redistribucion de los pesos debe mantener esa licencia.

## Enlaces

- Hugging Face: https://huggingface.co/BorisTM/character-vectors
- Carpeta de pesos: https://huggingface.co/BorisTM/character-vectors/tree/main/weights
- Resultados por consulta: https://huggingface.co/BorisTM/character-vectors/tree/main/results
- Codigo en GitHub: https://github.com/BlessedTatonka/character-vectors
- Dataset de origen: https://huggingface.co/datasets/wikimedia/wikipedia
