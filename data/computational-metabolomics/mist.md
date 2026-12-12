# computational-metabolomics/mist

## Resumen

MIST (Mass Spectrometry Interactive Search Tool) es un conjunto de checkpoints de modelos de aprendizaje profundo orientados a la anotacion e identificacion de metabolitos a partir de datos de espectrometria de masas en tandem (MS/MS). El repositorio, publicado por el grupo computational-metabolomics, no contiene un modelo de lenguaje sino los pesos entrenados (un modelo de fingerprint molecular y un modelo contrastivo) que alimentan la herramienta MIST, distribuida principalmente como herramienta de Galaxy. El paquete se ofrece como espejo sin modificaciones del codigo fuente original alojado en GitHub y Zenodo.

La relevancia de este repositorio es de infraestructura: facilita que la herramienta MIST de Galaxy pueda descargar automaticamente sus pesos mediante el data manager `data_manager_mist_models`, y que estos puedan importarse a una historia de Galaxy a traves de la integracion con Hugging Face. La version actual es la 2.0.0, compatible con el software `mist >=2.0,<3.0`, y el trabajo subyacente se describe en Goldman et al. (2023), publicado en Nature Machine Intelligence.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados, ya que la model card se limita a describir la procedencia, el versionado y la licencia de los ficheros. El tamano del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (registrada como MIT, licencia del proyecto MIST; el registro Zenodo de la version 2.0.0 indica "other-open" para los checkpoints) |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) |
| Version actual | 2.0.0 (rama `models-2.0.0-r1`) |
| Compatibilidad de software | `mist >=2.0,<3.0` |
| Tamano del repositorio | ~0,1 GB |
| Dominio | metabolomica, espectrometria de masas en tandem (MS/MS), quimioinformatica |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos. La model card unicamente identifica dos artefactos: `mist_fp_canopus_pretrain.ckpt`, correspondiente a un modelo de prediccion de fingerprints moleculares, y `mist_contrastive_canopus_pretrain.ckpt`, correspondiente a un modelo contrastivo. Ambos fueron preentrenados sobre datos de CANOPUS, un recurso de anotacion de espectros de masas, segun se deduce de los nombres de fichero.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). Para los detalles metodologicos completos es necesario consultar la publicacion de Goldman et al. (2023) y el repositorio GitHub del proyecto, referenciados en la model card.

## Capacidades

- Prediccion de fingerprints moleculares a partir de datos de espectrometria de masas en tandem (modelo `mist_fp_canopus_pretrain`).
- Aprendizaje contrastivo para representaciones de espectros, orientado a la comparacion y recuperacion de candidatos (modelo `mist_contrastive_canopus_pretrain`).
- Anotacion e identificacion de metabolitos en flujos de metabolomica.
- Integracion con la herramienta MIST dentro de Galaxy mediante el data manager `data_manager_mist_models`.
- Importacion directa a historias de Galaxy a traves de la integracion con Hugging Face.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, vision, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Anotacion de metabolitos en estudios de metabolomica no dirigida: el modelo de fingerprint permite proponer estructuras candidatas a partir de espectros MS/MS, reduciendo el trabajo manual de identificacion.
- Analisis de datos LC-MS/MS en espectrometria de masas en tandem: los checkpoints alimentan el pipeline de MIST para comparar espectros experimentales con espectros de referencia.
- Despliegue en Galaxy: el data manager `data_manager_mist_models` descarga automaticamente los pesos de este repositorio, de modo que un servidor Galaxy puede ofrecer la herramienta MIST lista para usar sin configuracion manual.
- Reproducibilidad de experimentos: al ser un espejo sin modificaciones de la version 2.0.0, los hashes SHA-256 publicados permiten verificar la integridad de los checkpoints y reproducir resultados de la publicacion original.
- Flujos de trabajo de quimioinformatica: la representacion contrastiva de espectros puede integrarse en pipelines de busqueda de similitud y recuperacion de candidatos dentro de estudios metabolomicos.
- Formacion y docencia en metabolomica computacional: la disponibilidad abierta bajo licencia MIT y la integracion con Galaxy facilitan el uso en practicas y cursos sin infraestructura propia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es de ~0,1 GB, lo que sugiere un modelo pequeno, pero no se confirma el consumo en GPU).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: herramienta MIST dentro de Galaxy (con data manager `data_manager_mist_models`); el paquete de software `mist` (version `>=2.0,<3.0`) en instalaciones locales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (anotacion de metabolitos por MS/MS) ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, generacion de texto).
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- Ambito de aplicacion restringido a metabolomica y espectrometria de masas; su uso fuera de ese dominio carece de sentido.
- La licencia figura como MIT, pero el registro Zenodo de la version 2.0.0 indica "other-open" para los checkpoints; conviene verificar las condiciones antes de un uso comercial en produccion.
- Los ficheros se distribuyen como espejo sin modificaciones; cualquier correccion o actualizacion proviene del repositorio upstream en GitHub.
- Compatibilidad limitada a la version de software `mist >=2.0,<3.0`; versiones fuera de ese rango pueden no ser compatibles con los checkpoints.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar el despliegue sin consultar la documentacion del proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/computational-metabolomics/mist
- Rama de la version 2.0.0: https://huggingface.co/computational-metabolomics/mist/tree/models-2.0.0-r1
- Repositorio GitHub y documentacion de MIST: https://github.com/samgoldman97/mist
- Fuente original (Zenodo): https://zenodo.org/records/8316682
- Herramientas de Galaxy para MIST: https://github.com/computational-metabolomics/galaxy-tools
- Integracion de Hugging Face en Galaxy: https://galaxyproject.org/news/2026-01-07-hf-integration/
- Publicacion: Goldman et al. (2023), Nature Machine Intelligence: https://www.nature.com/articles/s42256-023-00708-3
- Licencia del proyecto: https://github.com/samgoldman97/mist/blob/v2.0.0/LICENSE.md
