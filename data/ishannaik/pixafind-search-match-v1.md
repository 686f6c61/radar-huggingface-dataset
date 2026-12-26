# Ishannaik/pixafind-search-match-v1

## Resumen

PixaFind search matcher v1 es un modelo de embeddings estaticos (word vectors) desarrollado por Ishannaik para la aplicacion de escritorio PixaFind. Su objetivo es emparejar busquedas cortas del usuario (por ejemplo, "mietvertrag") con nombres de ficheros personales (por ejemplo, `lease_2023.docx`) sin conexion a internet y sobre CPU convencional.

Se trata de un ajuste fino de minishlab/potion-multilingual-128M (licencia MIT), reducido a 128 dimensiones por token y cuantizado a 4 bits, lo que da un fichero `matcher.safetensors` de 33,2 MB con 413.069 piezas de palabra. Incluye ademas un pequeno clasificador de intencion (`intent.npz`) que distingue si la busqueda pide un documento o una foto.

Su relevancia radica en el enfoque de despliegue: busqueda semantica multilingue (12 idiomas) completamente local, sin GPU y con un consumo minimo de almacenamiento, pensada para integrarse dentro de una aplicacion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (word vectors por pieza de palabra); ajuste fino de minishlab/potion-multilingual-128M, mas clasificador auxiliar de intencion |
| Parametros totales | No disponible en numero de parametros; fichero de 33,2 MB con 413.069 piezas de palabra de 128 dimensiones a 4 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estaticos, sin ventana de contexto conversacional) |
| Tipos de cuantizacion | 4 bits por numero en `matcher.safetensors`; ficheros auxiliares `cleaner.json` (0,3 MB) e `intent.npz` (0,35 MB) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, tr, ru, hi, ja |
| Licencia | MIT |
| Formato de pesos | `matcher.safetensors` (formato propio), `cleaner.json`, `intent.npz`; libreria declarada: numpy |

## Arquitectura y entrenamiento

El modelo parte de potion-multilingual-128M (MIT, 512 MB), un modelo de embeddings estaticos que representa cada pieza de palabra mediante un vector de 128 numeros en lugar de 256. Sobre esa base, Ishannaik aplica una compresion a 4 bits por valor (frente a 32 bits) y reduce el vocabulario a 413.069 piezas de palabra, obteniendo un fichero de 33,2 MB que se carga con numpy y se ejecuta en CPU sin dependencias de frameworks de deep learning.

El ajuste fino se realizo con aproximadamente 30.000 busquedas cortas emparejadas con nombres de ficheros personales inventados, generados por modelos Qwen3 (Apache 2.0). No se emplearon datos de usuarios reales. Adicionalmente, se entreno desde cero un clasificador de intencion (`intent.npz`) que decide si la busqueda solicita un documento o una imagen. El autor no documenta detalles sobre metodos de optimizacion, funcion de perdida ni regimen de entrenamiento (epochs, tasa de aprendizaje, hardware).

## Capacidades

- Generacion de embeddings estaticos por pieza de palabra para busqueda semantica de nombres de ficheros.
- Emparejamiento de consultas cortas con nombres de ficheros (por ejemplo, "mietvertrag" con `lease_2023.docx`).
- Clasificacion binaria de intencion: documento frente a foto, mediante `intent.npz`.
- Multilingue en 12 idiomas: ingles, aleman, frances, espanol, italiano, portugues, neerlandes, polaco, turco, ruso, hindi y japones.
- Ejecucion local en CPU, sin GPU y sin conexion a internet.
- Reglas de limpieza de texto proporcionadas en `cleaner.json`, derivadas del tokenizador original.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.

## Casos de uso

- Busqueda de ficheros dentro de una aplicacion de escritorio: el modelo convierte la consulta del usuario y los nombres de fichero en vectores y devuelve los mas cercanos, funcionando sin internet y con 33,2 MB de almacenamiento.
- Clasificacion de intencion en interfaces de busqueda: `intent.npz` permite decidir si una consulta como "foto playa" debe filtrar imagenes o documentos antes de ejecutar la busqueda.
- Busqueda multilingue en bibliotecas personales: al cubrir 12 idiomas, una consulta en aleman ("mietvertrag") puede recuperar un fichero nombrado en ingles (`lease_2023.docx`), util en equipos o usuarios con ficheros en varios idiomas.
- Indice de ficheros en dispositivos con recursos limitados: con un coste de 128 dimensiones y 4 bits por vector, es viable indexar cientos de miles de nombres de fichero en memoria en un portatil sin GPU.
- Filtrado previo en pipelines de gestion documental: como etapa rapida de recuperacion de candidatos antes de un reranker mas pesado, reduciendo el numero de documentos a procesar.
- Aplicaciones de privacidad estricta (sector sanitario, legal o corporativo): al procesar los datos localmente en CPU y sin llamadas de red, encaja en entornos donde no se permite enviar nombres de ficheros a servicios externos.
- Prototipado de motores de busqueda con numpy: al depender solo de numpy, puede integrarse en scripts y pruebas sin instalar frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo solo se ha probado con bibliotecas inventadas y que la mejora del ajuste fino frente al modelo base sin ajustar no esta demostrada.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en un procesador convencional dentro de una aplicacion de escritorio; no requiere GPU.
- VRAM estimada: no aplica (ejecucion en CPU; si se cargase en GPU, el fichero ocupa 33,2 MB mas el espacio descomprimido en memoria, no cuantificado).
- GPU recomendadas: no aplica por diseno; cualquier GPU consumer (por ejemplo, RTX 4090) podria alojarlo, pero no se aportan datos de rendimiento.
- Almacenamiento: 33,2 MB para `matcher.safetensors`, 0,3 MB para `cleaner.json` y 0,35 MB para `intent.npz`.
- Opciones de despliegue: libreria numpy; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el formato de pesos es propio y las librerias habituales no lo cargan).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Dimension del vector | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| PixaFind search matcher v1 | Embeddings estaticos 4 bits | 33,2 MB (413.069 piezas) | 128 | 12 | MIT | Ajustado para busqueda de nombres de fichero; formato propio |
| minishlab/potion-multilingual-128M | Embeddings estaticos | 512 MB | 128 | Multilingue (no detallado en la ficha) | MIT | Modelo base; no cuantizado a 4 bits segun la ficha |
| Otros modelos de embeddings de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo se ha evaluado con bibliotecas inventadas; no hay evidencia publicada de rendimiento en datos reales.
- La mejora del ajuste fino sobre el modelo base sin ajustar no esta demostrada segun el propio autor.
- El formato de pesos es propio: las librerias estandar de embeddings no lo cargan y requiere codigo especifico con numpy.
- Esta orientado a busquedas cortas y nombres de fichero; no es adecuado para consultas largas, documentos completos ni generacion de texto.
- Riesgo de sesgo en el vocabulario y en los datos sinteticos de ajuste (generados por modelos Qwen3), no analizado por el autor.
- Riesgo de falsos positivos o negativos en el emparejamiento semantico, especialmente en idiomas o dominios poco representados en el ajuste.
- No hay informacion sobre el comportamiento en 12 idiomas mas alla de la lista declarada en las etiquetas.
- Uso comercial permitido por la licencia MIT; conviene conservar el aviso de copyright de la licencia.
- No se documentan limitaciones de longitud de entrada ni de tokenizacion para piezas de palabra compuestas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ishannaik/pixafind-search-match-v1
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
