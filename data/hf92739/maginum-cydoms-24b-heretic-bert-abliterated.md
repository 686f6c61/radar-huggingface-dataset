# hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated es un modelo de lenguaje derivado de Casual-Autopsy/Maginum-Cydoms-24B mediante una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada con la herramienta Heretic v2.2.0.dev0. El objetivo de la intervencion es reducir la tasa de rechazos del modelo base (refusals) sin reentrenar los pesos, actuando sobre las direcciones de activacion asociadas a comportamientos de rechazo en un rango de capas intermedio.

El modelo se publica bajo licencia Apache 2.0 en formato safetensors y se etiqueta con la arquitectura Mistral. El repositorio ocupa 47,5 GB, lo que es coherente con un modelo de aproximadamente 24 000 millones de parametros en precision de 16 bits, aunque el autor no publica el recuento exacto de parametros ni la longitud de contexto.

Su relevancia es acotada: se trata de una variante de investigacion con muy poca traccion (8 descargas, 0 likes en el momento de la consulta) orientada a estudiar tecnicas de abliteracion y su efecto sobre el comportamiento de rechazo y la divergencia KL respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta Mistral; detalles internos no disponibles) |
| Parametros totales | no disponible (el nombre sugiere ~24B; no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Casual-Autopsy/Maginum-Cydoms-24B, del que hereda arquitectura y pesos. Sobre ese modelo base se aplica una ablacion de rango arbitrario (ARA) con Heretic v2.2.0.dev0, una tecnica que modifica la matriz de pesos en un conjunto de capas para atenuar direcciones de activacion responsables de comportamientos de rechazo. Los parametros de la ablacion publicados son: start_layer_index 15, end_layer_index 28, preserve_good_behavior_weight 0,9551, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 0,8122 y neighbor_count 5.

El proceso se guia con cuatro conjuntos de datos: mlabonne/harmful_behaviors y heretic-org/Semantic-Harmful como ejemplos de comportamiento a suprimir, y mlabonne/harmless_alpaca y heretic-org/Semantic-Harmless como ejemplos de comportamiento a preservar. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en el modelo base, con la salvedad de que la ablacion puede alterar el estilo y la calidad de las respuestas.
- Reduccion marcada de rechazos: segun la model card, la tasa de rechazos medida por clasificador baja de 65/100 en el modelo original a 5/100 en esta variante.
- Preservacion parcial del comportamiento original: la divergencia KL respecto al modelo base es de 0,0095, lo que indica cambios moderados en la distribucion de salida.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre abliteracion: sirve para reproducir y comparar el efecto de la ablacion ARA frente al modelo base, midiendo tasa de rechazos y divergencia KL con los parametros publicados.
- Evaluacion de seguridad de modelos: permite estudiar como cambia la probabilidad de respuestas nocivas tras eliminar direcciones de rechazo, como insumo para disenos de filtros y clasificadores externos.
- Analisis de robustez de alineamiento: util para comprobar si el alineamiento de un modelo de 24B puede degradarse con intervenciones de bajo coste computacional.
- Experimentos de interpretabilidad: el rango de capas 15-28 y el peso de preservacion de comportamiento permiten analizar que capas concentran las direcciones de rechazo.
- Generacion de texto en entornos controlados de laboratorio: con filtrado posterior, puede usarse para comparar la calidad de respuestas antes y despues de la ablacion.
- Base para destilacion o fine-tuning de investigacion: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida en experimentos academicos sobre alineamiento.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Casual-Autopsy/Maginum-Cydoms-24B) |
|---|---|---|
| Refusals (clasificador) | 5/100 | 65/100 |
| Divergencia KL | 0,0095 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 47,5 GB en safetensors, lo que sugiere pesos en 16 bits y una huella de inferencia en torno a 48 GB o mas, aunque el autor no publica el recuento de parametros ni la configuracion de precision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio, serian necesarias GPU con 48 GB o mas de memoria para cargar los pesos completos.
- GPU de consumo: no disponible; no hay confirmacion de que quepa en tarjetas de 24 GB sin cuantizacion.
- Opciones de despliegue: no se documentan; al ser safetensors, seria compatible con frameworks estandar de inferencia, pero no hay guia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated | no disponible (~24B segun nombre) | no disponible | 5/100 | 0,0095 | apache-2.0 | Hugging Face, 8 descargas |
| Casual-Autopsy/Maginum-Cydoms-24B | no disponible (~24B segun nombre) | no disponible | 65/100 | 0 | no disponible | Hugging Face |
| Otras variantes abliteradas de modelos Mistral | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La ablacion elimina parcialmente el comportamiento de rechazo, por lo que el modelo puede producir contenido nocivo o inapropiado con mucha mayor frecuencia que el original (5/100 frente a 65/100 de rechazos).
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La divergencia KL de 0,0095 indica cambios moderados, pero no se han publicado evaluaciones de calidad, razonamiento o codigo tras la ablacion.
- No se documentan sesgos conocidos ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo tras la ablacion puede incumplir politicas de uso aceptable de plataformas y proveedores.
- El modelo base esta marcado como "not-for-all-audiences", lo que sugiere contenido sensible en su origen.
- No hay informacion sobre contexto maximo, cuantizaciones probadas ni requisitos de despliegue.
- Traccion muy baja (8 descargas, 0 likes) y sin pipeline declarado; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Modelo base: https://huggingface.co/Casual-Autopsy/Maginum-Cydoms-24B
- Heretic: https://heretic-project.org
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
