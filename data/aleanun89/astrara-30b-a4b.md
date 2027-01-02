# aleanun89/Astrara-30B-A4B

## Resumen

Astrara-30B-A4B es un modelo de lenguaje experimental publicado por el usuario aleanun89 en Hugging Face, diseñado como banco de pruebas para estudiar el entrenamiento de redes de mezcla de expertos (MoE) con recurrencia. Emplea una arquitectura de transformer recurrente con 30.004.079.616 parametros independientes, de los que 3.992.841.216 se activan por token en una pasada, y un contexto de 4.096 tokens.

El preentrenamiento es minimo y, segun el propio autor, el modelo todavia no produce conversaciones ni programas fiables. Su interes radica en el diseno experimental: un nucleo de 12 bloques recurrentes que comparten pesos entre vueltas, 56 expertos por bloque con 6 seleccionados por token, y un formato de pesos que regenera matrices FP32 de forma determinista a partir de factores comprimidos.

Se distribuye con un motor propio, tokenizador, datos sinteticos, ejemplos de entrenamiento y la herramienta Astrara Studio 1.0 para ajustar el modelo en local. Los safeTensors no son compatibles con Transformers, LM Studio, Ollama ni llama.cpp, lo que limita su uso a la infraestructura que acompaña al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con mezcla de expertos (MoE), 12 bloques de entrada, 12 centrales recurrentes y 12 de salida |
| Parametros totales | 30.004.079.616 |
| Parametros activos | 3.992.841.216 por token en una pasada |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (los pesos se regeneran en FP32 desde factores) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con factores y regeneracion determinista de matrices FP32 (semilla 2026); no compatible con Transformers, LM Studio, Ollama ni llama.cpp |

Datos adicionales de arquitectura: 56 expertos por bloque con 6 seleccionados por token, vocabulario de 32.768 entradas, tamano del repo de 5,6 GB con doce partes de base de 5,15 GB.

## Arquitectura y entrenamiento

La arquitectura combina un nucleo recurrente con mezcla de expertos. Los doce bloques centrales comparten pesos entre vueltas: con `--loops 2` se aplican 48 bloques en total mientras el numero de pesos independientes permanece fijo, y el coste de computo (y en modo completo el tamano de las actualizaciones) aumenta con cada vuelta. El motor regenera matrices FP32 de forma determinista con la semilla 2026 y aplica factores de actualizacion de SGD en orden, conservando una rotacion de un canal en la salida. Cada una de las doce partes requiere el indice, el motor y las otras partes de su estado.

El entrenamiento es minimo y experimental. Los tres primeros pasos del piloto usaron cinco objetivos; el paso de herramientas anadio cuatro preguntas y el de codigo siete fragmentos. Existe un adaptador independiente en `ensayo-capacity/` entrenado con una pregunta con llamada a herramienta, y un paso adicional de Python con 17 posiciones supervisadas. El conjunto de evaluacion conserva siete fuentes distintas (una por lenguaje) y 167 posiciones. No se reporta uso de RLHF ni DPO. El repositorio incluye datos sinteticos, dos ejemplos de entrenamiento independientes y pruebas, ademas de Astrara Studio 1.0 para importar datos desde JSONL, Parquet o Hugging Face y ajustar la mezcla de conjuntos y el numero de vueltas.

## Capacidades

- Generacion de texto basica: el modelo puede producir predicciones de siguiente token, aunque el autor advierte que no genera conversaciones fiables.
- Prediccion de codigo: los resultados muestran aciertos en Python (6 de 167) y C (2 de 167) con prefijo correcto, pero no demuestra capacidad de generar, ejecutar o reparar programas.
- Llamadas a herramientas: el adaptador de `ensayo-capacity/` se entreno con una pregunta que incluye una llamada a herramienta, aunque no se reportan metricas de exito.
- Modo de evaluacion reproducible: permite medir predicciones con prefijo correcto y una vuelta del nucleo.
- Reanudacion de entrenamiento: los pasos guardados permiten continuar el ajuste (por ejemplo, desde el paso adicional de Python).
- Capacidad multilingue: limitada al espanol segun la model card.
- No se documentan capacidades de vision, audio, razonamiento multi-paso fiable, agentes ni modo de pensamiento.

## Casos de uso

- Investigacion sobre MoE recurrente: el modelo sirve como banco de pruebas para estudiar el efecto de compartir pesos entre vueltas del bloque central y el coste de computo frente al numero de vueltas. Es adecuado porque expone la arquitectura, los factores y las pruebas de forma reproducible.
- Validacion de integridad de pesos: el menu clasico incluye una opcion para comprobar las doce partes del 30B mediante SHA-256, util en pipelines de verificacion de artefactos de modelos.
- Entrenamiento de adaptadores con datos propios: Astrara Studio permite importar datos en JSONL o Parquet y ajustar la mezcla de conjuntos y las vueltas del nucleo, orientado a experimentos de investigacion mas que a produccion.
- Pruebas de gradientes y reanudacion: el menu ofrece comprobar gradientes, mascaras y reanudacion con una red pequena sin descargar los pesos del 30B, lo que permite validar el pipeline de entrenamiento en CPU.
- Reproduccion de resultados de prediccion local: el conjunto de evaluacion con 167 posiciones y prefijo correcto permite reproducir la perdida media (10,8989; 10,4224; 9,7308 nats por token) y los aciertos de siguiente token.
- Estudio de compresion mediante factores: el formato de factores explica por que la base cabe en 5,15 GB frente a unos 120 GB en FP32, lo que lo hace util para investigar tecnicas de almacenamiento y regeneracion determinista de pesos.

## Benchmarks y rendimiento

Resultados reproducibles publicados en la model card (conjunto de evaluacion de siete fuentes, 167 posiciones, una vuelta del nucleo):

| Estado | Perdida media (nats/token) | Aciertos de siguiente token |
|---|---:|---:|
| Herramientas | 10,8989 | 0 de 167 |
| Base de codigo, doce partes | 10,4224 | 0 de 167 |
| Base mas paso de Python | 9,7308 | 8 de 167 |

Seis aciertos corresponden a Python y dos a C; los otros cinco fragmentos tuvieron cero aciertos. La muestra es pequena y comparte plantillas con el entrenamiento. El autor indica que estos datos no establecen que el modelo pueda generar, ejecutar o reparar programas por si mismo, y que los resultados de la red Micro son independientes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la base ocupa 5,15 GB en factores, pero materializar las matrices del modelo base en FP32 requiere unos 120 GB solo para los parametros.
- GPU recomendadas: no disponible; el autor solo menciona una GPU NVIDIA compatible para el adaptador CUDA de Astrara Studio, sin especificar modelos.
- Cabe en consumer GPU: no disponible; el entrenamiento con CUDA queda pendiente de verificacion segun la model card.
- Opciones de despliegue: motor propio incluido en el repositorio; Astrara Studio 1.0 (ejecucion en local, probado en Linux con CPU); lanzadores para Windows (`.cmd`) y CUDA. No compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad | Compatibilidad |
|---|---|---|---|---|---|---|
| Astrara-30B-A4B | 30,0 B | 3,99 B | 4.096 tokens | Apache 2.0 | Hugging Face, 1 like, 0 descargas | Motor propio; no compatible con ecosistema estandar |
| Alternativas MoE de 30B con activacion ~3-4B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con modelos de la misma categoria con cifras verificables.

## Limitaciones y advertencias

- Preentrenamiento minimo: el autor advierte explicitamente que el modelo aun no produce conversaciones ni programas fiables.
- Rendimiento de prediccion muy bajo: 0 aciertos de siguiente token en dos de los tres estados evaluados y 8 de 167 en el mejor caso.
- Muestra de evaluacion pequena (167 posiciones) y con plantillas compartidas con el entrenamiento, por lo que los resultados no son concluyentes.
- Sesgos conocidos: no disponibles; el modelo solo se ha entrenado con datos sinteticos y textos limitados.
- Riesgo de alucinacion: no medido, pero dado el estado experimental el riesgo de salidas incoherentes o incorrectas es alto.
- Limitaciones de idioma: solo espanol segun la model card.
- Restricciones de licencia: Apache 2.0 para codigo, factores y ejemplos sinteticos, con uso comercial permitido, aunque la tabla de licencia del repositorio debe consultarse por si hay excepciones para los pesos.
- Caveats de produccion: los safeTensors no se pueden abrir en Transformers, LM Studio, Ollama ni llama.cpp; requieren el motor y el indice incluidos en el repo. El formato de factores y la rotacion de un canal complican la integracion con infraestructura estandar.
- Estado de verificacion: Astrara Studio solo se ha probado en Linux con CPU; los lanzadores de Windows y la ejecucion con CUDA estan pendientes de verificacion.
- Repositorio de reciente creacion (29 de diciembre de 2026) con 0 descargas y 1 like; no hay garantia de mantenimiento ni de comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aleanun89/Astrara-30B-A4B
- Guia de entrenamiento: https://huggingface.co/aleanun89/Astrara-30B-A4B/blob/main/ENTRENAMIENTO.md
- Resultados por lenguaje: https://huggingface.co/aleanun89/Astrara-30B-A4B/blob/main/resultados.json
- Sumas de la base: https://huggingface.co/aleanun89/Astrara-30B-A4B/blob/main/SHA256SUMS
- Astrara Studio 1.0 (ZIP, 208,5 MB): https://huggingface.co/aleanun89/Astrara-30B-A4B/resolve/main/Astrara-Studio-1.0.zip?download=true
- Guia de inicio: https://huggingface.co/aleanun89/Astrara-30B-A4B/blob/main/EMPIEZA-AQUI.md
- Licencia: https://huggingface.co/aleanun89/Astrara-30B-A4B/blob/main/LICENSE
