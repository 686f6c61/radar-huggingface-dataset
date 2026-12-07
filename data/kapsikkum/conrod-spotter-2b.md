# kapsikkum/conrod-spotter-2b

## Resumen

conrod-spotter-2b es un modelo de vision-lenguaje de pequeno tamano (1.720.574.976 parametros) desarrollado por el usuario kapsikkum como fine-tune de Qwen3-VL-2B-Instruct. Su proposito es muy concreto: leer un vehiculo a partir de una fotografia y devolver un objeto JSON estructurado con campos como marca, modelo, matricula, numero de competicion, ubicacion del numero, texto visible en la librea, color exterior, tipo de carroceria y etiquetas de accion. Es el lector de vision que utiliza la aplicacion de seleccion de fotos Conrod.

El modelo esta empaquetado exclusivamente para llama.cpp en formato GGUF, con un par de ficheros por version (el modelo de lenguaje cuantizado a Q8_0 y el proyector de vision o mmproj en F16). La version actual es la v4, que cubre coches, motocicletas, camiones y autobuses; la v3 se mantiene por compatibilidad con compilaciones antiguas de la aplicacion. Se distribuye bajo licencia Apache-2.0, heredada de su modelo base.

Su relevancia radica en el enfoque: en lugar de un modelo generalista, es un extractor de campos especializado que cabe en hardware modesto gracias a sus 2B parametros y a la cuantizacion Q8_0, y que produce salida JSON directamente consumible por una aplicacion. La ventana de contexto operativa recomendada en el ejemplo de uso es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (fine-tune de Qwen3-VL-2B-Instruct) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue del autor (valor recomendado, no limite declarado) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el proyector de vision (mmproj) |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base Qwen3-VL es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-VL-2B-Instruct, un transformer vision-lenguaje de la familia Qwen3-VL. La arquitectura combina un codificador de vision con un modelo de lenguaje; en el despliegue con llama.cpp, el proyector de vision se carga como fichero separado (mmproj) junto al modelo de lenguaje cuantizado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tune ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de la tarea: el modelo esta entrenado para responder con un unico objeto JSON con campos opcionales, devolviendo null cuando un valor no es visible, y con instrucciones explicitas de no adivinar. El numero de competicion conserva la letra de clase pintada junto a el (por ejemplo, C151 o 103F), y una etiqueta de clase aislada no se considera numero. Los valores se extraen solo de los pixeles de la imagen.

## Capacidades

- Lectura de vehiculos en imagenes: coches, motocicletas, camiones y autobuses.
- Extraccion estructurada en JSON de marca, modelo, matricula, numero de competicion, ubicacion del numero, texto visible en la librea, color exterior, tipo de carroceria y etiquetas de accion.
- Transcripcion de texto visible en el vehiculo (badges, rotulaciones, libreas).
- Deteccion de multiples numeros con su ubicacion (campo numbers como lista).
- Clasificacion de acciones visibles (por ejemplo, sideways, tyre_smoke) y campo booleano is_competition.
- Campo de evidencia (por ejemplo, badge) y puntuacion de confianza por respuesta.
- Generacion de una descripcion textual breve del vehiculo.
- Salida JSON de un solo objeto, validable por el llamador.
- No realiza identificacion de personas ni actua como base de datos de matricula o rostros.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas en la model card.

## Casos de uso

- Seleccion y clasificacion automatica de fotos en una aplicacion de automocion: el modelo lee cada recorte de vehiculo y devuelve los metadatos en JSON, permitiendo filtrar y ordenar un catalogo fotografico por marca, modelo, color o numero de competicion.
- Catalogacion de fotografia de motorsport: con el campo number y number_location se puede indexar una sesion de fotos por dorsal de coche y ubicacion del numero, agilizando la entrega a equipos o medios.
- Digitalizacion de matriculas y rotulaciones para inventario de flotas: el modelo transcribe la matricula y el texto visible de camiones y autobuses, util para registrar vehiculos en una base de datos interna (con validacion posterior del JSON).
- Etiquetado de datasets de vision: al generar campos estructurados y una descripcion breve, sirve para preanotar imagenes de vehiculos antes de una revision humana.
- Moderacion y filtrado de contenido en plataformas de compraventa: permite detectar marca, modelo y color declarados frente a los visibles en la foto, y marcar discrepancias.
- Analisis de libreas y patrocinios: el campo visible_text extrae los textos pintados, util para inventariar patrocinadores o marcas presentes en una imagen.
- Asistente de accesibilidad o descripcion de imagenes: genera una descripcion textual del vehiculo que puede leerse en voz alta o mostrarse como pie de foto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje Q8_0 ocupa 1.834.427.520 bytes (~1,7 GB) y el proyector de vision F16 819.394.784 bytes (~0,76 GB); en total, aproximadamente 2,5 GB de pesos, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM libre deberia poder alojar los pesos; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp mediante llama-server (opcion documentada por el autor), con soporte de API compatible con OpenAI (endpoints_compatible). Otros runners basados en llama.cpp (Ollama, LM Studio) podrian cargarlo si aceptan el par modelo + mmproj, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| conrod-spotter-2b | 1.720.574.976 | 4096 (recomendado) | Si | Apache-2.0 | GGUF | Extraccion JSON de vehiculos |
| Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | Si | Apache-2.0 (segun model card) | safetensors, GGUF | Vision-lenguaje generalista |
| Modelos VLM generalistas de ~2B | ~2B | variable | Si | variable | variable | Descripcion y VQA general |

La comparacion relevante es con su modelo base Qwen3-VL-2B-Instruct: conrod-spotter-2b sacrifica generalidad a cambio de una salida JSON especializada y consistente para lectura de vehiculos. Frente a VLM generalistas del mismo tamano, su ventaja es la estructura de salida y la disciplina de no adivinar; su desventaja es que solo cubre vehiculos y no otras tareas de vision. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Un solo vehiculo por recorte: aglomeraciones, coches de fondo lejanos y oclusiones fuertes confunden al modelo.
- La legibilidad condiciona la precision: texto pequeno, borroso o parcialmente oculto suele devolverse como null, y los nombres de modelo solo se dan cuando hay un badge o rotulacion visible.
- El modelo describe y transcribe; no identifica personas ni es una base de datos de rostros o matriculas.
- La salida es texto JSON: el llamador debe validarla antes de consumirla en produccion.
- Riesgo de alucinacion: aunque se le instruye a no adivinar y a devolver null, no hay garantia de que siempre lo cumpla; conviene validar campos y confianza.
- Cobertura limitada a vehiculos (coches, motocicletas, camiones y autobuses); lectores de personas, fauna y otros sujetos no estan disponibles en esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se aplican la licencia de Qwen3-VL y sus avisos sobre los pesos base.
- Idiomas: no declarados; el comportamiento multilingue depende del modelo base y no esta verificado para esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapsikkum/conrod-spotter-2b
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
