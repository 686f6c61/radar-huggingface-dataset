# dryson/zet-2.4-flash

## Resumen

zet-2.4-flash es un modelo de generacion de codigo especializado en Three.js y activos 3D, desarrollado por el usuario dryson y publicado en Hugging Face. Se trata de un modelo destilado a partir de zet-2.2-flash, entrenado durante 1000 pasos de destilacion usando como profesor a Kimi-k3.2-flash sobre 364 ejemplos completos de escenas Three.js en HTML con exportacion a GLB. Su propuesta principal es el razonamiento sobre grafos de escena: antes de escribir codigo, identifica las partes nombradas de un activo y sus caracteristicas para emitir una escena Three.js completa en un unico archivo.

El modelo se apoya en la torre de vision multimodal de Qwen3.5, lo que le permite tomar una imagen de referencia, analizar su estructura y generar un activo 3D equivalente en Three.js con un boton de exportacion a GLB. Esta orientado a la generacion de codigo 3D asistida por imagen, un nicho poco cubierto por los modelos generalistas.

Es relevante ahora porque combina destilacion de bajo coste con una tarea muy concreta (codigo Three.js estructuralmente coherente), y porque el checkpoint se distribuye ya fusionado en bf16 junto con un adaptador LoRA, lo que simplifica su carga directa. El repositorio ocupa 9,4 GB, aunque el autor no ha publicado el numero de parametros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5 (torre de vision + decodificador de texto); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (las licencias upstream siguen aplicando) |
| Formato de pesos | safetensors (bf16 fusionado) + carpeta `lora/` |

## Arquitectura y entrenamiento

La model card indica que zet-2.4-flash se construye sobre zet-2.2-flash como modelo base y hereda la torre de vision multimodal de Qwen3.5, lo que habilita la entrada de imagen junto con texto (pipeline `image-text-to-text` en las etiquetas, aunque el pipeline declarado es `text-generation`). No se detallan el numero de capas, la dimension oculta ni el mecanismo de atencion.

El entrenamiento consiste en 1000 pasos de destilacion con un objetivo doble: entropia cruzada con mascara de prompt sobre el codigo del asistente y divergencia KL (temperatura 2) respecto a un profesor congelado en las posiciones de codigo. Los datos del profesor son 364 ejemplos completos de HTML con Three.js y GLB, generados por Kimi-k3.2-flash y anotados con bloques explicitos de grafo de escena (`ASSET STRUCTURE`). No se menciona RLHF ni DPO. La innovacion destacable es el enfoque "structure-aware": el modelo razona primero sobre las partes del activo y despues emite el codigo, lo que reduce escenas incompletas o incoherentes.

## Capacidades

- Generacion de codigo Three.js en un unico archivo HTML, con escena completa y exportacion a GLB.
- Razonamiento sobre grafos de escena: identifica partes nombradas de un activo (chasis, cristales, aleron, ruedas, faros, etc.) antes de escribir codigo.
- Generacion de activos 3D a partir de una imagen de referencia (image-to-3D) mediante la torre de vision de Qwen3.5.
- Capacidad multimodal de entrada imagen + texto (etiqueta `image-text-to-text`).
- Generacion de texto conversacional segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- Capacidades multilingues no disponibles.

## Casos de uso

- Generacion de escenas Three.js para prototipado web: el modelo emite un HTML autocontenido con la escena y el boton de exportacion a GLB, adecuado para demos rapidas de producto en el navegador.
- Conversion de imagenes de referencia a activos 3D: a partir de una foto o render, el modelo analiza la estructura y produce el codigo Three.js correspondiente, util para catalogos o fichas de producto.
- Automatizacion de pipelines de contenido 3D: integrado en un flujo que recibe descripciones o imagenes y devuelve HTML+GLB listo para publicar en una web.
- Educacion y documentacion tecnica: generar ejemplos didacticos de escenas Three.js con partes bien nombradas y estructura explicita, utiles para tutoriales.
- Generacion de variantes de activos: dado un activo base descrito en texto, pedir modificaciones (cambiar ruedas, anadir aleron) manteniendo la coherencia del grafo de escena.
- Prototipado de visores 3D en el navegador: el modelo produce el codigo del visor y la exportacion GLB sin dependencias externas complejas.
- Asistencia a artistas tecnicos: como borrador inicial de codigo Three.js que luego se refina manualmente, gracias a que el modelo explicita la estructura antes de codificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica el numero de parametros y advierte que el recuento de parametros del repositorio no esta verificado.
- El repositorio pesa 9,4 GB en bf16 fusionado, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM dependeria del numero real de parametros y del tipo de cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="auto"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-2.4-flash | no disponible | no disponible | Codigo Three.js y 3D structure-aware, multimodal | Apache-2.0 | Hugging Face (dryson/zet-2.4-flash) |
| zet-2.2-flash | no disponible | no disponible | Modelo base del que se destila zet-2.4-flash | no disponible | Referenciado en la model card |
| Kimi-k3.2-flash | no disponible | no disponible | Profesor usado para generar los 364 ejemplos | no disponible | Referenciado en la model card |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El entrenamiento se basa en solo 364 ejemplos del profesor, lo que limita la cobertura de estilos y tipos de activos.
- La licencia declarada es Apache-2.0, pero las licencias upstream (Qwen3.5 y el modelo base) siguen aplicando y deben revisarse antes de uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; el comportamiento fuera del dominio Three.js/3D es incierto.
- Riesgo de alucinacion en APIs de Three.js y en nombres de partes del grafo de escena, especialmente en activos poco representados en el conjunto de destilacion.
- El pipeline declarado es `text-generation` aunque las etiquetas incluyen `image-text-to-text`; la carga multimodal puede requerir configuracion adicional no documentada.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- El adaptador LoRA se menciona como "cuando este presente"; su disponibilidad efectiva en el repo no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/zet-2.4-flash
- Modelo base referenciado: zet-2.2-flash (sin enlace en la informacion disponible)
- Profesor referenciado: Kimi-k3.2-flash (sin enlace en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
