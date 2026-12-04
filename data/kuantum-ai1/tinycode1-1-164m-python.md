# Kuantum-ai1/TinyCode1.1-164M-Python

## Resumen

TinyCode1.1-164M-Python es un modelo de autocompletado de codigo Python de pequeno tamano (164 millones de parametros) desarrollado por Kuantum-ai1. Se trata de un ajuste fino (fine-tune) del modelo v1 del mismo autor, que a su vez deriva de bigcode/tiny_starcoder_py. El modelo esta disenado especificamente para generar codigo Python a partir de contexto, incluyendo pares docstring-a-codigo.

La version 1.1 se entrena sobre 80 millones de tokens de codigo Python filtrado, combinando datos de instruccion estilo docstring (Magicoder-OSS-Instruct, self-oss-instruct-sc2) con archivos Python de calidad educativa del dataset jon-tow/starcoderdata-python-edu. El entrenamiento se realizo en 2x NVIDIA T4 con precision mixta fp16 y una longitud de secuencia de 1024 tokens.

El modelo es relevante por su caracter didactico y de investigacion: demuestra que un modelo de 164M puede mejorar de forma medible en tareas de generacion de codigo con un pipeline de filtrado riguroso y datos de instruccion, aunque sus capacidades siguen siendo limitadas y no aptas para produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BigCode (transformer decoder-only) |
| Parametros totales | 164.144.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publica GGUF; pesos safetensors en fp16/fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BigCode, un transformer decoder-only con atencion causal, heredada de bigcode/tiny_starcoder_py. Cuenta con 164.144.128 parametros. El entrenamiento se realizo sobre 80 millones de tokens en una sola pasada, con una longitud de secuencia de 1024 tokens, batch efectivo de 65k tokens, LR pico de 5e-05 y schedule coseno, usando 2x NVIDIA T4 con DDP y precision mixta fp16.

La composicion del dataset incluye aproximadamente 10 millones de tokens de pares instruccion-estilo docstring a codigo (Magicoder-OSS-Instruct y self-oss-instruct-sc2) y el resto de jon-tow/starcoderdata-python-edu. El filtrado es notablemente riguroso: validacion sintactica con ast.parse, limites de longitud y de longitud de linea, comprobacion de ratio alfabetico, deduplicacion exacta y eliminacion de cualquier muestra que comparta una linea normalizada (40+ caracteres) con HumanEval (prompt, solucion, tests) o cualquier split de MBPP, o que contenga una descripcion de tarea MBPP (se eliminaron 14 muestras candidatas). Los datos empaquetados se reescanearon tras la tokenizacion como comprobacion final. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion y autocompletado de codigo Python a partir de contexto (firmas de funcion, docstrings, comentarios).
- Generacion de codigo a partir de pares docstring-a-codigo (estilo instruccion).
- Completado de funciones y fragmentos de codigo en un unico turno.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (idioma declarado en la model card).
- Sin modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Autocompletado en editores de codigo: el modelo puede sugerir continuaciones de funciones Python a partir de una firma o un docstring, integrado en plugins de IDE para asistencia basica en tiempo real.
- Generacion de esqueletos de funciones: dado un docstring descriptivo, el modelo produce una implementacion inicial que el desarrollador revisa y completa, util en prototipado rapido.
- Material didactico y ensenanza de Python: sirve para ilustrar como un modelo pequeno genera codigo a partir de descripciones, en contextos academicos o de formacion.
- Experimentacion en investigacion: como baseline ligero para estudiar tecnicas de filtrado de datos, deduplicacion y ajuste fino en modelos de codigo de 164M.
- Generacion de tests unitarios simples: a partir de una funcion, el modelo puede proponer casos de prueba basicos que luego se validan manualmente.
- Pruebas de integracion en pipelines de CI: puede usarse para generar fragmentos de codigo de relleno o ejemplos en documentacion tecnica, siempre con revision humana antes de fusionar.
- Entrenamiento de modelos derivados: al ser un modelo base con licencia openrail-m, puede servir como punto de partida para fine-tunes especializados en dominios concretos de Python.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, pass@1 (%), mismo harness para todos los modelos (maximo 200 tokens nuevos, timeout de 10 s por programa). HumanEval usa prompts estandar; MBPP (500 problemas de test) es zero-shot con prompt estilo docstring que contiene la tarea y el primer test, por lo que los numeros no son directamente comparables con cifras few-shot publicadas en otros sitios.

| Modelo | Parametros | MBPP |
|---|---|---|
| bigcode/tiny_starcoder_py (base) | 164M | 4.8 |
| Kuantum-ai1/TinyCode1.1-164M-Python-Instruct (version mas reciente) | 164M | 12.6 |
| Kuantum-ai1/TinyCode1.1-164M-Python (v1.1, este modelo) | 164M | 9.8 |
| Kuantum-ai1/TinyCode1-164M-Python (v1) | 164M | 3.8 |

Frente a v1, la mejora es de +6.00 puntos absolutos de pass@1 en MBPP. Los numeros del modelo base provienen de una ejecucion anterior del mismo harness; v1 y v1.1 se evaluaron juntos en la ejecucion final.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 164M parametros; en fp16 ocupa aproximadamente 0,33 GB de pesos, y en fp32 unos 0,66 GB. Con overhead de activaciones y KV cache para contexto de 1024, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU para inferencia basica. Las T4 usadas en entrenamiento son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque el autor indica que no hay GGUF disponible.
- Latencia y throughput estimados: no disponible (no se publican cifras de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode1.1-164M-Python | 164M | 1024 | 9.8 | bigcode-openrail-m | Hugging Face |
| Kuantum-ai1/TinyCode1-164M-Python (v1) | 164M | 1024 | 3.8 | bigcode-openrail-m | Hugging Face |
| bigcode/tiny_starcoder_py | 164M | no disponible | 4.8 | bigcode-openrail-m | Hugging Face |
| Kuantum-ai1/TinyCode1.1-164M-Python-Instruct | 164M | no disponible | 12.6 | bigcode-openrail-m | Hugging Face |

## Limitaciones y advertencias

- Modelo de muy pequeno tamano: comete errores frecuentes y no debe usarse como codigo de produccion sin revision humana, tal como advierte el autor.
- Riesgo elevado de alucinacion en APIs, nombres de funciones y logica compleja.
- Ventana de contexto limitada a 1024 tokens, insuficiente para archivos grandes o conversaciones multi-turno.
- Solo soporta ingles como idioma declarado; el soporte de otros idiomas no esta garantizado.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- No hay GGUF disponible, lo que limita el despliegue en llama.cpp u Ollama sin conversion previa.
- Licencia bigcode-openrail-m: permite uso comercial con condiciones (incluye clausulas de uso aceptable y obligaciones de atribucion); conviene revisar el texto completo antes de integrarlo en productos.
- El benchmark MBPP es zero-shot con un harness propio, por lo que la comparacion con cifras few-shot de otros modelos no es directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python
- Modelo base v1: https://huggingface.co/Kuantum-ai1/TinyCode1-164M-Python
- Modelo original de bigcode: https://huggingface.co/bigcode/tiny_starcoder_py
- Dataset de codigo Python educativo: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
