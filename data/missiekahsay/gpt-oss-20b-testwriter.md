# missiekahsay/gpt-oss-20b-testwriter

## Resumen

gpt-oss-20b-testwriter es un ajuste fino de openai/gpt-oss-20b orientado a una tarea muy concreta: generar baterias de tests unitarios en Python que detecten bugs. Dado el nombre y la firma de una funcion junto con su contrato descrito en lenguaje natural, el modelo produce como maximo 8 casos de prueba en formato JSON. Lo desarrolla el usuario missiekahsay para la White Circle Halo Competition (pista ft-gpt-oss) y lo entrena con la herramienta Halo 1.3.0.

El modelo parte de los pesos BF16 de gpt-oss-20b (20.914.757.184 parametros, unos 20,9 mil millones) y aplica un ajuste en dos etapas: primero SFT sobre respuestas propias que obtuvieron puntuacion perfecta y despues GRPO offline sobre grupos de respuestas autogeneradas recompensadas por su puntuacion estricta. El resultado es un checkpoint especializado, no un modelo generalista: conserva la arquitectura y la ventana de contexto del modelo base, pero su comportamiento esta optimizado para la generacion de tests.

Es relevante ahora porque demuestra un patron de especializacion barato y reproducible sobre un modelo abierto con licencia Apache-2.0, usando LoRA r64 con fusion a BF16 y entrenamiento en una sola GPU B200. Para equipos que evaluan modelos pequenos y abiertos en tareas de verificacion de codigo, sirve como referencia de hasta donde llega el ajuste fino con RL sobre un modelo de 20B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt-oss (transformer, modelo base openai/gpt-oss-20b); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16; el modelo base admite cuantizaciones de la comunidad, no confirmadas aqui) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/gpt-oss-20b, un transformer de unos 20,9 mil millones de parametros. La model card no detalla la composicion interna (atencion, posible mezcla de expertos, atencion lineal u otras innovaciones), por lo que esos extremos quedan como no disponibles. El checkpoint distribuido esta en BF16 y se sirve con transformers o con vLLM usando la plantilla de chat propia de gpt-oss.

El entrenamiento se hizo en dos etapas sobre una sola GPU B200, con LoRA de rango 64 y alpha 128, fusionando el adaptador en un checkpoint BF16 despues de cada etapa y con semilla 42. La etapa 1 es SFT desde unsloth/gpt-oss-20b-BF16 (los pesos BF16 de openai/gpt-oss-20b) sobre las propias respuestas del modelo que alcanzaron puntuacion 1.0 en la tarea. La etapa 2 es GRPO offline sobre grupos de respuestas autogeneradas, recompensadas por su puntuacion estricta. El checkpoint publicado es el ultimo guardado de la etapa 2. Las recetas y el comando de entrenamiento estan en la carpeta `testwriter/` del codigo de la submission.

## Capacidades

- Generacion de tests unitarios en Python: a partir de la firma de una funcion y su contrato en palabras, produce hasta 8 casos de prueba en JSON.
- Razonamiento sobre especificaciones: interpreta el contrato descrito en lenguaje natural para derivar casos validos.
- Discriminacion de implementaciones correctas frente a defectuosas: la calidad se mide por si cada caso es correcto para toda implementacion correcta y por si la bateria distingue las implementaciones con bugs.
- Salida estructurada: el formato de respuesta es JSON, lo que facilita su consumo programatico.
- Herencia del modelo base: al ser un ajuste de gpt-oss-20b, conserva las capacidades generales del base (generacion de texto, codigo, etiquetas think, tool calling), aunque la model card no las documenta de forma explicita para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento: se sirve con esfuerzo de razonamiento medio segun la model card.

## Casos de uso

- Generacion automatica de tests en pipelines de CI: el modelo recibe la firma y el contrato de cada funcion y devuelve un JSON con hasta 8 casos, que se pueden volcar a pytest y ejecutar en cada pull request para detectar regresiones.
- Evaluacion de candidatos en competiciones de codigo: dada una implementacion propuesta, la bateria generada permite comprobar si cumple el contrato y separar soluciones correctas de las defectuosas, util en entornos tipo benchmark.
- Aumento de cobertura en bases de codigo legacy: para funciones sin tests, se describe su contrato y el modelo propone casos que cubren entradas limite y caminos alternativos.
- Docencia y revision de ejercicios: el modelo genera casos de prueba a partir del enunciado de un problema, lo que permite corregir automaticamente las entregas de alumnos.
- Verificacion de contratos en APIs internas: a partir de la firma y la descripcion de una funcion de servicio, se generan casos que validan el comportamiento esperado antes de desplegar.
- Aprendizaje por refuerzo con recompensa verificable: el modelo sirve como generador de tests en bucles de entrenamiento donde la recompensa depende de la calidad de la bateria, tal como se uso en su propia etapa GRPO.
- Prototipado rapido de suites de prueba: en una sola pasada y con salida JSON, se obtiene un borrador de suite que el ingeniero revisa y amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la metrica de la competicion (puntuacion estricta de la bateria de tests) sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (20,9B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 48 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: unos 21 GB de pesos; con 4 bits, unos 11 GB, aunque estas cuantizaciones no estan confirmadas para este checkpoint.
- GPU recomendadas: B200 (usada en entrenamiento), H100, A100 de 80 GB o A100 de 40 GB en BF16 con margen ajustado.
- GPU de consumo: en BF16 no cabe en tarjetas de 24 GB; con cuantizacion agresiva podria caber en una RTX 4090 o RTX 3090, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: vLLM con la plantilla de chat de gpt-oss (recomendado por el autor), transformers con la libreria indicada; llama.cpp u Ollama no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-testwriter | 20,9B | no disponible | Tests unitarios en Python | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b | 20,9B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| missiekahsay/gpt-oss-20b-testwriter-sft | 20,9B | no disponible | Tests unitarios (etapa SFT) | Apache-2.0 | Hugging Face |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es la especializacion en generacion de tests y el entrenamiento con GRPO; frente al checkpoint SFT, la etapa GRPO anade optimizacion por recompensa.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta pensado para generar tests en Python a partir de firmas y contratos; su rendimiento en otras tareas no esta documentado y puede haberse degradado respecto al base.
- Salida limitada: como maximo 8 casos de prueba por peticion, lo que puede ser insuficiente para funciones con muchos caminos.
- Riesgo de alucinacion: puede generar casos que no respeten el contrato o que asuman comportamientos no especificados; se recomienda revision humana o validacion automatica.
- Sesgos: no se documentan sesgos conocidos, pero al heredar el modelo base puede reproducir los sesgos de sus datos de entrenamiento.
- Idiomas: no se especifican idiomas soportados; la tarea esta descrita en ingles y el codigo es Python.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openai/gpt-oss-20b.
- Madurez: el repositorio tiene 2 descargas y 0 likes, y se creo en diciembre de 2026; no hay evidencia de uso en produccion.
- Dependencia de la plantilla de chat: el autor indica que se sirva con la plantilla de gpt-oss y esfuerzo de razonamiento medio; usar otra configuracion puede alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter
- Checkpoint SFT: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/missiekahsay/testwriter-train
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos BF16 del base usados en SFT: https://huggingface.co/unsloth/gpt-oss-20b-BF16
