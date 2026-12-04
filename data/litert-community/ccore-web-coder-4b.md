# litert-community/CCORE-Web-Coder-4B

## Resumen

CCORE-Web-Coder-4B es un modelo de lenguaje especializado en generación de código web, desarrollado por CCORE como un fine-tune de Qwen/Qwen3.5-4B-Base. Su tarea concreta es convertir una instrucción breve (un "brief") en un único archivo HTML con React, ya sea un sitio web, una presentación de diapositivas o una infografía web. El modelo original ha sido convertido por litert-community al formato LiteRT-LM (`.litertlm`) para su ejecución en dispositivos edge, incluyendo teléfonos Android y equipos de escritorio con CPU.

La arquitectura combina 24 capas Gated DeltaNet con 8 capas de atención completa, lo que da un total de 32 capas. Esta conversión incluye únicamente el decodificador de texto (texto entra, texto sale), con soporte declarado para modo "thinking" controlable mediante un interruptor. Se distribuye en dos variantes: una para escritorio con caché KV de 32.768 tokens y otra para teléfonos con 16.384 tokens, ambas con cuantización int8 y un tamaño de archivo de aproximadamente 4,35 GB.

El modelo es relevante porque demuestra la viabilidad de ejecutar un generador de código web de 4B parámetros directamente en hardware móvil de gama alta (Galaxy S26, Pixel 11 Pro) con velocidades de decodificación de aproximadamente 12,7-12,9 tokens por segundo en GPU. Su licencia Apache 2.0 facilita la integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet + 8 capas de atención completa (total 32 capas) |
| Parametros totales | 4B (heredados de Qwen3.5-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (variante escritorio); 16.384 tokens (variante teléfono) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B-Base, un transformer de 4B parámetros. El fine-tune de CCORE conserva la arquitectura híbrida del base: 24 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) combinadas con 8 capas de atención completa. Esta mezcla busca reducir el coste computacional y de memoria del caché KV en contextos largos, algo crítico para la ejecución en dispositivos edge. La conversión a LiteRT-LM se realizó con litert-torch en el commit 7b614004 para LiteRT-LM 0.20.0.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el fine-tune. La model card del conversor indica que el editor original afirma que una respuesta completa, incluyendo el razonamiento, consume típicamente alrededor de 20.000 tokens de salida, lo que sugiere que el modelo está entrenado para generar archivos HTML extensos con React. El template de chat incluye etiquetas think para el modo de razonamiento, que puede desactivarse mediante `enable_thinking`.

## Capacidades

- Generación de código HTML y React a partir de instrucciones breves, produciendo un único archivo autocontenido.
- Creación de sitios web, presentaciones de diapositivas e infografías web.
- Modo "thinking" declarado y controlable mediante interruptor (`enable_thinking`), con etiquetas think en el template.
- Generación de texto general (pipeline text-generation).
- Ejecución en dispositivos edge: CPU y GPU en Android, CPU en macOS.
- No soporta visión ni audio (declarado explícitamente en el manifiesto LiteRT-LM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de prototipos web en el dispositivo: un desarrollador puede dictar un brief en su teléfono Android y obtener un archivo HTML con React listo para previsualizar, sin conexión a la nube, gracias a la variante de 16.384 tokens y la ejecución en GPU.
- Creación de presentaciones rápidas: a partir de una descripción textual, el modelo genera un archivo HTML con diapositivas navegables, adecuado para reuniones o demos internas donde no se requiere un diseño pulido.
- Infografías web bajo demanda: periodistas o equipos de marketing pueden generar infografías HTML autocontenidas para incrustar en artículos, aprovechando la capacidad de producir un solo archivo sin dependencias externas.
- Asistente de código offline en el editor: integrado mediante LiteRT-LM en un portátil Mac, el modelo puede generar fragmentos de HTML/React para complementar el autocompletado sin enviar código a servidores externos.
- Educación y formación en desarrollo web: estudiantes pueden experimentar con prompts y ver resultados HTML inmediatos en su propio dispositivo, con la ventana de 32.768 tokens que permite incluir contexto de ejercicios previos.
- Pruebas de concepto en CI/CD para maquetación: el modelo puede generar variantes de una página a partir de descripciones en un pipeline, sirviendo como generador de fixtures HTML para tests de renderizado.
- Demos en ferias o entornos sin conectividad: la ejecución local en teléfonos de gama alta permite mostrar generación de webs en tiempo real sin depender de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card del conversor únicamente reporta métricas de velocidad y fidelidad de la conversión:

| Metrica | Valor |
|---|---|
| Decodificacion en GPU Galaxy S26 (SM8850) | 12,734–12,861 tok/s tras prompt de 1.024 tokens (256 tokens generados) |
| Fidelidad vs. modelo float32 en Transformers (7 preguntas) | Respuesta token a token idéntica |
| Fidelidad en la 8.ª pregunta | Primeros 15 tokens idénticos |
| Memoria residente pico en Mac (primera ejecución) | ~12,4 GB (incluye caché de pesos de ~4,2 GB) |
| Memoria residente pico en Mac (ejecución con caché) | ~7,5 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa ~4,35 GB; en Mac se observó un pico de ~12,4 GB de memoria residente en la primera ejecución (incluyendo caché de pesos de ~4,2 GB) y ~7,5 GB en ejecuciones posteriores con caché.
- GPU recomendadas: GPU integrada de Snapdragon SM8850 (Galaxy S26) y PowerVR GPU del Tensor G6 (Pixel 11 Pro) para la variante de teléfono; en escritorio, CPU de Apple silicon (macOS 27.0).
- ¿Cabe en GPU consumer? No se dispone de datos para GPUs de escritorio dedicadas (RTX 4090, etc.). El formato `.litertlm` está orientado a LiteRT-LM, no a ecosistemas como CUDA/vLLM.
- Opciones de despliegue: LiteRT-LM 0.20.0 (paquete `litert-lm` en PyPI, Python ≥3.10) mediante el comando `litert-lm run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~12,7-12,9 tok/s en GPU de Galaxy S26 con la variante de teléfono; no se reportan cifras para CPU de teléfono ni para Mac.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Se puede señalar que el modelo base es Qwen/Qwen3.5-4B-Base (4B parámetros, licencia no disponible en esta ficha) y que la variante original sin convertir es ccore/CCORE-Web-Coder-4B. No se conocen alternativas directas de generación de HTML/React en formato LiteRT-LM con las que comparar parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| CCORE-Web-Coder-4B (LiteRT-LM) | 4B | 32.768 / 16.384 | Apache 2.0 | `.litertlm` |
| ccore/CCORE-Web-Coder-4B (original) | 4B | no disponible | no disponible | no disponible |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo incluye el decodificador de texto: no procesa imágenes ni audio, pese a que el modelo base podría tener otras capacidades.
- El modo "thinking" puede consumir hasta ~20.000 tokens de salida por respuesta completa, lo que agota rápidamente la ventana de 16.384 tokens de la variante de teléfono; es necesario gestionar el truncamiento.
- La variante de teléfono (16.384 tokens) no soporta backend GPU según el manifiesto (solo CPU), aunque la model card reporta pruebas en GPU; verificar compatibilidad antes de desplegar.
- Requiere LiteRT-LM 0.20.0 o superior; versiones anteriores no incluyen el soporte de layout channels-last necesario para la GPU (LiteRT #11565).
- En macOS con el `python3` del sistema (3.9.6) la instalación falla; se necesita Python ≥3.10.
- No se han publicado evaluaciones de sesgos, alucinación o calidad de código; el modelo podría generar HTML con errores o dependencias no deseadas.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen3.5-4B-Base y del fine-tune original de CCORE; verificar antes de producción.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano.
- El tamaño del repo (8,7 GB) incluye ambos archivos; descargar solo el necesario para el dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/CCORE-Web-Coder-4B
- Modelo base original: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión litert-torch: https://github.com/google-ai-edge/litert-torch
- Pull request LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
