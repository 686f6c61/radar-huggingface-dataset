# dryson/zet-2.2-flash

## Resumen

zet-2.2-flash es un modelo multimodal de tipo image-text-to-text y generacion de texto publicado por el usuario dryson en Hugging Face el 24 de diciembre de 2026. La model card lo describe como un modelo de codificacion 3D y Three.js equilibrado entre varios dominios: destaca en activos 3D con Three.js y GLB, codigo Python, matematicas y conocimiento general. La arquitectura declarada en las etiquetas es qwen3_5, lo que sugiere una base derivada de la familia Qwen (el dato exacto de arquitectura interna no esta detallado en la informacion disponible).

El entrenamiento se presenta como un ajuste fino supervisado (SFT) reequilibrado sobre SciQ, ARC, GSM8K, AQuA, MBPP, instrucciones de Python y ejemplos curados de Three.js. El repositorio ocupa 45,1 GB, lo que indica pesos en precision alta o mixta, aunque no se especifica el numero de parametros. Su interes principal es que cubre un nicho poco comun: generacion de escenarios y activos 3D directamente como codigo Three.js y ficheros GLB, combinado con capacidades de codigo Python y matemeticas en un unico modelo.

La licencia declarada en la model card es Apache-2.0, aunque el campo de licencia en los metadatos de Hugging Face figura como no disponible y la propia card advierte de que se aplican las licencias upstream. El modelo lleva 196 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 segun la model card, con licencias upstream aplicables; el campo de licencia en HF figura como no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo con la etiqueta qwen3_5, lo que apunta a una arquitectura transformer de la familia Qwen, pero no se detallan el numero de capas, dimensiones de atencion, tipo de normalizacion ni mecanismos de atencion especificos. Tampoco se indica si se trata de un modelo denso o de mezcla de expertos, ni el tamano total en mil millones de parametros. Las etiquetas de imagen-texto a texto y de generacion de texto indican que el modelo admite entradas multimodales, aunque la card no describe el codificador visual asociado.

El entrenamiento declarado es un SFT reequilibrado sobre conjuntos de datos de dominio variado: SciQ y ARC para conocimiento general y cientifico, GSM8K y AQuA para matematicas, MBPP e instrucciones de Python para codigo, ademas de ejemplos curados de Three.js. No se menciona el numero total de tokens de entrenamiento, la composicion exacta del dataset, la existencia de fases de RLHF o DPO, ni tecnicas de decodificacion especulativa o atencion lineal. Tampoco se aporta informacion sobre el proceso de filtrado o deduplicacion de los datos.

## Capacidades

- Generacion de texto conversacional y multiuso, segun las etiquetas text-generation y conversational.
- Generacion de codigo Three.js y activos 3D en formato GLB, que es el dominio destacado en la model card.
- Generacion y comprension de codigo Python, incluida la resolucion de problemas de programacion tipo MBPP.
- Razonamiento matematico en problemas de aritmetica y razonamiento numerico tipo GSM8K y AQuA.
- Conocimiento general y cientifico tipo SciQ y ARC.
- Procesamiento de entradas de imagen y texto (image-text-to-text), aunque no se detallan tareas concretas de vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Generacion de escenas Three.js para contenido web interactivo: el modelo puede producir codigo Three.js a partir de una descripcion textual, lo que permite prototipar visores 3D, escenas de producto o demos interactivas sin escribir el codigo a mano.
- Creacion de activos 3D en GLB: la inclusion de ejemplos curados de GLB sugiere que puede generar o asistir en la generacion de activos 3D para pipelines de diseno y desarrollo web.
- Asistencia en pipelines de Python: con entrenamiento en MBPP e instrucciones de Python, puede emplearse para autocompletar funciones, escribir tests o traducir especificaciones a codigo en entornos de desarrollo.
- Tutoria y resolucion de problemas matematicos: los datos de GSM8K y AQuA lo orientan a resolver problemas de razonamiento aritmetico paso a paso en contextos educativos.
- Responder preguntas de conocimiento general y cientifico: el entrenamiento sobre SciQ y ARC lo hace adecuado para bots de preguntas y respuestas en dominios cientificos basicos.
- Mesas de ayuda tecnicas en desarrollo 3D: puede explicar errores de Three.js, proposiciones de refactorizacion de escenas o sugerir alternativas de renderizado dentro de conversaciones.
- Prototipado rapido de aplicaciones con interfaz 3D: combinando codigo Python y Three.js, puede generar prototipos completos de backend minimo y frontend 3D en una misma sesion de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 45,1 GB en safetensors, pero no se conoce el numero de parametros ni el tipo de precision, por lo que no es posible dar una cifra fiable de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la model card no informa de cuantizaciones ni de pesos reducidos.
- Opciones de despliegue: la libreria declarada es transformers, por lo que la via documentada es la inferencia con la libreria de Hugging Face. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros y contexto de zet-2.2-flash, por lo que la comparativa no puede realizarse con rigor numerico. Como referencia cualitativa de categoria, se listan modelos de la misma familia y de tarea comparable, con los datos publicos habituales:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zet-2.2-flash | no disponible | no disponible | Apache-2.0 (card) / no disponible (HF) | Enfasis en Three.js, GLB, Python, matematicas y conocimiento general |
| Qwen2.5-Coder (variantes) | 1,5B a 32B | 32K a 128K | Apache-2.0 en la mayoria de variantes | Especializado en codigo, sin enfasis 3D |
| Qwen2.5-VL (variantes) | 3B a 72B | 32K a 128K | Apache-2.0 / licencias especificas segun variante | Multimodal imagen-texto, sin enfoque Three.js |
| DeepSeek-Coder (variantes) | 1,3B a 33B | 16K a 128K | Permisiva con restricciones | Codigo y matematicas, sin 3D |

La comparativa detallada de rendimiento, contexto efectivo y disponibilidad de cuantizaciones no puede completarse con la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion; en tareas de generacion de codigo 3D es esperable que el modelo produzca llamadas a API de Three.js inexistentes o incorrectas si el ejemplo no esta bien representado en los datos de SFT.
- Limitaciones de contexto: la longitud de contexto no esta informada, lo que impide garantizar el comportamiento en conversaciones largas o ficheros de codigo extensos.
- Idiomas: no se especifican los idiomas soportados; la ficha de Hugging Face no incluye el campo de idiomas, por lo que el soporte multilingue no puede confirmarse.
- Licencia: la model card declara Apache-2.0, pero el campo de licencia en Hugging Face figura como no disponible y se advierte de que aplican las licencias upstream. Antes de un uso comercial conviene verificar la licencia efectiva de los pesos base y de los datasets de SFT empleados (SciQ, ARC, GSM8K, AQuA, MBPP y ejemplos de Three.js tienen condiciones propias).
- Repositorio de pesos de gran tamano: 45,1 GB en safetensors, lo que puede dificultar el despliegue en entornos con espacio limitado y no hay cuantizaciones publicadas para reducir la huella.
- Modelo reciente y con poca validacion externa: 196 descargas y 0 likes en Hugging Face, sin benchmarks publicados ni evaluaciones independientes.
- Metadatos incompletos: no se informan parametros, contexto, idiomas ni cuantizaciones, lo que limita las garantias para uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-2.2-flash
- Model card: https://huggingface.co/dryson/zet-2.2-flash/blob/main/README.md
- Repositorio de archivos: https://huggingface.co/dryson/zet-2.2-flash/tree/main
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
