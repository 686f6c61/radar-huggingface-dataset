# cyttic/exp40-htrvt-allreal-synpunct

## Resumen

exp40-htrvt-allreal-synpunct es un modelo de reconocimiento de texto manuscrito (HTR) para hebreo, publicado por el usuario cyttic en Hugging Face. Su tarea es convertir imagenes de lineas de texto manuscrito en hebreo a transcripciones de caracteres, empleando una arquitectura hibrida de CNN residual con enmascarado de spans, un transformer de 6 capas y una cabeza CTC lineal. El modelo se entrenó desde cero sobre una mezcla de datos que combina los corpus HHD, SCE y Pinkas con un 20 % de lineas sinteticas de digitos y puntuacion.

Con 13,8 millones de parametros y un repositorio de aproximadamente 0,1 GB, el modelo es ligero y está pensado para lineas en escala de grises de 64 px de altura, espejadas para convertir el sentido de escritura RTL en LTR. El set de caracteres empleado es Mishkefet-v1 y la validacion sobre HHD arroja un CER codicioso de 4,70. Es una pieza relevante para proyectos de digitalizacion de documentos historicos hebreos que necesitan un modelo abierto, pequeño y entrenable localmente, aunque su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual + span masking + transformer de 6 capas (dim 384) + cabeza CTC lineal |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea de texto, no secuencia conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema OCR/HTR clasico de reconocimiento de lineas: una red convolucional residual extrae caracteristicas de la imagen de entrada, se aplica un mecanismo de enmascarado de spans sobre las representaciones y a continuacion un transformer de 6 capas con dimension de modelo 384 modela las dependencias del eje horizontal. La salida pasa por una cabeza lineal conectada a una funcion de perdida CTC para la transcripcion de secuencias sin alinear previamente. La entrada es una linea en escala de grises de 64 px de altura, espejada para transformar la escritura de derecha a izquierda en un sentido izquierda a derecha que facilita el procesamiento secuencial.

El entrenamiento se realizo desde cero (sin inicializacion a partir de pesos preentrenados) sobre una mezcla de datos de HHD, SCE y Pinkas, a la que se añadió un 20 % de lineas sinteticas de digitos y puntuacion. El conjunto de caracteres definido es Mishkefet-v1. No se dispone de informacion sobre el numero total de tokens o lineas de entrenamiento, composicion exacta del dataset en porcentajes ni sobre fases de RLHF o DPO. En la validacion con decodificacion codiciosa sobre HHD se reporta un CER de 4,70; los detalles adicionales se remiten a un archivo `results.json` no disponible en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imagenes de lineas de texto.
- Reconocimiento de digitos y signos de puntuacion, reforzado mediante lineas sinteticas en el entrenamiento.
- Lectura de documentos con escritura hebrea de derecha a izquierda, gracias al preprocesado de espejado de la imagen.
- Decodificacion CTC con alineamiento no explicitado en etiquetas por caracter.
- Procesamiento de lineas en escala de grises a 64 px de altura.
- Sin soporte documentado de tool calling, function calling, agentes, multilingue (solo hebreo), vision general, audio o modo de razonamiento.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo transcribe lineas manuscritas de colecciones como HHD o Pinkas, lo que permite indexar y buscar texto en fondos documentales que hasta ahora solo existian como imagen.
- Extraccion de datos en censos y registros comunitarios: al reconocer digitos y puntuacion de forma explicita, resulta util para procesar campos numericos de registros hebreos manuscritos y poblar bases de datos estructuradas.
- Preservacion de documentos con escritura RTL: el esquema de espejado interno evita tener que reentrenar modelos LTR explicitamente, por lo que encaja en pipelines de digitalizacion que ya trabajan con imagenes de lineas hebreas.
- Prototipado academico de modelos HTR: con 13,8 millones de parametros y 0,1 GB de pesos, es adecuado como linea base reproducible para experimentos de investigacion sobre reconocimiento de escritura hebrea comparando arquitecturas CNN-transformer.
- Transicion de OCR impreso a HTR en repositorios hebreos: puede incorporarse como etapa de transcripcion dentro de flujos que ya segmentan lineas y necesitan un componente ligero para la parte manuscrita.
- Clasificacion y revision asistida de manuscritos: el CER reportado de 4,70 sobre HHD permite usar el modelo como primera pasada de transcripcion que un revisor humano corrige, reduciendo el tiempo de transcripcion manual.

## Benchmarks y rendimiento

Los unicos datos disponibles en la informacion proporcionada son los siguientes:

| Benchmark | Metrica | Resultado | Nota |
|---|---|---|---|
| HHD (validacion) | CER (greedy) | 4,70 | Datos del autor en la model card; detalles en `results.json` |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13.821.574 parametros en safetensors (precision no documentada), el peso en memoria seria de decenas de MB en fp32 o de algunos MB en fp16/bf16, mas el coste de activaciones para imagenes de 64 px de altura.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamaño, cualquier GPU consumer moderna deberia poder ejecutar el modelo.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no se indica una GPU concreta validada.
- Opciones de despliegue: no disponible; el formato safetensors sugiere inferencia via frameworks de Python, pero no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp40-htrvt-allreal-synpunct | 13.821.574 | no disponible | CER 4,70 en HHD | CC BY-NC-SA 4.0 | Hugging Face |
| Modelos HTR hebreo comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente para hebreo; no hay soporte documentado para otros idiomas.
- Restringido a lineas de texto en escala de grises de 64 px de altura; entradas con otra resolucion o con layout de multiples columnas requeriran preprocesado y segmentacion externos.
- La escritura hebrea debe espejarse antes de la inferencia; si esa transformacion no se aplica, el rendimiento esperado cae.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion de caracteres en CTC: en zonas de baja calidad de imagen o con caligrafia muy cursiva el modelo puede generar transcripciones erroneas; el CER de 4,70 sobre HHD no garantiza el mismo rendimiento en otros dominios.
- Sesgos no caracterizados: no hay informacion sobre la distribucion demografica, cronologica o por escribano de los datos de entrenamiento, lo que puede introducir sesgos hacia el estilo de los corpus HHD, SCE y Pinkas.
- No se documentan pruebas frente a ataques adversariales, ruido de escaneado o artefactos de compresion.
- Estado del repositorio: 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad; conviene evaluar el modelo con datos propios antes de integrarlo en produccion.
- No se dispone de informacion sobre cuantizaciones soportadas ni frameworks de despliegue probados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp40-htrvt-allreal-synpunct
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion disponible.
