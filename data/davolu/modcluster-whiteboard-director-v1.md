# davolu/modcluster-whiteboard-director-v1

## Resumen

ModCluster Whiteboard Director v1 es un modelo de lenguaje pequeno (SLM) de 18,0 MB desarrollado por el usuario davolu para la aplicacion ModCluster Whiteboard Explainer Studio. Su funcion concreta es convertir un guion de varias parrafos o un tema de una sola frase en un storyboard estructurado de multiples escenas para videos explicativos de pizarra blanca animados. Cuando se le entrega un guion pegado, el modelo preserva la redaccion y el flujo originales al segmentarlo en escenas.

El modelo se presenta como entrenado desde cero especificamente para esta tarea, con un enfoque de ejecucion 100% offline en el navegador (sin llamadas a API en la nube ni limites mensuales). Se distribuye bajo licencia Apache-2.0 y sus pesos son libres de descargar e inspeccionar sin necesidad de cuenta. El repositorio de Hugging Face ocupa 0,0 GB y contiene un fichero de pesos `whiteboard-director-v1.bin` (18,0 MB) y un `tokenizer.json` compartido con la aplicacion.

La relevancia actual del modelo es acotada: no es un modelo de proposito general, sino un componente especializado de un producto concreto. Resulta interesante como ejemplo de SLM ultracompacto orientado a una tarea de estructuraccion de guiones y de despliegue en navegador, pero la informacion publica disponible es muy escasa (0 descargas, 0 likes, sin pipeline declarado, sin idiomas declarados y sin datos de arquitectura ni entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 18,0 MB en formato binario compacto) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | fichero binario propietario `whiteboard-director-v1.bin` (18,0 MB) + `tokenizer.json` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones de atencion, mecanismo de atencion, etc.). La model card solo indica que es un "small language model" entrenado desde cero para ModCluster Whiteboard Explainer Studio, con un tamano de fichero de pesos de 18,0 MB y un vocabulario compartido con la aplicacion (`tokenizer.json`).

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF, DPO o SFT. La unica innovacion destacable documentada es el propio enfoque de despliegue: ejecucion 100% offline en navegador, lo que implica un modelo lo suficientemente compacto para correr en portatil o movil sin llamadas a la nube.

## Capacidades

- Generacion de storyboards estructurados de multiples escenas a partir de un guion de varios parrafos.
- Conversion de un tema de una sola frase en un storyboard de escenas para video explicativo de pizarra blanca.
- Preservacion de la redaccion y el flujo originales cuando se le entrega un guion pegado (segmentacion sin reescritura).
- Ejecucion 100% offline en el navegador, sin dependencia de API en la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de razonamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Generacion de storyboards para videos explicativos de pizarra blanca: el modelo recibe un guion de varios parrafos y devuelve un storyboard con escenas estructuradas, lo que permite a un equipo de marketing o formacion pasar de texto a plan de video sin trabajo manual de segmentacion.
- Segmentacion automatica de guiones largos: al preservar la redaccion y el flujo originales, el modelo sirve para dividir un guion existente en escenas sin alterar el texto del autor, util en flujos editoriales donde la fidelidad al guion es requisito.
- Creacion rapida de borradores a partir de un tema: con un prompt de una sola frase, el modelo produce un storyboard inicial que el creador puede refinar despues, reduciendo el tiempo de arranque de un proyecto de video.
- Herramientas educativas offline: al ejecutarse en el navegador sin API en la nube, encaja en entornos con conectividad limitada o requisitos de privacidad, como aulas o formacion interna corporativa.
- Integracion en el SDK open source de ModCluster: el modelo puede invocarse desde el SDK (`github.com/davolu/modcluster-sdk`) para automatizar la generacion de storyboards dentro de pipelines propios del usuario.
- Prototipado de aplicaciones de guion en navegador: por su tamano (18,0 MB) y su licencia Apache-2.0, es adecuado para experimentar con generacion de storyboards en aplicaciones web ligeras sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de pesos es de 18,0 MB, por lo que la huella en memoria es muy reducida, pero no se especifica el consumo real.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, por el tamano de 18,0 MB es compatible con cualquier equipo; no se detallan requisitos concretos.
- Opciones de despliegue: ejecucion en navegador mediante ModCluster Whiteboard Explainer Studio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es un binario propietario (`whiteboard-director-v1.bin`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (SLM especializados en storyboards de pizarra blanca para navegador).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo especializado en segmentacion de guiones, el riesgo principal seria la generacion de escenas no fieles al guion, pero no hay evaluacion publicada.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; la model card esta en ingles y no se confirma soporte de castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no declara pipeline, no tiene benchmarks ni documentacion tecnica de arquitectura o entrenamiento; el formato de pesos es propietario y no se documenta integracion con servidores de inferencia estandar. Su uso en produccion fuera de la aplicacion ModCluster requeriria validacion propia.
- El repositorio ocupa 0,0 GB segun Hugging Face, lo que contrasta con el fichero de 18,0 MB citado en la model card; conviene verificar el contenido real del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-whiteboard-director-v1
- Aplicacion Whiteboard Studio: https://modcluster.com/dashboard/whiteboard-studio
- Sitio de ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
