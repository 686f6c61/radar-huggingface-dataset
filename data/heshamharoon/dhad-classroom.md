# HeshamHaroon/dhad-classroom

## Resumen

Dhad Classroom (ضاد للتعلّم) es un modelo de lenguaje decoder-only de 246.240 parametros desarrollado por HeshamHaroon dentro del proyecto Malakah, orientado a la ensenanza practica del modelado de lenguaje en arabe. No es un modelo destinado a produccion: su proposito es servir como material didactico para inspeccionar tokenizacion, mascaras de prompt y puntos de parada de generacion en un entrenamiento reproducible en CPU.

El checkpoint se inicializa de forma independiente respecto a la familia Dhad 90M y dispone de su propio tokenizador byte-level BPE de 512 entradas. La arquitectura sigue el estilo Llama con dos bloques decoder, anchura 96, seis cabezas de consulta y dos cabezas clave/valor, con embeddings de entrada y salida compartidos. El contexto maximo combinado de prompt y respuesta es de 256 tokens.

Su relevancia es exclusivamente educativa: permite entrenar desde cero en 100 actualizaciones sobre CPU y observar como un modelo minusculo falla en tareas de razonamiento simple, lo que resulta util para entender los limites del preentrenamiento y del ajuste supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (2 bloques, anchura 96, 6 cabezas Q, 2 cabezas KV, embeddings compartidos) |
| Parametros totales | 246.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (prompt + respuesta combinados) |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de dos bloques con atencion de multiples cabezas y atencion agrupada (GQA) con seis cabezas de consulta y dos de clave/valor. La anchura oculta es de 96 y los embeddings de entrada y salida estan compartidos. Los pesos se almacenan en FP32 y el tokenizador es un byte-level BPE de 512 entradas entrenado especificamente para arabe.

El procedimiento de entrenamiento documentado consta de tres fases: ajuste del tokenizador BPE de 512 entradas, preentrenamiento durante 60 actualizaciones sobre un corpus de 40 lineas de historia en arabe, y ajuste supervisado durante 40 actualizaciones sobre 160 muestras extraidas con reemplazo de un conjunto de 2.560 ejemplos sinteticos. En la fase de ajuste solo contribuyen a la perdida la respuesta y el token de fin. El repositorio incluye un archivo `run.json` con la semilla 731, hashes de entrada y perdidas de entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en arabe a nivel de continuacion de secuencias muy cortas.
- Inspeccion de IDs de token, mascara de prompt y punto de parada de generacion como fines didacticos.
- Ejecucion de inferencia en CPU con PyTorch y Transformers.
- Reproduccion completa del entrenamiento en CPU (100 actualizaciones).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al arabe; no se documentan otros idiomas.
- En las dos pruebas de una palabra documentadas por el autor, el modelo obtuvo 0 de 256, con respuestas vacias, palabras repetidas y fragmentos como comportamiento esperado.

## Casos de uso

- Docencia de tokenizacion en arabe: el modelo permite mostrar como un BPE de 512 entradas segmenta palabras arabes y digitos individuales, comparando el resultado con tokenizadores de modelos mayores.
- Practica de preentrenamiento desde cero: con 60 actualizaciones sobre 40 lineas de corpus, sirve para ilustrar el efecto del numero de pasos y del tamano del dataset en la calidad de las continuaciones.
- Estudio del ajuste supervisado: comparar el modelo ajustado con una copia entrenada con `--sft-steps 0` permite observar el impacto del SFT en las respuestas generadas.
- Analisis de fallos de razonamiento: el conjunto de ocho preguntas derivadas de un mismo escenario (intercambio de deportes y de personas) sirve para medir la sensibilidad del modelo a permutaciones de atributos.
- Demostracion de inferencia en CPU: el checkpoint se ejecuta en un portatil sin GPU, lo que facilita talleres y clases practicas sin infraestructura especializada.
- Reproducibilidad de experimentos: el archivo `run.json` con semilla, hashes y perdidas permite auditar y replicar el entrenamiento en un entorno docente.
- Evaluacion de pipelines de generacion: sirve para probar integraciones de Transformers, plantillas de chat y manejo de `eos_token_id`/`pad_token_id` en un modelo de juguete antes de pasar a modelos reales.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Pruebas de una palabra (dos casos) | 0 / 256 | Respuestas vacias, palabras repetidas y fragmentos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor documenta explicitamente que el modelo falla ambas pruebas de una palabra y que su comportamiento errático es esperado por su naturaleza didactica.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB en FP32 (246.240 parametros x 4 bytes ≈ 1 MB), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con PyTorch 2.5 o superior.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con un consumo despreciable.
- Opciones de despliegue: Transformers con PyTorch; compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 246.240 parametros en CPU, la generacion de 16 tokens es practicamente instantanea.
- Requisitos de software: Python 3.10+, torch >=2.5 <3, transformers >=4.57 <6, jinja2 >=3.1 <4, safetensors >=0.5 <1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeshamHaroon/dhad-classroom | 246.240 | 256 tokens | Ensenanza de modelado de lenguaje en arabe | Apache 2.0 | Hugging Face |
| HeshamHaroon/dhad-90m-base | ~90M (segun nombre) | no disponible | Preentrenamiento base en arabe | no disponible en la informacion | Hugging Face |
| HeshamHaroon/dhad-90m-chat | ~90M (segun nombre) | no disponible | Respuesta a prompts tras SFT | no disponible en la informacion | Hugging Face |
| HeshamHaroon/dhad-90m-align | ~90M (segun nombre) | no disponible | Respuesta a preguntas de un atributo con perdida de atencion | no disponible en la informacion | Hugging Face |

Los tres modelos de 90M pertenecen a la misma familia Malakah y se comparan con Dhad Classroom en las notas de experimentos del repositorio. No se dispone de datos de benchmarks publicados para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que las respuestas deben tratarse como observaciones sobre el entrenamiento y nunca como consejo factual.
- El modelo obtuvo 0 de 256 en las dos pruebas de una palabra documentadas; produce respuestas vacias, palabras repetidas y fragmentos.
- La ventana de contexto de 256 tokens (prompt + respuesta) es muy reducida y limita cualquier tarea conversacional real.
- Solo soporta arabe; no hay capacidades multilingues documentadas.
- No dispone de tool calling, agentes, vision, audio ni modo de pensamiento.
- Aunque la licencia es Apache 2.0, el aviso del proyecto cubre por separado el codigo original y los ejemplos educativos; conviene revisar el archivo NOTICE antes de reutilizar componentes.
- No es adecuado para uso en produccion ni para aplicaciones que requieran precision factual.
- El modelo se inicializa de forma independiente respecto a la familia Dhad 90M, por lo que no hereda sus capacidades.
- El conjunto de datos de evaluacion (`malakah-swap-test`) es sintetico y de alcance limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeshamHaroon/dhad-classroom
- Repositorio GitHub del proyecto Malakah: https://github.com/h9-tec/malakah
- Guia de modelos: https://github.com/h9-tec/malakah/blob/main/docs/models.md
- Datos y derechos: https://github.com/h9-tec/malakah/blob/main/docs/data.md
- Notas de experimentos: https://github.com/h9-tec/malakah/blob/main/docs/experiments.md
- Tutorial de construccion en CPU: https://github.com/h9-tec/malakah/blob/main/docs/build.md
- Corpus de ejemplo: https://github.com/h9-tec/malakah/blob/main/examples/corpus.txt
- Conjunto de datos de entrenamiento: https://github.com/h9-tec/malakah/blob/main/data/train.jsonl
- Aviso del proyecto: https://github.com/h9-tec/malakah/blob/main/NOTICE
- Dataset de evaluacion: https://huggingface.co/datasets/HeshamHaroon/malakah-swap-test
- Coleccion Malakah Dhad 90M: https://huggingface.co/collections/HeshamHaroon/malakah-dhad-90m-6b2a6ada5e9fcb5fd8b2b1ce
- Modelo relacionado dhad-90m-base: https://huggingface.co/HeshamHaroon/dhad-90m-base
- Modelo relacionado dhad-90m-chat: https://huggingface.co/HeshamHaroon/dhad-90m-chat
- Modelo relacionado dhad-90m-ce: https://huggingface.co/HeshamHaroon/dhad-90m-ce
- Modelo relacionado dhad-90m-align: https://huggingface.co/HeshamHaroon/dhad-90m-align
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
