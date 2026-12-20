# davolu/modcluster-whiteboard-choreographer-v1

## Resumen

ModCluster Whiteboard Choreographer v1 es un modelo de lenguaje pequeno (18,0 MB) desarrollado por el usuario davolu y entrenado desde cero para la herramienta ModCluster Whiteboard Explainer Studio. Su funcion es orquestar la coreografia de videos explicativos de pizarra blanca: calcula el ritmo por trazo del rotulador, las pausas naturales de lectura, los desplazamientos suaves de camara sobre un lienzo infinito y un zoom-out final que muestra el conjunto de la pizarra.

El modelo se distribuye con licencia Apache-2.0 y esta disenado para ejecutarse integramente en el navegador, sin llamadas a API en la nube ni limites mensuales. Esta orientacion offline y de bajo consumo lo hace relevante para flujos de creacion de contenido donde la privacidad, la latencia y el coste por inferencia son criticos, y donde no se requiere un modelo generalista sino un componente especializado de temporizacion y camara.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; muchos datos tecnicos habituales (arquitectura, contexto, benchmarks) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamano de pesos: 18,0 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato .bin compacto listo para navegador) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio (whiteboard-choreographer-v1.bin), tokenizer.json |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero ("trained from scratch") de forma especifica para la generacion de videos explicativos de pizarra animada dentro de ModCluster Whiteboard Explainer Studio. No se detalla la arquitectura interna (transformer, MoE, SSM u otra), ni el numero de parametros, ni la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO.

El unico dato cuantitativo sobre el entrenamiento es el tamano final de los pesos: 18,0 MB en un unico archivo binario, acompanado de un tokenizer.json compartido con la aplicacion Whiteboard Explainer Studio. Este volumen sugiere un modelo muy compacto, coherente con su objetivo de ejecucion local en navegador.

## Capacidades

- Coreografia de temporizacion por trazo: calcula el ritmo del rotulador para cada trazo individual.
- Generacion de pausas naturales de lectura entre trazos y bloques de contenido.
- Planificacion de movimientos de camara suaves sobre un lienzo infinito.
- Generacion de un zoom-out final de pizarra completa como remate del video.
- Ejecucion 100% offline en el navegador, sin llamadas a API en la nube.
- Integracion con el SDK open source de ModCluster (github.com/davolu/modcluster-sdk).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso generico.

## Casos de uso

- Creacion de videos explicativos de pizarra blanca: el modelo genera la secuencia de temporizacion y camara que la aplicacion Whiteboard Explainer Studio reproduce para animar trazos y pausas, eliminando el ajuste manual de keyframes.
- Edicion automatizada de contenido educativo: al integrarse en el SDK de ModCluster, permite producir videos explicativos de forma programatica dentro de pipelines de generacion de contenido, sin depender de servicios en la nube.
- Herramientas de e-learning offline: al ejecutarse en el navegador, es adecuado para plataformas educativas que necesitan generar animaciones en dispositivos sin conexion o con requisitos de privacidad estrictos.
- Prototipado rapido de explicaciones visuales: desarrolladores pueden usar el modelo y el SDK para generar borradores animados de conceptos tecnicos y revisar el resultado antes de producir una version final.
- Aplicaciones moviles de bajo consumo: con 18,0 MB de pesos, el modelo puede embeberse en apps web progresivas para portatil o movil sin coste de inferencia por uso.
- Demostraciones comerciales y marketing: permite generar videos de pizarra animada para presentaciones de producto de forma local y reproducible, sin cuotas mensuales ni limites de API.
- Integracion en flujos de documentacion tecnica: el SDK permite automatizar la generacion de animaciones explicativas a partir de guiones o diagramas en repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de pesos (18,0 MB) sugiere que cabe en memoria de cualquier dispositivo moderno, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU dentro del navegador.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de 18,0 MB, aunque no se especifican modelos concretos.
- Opciones de despliegue: ejecucion en navegador mediante Whiteboard Explainer Studio y el SDK de ModCluster; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (coreografia de animaciones de pizarra para navegador). Los modelos de lenguaje pequenos generalistas no cubren esta tarea especializada, por lo que no se ofrece comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ModCluster Whiteboard Choreographer v1 | no disponible (18,0 MB) | no disponible | Apache-2.0 | Hugging Face, SDK ModCluster |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no se documentan arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera del caso de uso previsto.
- El modelo esta especializado en una unica tarea (coreografia de videos de pizarra); no debe esperarse un comportamiento generalista de lenguaje.
- No hay benchmarks publicados que permitan verificar la calidad de las coreografias generadas.
- El formato de pesos es un binario propio (.bin) acompanado de tokenizer.json; no se ofrece GGUF ni safetensors, lo que limita su uso fuera del ecosistema ModCluster.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del SDK y de la aplicacion Whiteboard Explainer Studio antes de integrarlo en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-whiteboard-choreographer-v1
- Aplicacion Whiteboard Explainer Studio: https://modcluster.com/dashboard/whiteboard-studio
- Sitio de ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
