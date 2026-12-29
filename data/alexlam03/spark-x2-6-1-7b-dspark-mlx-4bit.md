# alexLam03/Spark-X2.6-1.7B-DSpark-MLX-4bit

## Resumen

Spark-X2.6-1.7B-DSpark-MLX-4bit es una conversion no oficial a formato MLX 4-bit del modelo borrador (draft model) DSpark de XHToken, pensado para acelerar la inferencia del modelo objetivo Spark-X2.6-1.7B mediante decodificacion especulativa. No es un modelo autonomo: propone hasta 7 tokens en una pasada y el modelo objetivo los verifica en bloque, descartando las predicciones erroneas. El resultado es un cambio en la velocidad de generacion, no en la identidad del modelo que produce la respuesta.

La conversion la firma alexLam03, pesa aproximadamente 194 MB en el repositorio (0,2 GB) y esta cuantizada a 4 bits con grupo de 64, dejando normas y la cabeza de confianza en BF16. Una peculiaridad importante es que no incluye embeddings de tokens: se toman del modelo objetivo, y el `config.json` se ha generado a partir del config de Spark-X2.6-4B-DSpark ajustado con los tamanos y capas objetivo del fichero GGUF de 1.7B. Segun el autor, no se ha probado con otros runtimes MLX distintos de la aplicacion Swift nativa sobre mlx-swift-lm.

Su relevancia actual es practica: permite probar decodificacion especulativa 4-bit en Apple Silicon (M4 Pro, 24 GB) con un coste de memoria muy bajo (194 MB), aunque las ganancias medidas son muy dependientes del tipo de texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (borrador de decodificacion especulativa con cabeza Markov, layout heredado de Spark-X2.6-4B-DSpark) |
| Parametros totales | no disponible (el ID indica 1.7B, pero corresponde al modelo objetivo, no al borrador; el recuento de parametros aparece como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (group size 64, redondeo afin estandar, sin calibracion); normas y cabeza de confianza en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador asociado a un mecanismo de decodificacion especulativa denominado DSpark. El borrador genera hasta 7 tokens candidatos por pasada y el modelo objetivo (Spark-X2.6-1.7B, de 1,7B parametros) los valida simultaneamente. El runtime debe implementar DSpark y leer los estados ocultos de las capas objetivo listadas en `target_layer_ids`, por lo que la integracion no es generica: requiere un port que soporte esta API en particular.

Los datos de entrenamiento, el numero de tokens consumidos, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. La ficha reporta unicamente el proceso de conversion: se parte de la revision `1f133422b9c6ddc1198863a9fc5a2fbe46140da8` del GGUF BF16 de XHToken, se renombran los tensores al layout de Spark-X2.6-4B-DSpark y se cuantizan capas lineales y la cabeza Markov. No se incluyen embeddings de tokens ni scripts de uso en Python, y el port Swift del borrador no forma parte del repositorio.

## Capacidades

- Generacion de texto como modelo borrador en pipelines de decodificacion especulativa (no como modelo autonomo).
- Proposicion de hasta 7 tokens por pasada para verificacion en bloque por el modelo objetivo Spark-X2.6-1.7B.
- Codificacion cuantizada 4-bit compatible con el runtime MLX de Apple Silicon.
- Integracion con el layout de Spark-X2.6-4B-DSpark y lectura de estados ocultos de las capas objetivo (`target_layer_ids`).
- No es un modelo para tool calling, agentes, vision, audio ni razonamiento multi-paso por si mismo: esas capacidades dependen del modelo objetivo.
- Idiomas soportados: no disponible (heredados en la practica del modelo objetivo, sin documentacion al respecto).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Spark-X2.6-1.7B en un Mac con M4 Pro (24 GB) usando mlx-swift-lm y este borrador de 194 MB para decodificacion especulativa, con el runtime encargado de desactivar el borrador cuando la tasa de aceptacion baja.
- Generacion de codigo exploratoria en entorno Swift: el autor reporta factor x1.0 en codigo, por lo que el caso de uso realista es mantenerlo activado sin ganancia cuando el texto es predecible y dejarlo inactivo cuando no lo es.
- Prototipado de runtimes MLX para decodificacion especulativa: usar los ficheros como referencia para implementar la lectura de estados ocultos y la validacion de tokens candidatos en un runtime propio.
- Pruebas de calidad de cuantizacion 4-bit sin calibracion: evaluar el impacto del redondeo afin en la tasa de aceptacion del borrador frente al GGUF BF16 original.
- Investigacion sobre politicas de longitud de borrador: partir de un draft model pequeño y medir el efecto de variar el numero de tokens propuestos (hasta 7) sobre el throughput.
- Evaluacion de dependencia del tipo de texto: comparar rendimiento en matematicas, codigo y texto libre en un banco de pruebas propio, dado que la documentacion reporta comportamientos muy distintos (x1.45, x1.0 y x0.8).

## Benchmarks y rendimiento

Velocidad relativa al modelo objetivo sin borrador, medida sobre Apple M4 Pro con 24 GB, en una aplicacion Swift nativa sobre mlx-swift-lm, con modo thinking desactivado:

| Tarea | Velocidad relativa |
|---|---:|
| Matematicas | x1.45 |
| Codigo | x1.0 |
| Texto libre | x0.8 |

El propio autor advierte de que estas cifras son aproximadas: tres prompts por columna y otra carga compartiendo GPU. El texto predecible es el que mas se beneficia; en texto libre no hay ganancia y puede haber penalizacion, por lo que la longitud de borrador se elige automaticamente hasta desactivar el borrador por completo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Memoria: 194 MB de pesos en 4-bit, mas el estado del runtime y las estructuras auxiliares; los embeddings se toman del modelo objetivo, por lo que no se duplican.
- Hardware de referencia: Apple M4 Pro con 24 GB, sobre mlx-swift-lm en aplicacion Swift nativa.
- GPU CUDA (A100, H100, RTX 4090) u otras: no aplica ni hay datos, el formato es MLX y no esta probado con otros runtimes.
- Despliegue: MLX (via mlx-swift-lm) con soporte DSpark; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput absolutos: no disponibles; solo se reportan los factores relativos frente al modelo objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexLam03/Spark-X2.6-1.7B-DSpark-MLX-4bit | Borrador DSpark (conversion no oficial) | safetensors MLX 4-bit | 0,2 GB en repo | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| XHToken/Spark-X2.6-1.7B-DSpark-GGUF | Borrador DSpark original | GGUF BF16 (origen de la conversion) | no disponible | Apache 2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B-DSpark | Borrador DSpark (otro tamano, mismo layout) | no disponible | no disponible | no disponible | Hugging Face |
| Spark-X2.6-1.7B | Modelo objetivo, no borrador | no disponible | 1,7B parametros (segun nombre) | no disponible | Hugging Face |

No se dispone de cifras de rendimiento comparativas entre estas variantes en la informacion provided.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido emparejado con Spark-X2.6-1.7B y con un runtime que implemente DSpark y lea los estados ocultos de `target_layer_ids`.
- Conversion no oficial y no respaldada por XHToken; el `config.json` no es un fichero oficial y deriva del config de Spark-X2.6-4B-DSpark con ajustes del GGUF de 1.7B.
- No incluye embeddings de tokens: si el runtime los espera en el paquete, fallara o habra que tomarlos del objetivo.
- Cuantizacion 4-bit sin calibracion: el redondeo afin sobre capas lineales y cabeza Markov puede degradar la tasa de aceptacion frente al BF16 original, dato no medido en la ficha.
- Sin scripts de uso en Python y sin port Swift incluido: el usuario debe aportar la integracion completa.
- Las ganancias de velocidad son inestables y llegan a ser negativas en texto libre (x0.8); la longitud de borrador debe gestionarse dinamicamente.
- Sin datos sobre sesgos, alucinacion, contextos maximos ni idiomas: el borrador solo propone tokens y su calidad queda supeditada al modelo objetivo.
- Licencia Apache 2.0 igual que el original, sin restricciones comerciales conocidas, pero la conversion no esta avalada por el autor original.
- Repositorio sin traccion (0 descargas, 0 likes) y creado y actualizado el 29 de diciembre de 2026: ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-DSpark-MLX-4bit
- Modelo base (GGUF): https://huggingface.co/XHToken/Spark-X2.6-1.7B-DSpark-GGUF
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Referencia de layout (Spark-X2.6-4B-DSpark): https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark
- Runtime citado (mlx-swift-lm): https://github.com/ml-explore/mlx-swift-lm
