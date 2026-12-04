# bhathri/mathgpt

## Resumen

MathGPT es un modelo de lenguaje de tipo decoder-only construido desde cero en PyTorch por Bhathrinaathan Muthuramalingam Bhanumathi (usuario `bhathri`) para resolver aritmetica entera basica. Se trata de un proyecto academico desarrollado para el modulo de Machine Learning (CS7CS4) del M.Sc. en Computer Science (Intelligent Systems) del Trinity College Dublin durante el curso 2025/26. No es un modelo de proposito general ni un competidor de los LLM actuales: es una demostracion didactica de como entrenar un transformer completo con un presupuesto minimo.

El modelo cuenta con 2,24 millones de parametros y una arquitectura de 5 capas, 6 cabezas de atencion y dimension de embedding de 192, con feed-forward ReLU. Trabaja a nivel de caracter con un vocabulario de solo 18 simbolos (digitos del 0 al 9, los operadores `+`, `-`, `*`, `/`, parentesis, el signo igual y el salto de linea) y una ventana de contexto de 40 caracteres. Su tarea es generar el lado derecho de una expresion aritmetica entera dada como `95*36=`, produciendo la respuesta caracter a caracter mediante atencion causal.

Su relevancia es fundamentalmente pedagogica: sirve como referencia minima y reproducible de un pipeline completo de entrenamiento (tokenizacion, definicion de arquitectura, bucle de entrenamiento con AdamW, evaluacion por exact-match) y como contrapunto a los modelos masivos actuales. No esta pensado para uso en produccion ni para tareas fuera de la aritmetica entera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 5 capas, 6 cabezas, 192 dimensiones, feed-forward ReLU |
| Parametros totales | 2,24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; el modelo solo opera con simbolos aritmeticos) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state dict) |

## Arquitectura y entrenamiento

MathGPT es un transformer decoder-only clasico con atencion causal multi-cabeza, cinco bloques y una cabeza de lenguaje sobre un vocabulario de 18 caracteres. El tokenizador es a nivel de caracter, sin subword tokenization, lo que simplifica el modelado pero limita la longitud efectiva de las expresiones que puede procesar. La salida se genera de forma autorregresiva con temperatura ajustable (el ejemplo de la model card usa `temperature=0.1`).

El entrenamiento consistio en 7.000 iteraciones con el optimizador AdamW y tasa de aprendizaje 3e-4 sobre 40.000 expresiones aritmeticas enteras. Se valido cada 500 pasos y la metrica reportada es exact-match sobre un conjunto de test retenido de 500 expresiones. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; tampoco se detalla la composicion exacta del dataset mas alla de que son expresiones aritmeticas enteras con los operadores soportados.

## Capacidades

- Generacion de resultados de operaciones aritmeticas enteras con `+`, `-`, `*`, `/` y parentesis.
- Generacion autorregresiva caracter a caracter con atencion causal.
- Soporte de expresiones con parentesis anidados dentro del limite de 40 caracteres de contexto.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso mas alla de la aritmetica directa.
- No dispone de capacidades multilingues: el vocabulario se limita a simbolos aritmeticos.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostracion educativa de un transformer completo: util en cursos de machine learning para ilustrar el ciclo completo de definicion de arquitectura, tokenizacion a nivel de caracter, entrenamiento y evaluacion.
- Referencia de linea base para investigacion en aritmetica neuronal: sirve como punto de comparacion minimo frente a modelos mas grandes que abordan tareas de calculo.
- Pruebas de infraestructura de inferencia en CPU: al pesar unos pocos megabytes, permite validar pipelines de carga de pesos `.pth` y generacion autorregresiva en entornos sin GPU.
- Experimentos de reproducibilidad: el codigo companion en GitHub permite replicar el entrenamiento en minutos y estudiar el efecto de hiperparametros sobre la exactitud.
- Generacion de datos sinteticos de expresiones aritmeticas para pruebas de otros sistemas, siempre que se validen las salidas por el 78,2 % de exactitud reportado.
- Ejercicios de interpretabilidad: el modelo es lo bastante pequeno para inspeccionar pesos y patrones de atencion en un cuaderno, algo inviable en LLM de gran escala.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exact-match en test retenido (500 expresiones) | 78,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la exactitud por coincidencia exacta sobre el conjunto de test propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en CPU (el ejemplo de la model card carga con `map_location="cpu"`).
- GPU recomendadas: cualquier GPU consumer es sobredimensionada; funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo con carga de `state_dict`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathGPT (bhathri) | 2,24 M | 40 caracteres | Aritmetica entera | MIT | Hugging Face |
| BooleanGPT (bhathri) | no disponible | no disponible | Logica booleana | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Lenguaje general | MIT | Hugging Face |
| Modelos aritmeticos especializados de mayor escala | no disponible | no disponible | Aritmetica | variable | no disponible |

La comparativa con modelos de proposito general no es homogenea: MathGPT esta especializado en una unica tarea y su tamano es dos ordenes de magnitud inferior al de GPT-2 small. No se dispone de datos de benchmarks comparables con alternativas especializadas en aritmetica en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite enteros; no maneja decimales, fracciones ni notacion cientifica.
- Ventana de contexto de 40 caracteres, lo que restringe la longitud de las expresiones que puede procesar.
- Exactitud del 78,2 % en exact-match: aproximadamente una de cada cinco respuestas es incorrecta, por lo que no es apto para calculo fiable en produccion.
- Riesgo de alucinacion aritmetica: al generar caracter a caracter puede producir digitos plausibles pero incorrectos.
- Vocabulario de 18 simbolos: no comprende lenguaje natural ni otros idiomas.
- No se documentan sesgos ni evaluaciones de seguridad; al ser un modelo academico no se han realizado pruebas de robustez.
- Licencia MIT permite uso comercial, pero el modelo no es adecuado para ello dada su baja exactitud y su alcance limitado.
- No se especifican limitaciones de cuantizacion ni formatos alternativos de pesos; solo se distribuye el `state_dict` en `.pth`.

## Enlaces

- Hugging Face: https://huggingface.co/bhathri/mathgpt
- BooleanGPT (modelo companion): https://huggingface.co/bhathri/booleangpt
- Codigo en GitHub: https://github.com/Bhathrinaathan/mathgpt-booleangpt
- Web del autor: https://bhathrinaathan.github.io
