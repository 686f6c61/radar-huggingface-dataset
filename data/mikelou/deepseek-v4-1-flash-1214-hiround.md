# mikelou/DeepSeek-V4.1-Flash-1214-HiRound

## Resumen
DeepSeek-V4.1-Flash-1214-HiRound es una cuantizacion especializada del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario mikelou. Su objetivo es permitir la inferencia de un modelo de gran tamano (173,5 GB en el repositorio) en un PC con una sola GPU, combinando VRAM, RAM y SSD mediante un formato de particionado en tres niveles de precision por experto.

La innovacion principal es que los bits de los expertos se reorganizan en tres partes: usar solo la parte 1 ofrece 2,25 bits por peso, las partes 1 y 2 ofrecen 3,25 bits, y las tres juntas reconstruyen exactamente los pesos originales sin perdida. Incluye tambien el drafter DSpark para decodificacion especulativa.

El modelo es relevante para despliegues on-device de modelos MoE de gran escala, pero con una advertencia critica: el programa que interpreta estos archivos, `pes`, no es publico todavia, y ni llama.cpp, ni vLLM, ni Transformers pueden leerlos. Ademas, la subida aun estaba en curso en el momento de la publicacion, por lo que faltan algunos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas, 384 expertos por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Particionado propio en 3 partes por experto: 2,25 bits/peso (parte 1), 3,25 bits/peso (partes 1+2), lossless con partes 1+2+3 |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | MIT |
| Formato de pesos | `core.safetensors` + `parts/L00.bin` a `parts/L39.bin` + `parts/drafter.npy` (formato propio no compatible con llama.cpp, vLLM ni Transformers) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura MoE con 40 capas y 384 expertos por capa. La variante HiRound no es un modelo reentrenado: todos los pesos originales conservan su valor y no se ha realizado entrenamiento adicional. El cambio consiste en reordenar los bits de los expertos para que la parte 1 funcione de forma autonoma como una version mas gruesa del modelo, mientras que las tres partes juntas reconstruyen los pesos liberados por DeepSeek de forma exacta.

La unica modificacion numerica es la omision del signo menos en los ceros, sin efecto sobre el resultado. Se excluye la parte del modelo dedicada a imagenes. Adicionalmente se incluye DSpark, un drafter que permite decodificacion especulativa por adelantado, almacenado en `parts/drafter.npy` en el orden que utiliza la GPU.

## Capacidades
- Generacion de texto en ingles y codigo, segun las pruebas reportadas por el autor (seis preguntas sobre texto y dos sobre codigo, respuestas de hasta 512 tokens).
- Decodificacion especulativa mediante el drafter DSpark integrado.
- Ejecucion parcial con mezcla dinamica de precisiones: el programa `pes` combina las tres partes durante la inferencia.
- Capacidades multilingues: no disponibles (los idiomas no se declaran).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidad de vision: excluida explicitamente en esta version.

## Casos de uso
- Inferencia de un modelo MoE de gran escala en un PC de escritorio con una unica GPU: el formato permite ejecutar el modelo combinando VRAM, RAM y SSD, con 49 GB de RAM y una RTX 5090 (32 GB) segun el benchmark del autor.
- Prototipado local de modelos MoE de frontera sin acceso a clusters: con el drafter DSpark se obtienen 41,4 tokens por segundo manteniendo un 90,5% de coincidencia en el siguiente token respecto al modelo original.
- Evaluacion comparativa de precisiones mixtas: el particionado en tres niveles permite medir el impacto de 2,25, 3,25 y 4,25 bits por peso sobre la fidelidad del modelo, util para estudios de cuantizacion.
- Investigacion sobre formatos de pesos alternativos: el diseno se aparta de GGUF y safetensors estandar, por lo que sirve como referencia para disenar esquemas de cuantizacion particionada.
- Despliegue en entornos con almacenamiento NVMe de alta velocidad: el autor reporta dos SSD combinados a hasta 13,5 GB/s como parte del hardware de prueba, escenario aplicable a estaciones de trabajo con almacenamiento rapido.
- Estudios de decodificacion especulativa: la integracion de un drafter en formato `.npy` permite analizar el compromiso entre velocidad y fidelidad (de 75,2 tokens/s con 82,1% de coincidencia a 41,4 tokens/s con 90,5%).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas propias de velocidad y coincidencia del siguiente token frente al modelo original:

| Configuracion | Tokens por segundo | Solo codigo | Coincidencia siguiente token |
|---|---|---|---|
| pes (precision alta) | 41,4 | 49,4 | 90,5% |
| pes (media) | 56,6 | 69,0 | 88,1% |
| pes (mas rapida) | 70,7 | 90,7 | 84,3% |
| pes (maxima velocidad) | 75,2 | 96,9 | 82,1% |
| Strata 0.2.44 (referencia) | 25,7 | 26,1 | 79,7% |

| Partes usadas | Bits por peso | Coincidencia siguiente token |
|---|---|---|
| 1 | 2,25 | 77,5% |
| 1 y 2 | 3,25 | 88,5% |
| 1 a 3 | 4,25 | pesos originales (lossless) |

Equipo de prueba: RTX 5090 (32 GB VRAM), Ryzen 9 9950X, dos SSD combinados a hasta 13,5 GB/s, 62 GB de RAM libres. `pes` uso ~49 GB de RAM y el 93% de la VRAM; Strata, ~49 GB de RAM y el 97% de la VRAM. Las metricas de coincidencia se midieron sobre 128 textos web.

## Requisitos de hardware
- VRAM estimada: con 2,25 bits/peso (solo parte 1), el modelo ocupa una fraccion del repo de 173,5 GB; el benchmark completo afirma que la descarga total son 304 GB incluyendo los archivos originales necesarios.
- GPU recomendada por el autor: RTX 5090 (32 GB) con 62 GB de RAM libres y almacenamiento NVMe rapido; el consumo de VRAM llego al 93%.
- Cabe en GPU consumer?: si, segun el benchmark del autor sobre RTX 5090, aunque depende de la disponibilidad de RAM y SSD.
- Opciones de despliegue: unicamente el programa `pes`, que no es publico. llama.cpp, vLLM y Transformers no pueden leer este formato.
- Latencia y throughput: 41,4 tokens/s con 90,5% de coincidencia, hasta 75,2 tokens/s con 82,1%; en codigo, entre 26 y 39% mas rapido que en texto segun el autor.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214-HiRound | DeepSeek-V4.1-Flash-1214 (original) | Strata 0.2.44 (referencia) |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento medido | 41,4–75,2 tokens/s; 82,1–90,5% coincidencia | referencia | 25,7 tokens/s; 79,7% coincidencia |
| Licencia | MIT | MIT | no disponible |
| Disponibilidad | Publicado, pero inejecutable sin `pes` (no publico) y subida incompleta | Publico en Hugging Face | Programa publico en GitHub |

## Limitaciones y advertencias
- El programa `pes` no es publico todavia: los archivos se pueden descargar, pero no ejecutar; llama.cpp, vLLM y Transformers no los leen.
- La subida estaba en curso en el momento de la publicacion: algunos archivos faltan.
- No es un modelo completo por si mismo: requiere tambien archivos del modelo original (embeddings, capa de salida, resto de DSpark, tablas n-gram y tokenizer).
- La parte de vision ha sido omitida.
- Con menos memoria se pierde calidad: la coincidencia con el modelo original baja al 77,5% usando solo la parte 1.
- Las pruebas de velocidad son del autor sobre un unico equipo; no hay benchmarks estandar ni evaluaciones independientes.
- Los idiomas soportados no estan declarados.
- Riesgo de sesgos y alucinacion: no hay informacion especifica; se hereda la del modelo base no evaluada en esta ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mikelou/DeepSeek-V4.1-Flash-1214-HiRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Proyecto Strata (programa de referencia citado): https://github.com/Niko1221/Strata
