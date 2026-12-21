# davolu/modcluster-motion-stage-v1

## Resumen

ModCluster 3D Stage & Product Rig Composer v1 es un modelo de lenguaje pequeño (SLM) especializado, desarrollado por davolu para la plataforma ModCluster, que actúa como compositor de escenarios 3D y rigs de producto dentro de un flujo de generación de anuncios motion. Su función concreta es componer el rig 3D del producto, la iluminación de estudio, el mood de color, el contenido de pantallas interactivas y el shader de fondo procedural a partir de la categoría de producto y el storyboard.

El modelo se presenta como parte de un equipo de tres SLM (director de storyboard, compositor de escenario y coreógrafo de cámara/tipografía cinética) que suman aproximadamente 58,3 MB en total. Está diseñado para ejecutarse 100 % en local, directamente en el navegador (portátil o móvil), sin llamadas a APIs en la nube, lo que lo orienta a privacidad de briefs y a un despliegue sin coste recurrente.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card; no se han publicado detalles sobre arquitectura interna, dataset de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "small language model" entrenado desde cero) |
| Parametros totales | no disponible (tamaño del repo: 22,32 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo de lenguaje pequeño entrenado desde cero ("trained from scratch") para la tarea de composición de escenarios 3D y rigs de producto en anuncios motion. No se especifica el tipo de arquitectura (transformer, MoE, SSM o híbrida), el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento.

Tampoco se documenta si se aplicaron técnicas de ajuste como RLHF, DPO o SFT, ni si se emplearon innovaciones como decodificación especulativa o atención lineal. El único dato cuantitativo disponible es el tamaño del artefacto (22,32 MB), coherente con un SLM muy compacto pensado para inferencia en navegador.

## Capacidades

- Composición de rigs 3D de producto a partir de la categoría de producto y el storyboard.
- Configuración de iluminación de estudio y mood de color para escenas de anuncio.
- Generación de contenido para pantallas interactivas en vivo dentro de la escena.
- Generación de shaders de fondo procedurales.
- Ejecución 100 % offline en navegador (portátil o móvil), sin llamadas a la nube.
- Integración como parte de un pipeline de tres modelos (director, stage y choreographer) para la producción de anuncios motion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación automática de escenarios 3D para anuncios de producto SaaS: el modelo recibe la categoría de producto y el storyboard y devuelve la configuración de rig, iluminación y shader de fondo, lo que permite prototipar anuncios sin diseñador 3D.
- Estudio de motion ads en el navegador: al ejecutarse offline en el cliente, permite a equipos de marketing previsualizar anuncios 3D en un portátil o móvil sin instalar software ni enviar briefs a servicios externos.
- Pipeline de tres etapas con los modelos hermanos: se encadena con `modcluster-motion-director-v1` (storyboard) y `modcluster-motion-choreo-v1` (cámara y tipografía cinética) para producir un anuncio completo de principio a fin.
- Prototipado rápido de variantes creativas: al ser un modelo de 22,32 MB, se pueden generar múltiples configuraciones de escena e iluminación para comparar variantes de un mismo brief.
- Herramientas de creación de contenido para agencias: integrado vía el SDK de ModCluster, permite automatizar la composición de escenas para campañas de productos 3D y SaaS.
- Aplicaciones con requisitos de privacidad: briefs de producto que no pueden salir de la organización se procesan localmente en el navegador, sin tráfico a APIs externas.
- Educación y demos de IA en navegador: sirve como ejemplo de SLM especializado ejecutado en cliente para tareas de composición visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del artefacto (22,32 MB) sugiere un modelo muy pequeño, apto para ejecución en CPU y en navegador.
- GPU recomendadas: no disponible; el diseño apunta a ejecución en cliente (portátil o móvil) sin GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: navegador (según la model card) y SDK de ModCluster (`github.com/davolu/modcluster-sdk`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones internas suficientes para comparar con alternativas. Como referencia del mismo ecosistema, la model card menciona los modelos hermanos:

| Modelo | Rol | Tamaño | Licencia |
|---|---|---|---|
| `davolu/modcluster-motion-director-v1` | Director de storyboard | 17,97 MB | Apache-2.0 |
| `davolu/modcluster-motion-stage-v1` | Compositor de escenario 3D y rig | 22,32 MB | Apache-2.0 |
| `davolu/modcluster-motion-choreo-v1` | Coreógrafo de cámara y tipografía cinética | 17,97 MB | Apache-2.0 |

No se identifican modelos comparables de la misma categoría (SLM de composición 3D para motion ads) en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- Riesgo de alucinación: no evaluado; al ser un SLM entrenado desde cero y muy pequeño, la fidelidad de las composiciones generadas no está verificada con benchmarks públicos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- El modelo está altamente especializado en una tarea concreta (composición de escenario 3D y rig de producto) y no debe esperarse de él un comportamiento generalista.
- Los metadatos de Hugging Face indican un tamaño de repo de 0,0 GB frente a los 22,32 MB citados en la model card; conviene verificar los artefactos reales antes de integrarlo en producción.
- No se documenta el formato de pesos ni el procedimiento de carga en el SDK; es necesario consultar el repositorio `modcluster-sdk` para conocer la integración real.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-motion-stage-v1
- Modelo hermano (director): https://huggingface.co/davolu/modcluster-motion-director-v1
- Modelo hermano (choreographer): https://huggingface.co/davolu/modcluster-motion-choreo-v1
- Sitio del proyecto: https://modcluster.com
- SDK: https://github.com/davolu/modcluster-sdk
