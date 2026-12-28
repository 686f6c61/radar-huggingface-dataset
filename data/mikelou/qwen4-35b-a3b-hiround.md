# mikelou/Qwen4-35B-A3B-HiRound

## Resumen

Qwen4-35B-A3B-HiRound es una cuantización jerárquica del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) publicada por el usuario mikelou. El objetivo es ejecutar un modelo de ese tamaño en Apple Silicon con entre 6 y 8 GB de memoria dedicada al modelo, leyendo del SSD las partes que no caben en RAM en lugar de descartarlas. La técnica, denominada HiRound (hierarchical rounding), parte de SignRound y divide cada experto en cuatro partes de precisión creciente.

El formato solo es compatible con el programa `pes`, cuyo repositorio aún no es público, y no funciona con llama.cpp, MLX ni Transformers. El repositorio ocupa 24,8 GB y sirve para cualquier presupuesto de memoria: el flag `--ram` decide cuánto se carga en RAM. Requiere un Mac con chip M2 o superior y 70 GB libres en disco, además de descargar 42 GB adicionales del modelo original para la tabla de n-gramas que usa `pes serve`.

Su relevancia es experimental: demuestra que un MoE de 35B puede responder a 32-42 tokens por segundo en un Mac mini M4 de 16 GB manteniendo el 90,5-90,8 % de coincidencia de siguiente token con el modelo original, frente a 8,2-11,2 tokens por segundo de Strata con cuantización GSQ-RCO Q3_K_XL (89,9 % de coincidencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HiRound en 4 partes: 2,125 / 3,125 / 4,125 / 5,125 bits por peso segun partes usadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario de HiRound, compatible solo con `pes` |
| Tamano del repositorio | 24,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Requisitos de plataforma | macOS 15.3.1 o superior, chip M2 o posterior, 70 GB libres en SSD |

## Arquitectura y entrenamiento

HiRound (hierarchical rounding) cuantiza cada experto en cuatro partes cuyo tamaño se subdivide progresivamente respecto a la parte anterior, construyendo sobre SignRound (arXiv:2309.05516). El programa `pes` mantiene en memoria las partes más útiles, lee otras del SSD cuando la latencia lo justifica y omite las de menor impacto. Los expertos, el núcleo, la capa de salida y la cabeza MTP del modelo base Qwen/Qwen4-35B-A3B fueron redondeados a menos bits y reordenados; la tokenización es la del original.

No hubo entrenamiento adicional. La parte visual del modelo base se ha eliminado. El repositorio incluye en `bench/` 16 textos de FineWeb (ODC-BY) en forma de números de token junto con las predicciones del modelo original para medir la coincidencia con `pes bench`. Con las cuatro partes de todos los expertos se alcanza el 91,9 % de coincidencia de siguiente token con el original; con 1, 2 y 3 partes, el 79,5 %, 86,6 % y 90,3 % respectivamente, medido sobre 128 textos web.

## Capacidades

- Generación de texto autoregresiva mediante `pes serve`, con API compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Cabeza MTP (multi-token prediction) heredada del modelo base, cuantizada con HiRound.
- Selección dinámica de precisión por experto: el programa mezcla niveles de bits durante la ejecución.
- Ejecución limitada por memoria: la misma copia de 25 GB sirve para 6, 7 u 8 GB de RAM.
- Granularidad de memoria configurable mediante el flag `--ram`.
- No soporta imágenes ni tool calling (indicado explícitamente en la model card).
- No soporta cadenas de herramientas de Hugging Face: no es compatible con llama.cpp, MLX ni Transformers.

## Casos de uso

- Inferencia local en Mac con poca memoria: un Mac mini M4 de 16 GB puede servir un MoE de 35B dedicando 6-8 GB al modelo y el resto al sistema, algo imposible con cuantizaciones convencionales que no recurren al SSD.
- Evaluación experimental de esquemas de cuantización: `bench/` y `pes bench` permiten reproducir la coincidencia de siguiente token frente al binario original en textos fijos de FineWeb.
- Sustitución de un servicio en la nube por inferencia on-device: la API compatible con OpenAI permite redirigir clientes existentes a `http://127.0.0.1:8000/v1` sin reescribir la capa de aplicación.
- Pruebas de decodificación con presupuesto de memoria variable: lanzar el mismo modelo con `--ram 6GB`, `7GB` u `8GB` para medir el compromiso entre velocidad (32,1, 37,3 y 42,2 tokens/s) y uso de memoria.
- Experimentación con lectura paginada desde SSD: los propios resultados documentados sirven de referencia para diseñar otros cargadores de pesos que mezclen RAM y almacenamiento (la SSD de referencia rinde unos 2 GB/s).
- Prototipado de investigación en modelos MoE grandes en hardware personal, sin GPU de datacenter y dentro de un permiso Apache 2.0.

## Benchmarks y rendimiento

| Metric | 6 GB | 7 GB | 8 GB |
|---|---|---|---|
| `pes`, tokens por segundo | 32,1 | 37,3 | 42,2 |
| Mismo siguiente token que el original | 90,5 % | 90,8 % | 90,7 % |
| Strata 0.2.44 con Q3_K_XL, tokens por segundo | 8,2 | 9,7 | 11,2 |

Medido en un Mac mini M4 de 16 GB con macOS 15.3.1 y SSD propio (≈2 GB/s) sobre cuatro textos web de 1.024 tokens. Strata usa GSQ-RCO Q3_K_XL, con un 89,9 % de coincidencia de siguiente token. La latencia de un prompt de 1.024 tokens es de 3,4 segundos con 6 GB.

| Partes usadas | Bits por peso | Coincidencia de siguiente token (128 textos) |
|---|---|---|
| 1 | 2,125 | 79,5 % |
| 1 y 2 | 3,125 | 86,6 % |
| 1 a 3 | 4,125 | 90,3 % |
| 1 a 4 | 5,125 | 91,9 % |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria para el modelo: 6, 7 u 8 GB según el valor de `--ram`; el propio factor de forma está pensado para esa franja.
- Equipo mínimo: Mac con chip M2 o posterior. El equipo de referencia es un Mac mini M4 de 16 GB.
- Almacenamiento: 70 GB libres en SSD (25 GB del repositorio HiRound más 42 GB de los 11 primeros ficheros safetensors del modelo original para la tabla de n-gramas).
- GPU recomendadas: no disponibles; el formato está orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: únicamente `pes` (`pes serve models/Qwen4-35B-A3B-HiRound --ram 6GB`). No hay soporte para llama.cpp, MLX, vLLM, TGI ni Ollama.
- Latencia de prompt: 3,4 s para 1.024 tokens con 6 GB.
- Rendimiento de generación: 32,1-42,2 tokens/s en el Mac mini M4 de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tokens/s en Mac mini M4 (6-8 GB) | Coincidencia con el original | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-HiRound (pes) | 35B MoE (3B activos) | HiRound | 32,1 / 37,3 / 42,2 | 90,5-90,8 % | Apache 2.0 | Solo `pes` |
| Qwen4-35B-A3B con Strata Q3_K_XL | 35B MoE (3B activos) | GSQ-RCO | 8,2 / 9,7 / 11,2 | 89,9 % | Apache 2.0 | Strata 0.2.44 |
| Qwen4-35B-A3B original | 35B MoE (3B activos) | Safetensors | No disponible | 100 % (referencia) | Apache 2.0 | Transformers, vLLM |

## Limitaciones y advertencias

- Dependencia de software no público: los pesos solo funcionan con `pes`, cuyo repositorio no está abierto al público todavía. No hay alternativa de despliegue.
- Sin soporte de tool calling ni de imágenes pese a que el modelo base sí los ofrece.
- Sin datos de idiomas soportados; la cuantización no crea idiomas nuevos, pero la model card no los lista.
- Sin longitud de contexto documentada en la model card; debe consultarse en el modelo base.
- Pérdida de fidelidad: entre el 9,1 % y el 9,5 % de los siguientes tokens difieren del modelo original en la ventana de 6-8 GB, y el 79,5 % con solo la primera parte.
- Requiere hardware Apple compartido, macOS 15.3.1, chip M2 o superior y 70 GB de SSD libre; no sirve para runners Linux ni GPUs NVIDIA.
- El modelo no está entrenado adicionalmente; hereda los sesgos y alucinaciones del modelo base.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin validación externa por parte de la comunidad.
- Licencia Apache 2.0, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Programa `pes` (enlace inaccesible al no estar el repositorio público): https://github.com/mikelou1/pes
- Paper de SignRound: https://arxiv.org/abs/2309.05516
- Strata (herramienta de cuantización comparada): https://github.com/Niko1221/Strata
- Dataset FineWeb usado en `bench/`: https://huggingface.co/datasets/HuggingFaceFW/fineweb
