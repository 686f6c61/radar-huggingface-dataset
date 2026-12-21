# davolu/modcluster-motion-director-v1

## Resumen

ModCluster Motion Ad Storyboard Director v1 es un modelo de lenguaje pequeno (17,97 MB) desarrollado por davolu para la plataforma ModCluster, orientado a la generacion de guiones graficos (storyboards) de anuncios de motion 3D para productos y SaaS. El modelo convierte una descripcion de producto o un brief estructurado en un guion comercial de 3 a 5 beats temporizados con titulares, subcopy y descripciones visuales, preservando marcas y metricas exactas.

Forma parte de un equipo de tres modelos especializados (junto con un compositor de escena 3D y un coreografo de camara y tipografia cinetica) que suman unos 58,3 MB en total. Su propuesta principal es ejecutarse 100 % offline dentro del navegador, sin llamadas a APIs en la nube, lo que permite procesar briefs de producto con privacidad completa en portatiles o telefonos.

El modelo esta publicado bajo licencia Apache-2.0 y se distribuye con etiquetas que lo identifican como small language model especializado en motion ads y 3D commercials. No se dispone de informacion publica sobre su arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamano del repo: 17,97 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 0,0 GB en Hugging Face) |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero ("trained from scratch") como small language model especializado, con un rol concreto: Ad Storyboard Director. No se detalla la arquitectura (transformer, MoE, SSM u otra), el numero de parametros, la longitud de contexto ni el volumen o composicion de los datos de entrenamiento.

Tampoco se especifica si se aplicaron tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato cuantitativo disponible es el tamano del artefacto (17,97 MB), coherente con un modelo muy pequeno disenado para inferencia en navegador.

## Capacidades

- Generacion de storyboards publicitarios de 3 a 5 beats temporizados a partir de prompts naturales o briefs estructurados.
- Produccion de titulares (headlines), subcopy y descripciones de beats visuales.
- Preservacion exacta de marcas y metricas incluidas en el brief.
- Ejecucion 100 % offline en navegador (portatil o telefono), sin llamadas a APIs externas.
- Integracion con los otros dos modelos del equipo ModCluster (stage composer y choreographer) para el flujo completo de motion ads 3D.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de guiones para anuncios de producto SaaS: el modelo recibe un brief con nombre de marca, propuesta de valor y metricas clave, y devuelve un storyboard de 3 a 5 beats listo para produccion, manteniendo literalmente las cifras y nombres de marca.
- Creacion de anuncios de producto 3D en el navegador: al ejecutarse offline, permite a equipos de marketing generar storyboards sin enviar informacion confidencial del producto a servicios en la nube.
- Prototipado rapido de campanas publicitarias: un disenador puede iterar sobre distintos briefs y obtener variantes de storyboard en segundos, sin coste de API.
- Integracion en pipelines de edicion de video o motion graphics: el storyboard generado puede alimentar directamente los modelos companion (stage y choreographer) para construir la escena 3D y la coreografia de camara.
- Demos interactivas en la web de producto: al ser un modelo de 17,97 MB ejecutable en navegador, puede incrustarse en una landing para que el visitante genere su propio storyboard a partir de un prompt.
- Educacion y formacion en publicidad: permite a estudiantes de marketing o motion design explorar estructuras de anuncios de 3 a 5 beats con ejemplos generados localmente.
- Generacion de variantes A/B de copy publicitario: el modelo puede producir multiples storyboards con distintos enfoques creativos a partir del mismo brief para testear mensajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con un artefacto de 17,97 MB, es razonable esperar requisitos muy bajos, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el modelo esta disenado para ejecutarse en navegador en portatil o telefono, lo que sugiere compatibilidad con hardware de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: ejecucion en navegador mediante el SDK de ModCluster (https://github.com/davolu/modcluster-sdk) y la plataforma https://modcluster.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (small language models especializados en storyboards publicitarios ejecutables en navegador). Los modelos del mismo equipo ModCluster (modcluster-motion-stage-v1 y modcluster-motion-choreo-v1) son complementarios, no alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modcluster-motion-director-v1 | no disponible (17,97 MB) | no disponible | Apache-2.0 | Hugging Face |
| modcluster-motion-stage-v1 | no disponible (22,32 MB) | no disponible | no disponible | Hugging Face |
| modcluster-motion-choreo-v1 | no disponible (17,97 MB) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo muy pequeno y especializado, conviene validar la preservacion de marcas y metricas en produccion.
- Limitaciones de contexto o idioma: no disponibles. La model card esta en ingles y no se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- El repositorio en Hugging Face muestra 0 descargas y 0 likes, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos podrian no estar publicados o que el modelo es muy reciente; conviene verificar la disponibilidad real de los archivos antes de integrarlo.
- La fecha de creacion del repositorio (2026-12-20) es posterior a la fecha actual en algunos contextos; verificar la vigencia de los enlaces.
- No hay informacion sobre latencia, throughput ni calidad de salida en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-motion-director-v1
- Plataforma ModCluster: https://modcluster.com
- SDK de ModCluster: https://github.com/davolu/modcluster-sdk
- Modelo companion (stage): https://huggingface.co/davolu/modcluster-motion-stage-v1
- Modelo companion (choreo): https://huggingface.co/davolu/modcluster-motion-choreo-v1
