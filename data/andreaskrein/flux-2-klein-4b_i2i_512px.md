# andreaskrein/flux-2-klein-4B_I2I_512px

## Resumen

flux-2-klein-4B_I2I_512px es un artefacto TorchScript derivado de FLUX.2-klein-4B, el modelo de difusion texto-a-imagen de Black Forest Labs. El autor, andreaskrein, lo publica como un fichero `.cat` (Cattery) trazado para Nuke Inference, la herramienta de composicion digital de Foundry. No se trata de un modelo entrenado desde cero, sino de una exportacion del modelo base adaptada al pipeline de Nuke para tareas de image-to-image a 512 px.

El problema que resuelve es la integracion de un modelo generativo de imagen dentro de un entorno de postproduccion profesional: en lugar de invocar un servicio externo o montar un script de Python, el artista carga el nodo en Nuke y ejecuta inferencia local con pesos trazados. El repositorio ocupa 8,1 GB, coherente con un modelo de difusion de aproximadamente 4.000 millones de parametros en precision de inferencia.

La relevancia es acotada: 13 descargas y 0 likes en el momento de la consulta indican un uso experimental. La licencia del codigo es Apache 2.0, pero el propio autor advierte que los pesos preentrenados y los datos de entrenamiento subyacentes pueden estar sujetos a restricciones adicionales, posiblemente no comerciales, no cubiertas por esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (FLUX.2-klein) exportado a TorchScript; no se detalla la variante interna |
| Parametros totales | aproximadamente 4.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en lenguaje natural; no se especifican idiomas) |
| Licencia | Apache 2.0 para el codigo; pesos y datos del modelo base con posibles restricciones adicionales |
| Formato de pesos | TorchScript trace dentro de un fichero `.cat` de Nuke (Cattery) |

## Arquitectura y entrenamiento

El artefacto es un trace de TorchScript del modelo FLUX.2-klein-4B, es decir, una captura del grafo de computacion con pesos congelados, empaquetada en el formato Cattery que consume Nuke Inference. El modelo subyacente pertenece a la familia FLUX.2 de Black Forest Labs, de la que no se aportan en esta ficha detalles sobre el número de bloques, el tipo de atencion ni la composicion del dataset de entrenamiento. El sufijo "distilled" en la model card indica que la variante klein se ha destilado, lo que reduce el numero de pasos de muestreo necesarios.

No hay informacion sobre tokens de entrenamiento, uso de RLHF/DPO, ni innovaciones tecnicas especificas del trace. La unica particularidad documentada es la exportacion a TorchScript para ejecucion dentro de Nuke, con resolucion fija de 512 px en la tarea image-to-image.

## Capacidades

- Generacion image-to-image: transforma una imagen de entrada en una salida guiada por un prompt, a resolucion de 512 px.
- Ejecucion local dentro de Nuke Inference mediante el nodo `.cat`, sin necesidad de servicios externos.
- Integracion en flujos de composicion digital: el resultado puede encadenarse con el resto de nodos de Nuke.
- Trazado TorchScript: no requiere Python en tiempo de ejecucion para la inferencia.
- No se documentan capacidades de tool calling, agentes, vision adicional, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; no se especifica el tratamiento de prompts en distintos idiomas.

## Casos de uso

- Previsualizacion de conceptos en composicion: el artista parte de un render o fotografia y genera variaciones a 512 px para explorar direcciones visuales antes de comprometer recursos en alta resolucion.
- Limpieza y retoque guiado por prompt: aplicar image-to-image sobre placas con elementos no deseados para obtener una base limpia que luego se refina manualmente.
- Generacion de matte paintings de baja resolucion: producir borradores de fondo que se escalan y pintan despues en el pipeline de Nuke.
- Variaciones de iluminacion y paleta: usar la misma imagen de entrada con prompts distintos para comparar atmosferas dentro del mismo script de Nuke.
- Prototipado de assets para videojuego o animacion: generar texturas o conceptos rapidos a 512 px antes de la produccion final.
- Pruebas de integracion en pipeline: validar el nodo Cattery en un flujo de postproduccion antes de adoptar modelos mayores o servicios en la nube.
- Docencia y experimentacion: entorno controlado para estudiar el comportamiento de un modelo de difusion destilado dentro de una aplicacion de composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio de 8,1 GB sugiere que los pesos en el formato exportado ocupan ese orden de magnitud, por lo que se necesita al menos una GPU con 10-12 GB de VRAM para cargarlos, mas el margen de activaciones.
- GPU recomendadas: no disponibles; por el tamano, una RTX 4090 (24 GB) o una A100/H100 serian suficientes, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente en RTX 3090, 4080, 4090 y equivalentes con 16 GB o mas; no confirmado.
- Opciones de despliegue: Nuke Inference con el fichero `.cat`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flux-2-klein-4B_I2I_512px | aproximadamente 4.000 M | no aplica | image-to-image 512 px | Apache 2.0 (codigo) con posibles restricciones en pesos | Hugging Face, 13 descargas |
| FLUX.2-klein-4B (base) | aproximadamente 4.000 M | no aplica | texto-a-imagen e image-to-image | segun repositorio original | Hugging Face |
| Alternativas de difusion image-to-image de tamano similar | no disponible | no aplica | image-to-image | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: 13 descargas y 0 likes, sin validacion comunitaria documentada.
- Resolucion fija de 512 px: no apta para entregables finales de alta resolucion sin reescalado posterior.
- Licencia ambigua en la practica: el codigo es Apache 2.0, pero el autor advierte que los pesos y datos del modelo base pueden tener restricciones no comerciales; el uso comercial exige revisar el repositorio original de FLUX.2-klein-4B.
- El autor declina responsabilidad legal sobre los resultados generados.
- Sin informacion sobre sesgos, tasas de alucinacion visual, fidelidad al prompt ni comportamiento multilingue.
- Dependencia de Nuke y de su version de Inference: el trace TorchScript puede no ser portable a otras herramientas.
- Sin datos de latencia ni de consumo de VRAM verificados, lo que dificulta planificar produccion.
- No hay garantia de mantenimiento ni actualizaciones mas alla de la ultima modificacion registrada (2026-11-03).

## Enlaces

- Hugging Face: https://huggingface.co/andreaskrein/flux-2-klein-4B_I2I_512px
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio del autor para Nuke: https://github.com/andreaskrein/flux-2-klein-4B-for-Nuke
- Documentacion de Cattery en Foundry: https://learn.foundry.com/nuke/developers/14.0/catfilecreationreferenceguide/introduction.html
