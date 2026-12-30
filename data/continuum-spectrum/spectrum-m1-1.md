# continuum-spectrum/spectrum-m1.1

## Resumen

Spectrum M1.1 es un modelo de generacion de texto de 596 millones de parametros desarrollado por Continuum Technologies (continuum-spectrum), que constituye un ajuste fino del modelo base Qwen/Qwen3-0.6B-Base de Qwen team bajo licencia Apache 2.0. El modelo esta orientado a tareas sencillas de tipo escolar (cuentas y fracciones basicas), programacion corta en Python y conversacion cotidiana, con enfasis en reconocer cuando no sabe algo.

Se publica en dos formatos: pesos completos en safetensors de 16 bits (utilizables, por ejemplo, con mlx_lm en Mac) y una copia ONNX comprimida a 8 bits para su ejecucion en navegador con Transformers.js y WebGPU. El entrenamiento se realizo en una GPU de Kaggle durante 5 horas adicionales sobre el modelo M1, usando datasets publicos de razonamiento matematico, codigo y conversacion (GSM8K, MBPP, OpenCodeInstruct, Dolly 15k, OASST2) junto con ejemplos propios.

Su relevancia radica en ser un modelo pequeno, con licencia permisiva y despliegable en cliente (navegador o portatil), que alcanza en pruebas propias interna una tasa de acierto notable en tareas simples de codigo y verificacion de afirmaciones, aunque con limitaciones graves de memoria a corto plazo, aritmetica de varios pasos y propension a aceptar premisas falsas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (Qwen/Qwen3-0.6B-Base); no se detalla mas |
| Parametros totales | 596.049.920 (≈596 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (la model card indica que el entrenamiento se limito a 512 tokens) |
| Tipos de cuantizacion | 16 bits (safetensors completo); 8 bits (ONNX para navegador, dtype "q8") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16-bit) y ONNX (8-bit, con external data) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer de Qwen3-0.6B-Base y se obtiene ajustando finamente todos los pesos del modelo base. El ajuste de M1.1 parte de Spectrum M1 y se entreno durante 5 horas adicionales en una GPU de Kaggle, combinando ejemplos de codigo de M1, mas datos de la misma naturaleza de codigo, 8.000 ejemplos adicionales de M1 de otras categorias y nuevos ejemplos creados por el autor sobre codigo, sumas y no inventar informacion. La model card no indica el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de entrenamiento provienen de cinco datasets publicos: GSM8K (OpenAI, MIT), MBPP (Google Research, CC BY 4.0), OpenCodeInstruct (NVIDIA, CC BY 4.0, respuestas generadas por Qwen2.5), Dolly 15k (Databricks, CC BY-SA 3.0) y OASST2 (OpenAssistant, Apache 2.0), mas ejemplos cortos propios escritos con ayuda de Claude. La copia de navegador se convirtio a ONNX y se comprimio a 8 bits.

## Capacidades

- Generacion de texto en ingles con formato de prompt en texto plano (`User: ... / Spectrum: ...`).
- Resolucion de sumas, fracciones y problemas aritmeticos simples (mejora declarada respecto a M1).
- Generacion de programas cortos en Python.
- Reconocimiento de cuando el modelo no sabe algo (mejora declarada respecto a M1).
- Verificacion de afirmaciones factuales simples (con fiabilidad limitada, ver limitaciones).
- Conversacion de varios turnos manteniendo el historial con el separador `<|endoftext|>`.
- Ejecucion en navegador mediante Transformers.js y WebGPU (copia ONNX de 8 bits).
- No soporta tool calling, function calling, capacidades de agente, vision, audio ni etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Ayuda con deberes escolares basicos: sumas, fracciones y problemas aritmeticos sencillos; adecuado por su ajuste especifico sobre GSM8K y ejemplos propios de sumas, aunque requiere supervision en operaciones de varios pasos.
- Asistente de Python en el navegador: la copia ONNX de 8 bits permite ofrecer autocompletado o generacion de fragmentos cortos de Python directamente en cliente con WebGPU, sin servidor.
- Chat conversacional ligero en aplicaciones web: su tamano (596 M) y su licencia Apache 2.0 permiten incrustarlo en demos y prototipos educativos con turnos cortos (hasta 512 tokens).
- Filtro de afirmaciones en materiales didacticos: puede usarse como primera capa para detectar afirmaciones dudosas o respuestas evasivas, dado que se entreno con ejemplos de verificacion de claims, aunque con revision humana.
- Prototipado rapido en Mac: los pesos safetensors de 16 bits funcionan con mlx_lm, lo que permite experimentar con ajustes y prompts en local sin infraestructura cloud.
- Evaluacion de pipelines de cuantizacion: sirve como banco de pruebas para comparar safetensors 16-bit frente a ONNX 8-bit, ya que la model card reporta puntuaciones casi identicas entre ambas versiones.
- Generacion de respuestas de "no lo se": en escenarios de atencion al cliente o FAQ donde se prefiere una abtencion a una respuesta inventada, el enfasis del entrenamiento en no inventar cosas lo hace util como componente de moderacion, siempre acompanado de validacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas propias del autor, corregidas manualmente por Claude, que el propio autor advierte que favorecen al modelo porque se disearon alrededor de sus puntos debiles. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar publicados.

| Test | M1 | M1.1 | M1.1 navegador (8-bit) |
|---|---|---|---|
| Codigo, sumas, no inventar (34) | 17 | 32 | 32 |
| General (54) | 48 | 49 | 48 |
| General, reservado (14) | 13 | 14 | 14 |
| Verificacion de afirmaciones (45) | 41 | 40 | 40 |
| Verificacion de afirmaciones, reservado (14) | 13 | 12 | 12 |

Comparativa adicional de la generacion anterior (M0.9, M1 y M1 8-bit en el procesador) reportada en la misma model card:

| Test | M0.9 | M1 | M1 8-bit (procesador) |
|---|---|---|---|
| 54 preguntas | 16 | 48 | 48 |
| 14 reservadas | 6 | 13 | 13 |
| 45 preguntas de M0.9, mayoritariamente verificacion | 39 | 41 | 40 |
| 14 reservadas de M0.9 | 12 | 13 | 13 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en FP16 para los pesos completos (596 M parametros); menos de 1 GB en la copia ONNX de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna sirve, dado el tamano; una RTX 3060 o superior ejecuta la version FP16 con holgura. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM dedicada; tambien puede ejecutarse en CPU y en navegador con WebGPU (la copia de 8 bits no se ha probado aun en navegador segun la model card).
- Opciones de despliegue: Transformers.js (via ONNX, con `dtype: "q8"` y `use_external_data_format: true`), mlx_lm en Mac para los pesos safetensors. No se reportan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum M1.1 | 596 M | 512 tokens (entrenamiento) | Pruebas propias del autor (ver arriba); sin benchmarks estandar | Apache 2.0 | Hugging Face, safetensors y ONNX |
| Qwen/Qwen3-0.6B-Base | 0,6 B | no disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face (es el modelo base) |
| Spectrum M1 | no disponible | 512 tokens (entrenamiento) | 17/34 en codigo/sumas/no inventar; 48/54 general | Apache 2.0 | Hugging Face (referenciado en la model card) |

No hay datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros modelos conversacionales de ~0,5-1 B); indicar "no disponible" para el resto de alternativas.

## Limitaciones y advertencias

- Alucinacion: la model card reconoce que inventa datos; como ejemplo, al preguntarle quien fue la primera persona en Marte respondio Buzz Aldrin.
- Sesgo de complacencia: puede aceptar afirmaciones falsas, como que el Sol gira alrededor de la Tierra.
- Memoria a corto plazo poco fiable: puede olvidar informacion mencionada dos mensajes antes.
- Aritmetica de varios pasos erronea: se cita el ejemplo de dar 10 como promedio de 4, 8 y 12.
- Repeticiones: algunas respuestas repiten la misma frase varias veces.
- Contexto muy corto: 512 tokens, lo que limita conversaciones largas y documentos extensos.
- Solo ingles: el campo de idiomas declara unicamente en.
- Conocimiento limitado: no tiene acceso a internet ni informacion en tiempo real y conoce solo unos pocos chistes.
- Formato de prompt no estandar: requiere texto plano `User: ... / Spectrum:` en lugar de la plantilla de chat; los consumidores deben respetarlo.
- Evaluacion no independiente: las puntuaciones las corrigio Claude y las pruebas fueron disenadas por el autor, por lo que favorecen al modelo; los datos de benchmarks estandar no estan disponibles.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero los datasets de entrenamiento incluyen Dolly 15k (CC BY-SA 3.0) y otros con condiciones de atribucion que conviene revisar en el contexto de redistribucion.
- Estado del proyecto: la model card indica que la copia de navegador no se ha probado aun en un navegador real; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un lanzamiento muy reciente y sin validacion de la comunidad.
- Generacion con decodificacion codiciosa: la model card recomienda tomar el token mas probable y detenerse en `<|endoftext|>`; no hay datos sobre el efecto de otras estrategias de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo anterior: https://huggingface.co/continuum-spectrum/spectrum-m1
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
