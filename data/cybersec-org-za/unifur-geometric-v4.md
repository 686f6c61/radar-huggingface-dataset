# cybersec-org-za/unifur-geometric-v4

## Resumen

Unifur Geometric V4 es un modelo experimental de generación de texto orientado a completar código Python, concretamente una única expresión tras la palabra clave `return`. Lo desarrolla el usuario cybersec-org-za y se publica bajo el identificador `cybersec-org-za/unifur-geometric-v4`. A diferencia de los LLM convencionales, no es un transformer denso de gran escala, sino un modelo de lenguaje causal a nivel de byte (byte-level) con un flujo geométrico y una cabeza de finalización especializada en expresiones Python.

El modelo destaca por su enfoque: está pensado para ejecutarse en CPU sin GPU, sin servicios de inferencia alojados y sin un segundo modelo de lenguaje, usando un runtime propio escrito en Rust (con Burn 0.21) y Python con NumPy. Su objetivo es sugerir la expresión que sigue a `return` a partir de la firma de una función y una descripción en inglés, combinando hasta cuatro operaciones en secuencia cuando el usuario las encadena con la palabra "then".

Es relevante ahora porque explora una alternativa de bajo coste computacional a los modelos de completado de código basados en transformers grandes, con una arquitectura poco convencional (atención lineal intercalada, routing de expertos y representación geométrica de conceptos). No obstante, el propio autor advierte de que el modelo es experimental y que sus resultados fuera de los patrones vistos en entrenamiento son muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Unifur GeometricStudent: modelo de lenguaje causal a nivel de byte con flujo geométrico; tronco de 8 capas, anchura 512, 8 cabezas de query, 2 cabezas de key/value, 3 capas de atención lineal por cada capa de atención densa; routing de expertos con un campo general, 4 capas de expertos y 2 expertos MLP por capa (uno seleccionado por sitio) |
| Parametros totales | 9.012.107 valores exportados (base y campo general) más 563.679 coeficientes de readout ajustados y arrays de soporte |
| Parametros activos | No disponible (expertos MLP con 2 expertos por capa y selección de uno por sitio; no se reporta el recuento activo) |
| Longitud de contexto | 1.024 posiciones de backbone; el front end de completado codifica términos individuales |
| Tipos de cuantizacion | No disponible (pesos nativos del runtime; no se documentan formatos de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Pesos nativos del runtime propio (Rust/Burn); no compatible con carga estándar de Transformers ni con el widget de generación alojado |

## Arquitectura y entrenamiento

La arquitectura, denominada Unifur GeometricStudent, es un modelo de lenguaje causal a nivel de byte con un flujo geométrico añadido. El tronco tiene 8 capas de anchura 512, con 8 cabezas de query y 2 de key/value, e intercala 3 capas de atención lineal por cada capa de atención densa. El routing de expertos consta de un campo general, 4 capas de expertos con 2 expertos MLP por capa y selección de uno por sitio. La representación geométrica usa 16 slots de concepto, con 32 coordenadas por slot, 4 pasos de refinamiento y 64 códigos de concepto anidados configurados. La cabeza de finalización dispone de 448 anclas de término y 211 direcciones de operación normalizadas, y predice bytes por posición.

La tokenización opera sobre 256 valores de byte más símbolos de inicio, fin y padding. El entrenamiento se realizó sobre el dataset `bigcode/the-stack-smol-xl`, según los metadatos del repositorio. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovaciones destacables, el modelo incorpora un adaptador nativo (`runtime/slots.rs`) que lee los vectores de concepto, y un decodificador (`runtime/geometry.py`) que combina posiciones de slot y similitudes, selecciona direcciones de operación aprendidas y predice bytes de expresión. Python se encarga de la sustitución de argumentos, un placeholder numérico por etapa y la regla explícita de secuenciación, además de comprobar la sintaxis y limitar la longitud de salida.

## Capacidades

- Generación de una expresión Python tras `return` a partir de una firma de función y una descripción en inglés.
- Secuenciación explícita de operaciones: reconoce operaciones separadas ("take first 17" y "sum") y construye un árbol de sintaxis Python para que la suma reciba el slice; puede combinar hasta cuatro etapas cuando se encadenan con la palabra "then".
- Sustitución de argumentos y manejo de un placeholder numérico por etapa.
- Comprobación de sintaxis y límite de longitud de salida en el decodificador.
- Abstención: una línea vacía indica que el modelo se abstiene.
- Ejecución local en CPU: no requiere GPU, servicio de inferencia alojado ni segundo modelo de lenguaje.
- No soporta carga estándar de Transformers ni el widget de generación alojado; usa un runtime propio Rust/Python.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso general, visión, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado de expresiones en editores y entornos de desarrollo: dado el esqueleto de una función con docstring en inglés, el modelo sugiere la expresión que sigue a `return`, útil como borrador que el desarrollador revisa antes de aceptar.
- Generación de one-liners de slicing y agregación: para patrones como "take first N then sum", el decodificador reconoce las operaciones y produce `sum(records[:17])`, adecuado para prototipado rápido de utilidades de colecciones.
- Asistencia en notebooks de análisis de datos: el modelo puede proponer expresiones de selección y reducción sobre listas o arrays a partir de una descripción breve en inglés, ejecutándose en CPU sin depender de servicios externos.
- Entornos con restricciones de hardware o de red: al ejecutarse íntegramente en local con NumPy y binarios Rust, encaja en máquinas Linux x86-64 sin GPU donde no se permite enviar código a servicios alojados.
- Evaluación e investigación de arquitecturas geométricas: el modelo y su decodificador sirven como banco de pruebas para estudiar representaciones de concepto, routing de expertos y atención lineal en modelos de código de escala reducida.
- Generación de borradores para tests de expresiones: los 72 casos de prueba públicos incluidos en el repositorio permiten integrar el modelo en pipelines de verificación de sintaxis de expresiones candidatas, siempre con revisión humana.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden coincidencia exacta de árbol de sintaxis de expresión Python dentro de 40 bytes; el evaluador nunca ejecuta el código predicho.

| Conjunto de prueba | Resultado | Interpretación |
|---|---:|---|
| Ejercicios originales | 11/12 | Tareas familiares, con 11 patrones objetivo vistos en entrenamiento |
| Segundo conjunto | 7/12 | Expresiones equivalentes pueden fallar la puntuación estricta de sintaxis |
| Transferencia a descripciones distintas | 15/20 | 16 patrones objetivo eran familiares |
| Ejemplos reales filtrados | 58/237 | 57 coincidencias familiares y un nuevo slice numérico |
| Secuencias explícitas (conjunto de desarrollo) | 16/16 | Conjunto usado para refinar el decodificador |
| Secuencias explícitas (otra comprobación) | 11/12 | Prompts separados fijados antes de los últimos cambios |

Datos adicionales reportados: el estudiante sin decodificador geométrico obtuvo 0/12 en la regresión original, frente a 11/12 del modelo liberado con cabeza geométrica y binder de argumentos. En la colección de instrucciones más amplia, solo 1 de 126 patrones no familiares coincidió. Las comprobaciones secuenciales cayeron a 0/16 y 0/12 al desactivar el paso de composición programado. Un control simple basado en palabras igualó 53/237 casos de instrucción. El autor señala que la evidencia de que la geometría por sí sola mejore el rendimiento es limitada.

## Requisitos de hardware

- CPU Linux x86-64 compatible; no requiere GPU.
- Python con NumPy (probado con Python 3.14.8 y NumPy 2.4.6 en un Intel Core i5-1235U).
- VRAM estimada: 0 GB (inferencia en CPU).
- GPU recomendadas: no aplica; el modelo no usa GPU.
- Cabe en cualquier CPU consumer x86-64 razonablemente moderna; el paquete ZIP de release ocupa 44,6 MB.
- Opciones de despliegue: runtime propio incluido en el ZIP (ejecutables Rust `slots` y `logits`, más `geometry.py` con NumPy). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa de categoría, los modelos de completado de código basados en transformers (por ejemplo, modelos pequeños tipo CodeGen o StarCoder-base) operan con tokenización BPE, se cargan con Transformers y suelen requerir GPU para inferencia práctica, mientras que Unifur Geometric V4 es un modelo byte-level de 9 millones de valores exportados que se ejecuta en CPU con un runtime propio y una tarea restringida a expresiones tras `return`. No se dispone de parámetros, contexto, rendimiento ni licencia de alternativas concretas para tabular.

## Limitaciones y advertencias

- Rendimiento muy limitado fuera de patrones vistos en entrenamiento: solo 1 de 126 patrones no familiares coincidió en la colección amplia de instrucciones.
- Las métricas miden igualdad exacta de árbol de sintaxis dentro de 40 bytes; no miden desarrollo de software completo ni corrección frente a tests unitarios no vistos.
- El evaluador nunca ejecuta el código predicho; las sugerencias deben tratarse como borradores que requieren revisión.
- La evidencia de que la representación geométrica por sí sola aporte mejora es limitada, según el propio autor.
- El modelo está marcado como experimental y su licencia no está disponible, lo que impide confirmar condiciones de uso comercial.
- Solo soporta inglés y una tarea muy acotada (expresiones Python tras `return` con uno a tres parámetros posicionales y docstring opcional en inglés).
- Contexto de backbone limitado a 1.024 posiciones.
- No compatible con la carga estándar de Transformers ni con el widget de generación alojado; requiere el runtime propio y revisar el código y los ejecutables antes de ejecutarlos.
- Riesgo de alucinación en expresiones: puede producir sintaxis válida pero semánticamente incorrecta; el decodificador solo comprueba sintaxis y longitud.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cybersec-org-za/unifur-geometric-v4
- Paquete Linux x86-64: https://huggingface.co/cybersec-org-za/unifur-geometric-v4/resolve/main/unifur-geometric-v4-linux-x86_64.zip?download=true
- Todos los archivos de release: https://huggingface.co/cybersec-org-za/unifur-geometric-v4/tree/main
- Guía de configuración (START.md): https://huggingface.co/cybersec-org-za/unifur-geometric-v4/blob/main/START.md
- Tests públicos (72 casos): https://huggingface.co/cybersec-org-za/unifur-geometric-v4/tree/main/tests
- Repositorio Unifur en GitHub: https://github.com/s-b-repo/unifur
- Sitio del autor (Cyber Sec): https://cybersec.org.za/
- Dataset de entrenamiento: bigcode/the-stack-smol-xl
