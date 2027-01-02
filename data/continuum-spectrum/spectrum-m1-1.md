# continuum-spectrum/spectrum-m1.1

## Resumen

Spectrum M1.1 es un modelo de generacion de texto de pequeno tamano desarrollado por Continuum Technologies (perfil `continuum-spectrum` en Hugging Face) como ajuste fino de Qwen3-0.6B-Base. Con 596 millones de parametros, esta orientado a tareas sencillas de deberes, programacion basica en Python y conversacion cotidiana en ingles. Se distribuye en tres formatos: pesos completos en `safetensors`, un archivo GGUF cuantizado a 8 bits y una copia ONNX en 8 bits para su uso en navegador con Transformers.js y WebGPU.

El modelo se presenta como una version mejorada de Spectrum M1, con mejoras declaradas en fracciones, programas simples y en reconocer cuando no sabe algo. La relevancia practica radica en que ocupa menos de 3 GB en el repositorio y puede ejecutarse en un navegador o en GPU de consumo, lo que lo hace util para prototipos ligeros y aplicaciones cliente-side. Sin embargo, el propio autor advierte de limitaciones importantes: alucina, acepta afirmaciones falsas y falla en calculos largos, por lo que no es adecuado para produccion sin verificacion.

Al estar construido sobre Qwen3-0.6B-Base y liberado bajo licencia Apache 2.0, resulta interesante como ejemplo de ajuste fino de bajo coste (5 horas en una GPU de Kaggle segun la model card) y como opcion para entornos con restricciones fuertes de memoria o despliegue en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (el entrenamiento se limito a 512 tokens; no se especifica ventana mayor) |
| Tipos de cuantizacion | 8 bits (GGUF q8_0 y ONNX q8) y 16 bits (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16-bit), GGUF (8-bit), ONNX (8-bit) |

Otros datos del repositorio: tamano del repo 2,7 GB, libreria `transformers.js`, pipeline `text-generation`, 382 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

Spectrum M1.1 es un ajuste fino completo (todos los pesos) del modelo Qwen3-0.6B-Base. No introduce cambios arquitectonicos propios: mantiene la arquitectura transformer del modelo base. La model card no detalla el numero exacto de capas, cabezas de atencion ni dimensiones internas, por lo que esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento partio de Spectrum M1 y se prolongo durante 5 horas adicionales en una GPU de Kaggle, usando ejemplos de codigo de M1, mas datos de codigo similares, 8.000 ejemplos no relacionados de M1 y nuevos ejemplos propios sobre codigo, sumas y evitacion de invenciones. Los conjuntos de datos citados son GSM8K (MIT), MBPP (CC BY 4.0), OpenCodeInstruct (CC BY 4.0, respuestas generadas por Qwen2.5), Dolly 15k (CC BY-SA 3.0), OASST2 (Apache 2.0) y ejemplos cortos escritos con Claude. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El entrenamiento se limito a secuencias de 512 tokens.

La copia para navegador se convirtio a ONNX y se comprimio a 8 bits. El formato de prompt recomendado es texto plano (`User: ...` / `Spectrum: ...`), no la plantilla de chat almacenada en el archivo GGUF, con decodificacion greedy (token mas probable) y parada en `<|endoftext|>`.

## Capacidades

- Generacion de texto conversacional en ingles para preguntas cotidianas y deberes sencillos.
- Resolucion de problemas aritmeticos basicos y fracciones simples (aunque falla en calculos largos).
- Generacion de codigo Python corto, con mejora declarada respecto a Spectrum M1.
- Reconocimiento de cuando no sabe algo, segun mejoras declaradas por el autor.
- Recuerdo de algunos datos proporcionados por el usuario en turnos anteriores.
- Ejecucion en navegador mediante Transformers.js con WebGPU (copia ONNX q8).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de deberes escolares basicos: el modelo puede responder preguntas de aritmetica elemental, fracciones y explicaciones cortas en ingles, adecuado para un entorno educativo donde el usuario verifica la respuesta.
- Generacion de snippets de Python: para tareas de programacion muy cortas y bien delimitadas, como funciones simples o ejemplos de sintaxis, aprovechando su ajuste con MBPP y OpenCodeInstruct.
- Chat de prototipo en navegador: gracias a la copia ONNX en 8 bits, puede integrarse en una aplicacion web cliente-side con Transformers.js y WebGPU sin enviar datos a un servidor.
- Demostraciones educativas de ajuste fino: sirve como ejemplo reproducible de fine-tuning de bajo coste (5 horas en Kaggle) sobre Qwen3-0.6B-Base para investigadores que quieran replicar el proceso.
- Pruebas de evaluacion de robustez: util como modelo de referencia pequeno para medir alucinacion y aceptacion de afirmaciones falsas en pipelines de evaluacion.
- Aplicaciones offline en dispositivos con poca memoria: el archivo GGUF q8_0 permite ejecucion local con llama.cpp en equipos modestos para tareas de chat muy basicas.
- Generacion de respuestas cortas en entornos restringidos: con contexto de 512 tokens, encaja en tareas de una sola pregunta y respuesta sin historial largo.

## Benchmarks y rendimiento

La model card incluye pruebas propias pequenas, calificadas manualmente por Claude. El autor advierte que el primer test se diseno alrededor de los puntos debiles de M1, por lo que favorece a M1.1.

| Test | M1 | M1.1 | M1.1 copia navegador (8-bit) |
|---|---|---|---|
| Codigo, sumas, no inventar (34) | 17 | 32 | 32 |
| General (54) | 48 | 49 | 48 |
| General, held out (14) | 13 | 14 | 14 |
| Verificacion de afirmaciones (45) | 41 | 40 | 40 |
| Verificacion de afirmaciones, held out (14) | 13 | 12 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son pruebas internas del autor y no comparables directamente con esos benchmarks.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en 16 bits (safetensors) y alrededor de 0,6-0,7 GB en 8 bits (GGUF q8_0 u ONNX q8), sin contar overhead de runtime.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM para los pesos en 8 bits; el modelo base puede ejecutarse en GPU de consumo como RTX 3060, RTX 4060 o superiores; tambien en Apple Silicon via MLX (`mlx_lm`), segun indica la model card.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en GGUF, Transformers.js en navegador con WebGPU (ONNX q8), MLX en Mac (safetensors), y en general cualquier runtime compatible con transformes de Qwen3-0.6B.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spectrum M1.1 | 596 M | 512 tokens | Apache 2.0 | Hugging Face, safetensors/GGUF/ONNX |
| Qwen3-0.6B-Base | 0,6 B | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Spectrum M1 | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de tamano similar (por ejemplo, Qwen3-0.6B-Base original) se limita a los datos disponibles: Spectrum M1.1 es un ajuste fino de ese modelo base con mejora declarada en tareas de codigo y sumas, pero sin benchmarks estandar publicados. No se dispone de datos comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Acepta algunas afirmaciones falsas (el autor cita explicitamente que el Sol orbita la Tierra y que las vacas ponen huevos).
- Errores en calculos largos: se documenta un fallo concreto al resolver (3/8 + 2/5 - 1/6) x 2, dando 13/40 en lugar de 73/60.
- Codigo potencialmente incorrecto: el ejemplo documentado de insertar una E delante de cada E genero un programa que no hace nada.
- No puede recordar la pregunta inmediatamente anterior, aunque si algunos datos del usuario.
- Algunas respuestas repiten frases y el repertorio de chistes es muy limitado.
- Sin acceso a internet ni informacion en tiempo real.
- Contexto limitado a 512 tokens, lo que restringe conversaciones multi-turno y documentos largos.
- Solo ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion; requiere verificacion humana en cualquier uso relevante.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el estado experimental del modelo desaconseja su uso en produccion sin validacion.
- El archivo GGUF no debe usarse con la plantilla de chat almacenada; es necesario aplicar el formato de prompt plano indicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m1.1
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Spectrum M1: https://huggingface.co/continuum-spectrum/spectrum-m1
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Transformers.js: https://github.com/huggingface/transformers.js
- llama.cpp: https://github.com/ggerganov/llama.cpp
- MLX: https://github.com/ml-explore/mlx
