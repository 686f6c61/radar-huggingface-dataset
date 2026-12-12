# bisectgroup/molecular-tokenizers

## Resumen

`bisectgroup/molecular-tokenizers` es un repositorio unificado de tokenizadores para representaciones de moleculas en formato textual, desarrollado por el grupo Bisect en el contexto del proyecto NovoMolGen. No es un modelo generativo en si mismo, sino un conjunto de seis tokenizadores que cubren las combinaciones de tres gramaticas de representacion molecular (SMILES, SELFIES y SAFE) con dos estrategias de segmentacion (atomwise y GPE, *grapheme pair encoding*), mas un alfabeto derivado de corpus en `selfies_alphabet.json`.

El problema que resuelve es la fragmentacion de vocabularios en la generacion molecular: cada trabajo previo define su propio esquema de tokenizacion, lo que dificulta comparar arquitecturas y reutilizar pesos entre pipelines. Este repositorio empaqueta las seis variantes bajo una API comun (`load_molecular_tokenizer`) y una licencia permisiva Apache 2.0, lo que permite intercambiar gramaticas sin reescribir el codigo de preprocesado.

Es relevante para investigadores que entrenan modelos de lenguaje quimico (generacion de moleculas, optimizacion de propiedades, *de novo design*) y necesitan un punto de partida reproducible. La informacion disponible no incluye detalles sobre arquitectura de los modelos que consumen estos tokenizadores, tamano de vocabulario, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de tokenizadores, no de modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio quimico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador (no se especifica formato exacto; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio contiene seis tokenizadores organizados en dos ejes. El primero es la gramatica de representacion: SMILES (lineal, ambigua), SELFIES (lineal, garantiza validez sintactica) y SAFE (fragmentacion basada en anillos y cadenas). El segundo es la estrategia de segmentacion: *atomwise*, que trata cada atomo como unidad, y GPE, un esquema de merges inspirado en BPE que aprende unidades subestructurales a partir de un corpus.

El fichero `selfies_alphabet.json` se describe como derivado de corpus, lo que sugiere que el vocabulario SELFIES se construyo a partir de un conjunto de moleculas de entrenamiento, aunque no se detalla su composicion, tamano ni procedencia. No hay informacion sobre el numero de merges de los tokenizadores GPE, el tamano de vocabulario resultante de cada variante ni los hiperparametros de entrenamiento del tokenizador. Tampoco se documenta si los tokenizadores se validaron contra conjuntos como ChEMBL, ZINC o PubChem.

## Capacidades

- Tokenizacion y detokenizacion de moleculas en tres gramaticas (SMILES, SELFIES, SAFE).
- Dos modos de segmentacion por gramatica: atomwise y GPE.
- Carga unificada mediante `load_molecular_tokenizer(org, repo, grammar, mode)`.
- Compatibilidad con la libreria `transformers` (tag `transformers`, `endpoints_compatible`).
- Alfabeto SELFIES derivado de corpus disponible como fichero JSON independiente.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es infraestructura de preprocesado.

## Casos de uso

- Entrenamiento de modelos de generacion molecular: usar los tokenizadores SELFIES o SAFE como capa de entrada para modelos autoregresivos, aprovechando que SELFIES garantiza validez sintactica de las cadenas generadas.
- Comparativa controlada de gramaticas: al compartir API, permite entrenar el mismo modelo con SMILES, SELFIES y SAFE y aislar el efecto de la representacion en la calidad de las moleculas generadas.
- Filtrado y canonicalizacion en pipelines de quimioinformatica: tokenizar lotes de moleculas de una base de datos para alimentar modelos de propiedades o de docking.
- Aumento de datos con SAFE: la fragmentacion en anillos y cadenas facilita tareas de *scaffold hopping* y generacion condicionada a fragmentos.
- Integracion en flujos con Hugging Face: al estar etiquetado como `endpoints_compatible`, puede desplegarse junto a modelos de la plataforma sin adaptadores propios.
- Reproducibilidad de experimentos: fijar la version del tokenizador en un repositorio evita divergencias de vocabulario entre ejecuciones y equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser tokenizadores, no requieren GPU: la carga y el uso son operaciones de CPU con huella de memoria minima (orden de kilobytes a pocos megabytes, no especificado).
- No aplica VRAM para inferencia de modelo; la VRAM dependera del modelo generativo que consuma estos tokenizadores.
- Compatible con cualquier entorno Python que soporte `transformers`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; en la practica quedan dominados por el modelo aguas abajo, no por el tokenizador.

## Comparativa con modelos similares

| Repositorio | Gramaticas | Estrategias | Licencia | API unificada |
|---|---|---|---|---|
| bisectgroup/molecular-tokenizers | SMILES, SELFIES, SAFE | atomwise, GPE | Apache 2.0 | Si |
| Tokenizadores SMILES ad hoc en repos de modelos | SMILES | variable | variable | No |
| Tokenizadores SELFIES de la comunidad | SELFIES | variable | variable | No |

No se dispone de datos de rendimiento ni de vocabulario para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo: no genera moleculas por si mismo, solo transforma representaciones. Cualquier expectativa de generacion requiere un modelo aguas abajo.
- No se documenta el corpus de entrenamiento de los tokenizadores GPE ni del alfabeto SELFIES, lo que impide evaluar sesgos de cobertura (por ejemplo, infrarrepresentacion de moleculas con metales o macrociclos).
- Ausencia total de metricas: no hay datos de compresion, tasa de reconstruccion exacta ni comparacion con tokenizadores previos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus quimicos empleados en su propio pipeline.
- Riesgo de alucinacion no aplica al tokenizador; si aplica al modelo que lo use, que puede producir cadenas sintacticamente validas pero quimicamente inviables.
- No hay informacion sobre mantenimiento, versionado semantico ni compatibilidad con versiones futuras de `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bisectgroup/molecular-tokenizers
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
