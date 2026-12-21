# davolu/modcluster-motion-choreo-v1

## Resumen

ModCluster Camera & Kinetic Typography Choreographer v1 es un modelo de lenguaje pequeno (17,97 MB) desarrollado por davolu dentro de la suite ModCluster, orientada a la generacion de anuncios motion 3D para productos y SaaS. Su rol dentro del conjunto de tres modelos es el de coreografo de camara y tipografia cinetica: genera keyframes de movimientos de camara 3D, transiciones sincronizadas con el ritmo y colocaciones de texto animado a lo largo de la linea temporal de un anuncio comercial.

El modelo forma parte de un equipo de tres piezas junto a Ad Storyboard Director (17,97 MB) y 3D Stage & Product Rig Composer (22,32 MB), sumando aproximadamente 58,3 MB en total. La propuesta principal es la ejecucion 100% offline directamente en el navegador, tanto en portatil como en movil, sin llamadas a APIs en la nube ni suscripciones, lo que permite mantener la privacidad de los briefs de producto.

Por su tamano y su enfoque de dominio muy acotado, no es un modelo de proposito general: esta especializado en una tarea concreta dentro de un pipeline de produccion de anuncios motion. La informacion publicada sobre arquitectura, datos de entrenamiento y benchmarks es practicamente inexistente, por lo que esta ficha refleja unicamente lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | small language model (detalles de arquitectura no disponibles) |
| Parametros totales | no disponible (peso del artefacto: 17,97 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card indica que se trata de un small language model entrenado desde cero ("trained from scratch") especificamente para el estudio de anuncios motion 3D de producto y SaaS de ModCluster. No se especifica la arquitectura interna (transformer, MoE, SSM u otra), ni el numero de parametros, ni la longitud de contexto, ni el volumen o composicion de los datos de entrenamiento. Tampoco se documenta si hubo fases de ajuste como RLHF, DPO o instruccion supervisada.

El dato tecnico mas concreto disponible es el tamano del artefacto: 17,97 MB, lo que sugiere un modelo muy compacto disenado para inferencia en navegador. El modelo se distribuye como parte de un equipo de tres piezas con roles diferenciados (direccion de storyboard, composicion de escenario y rig 3D, y coreografia de camara y tipografia), lo que indica un diseno modular por tareas dentro de un mismo pipeline creativo. No se ha publicado informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de keyframes de camara 3D: produce movimientos de camara suavizados a lo largo de la linea temporal de un anuncio.
- Transiciones sincronizadas con el ritmo (beat transitions) para montaje de anuncios motion.
- Colocacion de tipografia cinetica: posicionamiento y animacion de texto dentro de la escena 3D.
- Ejecucion 100% offline en navegador, en portatil o movil, sin llamadas a APIs externas.
- Integracion con el resto del equipo ModCluster (storyboard director y stage/rig composer) mediante el SDK.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo thinking, vision, audio ni otras capacidades especiales.

## Casos de uso

- Generacion automatica de movimientos de camara para anuncios de producto: el modelo produce keyframes de camara 3D a partir del brief y del storyboard, eliminando el trabajo manual de animacion de camara en herramientas de motion 3D.
- Creacion de anuncios SaaS con tipografia cinetica: coloca y anima titulares, claims y llamadas a la accion sincronizados con el ritmo del montaje, adecuado para piezas cortas de marketing.
- Edicion y prototipado en navegador sin conexion: al ejecutarse offline en el navegador, permite iterar sobre el brief en entornos con requisitos de privacidad, sin enviar informacion de producto a servicios en la nube.
- Pipelines de produccion de anuncios a escala: al integrarse en el SDK de ModCluster junto a los otros dos modelos del equipo, permite automatizar la cadena completa de storyboard, escenario 3D y coreografia de camara para generar variantes de anuncios.
- Herramientas para equipos de marketing sin perfil tecnico: al ofrecerse como aplicacion web en modcluster.com, un equipo de marketing puede generar coreografias de camara y texto animado sin manejar software de animacion 3D.
- Generacion de variantes de anuncios para test A/B: el modelo puede producir distintas coreografias de camara y colocaciones tipograficas para un mismo brief, facilitando la comparacion de creatividades.
- Prototipado rapido de conceptos creativos: permite validar ideas de movimiento de camara y jerarquia tipografica antes de invertir en produccion 3D completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se presenta como ejecutable 100% offline en navegador, tanto en portatil como en movil, lo que implica requisitos de hardware muy bajos.
- El tamano del artefacto es de 17,97 MB, coherente con inferencia en cliente sin GPU dedicada.
- No se especifican GPU recomendadas, ni VRAM estimada, ni si requiere aceleracion por GPU.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la via de uso indicada es el SDK de ModCluster y la aplicacion web modcluster.com.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (small language models especializados en coreografia de camara y tipografia cinetica para anuncios motion 3D). Los otros dos modelos del mismo equipo ModCluster son complementarios, no alternativas:

| Modelo | Rol | Tamano | Licencia |
|---|---|---|---|
| modcluster-motion-director-v1 | Ad Storyboard Director | 17,97 MB | Apache-2.0 |
| modcluster-motion-stage-v1 | 3D Stage & Product Rig Composer | 22,32 MB | Apache-2.0 |
| modcluster-motion-choreo-v1 | Camera & Kinetic Typography Choreographer | 17,97 MB | Apache-2.0 |

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de arquitectura, parametros, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar su calidad de forma independiente.
- El modelo esta especializado en una tarea muy concreta (coreografia de camara y tipografia cinetica para anuncios motion 3D); no es adecuado para tareas generales de lenguaje.
- No se documentan sesgos conocidos, pero al no haber informacion sobre datos de entrenamiento no es posible evaluar su comportamiento fuera de dominio.
- Riesgo de alucinacion no evaluado; no hay benchmarks ni pruebas publicadas.
- No se especifican idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el ecosistema de ejecucion (SDK y aplicacion web) puede tener condiciones propias no detalladas en la model card.
- El repositorio de Hugging Face muestra 0 descargas, 0 likes y un tamano de repo de 0,0 GB, lo que sugiere que los pesos podrian no estar publicados en el repositorio o que el proyecto es muy reciente; conviene verificar la disponibilidad real antes de integrarlo en produccion.
- No hay pipeline declarado en Hugging Face, por lo que la carga directa con librerias estandar (transformers, etc.) no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-motion-choreo-v1
- Aplicacion web: https://modcluster.com
- SDK: https://github.com/davolu/modcluster-sdk
- Modelo complementario (storyboard): https://huggingface.co/davolu/modcluster-motion-director-v1
- Modelo complementario (stage/rig): https://huggingface.co/davolu/modcluster-motion-stage-v1
