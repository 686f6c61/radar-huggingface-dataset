# asterbraid/awkweave-0.5b

## Resumen

Awkweave 0.5B es un modelo especializado en la generación de programas `awk` a partir de descripciones en lenguaje natural, desarrollado por Asterbraid. Se trata de un ajuste fino (LoRA fusionado) del modelo base Qwen2.5-Coder-0.5B-Instruct de Alibaba, con 494 millones de parámetros y una ventana de contexto heredada del modelo base. Su propósito es convertir instrucciones en inglés en un único programa `awk` desnudo, sin comandos de shell, nombres de fichero, Markdown ni explicaciones, listo para ejecutarse sobre una entrada de texto.

El modelo resuelve un nicho muy concreto: la traducción de lenguaje natural a `awk` para procesamiento de texto en línea de comandos, con inferencia local y sin dependencias de API. Es relevante para pipelines de procesamiento de datos ligeros, scripts de administración de sistemas y entornos con recursos limitados, donde un modelo de 0.5B puede ejecutarse en CPU en menos de un segundo por generación en caliente.

La propuesta se apoya en una metodología de verificación por ejecución: cada programa de referencia del conjunto de entrenamiento fue validado ejecutándolo sobre dos entradas. El modelo se distribuye con pesos en safetensors y cuantizaciones GGUF (Q4_K_M y Q8_0), bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct; la model card no la explicita) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en safetensors (BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 1.9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esta base se aplicó un ajuste fino con LoRA de rango 32, alpha 64 y dropout 0.05, que posteriormente se fusionó en los pesos ordinarios de Transformers. El entrenamiento se realizó en una única época con decaimiento coseno, tasa de aprendizaje 5e-05, tamaño de lote efectivo 64 y longitud máxima de secuencia 1024, en precisión BF16 con checkpointing de gradientes, AdamW no fusionado y norma máxima de gradiente 0.5.

El conjunto de datos combina 40.000 filas realistas más 20.000 filas de replay, totalizando 60.000 filas de entrenamiento y 500 de validación, procedentes de los datasets `asterbraid/awkweave-data` y `asterbraid/awkweave-realistic-data`. Cada programa de referencia fue verificado por ejecución sobre dos entradas distintas. La puerta de publicación exigía al menos un 90% de validez y un 50% de corrección en el conjunto de desarrollo; la precisión sobre el conjunto congelado no se usó para la selección de checkpoint. El contrato de salida es estricto: un único programa `awk` desnudo, sin vallas de Markdown ni texto adicional.

## Capacidades

- Generación de texto a código: traduce instrucciones en inglés a programas `awk` POSIX de una sola entrada.
- Contrato de salida estricto: emite un programa `awk` desnudo, sin comando de shell, nombre de fichero, Markdown ni explicación.
- Procesamiento de campos y operaciones típicas de `awk`: suma acumulada, selección de columnas, separación por espacios, filtrado por campos.
- Soporte de CSV simple sin comas entrecomilladas.
- Ejecución verificada: el CLI incluye la opción `--run` para ejecutar el programa generado con una guarda de seguridad.
- Inferencia local y offline, sin clave de API ni conexión a servicios externos.
- Despliegue en CPU: mediana en caliente de 0.82 s por generación en un entorno de 8 CPU con Transformers 4.57.6.
- No es un chatbot general ni un asistente de shell; su alcance está limitado a la generación de `awk`.
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Procesamiento de logs en servidores: el modelo genera un programa `awk` que extrae campos concretos (por ejemplo, IP y código de estado) de un fichero de log, permitiendo filtrar y resumir sin escribir el script manualmente. Adecuado por su latencia subsegundo en CPU y su independencia de red.
- Scripts de administración de sistemas: un operador describe en inglés una transformación sobre la salida de un comando y obtiene un `awk` listo para encadenar en un pipeline de shell, con la opción `--run` para validarlo antes de integrarlo.
- Sumarización y agregación de datos tabulares ligeros: instrucciones como sumar una columna o calcular medias por grupo se traducen a programas `awk` de una línea, útiles en entornos donde no se dispone de pandas ni de un intérprete de Python.
- Extracción de campos en CSV simple: el modelo genera programas que seleccionan y reordenan columnas de ficheros CSV sin comas entrecomilladas, apropiado para informes rápidos y tareas de ETL de baja complejidad.
- Automatización en pipelines de CI/CD: el CLI permite invocar el modelo desde scripts de integración para generar y verificar transformaciones de texto sobre artefactos de build, con la guarda de seguridad integrada.
- Docencia y formación en línea de comandos: el modelo sirve como herramienta didáctica que muestra el programa `awk` equivalente a una descripción en lenguaje natural, con salida limpia y ejecutable.
- Procesamiento en dispositivos con recursos limitados: al caber en cuantización Q4_K_M y ejecutarse en CPU, puede desplegarse en entornos sin GPU para tareas de transformación de texto puntuales.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Valid" significa que el programa se ejecuta sobre la entrada primaria; "Correct" exige igualdad exacta de salida en la entrada primaria y la secundaria. Solo se eliminan los tokens especiales finales.

| Modelo | Test valid | Test correct | Dev valid | Dev correct | Frozen valid | Frozen correct |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-0.5B base | 0.0% (0/3000) | 0.0% (0/3000) | 0.0% (0/33) | 0.0% (0/33) | 0.0% (0/37) | 0.0% (0/37) |
| Awkweave 0.5B | 100.0% (3000/3000) | 100.0% (3000/3000) | 100.0% (33/33) | 84.8% (28/33) | 83.8% (31/37) | 16.2% (6/37) |
| Awkweave 1.5B | 100.0% (3000/3000) | 100.0% (3000/3000) | 97.0% (32/33) | 78.8% (26/33) | 94.6% (35/37) | 29.7% (11/37) |

El conjunto Test contiene 3.000 filas generadas por gramática y mide solo comportamiento en distribución. Dev contiene 33 tareas redactadas por el autor usadas para guiar la expansión realista. Frozen contiene 37 tareas redactadas por separado, excluidas del entrenamiento y de la selección de checkpoint. El modelo base fallaba sistemáticamente porque envolvía cada predicción en Markdown y solía emitir un comando de shell en lugar de un programa desnudo.

Velocidad medida en un mismo entorno de 8 CPU con Transformers 4.57.6: mediana en caliente de 0.82 s para el 0.5B y 2.05 s para el 1.5B (unas 2,5 veces más rápido). La primera generación en frío tarda 4,55 s y 7,45 s respectivamente, incluyendo la inicialización del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en BF16 ocupan aproximadamente 1 GB; la cuantización Q8_0 ronda 0,5 GB y Q4_K_M alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para pesos completos; tarjetas como RTX 3060, RTX 4060 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m awkweave-0.5b.Q8_0.gguf`), Ollama (`ollama create awkweave-0.5b -f Modelfile`), y text-generation-inference según los tags del repositorio.
- Latencia y throughput: mediana en caliente de 0,82 s por generación en 8 CPU; primera generación en frío de 4,55 s incluyendo inicialización. La cuantización Q4_K_M superó una prueba real de generación con `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awkweave 0.5B | 494M | no disponible | 100% valid / 100% correct en Test; 83,8% valid / 16,2% correct en Frozen | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Awkweave 1.5B | no disponible | no disponible | 100% valid / 100% correct en Test; 94,6% valid / 29,7% correct en Frozen | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494M | no disponible | 0% valid / 0% correct en Test, Dev y Frozen | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos reportados en la model card. El modelo base no está especializado en `awk` y falla por formato de salida (Markdown y comandos de shell). El 1.5B es aproximadamente 2,5 veces más lento en CPU pero sustancialmente mejor en el conjunto Frozen (29,7% frente a 16,2% de corrección), por lo que el 0.5B no debe considerarse universalmente más preciso.

## Limitaciones y advertencias

- Solo inglés: no soporta instrucciones en otros idiomas.
- Alcance restringido a `awk` POSIX de una sola entrada; no admite uniones de múltiples ficheros ni pipelines externos.
- CSV simple sin comas entrecomilladas; los casos con comillas pueden fallar.
- No es un chatbot general ni un asistente de shell; las peticiones complejas o fuera de alcance pueden fallar.
- Sensibilidad a la formulación: la salida puede variar según cómo se redacte la petición; se recomienda indicar posiciones de campo y operaciones explícitas.
- El conjunto Frozen es pequeño (37 tareas) y no establece fiabilidad amplia; la corrección en Frozen es baja (16,2%).
- Riesgo de alucinación en programas que se ejecutan pero producen salida incorrecta; el modelo puede generar código válido sintácticamente pero semánticamente erróneo.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 para pesos y código, permisiva para uso comercial; los datos de entrenamiento son CC-BY-4.0 y requieren atribución a Asterbraid al redistribuirlos.
- Para producción se recomienda validar los programas generados con la guarda de seguridad incluida (`--run`) antes de ejecutarlos sobre datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-0.5b
- Modelo mayor (1.5B): https://huggingface.co/asterbraid/awkweave-1.5b
- Dataset original: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansión realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/awkweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
