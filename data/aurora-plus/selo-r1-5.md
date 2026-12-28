# Aurora-Plus/Selo-R1.5

## Resumen

Selo-R1.5 es un modelo publicado por la organizacion Aurora-Plus en Hugging Face el 28 de diciembre de 2026. La ficha del repositorio es practicamente vacia: no declara pipeline, licencia, idiomas, arquitectura ni parametros, y el repositorio no acumula descargas en el momento de la consulta. El unico dato estructural disponible es el tamano del repositorio, de 0,5 GB, lo que sugiere un conjunto de pesos pequeno o cuantizado, aunque no permite inferir el numero de parametros con fiabilidad.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los archivos. Esta restriccion, junto con la ausencia de documentacion, limita cualquier evaluacion tecnica previa a la obtencion del acceso. El nombre "R1.5" podria apuntar a una version incremental de una familia anterior, pero no hay informacion que lo confirme.

Por todo ello, esta ficha recoge unicamente los datos verificables del repositorio y marca como "no disponible" el resto de apartados. Cualquier cifra de rendimiento, arquitectura o capacidad requerira consultar la model card completa una vez concedido el acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo ocupa 0,5 GB, compatible con pesos cuantizados, pero no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |
| Tamano del repositorio | 0,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en los datos disponibles. Se desconoce si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o un modelo de espacio de estados, asi como el numero de parametros totales y activos.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, uso de datos sinteticos), sobre tecnicas de alineacion (RLHF, DPO, RL con verificacion) ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion figura como "no disponible".

## Capacidades

- Generacion de texto: no confirmada en la informacion disponible.
- Razonamiento y matematicas: no confirmado.
- Generacion de codigo: no confirmada.
- Capacidades multimodales (vision, audio): no confirmadas.
- Soporte de tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no confirmadas; el campo de idiomas del repositorio esta vacio.
- Modo de razonamiento explicito (etiquetas think): no confirmado.

## Casos de uso

La ausencia de documentacion y de acceso publico impide recomendar escenarios de uso con base tecnica. A continuacion se indican comprobaciones previas necesarias antes de plantear cualquier caso de uso:

- Verificar el pipeline declarado: al no figurar ninguno, hay que confirmar si el modelo es de generacion de texto, de embeddings o de otra tarea antes de integrarlo.
- Revisar la licencia tras aceptar el acceso: sin licencia declarada no es posible determinar si se permite uso comercial.
- Medir la longitud de contexto real: sin dato de contexto no se pueden disenar aplicaciones de对话 multi-turno o de documentos largos.
- Evaluar la calidad en el idioma objetivo: sin lista de idiomas hay que validar el comportamiento en castellano con un conjunto propio.
- Comprobar el formato de pesos descargado: el tamano de 0,5 GB sugiere cuantizacion, lo que condiciona el despliegue en llama.cpp u Ollama frente a vLLM o TGI.
- Validar el soporte de tool calling: solo si la model card lo confirma tendria sentido integrarlo en pipelines de agentes o CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (0,5 GB) es la unica referencia, y no permite calcular la VRAM de inferencia sin conocer la arquitectura y la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un repositorio de 0,5 GB seria compatible en principio con GPU de consumo de gama media, pero es una inferencia no verificada.
- Opciones de despliegue: no disponible. Habria que confirmar tras el acceso si los pesos estan en safetensors, GGUF u otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos de arquitectura, parametros ni rendimiento que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion inexistente: la ficha de Hugging Face no declara pipeline, licencia, idiomas ni arquitectura, lo que impide evaluar el modelo con rigor.
- Acceso restringido: la descarga requiere aceptar condiciones, y no se conocen los terminos asociados.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribucion.
- Riesgo de alucinacion: no evaluable sin model card ni pruebas.
- Sesgos: no evaluables; se desconoce la composicion de los datos de entrenamiento.
- Contexto e idiomas: sin datos, no se puede garantizar el rendimiento en castellano ni en tareas de contexto largo.
- Madurez del repositorio: creado y actualizado el mismo dia (28 de diciembre de 2026), con cero descargas registradas en el momento de la consulta; conviene tratarlo como un artefacto sin validacion comunitaria.
- Uso en produccion: desaconsejado hasta disponer de la model card completa, licencia explicita y resultados de evaluacion propios.

## Enlaces

- Hugging Face: https://huggingface.co/Aurora-Plus/Selo-R1.5
- Organizacion en Hugging Face: https://huggingface.co/Aurora-Plus (no verificado en la busqueda)
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
