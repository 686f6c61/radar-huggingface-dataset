# bhathri/booleangpt

## Resumen

BooleanGPT es un modelo transformer decoder-only de 0,34 millones de parámetros construido desde cero en PyTorch para evaluar expresiones de lógica booleana. Lo desarrolla Bhathrinaathan Muthuramalingam Bhanumathi en el contexto del módulo de Machine Learning (CS7CS4) del M.Sc. en Computer Science (Intelligent Systems) del Trinity College Dublin, curso 2025/26. El modelo recibe una expresión como `(True XOR True) AND False=` y genera el resultado carácter a carácter.

Se trata de un modelo de juguete (0,34 M de parámetros, contexto de 48 caracteres y vocabulario de 19 símbolos) que demuestra la viabilidad de entrenar un transformer desde cero con un dataset sintético de 40.000 expresiones booleanas. Alcanza un 98 % de exact-match en un conjunto de test reservado de 500 expresiones.

Su relevancia es didáctica y de referencia: no compite con modelos de propósito general, sino que sirve como ejemplo reproducible de pipeline completo (tokenizador carácter a carácter, arquitectura GPT, entrenamiento con AdamW y evaluación por exact-match) para quien quiera entender el ciclo de vida de un modelo pequeño y especializado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 3 capas, 4 cabezas, dimensión 96, feed-forward con GELU |
| Parámetros totales | 0,34 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 caracteres |
| Tipos de cuantización | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | en (solo tokens de lógica booleana) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (state_dict) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT con 3 capas, 4 cabezas de atención, dimensión de embedding de 96 y feed-forward con activación GELU. Usa un tokenizador a nivel de carácter con un vocabulario de 19 símbolos que cubre los literales `True`, `False`, los operadores `AND`, `OR`, `NOT`, `XOR`, `NAND`, `NOR`, `XNOR`, los paréntesis, el signo igual, el espacio y el salto de línea. La ventana de contexto es de 48 caracteres, suficiente para las expresiones del dataset.

El entrenamiento se realizó durante 6.000 iteraciones con el optimizador AdamW (lr=1e-3) sobre 40.000 expresiones de lógica booleana, con validación cada 500 pasos. La evaluación se hizo por exact-match sobre 500 expresiones reservadas, obteniendo un 98 % de acierto. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; el modelo genera de forma autorregresiva estándar.

## Capacidades

- Evaluación de expresiones booleanas con los operadores `AND`, `OR`, `NOT`, `XOR`, `NAND`, `NOR` y `XNOR`.
- Generación de texto carácter a carácter restringida al vocabulario de 19 símbolos.
- Manejo de paréntesis anidados dentro del límite de 48 caracteres de contexto.
- Respuesta determinista en formato `expresión=resultado`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso más allá de la evaluación directa.
- No tiene capacidades multilingües: solo entiende los tokens booleanos en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de transformers: el modelo sirve como ejemplo mínimo y reproducible para explicar en clase cómo se entrena un GPT desde cero, con código de carga y generación incluido en la model card.
- Verificación de expresiones booleanas en tests unitarios: puede integrarse como oráculo en pipelines de CI para comprobar la evaluación de expresiones lógicas simples, dado su 98 % de exact-match en el dominio de entrenamiento.
- Generación de datasets sintéticos de lógica: útil como referencia para comparar con generadores simbólicos y detectar discrepancias en expresiones pequeñas.
- Prototipado de tokenizadores carácter a carácter: su vocabulario de 19 símbolos y su contexto de 48 caracteres lo convierten en un banco de pruebas para experimentar con tokenización y ventanas cortas.
- Investigación sobre modelos diminutos: permite estudiar curvas de entrenamiento, sobreajuste y evaluación exact-match en un entorno de cómputo mínimo (CPU).
- Reproducibilidad educativa: al publicarse con licencia MIT y código companion en GitHub, se puede replicar el entrenamiento completo en un portátil para validar resultados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto |
|---|---|---|
| Exact-match en expresiones booleanas | 98 % | 500 expresiones reservadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en punto flotante de 32 bits, dado el tamaño de 0,34 M de parámetros.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna.
- Opciones de despliegue: PyTorch nativo (carga de `booleangpt.pth` con `torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, la generación de 6 tokens en CPU debería ser del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BooleanGPT | 0,34 M | 48 caracteres | Lógica booleana | MIT | Hugging Face |
| MathGPT (bhathri/mathgpt) | no disponible | no disponible | Aritmética | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Texto general | MIT | Hugging Face |

No se dispone de otros modelos directamente comparables en la información proporcionada. MathGPT es el modelo companion del mismo autor y comparte enfoque didáctico, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo evalúa expresiones booleanas con el vocabulario de 19 símbolos; cualquier entrada fuera de ese conjunto producirá resultados inválidos.
- Ventana de contexto de 48 caracteres: expresiones más largas se truncan y la evaluación será incorrecta.
- Tasa de error del 2 % en exact-match: no es fiable como oráculo en producción sin verificación adicional.
- Riesgo de alucinación en entradas malformadas: al ser un modelo generativo, puede producir secuencias sintácticamente válidas pero semánticamente incorrectas.
- Sesgos: no se documentan sesgos sociales, pero el dataset sintético puede introducir sesgos de distribución hacia ciertas formas de expresión.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está pensado para ello por su limitada capacidad.
- No apto para producción: es un proyecto académico sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhathri/booleangpt
- Modelo companion MathGPT: https://huggingface.co/bhathri/mathgpt
- Repositorio de código: https://github.com/Bhathrinaathan/mathgpt-booleangpt
- Página del autor: https://bhathrinaathan.github.io
