# MouseWurX/Wicked-Nano5-95B-Mistral-GGUF

## Resumen

Wicked Nano5 95B Mistral GGUF es una cuantizacion en formato GGUF del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario MouseWurX mediante un metodo propio denominado WickTrim con cuantizacion de precision mixta y matrices de importancia (imatrix). El modelo original es una mezcla de expertos (MoE) de 95.192.439.439 parametros totales y 7B parametros activos, desarrollada por Mistral AI, y esta version la reduce a ficheros de entre 27,3 GB y 45,9 GB para poder ejecutarse en hardware local con llama.cpp.

La relevancia de esta ficha radica en que compara directamente el error de cuantizacion de sus cinco ficheros frente a alternativas de Unsloth y Xylolabs sobre texto de Wikipedia, codigo C y codigo generico. El autor indica que hasta 46 GB los resultados son competitivos, y que a partir de 50 GB conviene usar las cuantizaciones de terceros, que presentan aproximadamente la mitad de error en texto y un tercio en codigo.

El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, heredada del modelo base, y el autor advierte explicitamente de que no es un lanzamiento oficial de Mistral ni cuenta con su respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el modelo base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (indicado en el nombre del modelo base, A7B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion del autor (no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB), con precision mixta e imatrix |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos de Mistral AI con 95.192.439.439 parametros totales y 7B activos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La contribucion tecnica de esta version es el metodo WickTrim, que combina cuantizacion de precision mixta con matrices de importancia y esta asociado a dos articulos (arXiv:2505.22988 y arXiv:2611.26157). El autor publica una metrica de error que mide la divergencia entre la distribucion de siguiente token del modelo cuantizado y la del modelo completo: cuanto menor, mejor. Los valores medidos son 0,128/0,114/0,071/0,032/0,019 en texto de Wikipedia, 0,215/0,200/0,144/0,076/0,048 en codigo C y 0,171/0,160/0,108/0,057/0,035 en otro codigo, para los ficheros de 27,3/29,8/34,0/40,0/45,9 GB respectivamente. El salto de calidad mas pronunciado se produce entre 34 GB y 40 GB, donde el error se reduce aproximadamente a la mitad.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo, evaluados en los tests del autor sobre C y otros lenguajes, con la cautela de que el autor solo ha probado texto, no imagenes.
- Capacidad de expertos dispersos: al ser MoE, se puede ejecutar con el parametro `--cpu-moe` de llama.cpp, que mantiene los expertos en RAM y solo lleva a la GPU el resto de componentes.
- Compatibilidad con endpoints, segun la etiqueta endpoints_compatible del Hub.
- Soporte de plantillas de chat con `--jinja` en llama-server.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Ejecucion local de un MoE de 95B en estaciones de trabajo con GPU de 48 GB: el fichero IQ3_XXS de 40,0 GB cabe en una A6000 o RTX 6000 Ada, ofreciendo la mitad del error del fichero de 34 GB segun las metricas del autor.
- Despliegue hibrido CPU/GPU mediante `--cpu-moe`: en equipos con 24 GB de VRAM y 64 GB o mas de RAM, los expertos permanecen en memoria principal y el modelo sigue siendo utilizable, aunque el autor no ha medido la latencia en esta configuracion.
- Servicio de chat conversacional con llama-server: el ejemplo del autor arranca con contexto de 32.768 tokens y plantilla Jinja, suficiente para asistentes de documentacion tecnica con historial extenso.
- Generacion y revision de codigo C y otros lenguajes en herramientas locales basadas en llama.cpp, donde el error de 0,048 en C del fichero de 45,9 GB es la mejor metrica disponible en esta familia WickTrim.
- Integracion en aplicaciones de escritorio tipo Ollama o LM Studio que consuman GGUF, aprovechando la reduccion de tamano de 53 GB del lanzamiento de Mistral a 27,3-45,9 GB.
- Evaluacion comparativa de metodos de cuantizacion en investigacion: los tres graficos publicados permiten contrastar WickTrim frente a GSQ-RCO de Xylolabs, los ficheros de Unsloth y la receta estandar de llama.cpp con metricas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval o GSM8K no figuran). El autor unicamente publica una metrica de error de cuantizacion frente al modelo completo:

| Fichero | Tamano | Error Wikipedia | Error codigo C | Error otro codigo |
|---|---|---|---|---|
| 27.3GB-IQ2_XXS | 27,3 GB | 0,128 | 0,215 | 0,171 |
| 29.8GB-IQ2_XXS | 29,8 GB | 0,114 | 0,200 | 0,160 |
| 34.0GB-IQ2_M | 34,0 GB | 0,071 | 0,144 | 0,108 |
| 40.0GB-IQ3_XXS | 40,0 GB | 0,032 | 0,076 | 0,057 |
| 45.9GB-IQ3_M | 45,9 GB | 0,019 | 0,048 | 0,035 |

Comparacion con otros fabricantes en Wikipedia (menor es mejor): Xylolabs GSQ-RCO 28 GB = 0,133, 32 GB = 0,087, 38 GB = 0,056, 44 GB = 0,023 y 50 GB = 0,008; Unsloth 38 GB = 0,059 y 50 GB = 0,009; Xylolabs ficheros regulares 28 GB = 0,615 y 40 GB = 0,096. ISTA DASLab no tiene ficheros publicados para este modelo y la receta de llama.cpp no estaba puntuada en el momento de la publicacion.

## Requisitos de hardware

- VRAM/RAM: los ficheros ocupan entre 27,3 GB y 45,9 GB; el autor recomienda elegir el mayor que quepa en GPU y memoria ordinaria juntos, con margen.
- GPU de 48 GB (A6000, RTX 6000 Ada, L40S): admiten IQ3_XXS de 40,0 GB e IQ3_M de 45,9 GB.
- GPU de 80 GB (A100, H100): admiten cualquiera de los cinco ficheros, con contexto amplio.
- GPU de consumo de 24 GB (RTX 4090, 3090): solo el fichero de 27,3 GB entra completo; el autor no recomienda esa variante por riesgo de repeticiones.
- Configuracion hibrida: con `--cpu-moe` los expertos residen en RAM del sistema, por lo que se necesitan tarjetas mas pequenas combinadas con 64 GB o mas de memoria principal.
- Opciones de despliegue: llama.cpp (`llama-server`), cualquier aplicacion construida sobre llama.cpp y, previsiblemente, Ollama o LM Studio por compatibilidad GGUF.
- Latencia y throughput: no disponibles; el autor indica que no ha medido el rendimiento con `--cpu-moe`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Tamano del fichero | Error Wikipedia | Error codigo C | Licencia |
|---|---|---|---|---|---|
| Wicked Nano5 95B Mistral 45,9 GB (este) | 95,2B / 7B | 45,9 GB | 0,019 | 0,048 | mistral-5-ecosystem-open-weight-license |
| Wicked Nano5 95B Mistral 40,0 GB (este) | 95,2B / 7B | 40,0 GB | 0,032 | 0,076 | mistral-5-ecosystem-open-weight-license |
| Xylolabs GSQ-RCO 50 GB | 95,2B / 7B | 50 GB | 0,008 | 0,015 | mistral-5-ecosystem-open-weight-license |
| Unsloth UD-Q3_K_XL | 95,2B / 7B | ~50 GB | no disponible | 0,015 | mistral-5-ecosystem-open-weight-license |
| Lanzamiento oficial de Mistral | 95,2B / 7B | 53 GB | referencia (error 0) | referencia (error 0) | mistral-5-ecosystem-open-weight-license |

## Limitaciones y advertencias

- El autor no ha probado las cuantizaciones con imagenes, solo con texto.
- Los ficheros de 27,3 GB y 34,0 GB repitieron contenido en 1 de cada 4 respuestas largas durante las pruebas del autor; los otros tres tamanos no.
- Por encima de 46 GB no hay ficheros de esta familia; si se dispone de 50 GB de espacio, las cuantizaciones de Xylolabs y Unsloth tienen aproximadamente la mitad de error en texto y un tercio en codigo.
- No es un lanzamiento oficial de Mistral y la compania no respalda esta version.
- Licencia mistral-5-ecosystem-open-weight-license: empaqueta o desplegada en entornos gestionados puede requerir comprobacion previa de condiciones, consultando el texto completo antes de uso comercial.
- Riesgo de alucinacion: no disponible como evaluacion especifica; no hay benchmarks de calidad del modelo base en esta ficha.
- Metrica de error de cuantizacion: se desconoce el metodo exacto de calculo y no se han publicado tasas de throughput, por lo que la comparativa se limita a la divergencia de distribucion de siguiente token.
- Los modelos MoE con 7B activos pueden tener latencias dependientes del numero de expertos activados por token; no hay mediciones publicadas por el autor.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/MouseWurX/Wicked-Nano5-95B-Mistral-GGUF)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Licencia del modelo base](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md)
- [Articulo tecnico WickTrim](https://huggingface.co/spaces/MouseWurX/WickTrim-paper)
- [Repositorio GitHub de WickTrim](https://github.com/MouseWurX/WickTrim)
- [Perfil en Hugging Face de MouseWurX](https://huggingface.co/MouseWurX)
- [Video explicativo](https://www.youtube.com/watch?v=_x4YjVZVz5Q)
- [Cuantizacion GGUF de Unsloth](https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF)
- [Cuantizacion GSQ-RCO de Xylolabs](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF)
- arXiv:2505.22988 y arXiv:2611.26157 (referenciados como etiquetas del modelo)
