# mradermacher/code-any-shape-4b-GGUF

## Resumen

Code-any-shape-4b es un modelo vision-lenguaje especializado en generar codigo que produce geometria 3D, formas CAD y modelado procedural. El modelo original lo desarrolla Dyfcalid y esta cuantizado en formato GGUF por mradermacher, un mantenedor habitual de cuantizaciones estaticas en Hugging Face. La tarea declarada en la pipeline es image-to-3d: recibe una imagen o descripcion y emite codigo (por ejemplo, para Blender o GeoFunc) que reconstruye o genera la forma correspondiente.

El modelo cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), lo que lo situa en la gama de modelos pequenos y desplegables en hardware de consumo. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y esta entrenado sobre el dataset CAS-600K (Dyfcalid/CAS-600K), orientado a pares de imagen y codigo de modelado 3D.

La relevancia de esta ficha radica en que combina dos areas poco cubiertas por los modelos generalistas: la sintesis de programas con salida geometrica y la conversion de vision a codigo 3D. Al estar disponible en GGUF, se puede ejecutar en entornos locales con llama.cpp u Ollama, lo que facilita prototipos de generacion procedural sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (detalles no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (Dyfcalid/code-any-shape-4b). Por el nombre, el tamano y la pipeline image-to-3d, se trata de un transformer vision-lenguaje de aproximadamente 4,2 mil millones de parametros que procesa imagenes y texto para emitir codigo. La model card del repositorio cuantizado no especifica el numero de capas, la dimension oculta ni el mecanismo de atencion.

El entrenamiento se realizo sobre el dataset Dyfcalid/CAS-600K, orientado a pares de imagen y codigo de modelado 3D (CAD, Blender, GeoFunc). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (no ponderadas por imatrix), segun indica la propia model card.

## Capacidades

- Generacion de codigo 3D: produce scripts y programas que generan formas, mallas y geometria CAD a partir de una imagen o una descripcion textual.
- Modelado procedural: genera codigo para Blender y GeoFunc, orientado a la construccion programatica de objetos.
- Vision-lenguaje: acepta imagenes como entrada (pipeline image-to-3d) y las traduce a representaciones de codigo.
- Generacion de codigo general: la model card incluye las etiquetas code-generation, coding y program-synthesis.
- Conversacion: el repositorio esta marcado como conversational y compatible con endpoints.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Conversion de bocetos a geometria 3D: a partir de una imagen de un objeto, el modelo genera codigo de Blender que reconstruye una aproximacion de la forma; util para prototipado rapido en diseno industrial.
- Generacion procedural de assets para videojuegos: el modelo emite scripts que crean variaciones de modelos 3D de forma parametrica, lo que permite poblar escenas con assets generados por codigo.
- Automatizacion de pipelines CAD: integrado en un flujo que recibe imagenes de piezas y produce codigo GeoFunc para su reproduccion o modificacion, reduciendo el trabajo manual de modelado.
- Educacion en modelado 3D: el modelo explica y genera codigo de Blender a partir de ejemplos visuales, lo que sirve como material didactico para aprender modelado procedural.
- Prototipado de joyeria y objetos decorativos: con 4,2 B de parametros y cuantizacion Q4, se ejecuta en una GPU de consumo para generar variantes de diseno a partir de fotos de referencia.
- Investigacion en sintesis de programas: el dataset CAS-600K y el modelo sirven como base para experimentos de program synthesis con salida geometrica, ejecutables en local gracias al formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,5 GB (f16); las cuantizaciones recomendadas Q4_K_M ocupan 2,8 GB y Q8_0 unos 4,6 GB.
- Componente multimodal: el proyector mmproj anade 0,5 GB (Q8_0) o 0,8 GB (f16) al consumo de memoria.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o A100 para f16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_M y en 8 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| code-any-shape-4b | 4,2 B | no disponible | image-to-3d, codigo 3D | Apache 2.0 | GGUF, safetensors |
| Modelos generalistas de codigo de ~4 B (p. ej. variantes Qwen o Llama) | ~4 B | variable | codigo general | variable | GGUF, safetensors |
| Modelos especializados en CAD/3D | no disponible | no disponible | generacion 3D | no disponible | no disponible |

No se dispone de datos de benchmarks ni de alternativas directas documentadas en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en ingles y en un dominio tecnico concreto, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinacion: alto en la generacion de codigo geometrico, ya que el codigo puede ser sintacticamente valido pero producir formas incorrectas o no ejecutarse.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles y no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset CAS-600K.
- Caveats para produccion: las cuantizaciones son estaticas (sin imatrix), por lo que las variantes de baja precision pueden degradar la calidad del codigo generado; se recomienda Q5_K_M o superior para tareas de sintesis de programas.
- Dependencia del entorno: el codigo generado para Blender o GeoFunc requiere esas herramientas instaladas y versiones compatibles para su ejecucion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Dataset: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#code-any-shape-4b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
