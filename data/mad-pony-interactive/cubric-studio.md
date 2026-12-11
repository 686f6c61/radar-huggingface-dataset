# Mad-Pony-Interactive/cubric-studio

## Resumen

Cubric Studio es un repositorio de pesos publicado por Mad-Pony-Interactive bajo el identificador `Mad-Pony-Interactive/cubric-studio`. Segun la model card, el repositorio aloja los checkpoints de "Cubric Vision v1.0.1" y tambien redistribuye pesos y LoRAs de la familia LTX de Lightricks (LTX-2.5 y LTX-2.3) bajo sus respectivas licencias comunitarias. No se trata, por tanto, de un modelo de lenguaje con parametros y contexto declarados, sino de un contenedor de artefactos de modelos de vision y generacion de video.

El repositorio tiene un tamano de 203,9 GB, lo que es coherente con el almacenamiento de multiples checkpoints de modelos de difusion y LoRAs de video. La model card no proporciona informacion sobre arquitectura, numero de parametros, longitud de contexto, idiomas, licencia propia ni pipeline de inferencia. Los unicos datos tecnicos explicitos son la existencia de los pesos LTX-2.5 y LTX-2.3 y sus rutas dentro de `vision/models/`.

La relevancia de este repositorio es fundamentalmente practica: agrupa en un solo lugar los pesos necesarios para ejecutar "Cubric Vision v1.0.1" junto con los modelos base LTX de Lightricks que probablemente consume. Para un desarrollador, esto simplifica la descarga y la trazabilidad de licencias, pero exige revisar con cuidado las licencias comunitarias de LTX antes de cualquier uso comercial. No hay informacion publica sobre benchmarks, rendimiento ni requisitos de hardware especificos de Cubric Vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible para Cubric Vision; los pesos LTX se rigen por LTX-2.x Community License y LTX-2 Community License |
| Formato de pesos | No disponible (el repositorio contiene checkpoints y LoRAs; no se detalla el formato) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura de Cubric Vision v1.0.1 en la model card. El repositorio contiene pesos de modelos de la familia LTX de Lightricks, que son modelos de generacion de video, pero la model card no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es la redistribucion organizada de pesos: cada carpeta de LTX incluye su licencia, su Acceptable Use Policy y una nota de atribucion con la lista de ficheros. Esto facilita el cumplimiento legal, pero no aporta detalles sobre el entrenamiento o el diseno del modelo.

## Capacidades

- Almacenamiento y redistribucion de checkpoints de Cubric Vision v1.0.1.
- Inclusión de pesos base LTX-2.5 y LTX-2.3 para generacion de video.
- Inclusión de LoRAs asociados a los modelos LTX.
- No se documentan capacidades de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales como thinking mode, vision o audio para Cubric Vision.

## Casos de uso

- Despliegue de Cubric Vision v1.0.1: descargar el repositorio completo y cargar los checkpoints en el pipeline de inferencia correspondiente, siempre que se conozca el framework compatible (no documentado).
- Generacion de video con LTX-2.5: usar los pesos y LoRAs incluidos en `vision/models/` para tareas de sintesis de video, respetando la LTX-2.x Community License.
- Generacion de video con LTX-2.3: emplear los pesos de la version anterior para comparar resultados o mantener compatibilidad con pipelines existentes, bajo la LTX-2 Community License.
- Ajuste fino con LoRAs: aplicar los LoRAs redistribuidos sobre los modelos base LTX para especializar el estilo o el dominio, verificando que la licencia lo permita.
- Archivado y trazabilidad de licencias: usar la estructura de carpetas `vision/models/LICENSES/` para auditar que ficheros estan cubiertos por cada licencia en un entorno corporativo.
- Reproduccion de experimentos: descargar un unico repositorio para replicar configuraciones de Cubric Vision y LTX sin depender de multiples fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (203,9 GB) incluye multiples checkpoints y LoRAs, por lo que no equivale a la VRAM necesaria para una sola inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama, TGI ni frameworks de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni proporciona datos que permitan una comparacion fiable con otros repositorios de pesos de video.

## Limitaciones y advertencias

- La model card no declara licencia para Cubric Vision v1.0.1; el uso comercial queda sin definir hasta que el autor lo aclare.
- Los pesos LTX-2.5 y LTX-2.3 estan sujetos a licencias comunitarias con restricciones de uso; es obligatorio revisar la Acceptable Use Policy de cada carpeta antes de desplegarlos.
- No hay informacion sobre sesgos, riesgo de alucinacion o limitaciones de idioma.
- El repositorio es muy grande (203,9 GB), lo que implica requisitos de almacenamiento y ancho de banda considerables.
- No se documenta el pipeline de inferencia ni el formato exacto de los pesos, lo que puede dificultar la integracion en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mad-Pony-Interactive/cubric-studio
- Licencia LTX-2.x (dentro del repo): vision/models/LICENSES/LTX-2.x/
- Licencia LTX-2 (dentro del repo): vision/models/LICENSES/LTX-2/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
