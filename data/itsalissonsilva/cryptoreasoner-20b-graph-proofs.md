# itsalissonsilva/CryptoReasoner-20B-Graph-Proofs

## Resumen

CryptoReasoner-20B-Graph-Proofs es un adaptador LoRA publicado por el usuario itsalissonsilva sobre el modelo base openai/gpt-oss-20b. No es un modelo completo, sino un conjunto de pesos PEFT (rank 32, solo en proyecciones de atención) entrenado para una tarea muy concreta: generar certificados de alcanzabilidad simbólica en grafos criptográficos sintéticos. El modelo recibe átomos conocidos inicialmente, hechos cifrados y un secreto objetivo, y devuelve un certificado JSON con la aserción de alcanzabilidad y la lista ordenada de índices de hechos que justifican la deducción.

La relevancia de este adaptador es metodológica más que de producto: demuestra que un ajuste fino ligero (el repositorio ocupa 0,1 GB) puede elevar la tasa de certificados válidos del 2,1% del modelo base al 51,0% en 96 casos retenidos, medido con un kernel verificador determinista independiente. La arquitectura subyacente es la del modelo base gpt-oss-20b, con una ventana de contexto y unos parámetros que dependen por completo de dicho modelo; el adaptador no modifica el vocabulario ni la longitud de contexto.

El proyecto está orientado a investigación y tiene un alcance deliberadamente acotado: las métricas solo son válidas para las reglas simbólicas del benchmark sintético utilizado, y el propio autor recomienda aceptar únicamente certificados que un verificador exacto marque como válidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre openai/gpt-oss-20b; LoRA solo en proyecciones de atencion, rank 32 original por proyeccion |
| Parametros totales | No disponible (depende del modelo base gpt-oss-20b; el adaptador ocupa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor evalua con base en BF16 y adaptador en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT; 192 tensores convertidos a FP32 verificados tras la carga) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre openai/gpt-oss-20b con la libreria PEFT. El adaptador aplica LoRA únicamente a las proyecciones de atención, con rank 32 por proyección. Los nombres de modulo de atención originales de Tinker se mapearon a los nombres de modulo de atención de Hugging Face para permitir la carga en el ecosistema transformers/PEFT. La revision base fijada es `6cee5e81ee83917806bbde320786a8fb61efebee`.

El entrenamiento utiliza el dataset sintetico `itsalissonsilva/crypto-protocol-traces-synthetic`, que contiene trazas de protocolos criptograficos con etiquetas deterministas. El adaptador aprende a producir certificados de alcanzabilidad (afirmacion sobre si un secreto es alcanzable y lista ordenada de indices de hechos que forman la cadena de deduccion). La evaluacion se realizo en una GPU NVIDIA A100-SXM4-80GB con inferencia del base en BF16 y pesos del adaptador en FP32. En la conversion se verificaron los 192 tensores FP32 tras la carga y se comprobo que cada hash de token de prompt coincidia con el fixture nativo. No se informa de datos sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de certificados de alcanzabilidad simbolica en forma JSON con los campos `secret_unreachable` y `steps` (lista ordenada de indices de hechos).
- Razonamiento multi-paso encadenado sobre hechos cifrados y claves conocidas (deduccion de cadena: `k1` revela `k2`, `k2` revela `secret`).
- Salida estructurada verificable de forma determinista por un kernel independiente (`crypto_compact_kernel.check`).
- Integracion con el ecosistema PEFT/transformers mediante la clase `ProofPolicy` del repositorio.
- Capacidad de generalizacion limitada a estructuras de grafo no vistas (21,9% de certificados validos en el split de estructuras no vistas).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion formal de cadenas de deduccion criptografica en entornos de investigacion: el modelo propone un certificado ordenado y un kernel determinista independiente lo valida, de modo que solo se aceptan pruebas comprobadas, lo que encaja en pipelines donde la correccion es el requisito prioritario.
- Analisis de protocolos simbologicos tipo Dolev-Yao en laboratorio: dado un conjunto de claves iniciales y hechos cifrados, el modelo genera la secuencia de revelaciones que conduce al secreto, acelerando la exploracion manual de trazas.
- Generacion de datos de entrenamiento etiquetados para otros modelos de razonamiento simbolico: la salida estructurada con indices de hechos permite filtrar automaticamente ejemplos correctos mediante el verificador y construir conjuntos de alta precision.
- Deteccion de secretos alcanzables en configuraciones de cifrado simplificadas: el campo `secret_unreachable` funciona como prediccion binaria que puede usarse como primera pasada en auditorias de modelos de amenaza sinteticos.
- Evaluacion comparativa de tecnicas de ajuste fino en tareas de razonamiento simbolico: el par base/adaptador con el mismo fixture congelado permite medir la ganancia de LoRA de forma reproducible (2,1% frente a 51,0%).
- Docencia e investigacion sobre razonamiento neurosimbolico: el ejemplo minimo incluido en la model card (dos hechos, una clave inicial) sirve para ilustrar como se combina un LM con un verificador determinista en un bucle de validacion.
- Integracion en pruebas de propiedad de sistemas de gestion de claves a escala reducida: el modelo puede proponer cadenas candidatas sobre grafos pequeños y el checker descarta las invalidas antes de aceptar cualquier conclusion.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la tasa de certificados validos evaluados con el kernel verificador incluido en el repositorio. Se comparan el adaptador y el modelo base sobre los mismos prompts congelados y los mismos ajustes de decodificacion.

| Split | Casos | Base | Adaptador |
|---|---:|---:|---:|
| Todos los casos (replay en Hugging Face) | 96 | 2,1% | 51,0% |
| Grafos mas profundos | 32 | 3,1% | 46,9% |
| Distribucion familiar | 32 | 3,1% | 84,4% |
| Estructuras de grafo no vistas | 32 | 0,0% | 21,9% |

| Evaluacion | Casos | Base | Adaptador |
|---|---:|---:|---:|
| Evaluacion nativa completa en Tinker | 768 | 4,9% | 55,7% |
| Subconjunto nativo de los 96 casos del replay | 96 | 3,1% | 53,1% |

La ganancia pareada en los 96 casos del replay en Hugging Face es de +49,0 puntos porcentuales, con un intervalo bootstrap por grupos del 95% de +35,4 a +61,5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor evalua sobre una NVIDIA A100-SXM4-80GB con el modelo base en BF16 y el adaptador en FP32. El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: A100-SXM4-80GB (configuracion usada en la evaluacion). Para el modelo base gpt-oss-20b se requiere una GPU con memoria suficiente para pesos en BF16 o cuantizados; no se facilitan cifras concretas en la informacion disponible.
- Ajuste en GPU de consumo: no disponible; el adaptador es ligero, pero el modelo base de 20B condiciona el requisito de memoria.
- Opciones de despliegue: la model card proporciona un flujo en Python con PEFT y transformers (`ProofPolicy`), requiriendo instalar `requirements.txt` y descargar los archivos Python del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados sobre el mismo benchmark sintetico ni con la misma tarea de generacion de certificados verificables. La unica comparacion disponible es frente al modelo base sin adaptador, resumida en la tabla siguiente.

| Modelo | Parametros | Contexto | Tasa de certificados validos (96 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openai/gpt-oss-20b (base) | no disponible | no disponible | 2,1% | no disponible | Hugging Face |
| CryptoReasoner-20B-Graph-Proofs (adaptador) | adaptador LoRA de 0,1 GB sobre base de 20B | heredado del base | 51,0% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las metricas (51,0% en 96 casos, 21,9% en estructuras no vistas) solo son validas para las reglas simbolicas del benchmark sintetico utilizado; no hay evidencia de transferencia a criptografia real.
- El rendimiento varia segun la familia de grafo y la profundidad; en estructuras no vistas cae al 21,9%, por lo que no es fiable como razonador general.
- Riesgo de alucinacion de pasos: casi la mitad de los certificados generados resultan invalidos, de modo que el modelo no debe usarse sin el verificador determinista (`crypto_compact_kernel.check`).
- La licencia del adaptador es Apache 2.0, pero la disponibilidad comercial del modelo base subyacente no aparece en la informacion proporcionada; conviene verificarla antes de un uso en produccion.
- No hay informacion sobre sesgos, idiomas soportados, contexto efectivo ni cuantizacion, por lo que estos aspectos no pueden evaluarse con los datos disponibles.
- El repositorio tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto de investigacion reciente y poco rodado.
- El autor recomienda fijar la revision del modelo base (`6cee5e81ee83917806bbde320786a8fb61efebee`) y aceptar solo certificados que el verificador marque como validos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/CryptoReasoner-20B-Graph-Proofs
- Dataset sintetico: https://huggingface.co/datasets/itsalissonsilva/crypto-protocol-traces-synthetic
- Revision del dataset: https://huggingface.co/datasets/itsalissonsilva/crypto-protocol-traces-synthetic/tree/f32dedb95a889ae8ff550eb61ca2e8a1bd9db5f9
- Jobs de evaluacion en Hugging Face: https://huggingface.co/jobs/itsalissonsilva/6aee41330e0338d1bb822d10
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
