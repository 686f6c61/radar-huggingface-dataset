# Kuantum-ai1/TinyCode1.2-164M-Python

## Resumen

TinyCode1.2-164M-Python es un modelo de generacion de codigo Python de muy pequeno tamano (164.144.128 parametros) desarrollado por Kuantum-ai1. Es la tercera iteracion de una familia de fine-tunes que parte de `bigcode/tiny_starcoder_py` y que se ha ido refinando a traves de las versiones v1, v1.1 y esta v1.2. El modelo esta disenado especificamente para autocompletado y generacion de codigo Python a partir de prompts o docstrings.

La relevancia de este modelo no reside en su rendimiento absoluto, sino en su caracter didactico y experimental: demuestra el flujo completo de fine-tuning de un modelo de codigo de 164M de parametros sobre 115M de tokens de Python filtrado, con un pipeline de limpieza de datos orientado a evitar contaminacion con benchmarks como HumanEval y MBPP. Es util para quienes quieren entender como se comporta un modelo muy pequeno en tareas de codigo y para experimentar con tecnicas de filtrado de datos.

Arquitecturalmente es un transformer tipo GPT BigCode (arquitectura de `tiny_starcoder_py`), con contexto de secuencia de 1024 tokens durante el entrenamiento, licencia BigCode OpenRAIL-M y pesos en formato safetensors. Su tamano reducido permite ejecutarlo en hardware muy modesto, incluidas GPUs de consumo e incluso CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT BigCode (gpt_bigcode) |
| Parametros totales | 164.144.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | Ingles (prompts y docstrings); codigo Python |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT BigCode, la misma arquitectura que `bigcode/tiny_starcoder_py`, con 164M de parametros. Se entreno como fine-tune de `Kuantum-ai1/TinyCode1.1-164M-Python` sobre 115M de tokens de codigo Python filtrado, en una sola pasada. La composicion del dataset combina aproximadamente 20M de tokens de pares instruccion-codigo de tipo docstring-a-codigo (procedentes de Magicoder-OSS-Instruct, Magicoder-Evol-Instruct y self-oss-instruct-sc2) y el resto de `jon-tow/starcoderdata-python-edu`, un dataset de archivos Python de calidad educativa.

El pipeline de filtrado es notablemente cuidadoso para un modelo de este tamano: se valida la sintaxis con `ast.parse`, se aplican limites de longitud y de longitud de linea, se comprueba la ratio alfabetica, se deduplica de forma exacta y se eliminan muestras que compartan alguna linea normalizada de 40 o mas caracteres con HumanEval (prompt, solucion o tests) o con cualquier split de MBPP, ademas de eliminar muestras que contengan descripciones de tareas MBPP (se retiraron 30 muestras candidatas). Los datos empaquetados se reescanearon tras la tokenizacion como comprobacion final. El entrenamiento se realizo en 2x NVIDIA T4 con DDP y precision mixta fp16, secuencia de 1024 tokens, batch de 65k tokens, LR maximo 4e-05 y schedule coseno. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo Python a partir de prompts de funcion o docstrings.
- Autocompletado de funciones y fragmentos de codigo Python.
- Generacion guiada por docstring (pares instruccion-codigo incluidos en el entrenamiento).
- Comprension de prompts en ingles para describir la tarea de codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el modelo esta orientado a ingles y Python.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Autocompletado en editores y IDE para Python: el modelo puede completar funciones a partir de una firma o un docstring, aprovechando su entrenamiento en pares docstring-a-codigo. Adecuado por su baja latencia y su reducido consumo de recursos.
- Generacion de snippets y ejemplos didacticos: util para producir ejemplos de codigo Python en documentacion o material formativo, siempre con revision humana posterior.
- Prototipado rapido de funciones auxiliares: sirve para generar borradores de funciones simples (utilidades, parsers basicos, scripts) que el desarrollador revisa y corrige.
- Experimentacion academica sobre modelos de codigo pequenos: permite estudiar el efecto del filtrado de datos, la contaminacion de benchmarks y las tecnicas de fine-tuning sobre un modelo de 164M de parametros en hardware de consumo.
- Base para fine-tunes especializados: al ser un modelo pequeno con licencia OpenRAIL-M, puede servir como punto de partida para experimentos de fine-tuning en dominios concretos de Python.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPUs de gama baja para tareas de generacion de codigo no criticas, como demos o entornos de pruebas.
- Evaluacion de pipelines de limpieza de datos: el modelo documenta un proceso de filtrado anti-contaminacion que puede replicarse como referencia metodologica.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a MBPP (500 problemas de test), decodificacion greedy, pass@1 en porcentaje, con un harness identico para todos los modelos (maximo 200 tokens nuevos, timeout de 10 s por programa). MBPP se evalua en zero-shot con un prompt estilo docstring que contiene la tarea y el primer test, por lo que los numeros no son directamente comparables con cifras few-shot de otras publicaciones.

| Modelo | Parametros | MBPP (pass@1, %) |
|---|---|---|
| bigcode/tiny_starcoder_py (base) | 164M | 4.8 |
| Kuantum-ai1/TinyCode1-164M-Python (v1) | 164M | 4.0 |
| Kuantum-ai1/TinyCode1.2-164M-Python (v1.2) | 164M | 8.8 |
| Kuantum-ai1/TinyCode1.1-164M-Python (v1.1) | 164M | 9.8 |

Respecto a v1.1, la version 1.2 pierde 1.00 punto absoluto de pass@1 en MBPP. No se publican resultados de HumanEval ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,33 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp32: aproximadamente 0,66 GB para pesos.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en 2x NVIDIA T4, y para inferencia basta una T4, una RTX 3060 o incluso GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales (RTX 20xx, 30xx, 40xx, etc.).
- Ejecucion en CPU: viable por el reducido tamano del modelo.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`). No hay GGUF disponible, por lo que llama.cpp y Ollama no tienen pesos oficiales publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode1.2-164M-Python | 164M | 1024 | 8.8 | bigcode-openrail-m | Hugging Face (safetensors) |
| Kuantum-ai1/TinyCode1.1-164M-Python | 164M | 1024 | 9.8 | bigcode-openrail-m | Hugging Face |
| bigcode/tiny_starcoder_py | 164M | no disponible | 4.8 | bigcode-openrail-m | Hugging Face |
| Kuantum-ai1/TinyCode1-164M-Python (v1) | 164M | 1024 | 4.0 | bigcode-openrail-m | Hugging Face |

## Limitaciones y advertencias

- Modelo muy pequeno: comete errores frecuentes y no debe usarse como codigo de produccion sin revision humana, tal como advierte el autor.
- Riesgo elevado de alucinacion: puede generar APIs inexistentes, imports invalidos o logica incorrecta.
- Rendimiento en MBPP modesto (8.8% pass@1) e inferior a la version anterior v1.1 (9.8%), lo que sugiere que la iteracion 1.2 no mejora a su predecesora en esa metrica.
- Contexto limitado a 1024 tokens, insuficiente para archivos grandes o conversaciones multi-turno extensas.
- Solo soporta ingles como idioma de prompt y Python como lenguaje de codigo; no hay capacidades multilingues documentadas.
- No hay pesos GGUF ni cuantizaciones publicadas, lo que limita el despliegue en llama.cpp u Ollama.
- La licencia bigcode-openrail-m impone restricciones de uso (clausulas de uso aceptable de OpenRAIL); conviene revisar sus terminos antes de un uso comercial.
- No se documentan sesgos especificos, pero al entrenarse sobre codigo de repositorios publicos puede reflejar sesgos de estilo y practicas de ese corpus.
- El modelo base es un fine-tune de un fine-tune de un fine-tune (`tiny_starcoder_py` -> v1 -> v1.1 -> v1.2), lo que puede acumular degradaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.2-164M-Python
- Modelo base inmediato (v1.1): https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python
- Modelo base original: https://huggingface.co/bigcode/tiny_starcoder_py
- Dataset de codigo Python educativo: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
