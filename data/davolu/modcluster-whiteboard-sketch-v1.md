# davolu/modcluster-whiteboard-sketch-v1

## Resumen

ModCluster Whiteboard Sketch v1 es un modelo de lenguaje pequeno (22,3 MB) entrenado desde cero por el autor davolu para la aplicacion ModCluster Whiteboard Explainer Studio. Su proposito es componer escenas de pizarra dibujadas a mano, sin solapamientos, seleccionando entre 10 estilos de diseno visual, 4 superficies de pizarra y 96 ilustraciones vectoriales, orientado a la generacion de videos explicativos de pizarra animada.

El modelo esta disenado para ejecutarse integramente en el navegador, sin llamadas a APIs en la nube, lo que permite usarlo en portatiles o telefonos de forma offline. Se distribuye bajo licencia Apache-2.0 con pesos descargables sin necesidad de cuenta, y forma parte del ecosistema ModCluster junto con un SDK de codigo abierto.

La informacion publicada es muy limitada: no se detallan arquitectura, parametros, contexto ni datos de entrenamiento, por lo que esta ficha refleja unicamente lo disponible en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamano de pesos: 22,3 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` (whiteboard-sketch-v1.bin) y `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero especificamente para la generacion de videos explicativos de pizarra animada. No se especifica la arquitectura subyacente (transformer, MoE, SSM u otra), el numero de parametros, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO.

El unico dato tecnico concreto es el tamano del fichero de pesos (22,3 MB), compatible con un modelo de lenguaje pequeno disenado para inferencia en navegador. Se distribuye junto a un `tokenizer.json` que comparte vocabulario con Whiteboard Explainer Studio. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Composicion de escenas de pizarra dibujadas a mano sin solapamientos.
- Seleccion entre 10 estilos de diseno visual.
- Seleccion entre 4 superficies de pizarra.
- Uso de un catalogo de 96 ilustraciones vectoriales.
- Ejecucion 100% offline en navegador (portatil o telefono), sin llamadas a API en la nube.
- Generacion orientada a videos explicativos de pizarra animada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Generacion de videos explicativos de pizarra animada: el modelo compone escenas con ilustraciones vectoriales y estilos de diseno, evitando solapamientos, para producir contenido educativo o de marketing de forma automatizada.
- Edicion de contenido en el navegador sin conexion: al ejecutarse 100% offline, permite crear escenas de pizarra en entornos sin acceso a internet o con requisitos de privacidad estrictos.
- Prototipado rapido de presentaciones visuales: los 10 estilos de diseno y 4 superficies permiten explorar variantes visuales de una misma escena sin depender de servicios en la nube.
- Integracion en flujos de Whiteboard Explainer Studio: el modelo y su tokenizer estan pensados para funcionar dentro de la aplicacion ModCluster, sirviendo como motor de composicion de escenas.
- Extension mediante el SDK de codigo abierto: desarrolladores pueden integrar el modelo en sus propias herramientas a traves del SDK publicado en GitHub.
- Despliegue en dispositivos con recursos limitados: el tamano de 22,3 MB facilita su carga en portatiles y telefonos para generar escenas de pizarra localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 22,3 MB, por lo que cabe en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en navegador, presumiblemente en CPU o aceleracion web.
- Compatibilidad con GPU de consumo: si, por el reducido tamano de los pesos, aunque no se detallan requisitos concretos.
- Opciones de despliegue: ejecucion en navegador dentro de ModCluster Whiteboard Explainer Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (composicion de escenas de pizarra o modelos de lenguaje pequenos para navegador).

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no se detallan arquitectura, parametros, contexto ni idiomas, lo que dificulta evaluar su idoneidad fuera del caso de uso previsto.
- El modelo esta altamente especializado en la composicion de escenas de pizarra para Whiteboard Explainer Studio; no hay evidencia de capacidades generales de lenguaje, razonamiento o codigo.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que no es posible verificar su rendimiento frente a alternativas.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se especifican condiciones adicionales del ecosistema ModCluster.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles publicamente en el momento de la consulta.
- El modelo se presenta como parte de una aplicacion concreta (ModCluster Whiteboard Explainer Studio); su uso fuera de ese ecosistema no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-whiteboard-sketch-v1
- Aplicacion Whiteboard Explainer Studio: https://modcluster.com/dashboard/whiteboard-studio
- Sitio de ModCluster: https://modcluster.com
- SDK de codigo abierto: https://github.com/davolu/modcluster-sdk
