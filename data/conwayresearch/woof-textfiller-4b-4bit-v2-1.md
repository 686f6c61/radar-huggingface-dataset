# ConwayResearch/woof-textfiller-4B-4bit-v2.1

## Resumen

woof-textfiller-4B-4bit-v2.1 es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2B) desarrollado por ConwayResearch (con la marca Loyal AI) y publicado en Hugging Face bajo licencia CC BY-NC 4.0. Su tarea concreta es generar el texto que debe introducirse en un campo de formulario de un navegador, a partir del objetivo del usuario, el campo seleccionado y el contexto de la pagina. Devuelve el valor del campo como un objeto JSON de texto.

El modelo se distribuye en formato MLX para Apple Silicon y en formato GGUF para runtimes compatibles, con pesos en safetensors y un tamano de repositorio de 5,1 GB. La etiqueta "4bit" del nombre indica una cuantizacion de 4 bits de un modelo base de 4B, orientada a inferencia local. Esta especializado en automatizacion de navegador (browser-automation) y en uso conversacional, no en proposito general.

Su relevancia radica en que cubre una tarea acotada y bien definida dentro de los agentes de navegador (rellenar campos de formularios con contexto de pagina), ejecutable en local en hardware de consumo. Al ser un modelo de nicho con licencia no comercial, su interes principal es para investigacion y prototipado de agentes de automatizacion web, no para despliegue comercial sin licencia adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido por el formato de pesos; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (variante 4bit del nombre); se distribuye en MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (uso no comercial; uso comercial requiere licencia separada) |
| Formato de pesos | safetensors, MLX y GGUF |
| Libreria | MLX |
| Tamano del repositorio | 5,1 GB |
| Pipeline | no disponible |
| Descargas / likes | 107 descargas, 2 likes |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Los metadatos indican que es un modelo de aproximadamente 4,2B de parametros, distribuido en una variante cuantizada a 4 bits, con soporte para MLX (Apple Silicon) y GGUF (runtimes compatibles como llama.cpp u Ollama).

La unica innovacion tecnica documentada es su especializacion funcional: el modelo recibe el objetivo del usuario, el campo seleccionado y el contexto de la pagina, y devuelve el valor del campo como un objeto JSON de texto. Esta salida estructurada en JSON sugiere un ajuste orientado a tareas de rellenado de formularios y automatizacion de navegador, aunque no se especifica el metodo de entrenamiento. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto orientada a una tarea concreta: producir el valor de un campo de formulario de navegador a partir de un objetivo de usuario y contexto de pagina.
- Salida estructurada en JSON de texto, adecuada para integrarse en pipelines de automatizacion.
- Soporte de uso conversacional (tag "conversational").
- Integracion con endpoints compatibles (tag "endpoints_compatible").
- Ejecucion local en Apple Silicon via MLX y en runtimes GGUF.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento extendido, vision, audio ni capacidades multilingues especificas.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de codigo o matematicas.

## Casos de uso

- Rellenado automatico de formularios web: el modelo recibe el objetivo del usuario, el campo seleccionado y el contexto de la pagina y devuelve el valor del campo en JSON, lo que permite integrarlo en agentes de navegador que completan formularios de registro, contacto o compra.
- Prototipado de agentes de automatizacion de navegador: al ejecutarse en local con MLX o GGUF, permite iterar sobre flujos de automatizacion sin depender de APIs externas ni enviar datos de pagina a terceros.
- Asistencia a usuarios en tareas de rellenado: puede sugerir el contenido de un campo a partir de la intencion expresada por el usuario y del contexto visible de la pagina.
- Automatizacion de pruebas de interfaz: en pipelines de QA, el modelo puede generar valores de campo realistas y coherentes con el contexto para pruebas de formularios.
- Extraccion y normalizacion de datos de entrada: al devolver JSON, el resultado puede consumirse directamente por sistemas posteriores que validen o envien el formulario.
- Ejecucion local en Apple Silicon: la variante MLX permite desplegar el modelo en portatiles y equipos de escritorio con chip Apple para tareas de navegador sin conexion a la nube.
- Uso en entornos con requisitos de privacidad: al procesar contexto de pagina en local, evita exponer datos sensibles de formularios a servicios remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,2B de parametros en cuantizacion de 4 bits, el peso ocupa aproximadamente 2-2,5 GB, mas overhead de contexto y runtime. El repositorio completo ocupa 5,1 GB.
- GPU recomendadas: no se especifican. La distribucion MLX esta pensada para Apple Silicon (chips M-series). La variante GGUF es compatible con GPUs consumer y de datacenter mediante runtimes GGUF.
- Cabe en GPU consumer: previsiblemente si, dado el tamano cuantizado a 4 bits, aunque no se documentan requisitos minimos concretos.
- Opciones de despliegue: MLX (Apple Silicon) y runtimes compatibles con GGUF (por ejemplo, llama.cpp u Ollama). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La tabla siguiente recoge solo los datos disponibles del modelo y deja las alternativas como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| woof-textfiller-4B-4bit-v2.1 | 4,2B | no disponible | CC BY-NC 4.0 | safetensors, MLX, GGUF | Especializado en rellenado de campos de navegador |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican modelos equivalentes en la informacion disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto indicado: license@conway.tech). Los componentes upstream conservan sus licencias originales (LICENSE-APACHE).
- Modelo de nicho: disenado exclusivamente para generar el valor de un campo de navegador a partir de objetivo y contexto; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Sin datos de entrenamiento ni de evaluacion: no se documentan dataset, tokens de entrenamiento, tecnicas de alineacion ni benchmarks, por lo que no es posible evaluar sesgos, alucinacion o robustez de forma cuantitativa.
- Idiomas no disponibles: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingue.
- Longitud de contexto no disponible: no se conoce la ventana maxima, relevante para paginas con mucho contexto.
- Riesgo de alucinacion en la generacion de valores de campo: al producir texto para formularios, puede generar datos incorrectos o inventados si el contexto de pagina es ambiguo; se recomienda validacion posterior.
- Dependencia de runtime especifico: la variante MLX requiere Apple Silicon; la variante GGUF requiere un runtime compatible. Los archivos del directorio seleccionado deben mantenerse juntos.
- Modelo con pocas descargas (107) y likes (2): senal de adopcion limitada y menor probabilidad de soporte comunitario o mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/woof-textfiller-4B-4bit-v2.1
- Loyal AI: https://loyal.ai/
- Contacto de licencia comercial: license@conway.tech
