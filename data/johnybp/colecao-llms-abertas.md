# johnybp/colecao-llms-abertas

## Resumen

`johnybp/colecao-llms-abertas` no es un modelo de lenguaje propiamente dicho, sino un repositorio agregador de pesos abiertos publicado en Hugging Face por el usuario `johnybp`. Su contenido consiste en una coleccion curada de modelos derivados de proyectos de terceros, reorganizados en carpetas donde cada una incluye los pesos descargados de la fuente oficial del proyecto original, ademas de un archivo `FICHA.md` con la procedencia, licencia, tamanos y hashes SHA-256 de los ficheros.

El autor declara explicitamente que los modelos alojados no son de su autoria y que cada uno conserva la licencia de su proyecto original. Solo se incorporan pesos cuya licencia permite redistribucion, excluyendo modelos con licencias restrictivas o con acceso restringido (gated). El proposito declarado es el estudio y la preservacion, no la inferencia directa del repositorio completo.

Es relevante como ejemplo de repositorio espejo o archivo documentado de pesos abiertos, util para auditoria de procedencia y verificacion por hashes. Sin embargo, el repositorio no constituye un artefacto desplegable con una arquitectura unica: no se proporciona informacion sobre modelo base, arquitectura o parametros concretos, y el tamano total del repo es de 0.4 GB, lo que sugiere que contiene pesos de modelos pequenos o parcialmente cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador de multiples modelos de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 (etiqueta del repositorio; cada modelo conserva su licencia original) |
| Formato de pesos | no disponible (los ficheros incluidos dependen de cada modelo original; el repo indica hashes SHA-256 por archivo) |

## Arquitectura y entrenamiento

No se especifica ninguna arquitectura, dato de entrenamiento, proceso de RLHF o DPO, ni innovacion tecnica en la model card. El contenido del repositorio es una coleccion de pesos de modelos preexistentes descargados de sus fuentes oficiales, cada uno con su propia ficha descriptiva (`FICHA.md`) que documenta origen, licencia, tamanos y hashes SHA-256.

El tamano del repositorio (0.4 GB) y las etiquetas `colecao` y `open-weights` indican que se trata de un archivo o espejo de modelos pequenos. No hay informacion sobre el numero de modelos incluidos, la composicion del dataset de entrenamiento de ninguno de ellos ni detalles tecnicos mas alla de los metadatos indicados.

## Capacidades

- Repositorio de agregacion, no modelo funcional unico; las capacidades concretas dependen de cada modelo incluido en las carpetas.
- Documentacion de procedencia: cada carpeta contiene un `FICHA.md` con origen, licencia, tamanos y hashes SHA-256.
- Preservacion de pesos abiertos procedentes de fuentes oficiales.
- Idioma documentado a nivel de repositorio: portugues e ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Auditoria de procedencia de modelos: revisar las fichas `FICHA.md` y los hashes SHA-256 para verificar que los pesos alojados coinciden con los publicados por el proyecto original.
- Espejo o archivo de preservacion: mantener copias de pesos abiertos por si los repositorios originales se retiran, siempre que la licencia permita redistribucion.
- Estudio academico de licenciamiento: analizar que modelos admiten redistribucion frente a los que estan restringidos o gated.
- Reproduccion de entornos de investigacion: disponer de un punto de descarga unico para conjuntos de modelos pequenos usados en experimentos docentes.
- Verificacion de integridad en pipelines de datos: usar los hashes documentados para comprobar ficheros antes de integrarlos en un proceso de evaluacion.
- Formacion sobre el ecosistema open weights: ejemplo practico de como documentar origen y licencia de pesos de terceros en un repositorio de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de cada modelo incluido en las carpetas.
- GPU recomendadas: no disponible.
- Viabilidad en GPU consumer: no disponible; el tamano total del repositorio (0.4 GB) sugiere modelos pequenos que probablemente caben en GPU consumer, pero no se aporta desglose por modelo.
- Opciones de despliegue: no disponible; el repositorio no es un modelo inferible de forma directa, sino una coleccion de pesos documentados. Seria necesario extraer las carpetas y cargar cada modelo con su libreria correspondiente (vLLM, llama.cpp, Ollama, TGI u otras), segun el formato resultante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio / modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `johnybp/colecao-llms-abertas` | Coleccion agregadora de terceros | No disponible | No disponible | Apache 2.0 en repo; cada modelo mantiene su licencia original | Publico en Hugging Face, 0 descargas, 0 likes |
| Repositorios espejo de modelos abiertos (generico) | Agregacion | No disponible | No disponible | Variable por modelo | Variable |
| Modelos individuales originales | Modelo | No disponible | No disponible | Su licencia original | Fuente oficial de cada proyecto |

No se dispone de informacion suficiente para establecer comparativas cuantitativas con modelos concretos. La comparativa se limita a la categoria de repositorios de agregacion o espejo.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado por el autor del repositorio; no debe citarse como modelo propio ni atribuirse capacidades de inferencia directa sobre el repositorio completo.
- Al no documentarse arquitectura ni parametros, no es posible evaluar rendimiento, contexto o requisitos de hardware a partir de esta ficha.
- La licencia Apache 2.0 figura en los metadatos del repositorio, pero cada modelo incluido conserva la licencia de su proyecto original; el uso comercial debe verificarse modelo a modelo en cada `FICHA.md`.
- Los tags `colecao` y `open-weights` describen el proposito del repositorio, no un tipo de arquitectura o capacidad.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion o uso por parte de la comunidad; no hay evidencia publica de que los pesos hayan sido probados.
- Riesgo de obsolescencia: si los modelos subyacentes reciben actualizaciones en sus fuentes oficiales, las copias en este repositorio pueden quedar desactualizadas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones por idioma mas alla de la cobertura pt/en a nivel general del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnybp/colecao-llms-abertas
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
