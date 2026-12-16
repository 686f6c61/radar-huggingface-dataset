# kfrancesco1/LoomNano-100K

## Resumen

LoomNano-100K es un transformer minúsculo de 98.112 parámetros entrenado desde cero por el usuario kfrancesco1, publicado en Hugging Face bajo licencia Apache 2.0. Implementa la arquitectura Llama (3 capas, ancho 64, 4 cabezas de atención) y está diseñado para una única tarea muy acotada: manipular secuencias de ocho dígitos mediante cinco operaciones simbólicas (ordenar, copiar, invertir, sumar y restar módulo 10.000).

El modelo no es un asistente generalista ni un LLM conversacional: es un experimento de juguete sobre datos sintéticos que demuestra que una red de menos de 100.000 parámetros puede memorizar y generalizar perfectamente un dominio formal pequeño. Su relevancia es didáctica y de investigación: sirve como caso de estudio de entrenamiento desde cero, tokenización a nivel de carácter/dígito y evaluación exhaustiva en un espacio de entrada cerrado.

El prompt tiene un formato estricto: un símbolo de operación, ocho dígitos y un signo igual, sin espacios (por ejemplo, `S40138491=`). El modelo se carga con Transformers sin código personalizado y funciona en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (3 capas, ancho 64, 4 cabezas) |
| Parametros totales | 98.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP32) |
| Idiomas soportados | No disponible (opera sobre símbolos y dígitos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 3 capas, dimensión de modelo 64 y 4 cabezas de atención, sumando 98.112 parámetros en FP32. Se entrenó desde cero sobre secuencias de dígitos generadas sintéticamente, divididas en 90% entrenamiento, 5% validación y 5% test. Cada par de números de cuatro dígitos permanece en un único split a través de ambos órdenes y de las cinco operaciones, evitando fuga de datos entre particiones.

El autor menciona que se ajustaron los ejemplos de entrenamiento usando errores de ejecuciones anteriores (un esquema iterativo de corrección de fallos). No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; dado el tamaño y la naturaleza del modelo, es razonable asumir que no hubo alineamiento por preferencias, pero no está confirmado en la model card.

## Capacidades

- Manipulación de cadenas de ocho dígitos con cinco operaciones: orden ascendente (`S`), copia (`C`), inversión (`R`), suma (`+`) y resta módulo 10.000 (`-`).
- Suma de dos números de cuatro dígitos con resultado de cinco dígitos y ceros a la izquierda (por ejemplo, `+40138491=` produce `12504`).
- Resta con envoltura modular en 10.000 (por ejemplo, `-00000037=` produce `9963`).
- Generación determinista con decodificación greedy (`do_sample=False`).
- Emisión de token de parada al final de cada respuesta.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Validación de pipelines de entrenamiento desde cero: sirve para comprobar que un flujo completo (tokenizador, arquitectura Llama, entrenamiento supervisado, evaluación) funciona de extremo a extremo antes de escalar a modelos mayores.
- Docencia en arquitecturas transformer: con 98.112 parámetros y 3 capas, el modelo se puede inspeccionar capa por capa en un portátil para explicar atención, embeddings y decodificación autoregresiva.
- Benchmark de juguete para comparar tokenizadores: al operar exclusivamente sobre dígitos y símbolos, permite medir cómo distintos esquemas de tokenización afectan a la precisión en tareas formales cerradas.
- Prueba de infraestructura de despliegue: se puede servir con `text-generation-inference` o `transformers` en CPU para validar endpoints compatibles antes de desplegar modelos grandes.
- Estudio de generalización en dominios cerrados: el espacio de entrada (símbolo × 10^8 combinaciones) es finito y verificable, lo que permite analizar empíricamente qué patrones aprende una red pequeña.
- Referencia negativa en evaluación de alucinación: al ser un modelo de dominio estricto, cualquier salida fuera de formato evidencia fallo de generalización, útil para calibrar métricas de robustez.
- Ejemplo educativo de corrección iterativa de datasets: el autor documenta que ajustó los ejemplos con errores de ejecuciones previas, lo que lo convierte en un caso práctico de curación de datos sintéticos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión en suite de evaluación (114.597 prompts) | 114.597 / 114.597 correctos (incluyendo token de parada) |
| Decodificacion | Greedy (token más probable en cada paso) |
| Cobertura de la suite | Entradas aleatorias, acarreos y préstamos largos, casos límite y ordenaciones difíciles |
| Nota metodologica | Los últimos 45.056 prompts se generaron después de elegir el modelo; algunos tests comparten dígitos entre operaciones, por lo que los resultados están correlacionados |
| Nota metodologica | Ejecuciones con otras semillas aleatorias produjeron errores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB en FP32 (98.112 parámetros × 4 bytes ≈ 392 KB), más el overhead del tokenizador y del runtime de PyTorch.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es sobrada.
- Cabe en cualquier GPU consumer y en Raspberry Pi.
- Opciones de despliegue: `transformers` (con `AutoModelForCausalLM` y `AutoTokenizer`, `trust_remote_code=False`), `text-generation-inference` (el repo está etiquetado como `endpoints_compatible`), y potencialmente `llama.cpp` si se convierte a GGUF, aunque no está documentado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la inferencia en CPU debería ser de milisegundos por prompt.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. LoomNano-100K no tiene equivalentes directos publicados en el ecosistema open source con esta combinación de tamaño (98.112 parámetros), tarea (aritmética y manipulación de cadenas de dígitos) y entrenamiento desde cero. Los modelos de la familia Llama de Meta comparten arquitectura pero difieren en órdenes de magnitud de tamaño y propósito.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-100K | 98.112 | No disponible | Manipulacion de digitos y aritmetica modular | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo acepta el formato estricto símbolo + ocho dígitos + `=`. Cualquier desviación (espacios, longitud incorrecta, símbolo desconocido) produce salidas no fiables.
- La suite de evaluación muestrea solo una parte del espacio de entrada; entradas nuevas pueden fallar.
- Ejecuciones con otras semillas aleatorias durante el entrenamiento produjeron errores, lo que sugiere que la precisión perfecta reportada depende del run concreto.
- Los resultados de la suite están correlacionados porque algunos tests comparten dígitos entre operaciones; la cifra de 114.597/114.597 no debe interpretarse como precisión independiente en todo el espacio.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no tiene utilidad práctica fuera de su dominio de juguete.
- El autor recomienda explícitamente usar una calculadora para verificar la aritmética en producción.
- No se documenta la longitud de contexto máxima; se recomienda no exceder el formato de prompt documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-100K
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
