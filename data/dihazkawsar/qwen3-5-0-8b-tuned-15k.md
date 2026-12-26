# dihazkawsar/qwen3.5-0.8b-tuned-15k

## Resumen

`qwen3.5-0.8b-tuned-15k` es un checkpoint afinado mediante SFT del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario dihazkawsar. Se trata de un modelo multimodal pequeño (clase `Qwen3_5ForConditionalGeneration`, pipeline `image-text-to-text`) de unos 853 millones de parámetros, pensado para razonamiento, generación de código y tool calling en entornos locales y de borde. El repositorio incluye el modelo completo en BF16 y un borrador de decodificación especulativa DFlash2 de tres capas y 98,86 millones de parámetros con bloques de 15 tokens.

El entrenamiento se realizó sobre el conjunto de datos `dihazkawsar/master-sft-15k-refined-v1`, con el modelo objetivo congelado durante el entrenamiento del borrador DFlash2 (2.500 pasos). Su relevancia radica en combinar un tamaño reducido (apto para GPU de consumo y dispositivos de borde) con capacidades multimodales y de agente, además de aceleración de inferencia mediante decodificación especulativa. Existe una réplica con cuantizaciones GGUF de 1 a 8 bits y un archivo `mmproj` para el procesador multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` (familia Qwen3.5) |
| Parametros totales | 852.985.920 (aproximadamente 853 M) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF de 1 a 8 bits en el repositorio `qwen3.5-0.8b-tuned-15k-GGUF` |
| Idiomas soportados | Ingles (segun la model card); no se indican otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB); GGUF en el repositorio cuantizado |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de la familia Qwen3.5 en su variante condicional multimodal, que procesa texto e imagen y genera texto. El checkpoint se ha obtenido mediante fine-tuning supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B ajustado sobre el conjunto `dihazkawsar/master-sft-15k-refined-v1`. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible.

La innovación técnica destacable es la inclusión de un borrador DFlash2 en el subdirectorio `dflash2/`: una red de tres capas, 98,86 millones de parámetros y `block_size=16`, entrenada durante 2.500 pasos con el modelo objetivo congelado para decodificación especulativa de 15 tokens. Esto permite acelerar la generación sin cambiar la salida del modelo objetivo.

## Capacidades

- Generación de texto y razonamiento con etiquetas `think` (modo de razonamiento explícito).
- Generación de código y resolución de problemas de programación.
- Soporte de tool calling y function calling.
- Uso orientado a agentes y razonamiento en varios pasos.
- Capacidades multimodales de entrada de imagen y texto (pipeline `image-text-to-text`, VLM) mediante archivos de procesador multimodal y el archivo `mmproj` en la versión GGUF.
- Decodificación especulativa acelerada con el borrador DFlash2 incluido.
- Capacidades conversacionales; idioma principal: inglés.
- Diseñado para ejecución local y en dispositivos de borde (SLM).

## Casos de uso

- Asistente de programación local en el portátil: el modelo puede resolver tareas de codificación y reversar listas enlazadas u otras funciones, tal como aparece en el ejemplo de la model card, ejecutándose en BF16 o en GGUF en una GPU modesta o incluso en CPU.
- Atención al cliente automatizada en local: al ser un SLM multimodal de bajo consumo, puede integrarse en dispositivos de borde para gestionar conversaciones multi-turno sin enviar datos a terceros.
- Agentes de automatización con tool calling: puede invocar herramientas externas (APIs, bases de datos) en flujos multi-paso en entornos de recursos limitados.
- Análisis de capturas e imágenes en el cliente: al soportar entrada de imagen y texto (`image-text-to-text`), sirve para asistir en tareas de descripción y clasificación ligera de imágenes dentro de aplicaciones de escritorio.
- Aceleración de inferencia en producción: el borrador DFlash2 incluido permite desplegarlo como sistema de decodificación especulativa para reducir latencia en la generación de texto largo.
- Prototipado de asistentes en dispositivos sin GPU dedicada: la disponibilidad de GGUF de 1 a 8 bits posibilita ejecutar el modelo en ARM o máquinas de bajo consumo.
- Documentación y razonamiento técnico: el razonamiento con etiquetas `think` facilita explicaciones paso a paso en tutorías y resolución de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Existe un dataset de registros de evaluación previos al ajuste (`dihazkawsar/pre-qwen3.5-0.8b-benchmark-logs`), pero no se han facilitado sus cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,7 GB solo para los pesos (853 M × 2 bytes), más overhead de activaciones y procesador multimodal; aproximadamente 2,5 GB en la práctica.
- Con cuantización GGUF de 8 bits: aproximadamente 0,9 GB; con 4 bits: aproximadamente 0,5 GB; con 1-2 bits: por debajo de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090), así como A100/H100 para despliegues en servidor con lote.
- Cabe en GPU de consumo (RTX 3060/4060/4090) y en dispositivos integrados con cuantización GGUF de baja precisión.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (ejemplo de la model card), llama.cpp u Ollama con los GGUF, vLLM y TGI para servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-tuned-15k | ~853 M | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face (repo principal y GGUF) |
| Qwen/Qwen3.5-0.8B | ~853 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativa de 1 B multimodal de codigo abierto | no disponible | no disponible | Si | no disponible | no disponible |

La comparación directa con el modelo base Qwen/Qwen3.5-0.8B es la más relevante: mismo tamaño y licencia, con la diferencia del ajuste SFT y el borrador DFlash2 incluido. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El modelo se ha ajustado sobre un conjunto de 15.000 ejemplos (según el nombre del dataset), lo que puede provocar sobreajuste en dominios concretos y degradación en tareas fuera de distribución.
- El idioma documentado es únicamente inglés; no se garantiza el rendimiento en castellano u otros idiomas.
- Riesgo de alucinación típico de los SLM de menos de 1.000 millones de parámetros, especialmente en razonamiento complejo y matemáticas.
- La longitud de contexto no está documentada, lo que dificulta dimensionar aplicaciones de contexto largo.
- El borrador DFlash2 requiere integración compatible con decodificación especulativa; su uso con otras herramientas (vLLM, llama.cpp) puede no estar probado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del dataset de entrenamiento.
- No hay benchmarks publicados ni evaluaciones independientes, por lo que no se recomienda su uso en producción crítica sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k
- Versión GGUF: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF
- Dataset de SFT: https://huggingface.co/datasets/dihazkawsar/master-sft-15k-refined-v1
- Registros de evaluación previos: https://huggingface.co/datasets/dihazkawsar/pre-qwen3.5-0.8b-benchmark-logs
- Repositorio de scripts de entrenamiento y LoRA: https://huggingface.co/datasets/dihazkawsar/sft-15k-staging
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
