# artspg/CoinLM-Genesis-GGUF

## Resumen

CoinLM Genesis es un modelo de lenguaje experimental y paródico publicado por el usuario artspg (repositorio ARTS-Night/CoinLM) cuyo propósito declarado es explorar el límite inferior de una arquitectura Transformer desplegable. No es un modelo entrenado: sus 554 parámetros almacenados se construyen de forma analítica, sin datos de entrenamiento, sin épocas y sin actualizaciones de gradiente. La arquitectura es un Transformer de estilo Llama con un único bloque, dimensión oculta de 2, una cabeza de atención y vocabulario de 263 tokens, serializado en formato GGUF con un peso mínimo de 8.928 bytes.

El modelo genera respuestas binarias (sí/no) de forma pseudoaleatoria. Su relevancia no es funcional sino estructural y educativa: sirve como referencia mínima para validar pipelines de inferencia GGUF, experimentos con WebGPU en navegador y comprobaciones de cumplimiento de dominio de salida, además de como pieza de parodia sobre las narrativas de eficiencia extrema en la industria de los modelos de lenguaje.

La ficha describe sus especificaciones reales y advierte de forma explícita de que el modelo no tiene comprensión semántica, no resuelve tareas útiles y no debe emplearse en producción para ningún caso que requiera calidad de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, 1 bloque |
| Parámetros totales | 554 almacenados (1.080 en la variante Original F32 sin pesos atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F32 y F16 (variantes publicadas); otras no disponibles |
| Idiomas soportados | No disponible (el dominio de salida es binario sí/no) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (safetensors no disponible) |
| Dimensión oculta | 2 |
| Cabezas de atención | 1 (1 KV head) |
| Anchura intermedia FFN | 1 |
| Tamaño de vocabulario | 263 |
| Parámetros exactamente cero | 274 (49,46% de esparsidad) |
| Matrices de salida independientes | 0 (embeddings de entrada y salida atados) |
| Huella GGUF mínima | 8.928 bytes (Compact F16) |

## Arquitectura y entrenamiento

CoinLM Genesis es un Transformer de una sola capa con dimensiones deliberadamente degeneradas: hidden size de 2, una única cabeza de atención y una FFN de anchura 1. Los embeddings de entrada y salida están atados, lo que elimina la matriz de proyección de salida independiente y reduce el recuento de parámetros almacenados en torno a un 48,7% respecto a la variante Original F32. Casi la mitad de los pesos (274 de 554) son exactamente cero, lo que da una esparsidad de pesos del 49,46%.

No hubo entrenamiento en ningún sentido convencional: cero tokens, cero épocas, cero actualizaciones de gradiente, sin optimizador y sin pérdida definida. Los pesos se construyeron analíticamente, presumiblemente para forzar el comportamiento de salida binaria observado. La model card presenta esto como una política de minimización de datos ("privacidad primero") y lo enmarca como una eliminación deliberada del pipeline de entrenamiento. La variante Compact F16 es la de menor tamaño serializado (8.928 bytes); la Original F32 es la que cuenta con validación reportada por usuarios en LM Studio.

## Capacidades

- Generación de respuestas binarias (sí/no) dentro de un dominio de salida restringido.
- Terminación de secuencia mediante EOS observada en el 100% de las pruebas del evaluador de referencia.
- Inferencia en navegador mediante WebGPU (experimental) y referencia en CPU con JavaScript.
- Inferencia solo en CPU y serialización GGUF nativa compatible con el ecosistema llama.
- Construcción del modelo totalmente reproducible a partir de los pesos analíticos.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente, matemáticas, código, visión ni audio.
- No dispone de capacidades multilingües ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Validación de pipelines GGUF: sirve para comprobar que un cargador GGUF, un tokenizador o un runtime interpretan correctamente cabeceras, tensores atados y vocabularios pequeños antes de pasar a modelos reales.
- Pruebas de integración de WebGPU en navegador: el modelo es lo bastante pequeño (8.928 bytes) para verificar el flujo completo de descarga, verificación SHA-256 de pesos y evaluación en el cliente sin coste de infraestructura.
- Test de conformidad de dominio de salida: útil como caso de prueba para verificar que un sistema de enmascaramiento o gramática restringida limita la generación a un conjunto finito de tokens (sí/no).
- Docencia y divulgación: permite ilustrar en clase qué es un Transformer, qué son los pesos atados y por qué el tamaño de parámetros no implica capacidad, con un artefacto inspeccionable byte a byte.
- Referencia de parodia y crítica: sirve como contraejemplo en artículos sobre métricas de eficiencia estructural y sobre afirmaciones de "modelos ultraligeros".
- Pruebas de terminación EOS y de robustez de decodificación: con 10.000 ensayos de muestreo reportados y 0 salidas inesperadas, es un banco de pruebas para validar lógica de parada en runtimes.
- Verificación de reproducibilidad: al no depender de datos ni de entrenamiento, permite comprobar que una build de pesos produce exactamente la misma distribución de salida.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de evaluación es del evaluador de referencia independiente en NumPy, que mide cumplimiento de dominio, no calidad:

| Métrica | Resultado |
|---|---|
| Ensayos de muestreo | 10.000 |
| Secuencias de entrada | 50 |
| Respuestas YES | 5.010 |
| Respuestas NO | 4.990 |
| Cumplimiento del dominio de salida | 100% observado |
| Terminación EOS | 100% observado |
| Salidas inesperadas | 0 observadas |

La propia model card proyecta una precisión esperada del 50% en preguntas binarias hasta 2050 bajo un supuesto de muestreo aleatorio equitativo, y lo describe como un escenario teórico sin actualizaciones, no como una previsión empírica. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en cualquier cuantización publicada; el fichero más pequeño ocupa 8.928 bytes.
- GPU recomendadas: cualquiera; no requiere acelerador dedicado. Funciona en CPU sin GPU.
- Cabe en cualquier GPU de consumo, incluida una iGPU o un navegador con WebGPU.
- Opciones de despliegue: llama.cpp, LM Studio (validación reportada por usuarios en la variante Original F32), inferencia WebGPU en navegador y referencia en JavaScript/CPU. vLLM, TGI y Ollama no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles de forma medida; por el tamaño, la latencia dominante será la de carga del runtime, no la de cómputo.

## Comparativa con modelos similares

No hay modelos comparables en la misma categoría funcional (parodia binaria de 554 parámetros). Se ofrece una comparación estructural con modelos mínimos reales de la familia Llama, sin implicar equivalencia de capacidad:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoinLM Genesis Compact F16 | 554 | No disponible | GPL-3.0 | GGUF en Hugging Face |
| TinyLlama 1.1B | ~1.100 M | 2.048 tokens | Apache-2.0 | Pesos y GGUF públicos |
| SmolLM2-135M | ~135 M | 8.192 tokens | Apache-2.0 | Pesos y GGUF públicos |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Apache-2.0 | Pesos y GGUF públicos |

La diferencia de escala es de entre dos y tres órdenes de magnitud en parámetros; CoinLM no compite en ninguna tarea de generación útil frente a estas alternativas.

## Limitaciones y advertencias

- No tiene comprensión semántica: el autor lo declara explícitamente. Genera respuestas binarias pseudoaleatorias.
- Precisión esperada del 50% en preguntas binarias, equivalente a azar; inútil para cualquier tarea factual.
- Riesgo de alucinación total por diseño: no hay conocimiento que pueda ser correcto o incorrecto.
- Sin datos de entrenamiento: no hay sesgos aprendidos, pero tampoco cobertura lingüística; el idioma de soporte no está declarado.
- Longitud de contexto no documentada; no debe asumirse ninguna ventana útil.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede ser incompatible con productos propietarios; revisar antes de cualquier integración.
- Etiquetado como experimental y parodia: no apto para producción, atención al cliente ni pipelines que requieran fiabilidad.
- La inferencia WebGPU es experimental y la compatibilidad de hardware no está garantizada.
- La fecha de creación del repositorio (2026-12-03) y el recuento de descargas y likes (0) indican un artefacto reciente y sin adopción verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artspg/CoinLM-Genesis-GGUF
- Sitio oficial: https://arts-night.github.io/CoinLM/
- Demo WebGPU: https://arts-night.github.io/CoinLM/#demo
- Repositorio GitHub: https://github.com/ARTS-Night/CoinLM
- Notebook de Colab: https://colab.research.google.com/github/ARTS-Night/CoinLM/blob/main/notebooks/CoinLM_Demo.ipynb
- Directorio de datos (Open Data Initiative): https://github.com/ARTS-Night/CoinLM/tree/main/data
