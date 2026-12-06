# myssss/fontgpt-v2

## Resumen

fontgpt v2 es un modelo autoregresivo de 144,2 millones de parámetros, con arquitectura transformer decoder-only, desarrollado por el usuario myssss (publicado también bajo el alias tenzer0). Su tarea no es generar texto, sino dibujar glifos tipográficos como contornos Bézier: dado un TTF u OTF de referencia y unas pocas letras de muestra, genera el resto de caracteres en el mismo estilo. Es, por tanto, un modelo de generación de fuentes (font synthesis) entrenado sobre secuencias de hasta 16 glifos de una misma familia.

Es la sucesión de fontgpt v1.5, con el que comparte el tokenizador outline2, lo que permite comparar directamente las pérdidas entre ambas versiones. Respecto a v1.5 incorpora cambios de arquitectura y de datos: una única capa de cross-attention en lugar de una por capa, una etiqueta de carácter en cada posición, la eliminación de 5.654 fuentes de entrenamiento que casi copiaban fuentes de evaluación, y el doble de tiempo de entrenamiento (unos 3,4 mil millones de tokens). El modelo se distribuye con pesos en formato PyTorch (`.pt`), no en safetensors ni GGUF.

La relevancia actual es de nicho pero concreta: automatiza una parte costosa del diseño tipográfico (la extensión de un alfabeto a partir de unas pocas letras maestras) y lo hace con un modelo pequeño que corre en CPU, sin necesidad de GPU dedicada. La licencia es "other", lo que obliga a revisar los términos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con una capa de cross-attention sobre el texto del carácter |
| Parámetros totales | 144,2 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.560 tokens por secuencia |
| Tipos de cuantización | no disponible (pesos distribuidos en precisión nativa, sin versiones cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre glifos y etiquetas de carácter, no sobre texto libre) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`, claves `model`, `model_config`, `data_config`, `merges`, `sources`, `step`) |
| Tamaño del repositorio | 0,6 GB |
| Paso de entrenamiento final | 24.200 |
| Ventana por glifo | hasta 16 glifos por secuencia, cada uno condicionado en su carácter |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 144,2 M de parámetros que genera glifos como secuencias de tokens de contorno Bézier mediante el tokenizador outline2 (el mismo de v1.5). Cada posición de la secuencia recibe una etiqueta que indica qué letra se está dibujando, y una única capa de cross-attention lee la representación textual del carácter; en v1.5 había una capa de cross-attention en cada capa del transformer. Una secuencia contiene hasta 16 glifos de una misma fuente, lo que permite al modelo condicionarse sobre el estilo de la familia mientras dibuja cada carácter.

El entrenamiento se realizó sobre unos 3,4 mil millones de tokens, el doble que la versión anterior. La mitad de las secuencias agrupan glifos que comparten partes (trazos o componentes reutilizables), lo que refuerza el aprendizaje de estructura tipográfica. Se eliminaron 5.654 fuentes de entrenamiento que casi copiaban fuentes del conjunto de evaluación para evitar filtración. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación. Entre las correcciones técnicas destaca que las puertas de atención leen 16 canales, lo que evita que la cross-attention se congele (en v1.5 había ocurrido en 10 de sus 16 capas). La decodificación admite tres modos deterministas o estocásticos: greedy, median (por defecto, toma la mediana de la distribución para coordenadas y tensiones de curva) y muestreo con temperatura.

## Capacidades

- Generación de glifos tipográficos como contornos Bézier a partir de unos pocos glifos de referencia de la misma fuente.
- Condicionamiento por carácter: cada glifo se dibuja sabiendo qué letra representa.
- Estilo consistente dentro de una secuencia de hasta 16 glifos de una misma familia.
- Salida en SVG (contornos Bézier, eje y hacia abajo, línea base en y = 0) y exportación a TTF.
- Generación de láminas de especimen (PNG) con referencias, glifos dibujados y comparación con los originales.
- Decodificación con máscara de gramática de contorno, presupuesto de tokens por glifo (900 por defecto) y selección mediana de coordenadas.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM de texto.
- No se documentan capacidades multilingües en el sentido habitual; el alcance es tipográfico.

## Casos de uso

- Extensión de alfabetos incompletos: un diseñador parte de unas pocas letras maestras de una fuente y el modelo dibuja el resto de glifos en el mismo estilo, reduciendo el trabajo manual de trazado.
- Prototipado rápido de familias tipográficas: generar especímenes en PNG y SVG para evaluar la coherencia visual de una fuente antes de invertir en el diseño completo.
- Creación de fuentes para scripts o alfabetos con pocos glifos de referencia, siempre que el modelo haya visto estilos similares durante el entrenamiento.
- Generación de variantes estilísticas: usar distintos conjuntos de referencias (`--refs`) para explorar cómo se propaga un estilo concreto al resto del alfabeto.
- Integración en pipelines de diseño con fontTools: los SVG y TTF generados pueden procesarse posteriormente con herramientas tipográficas estándar para ajustes finos.
- Investigación en generación de formas vectoriales: el modelo y su tokenizador outline2 sirven como base para experimentos de modelado autoregresivo de geometría Bézier.
- Automatización de tareas de relleno en estudios pequeños: con 15 a 35 segundos por glifo en 4 núcleos de CPU, es viable generar lotes de glifos sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados comparan v2 con v1.5 sobre las mismas filas de evaluación, glifo a glifo. La métrica de forma es el IoU estricto de cada dibujo con el glifo real, sin alineación de posición; un dibujo truncado por el presupuesto de tokens puntúa 0 (entre 94 y 95 de 5.758 en ambos modelos).

| Métrica | v1.5 | v2 | Cambio |
|---|---|---|---|
| Pérdida de test (nats por token, glifos retenidos de fuentes de entrenamiento) | 1,694 | 1,645 | -0,049 |
| unseen-6 (nats por glifo; 64 fuentes retenidas, 5.898 glifos) | 107,44 | 103,65 | -3,79 |
| pool (nats por glifo; 287 fuentes nunca entrenadas, 24.101 glifos) | 106,64 | 102,05 | -4,59 |
| Dibujos con `--decode greedy` (64 fuentes retenidas, 5.758 glifos) | 0,5003 | 0,5177 | +0,0174 |
| Dibujos con `--decode median` (por defecto, mismos glifos) | 0,5109 | 0,5275 | +0,0166 |

v2 mejora en todas las líneas. Por fuente, unseen-6 mejora en 64 de 64 fuentes y los dibujos con decodificación mediana en 57 de 64. En las 22 fuentes retenidas sin copia cercana en entrenamiento, las ganancias se mantienen: -5,3 nats por glifo en unseen-6 y +0,013 en dibujos medianos. El modelo es más débil que v1 en FE64 greedy (0,5177 frente a 0,5216) y queda por debajo de v1 RL (0,5497). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 144,2 M de parámetros; en precisión nativa ocupa del orden de 0,6 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor indica que en GPU es "mucho más rápido" que en CPU, sin cifras concretas.
- CPU: funciona en CPU; el autor reporta 15 a 35 segundos por glifo en 4 núcleos con 3 glifos decodificados juntos, más el tiempo de carga del modelo.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con memoria suficiente para los pesos y el estado de decodificación.
- Opciones de despliegue: el repositorio incluye un CLI propio (`generate.py`) y código de modelo y decodificador en `code/`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de pesos.
- Throughput: no disponible más allá de la cifra de CPU indicada; decodificar listas de glifos más largas reduce el coste por glifo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fontgpt v2 | 144,2 M | 2.560 tokens | Generación de glifos Bézier | other | Hugging Face (myssss/fontgpt-v2) |
| fontgpt v1.5 | no disponible | no disponible | Generación de glifos Bézier (mismo tokenizador) | other | Hugging Face (tenzer0/fontgpt-v1.5) |
| fontgpt v1 / v1 RL | no disponible | no disponible | Generación de glifos Bézier | no disponible | Referenciado en la model card |

La comparación se limita a las versiones previas del mismo autor, que son las alternativas documentadas en la información disponible. No se dispone de datos sobre otros modelos de generación de fuentes comparables.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial o de redistribución de los pesos o de las fuentes generadas.
- Riesgo de imitación de estilos: aunque se eliminaron 5.654 fuentes de entrenamiento que casi copiaban fuentes de evaluación, el modelo puede reproducir de cerca estilos vistos durante el entrenamiento; conviene verificar la originalidad de las salidas.
- Calidad variable: el IoU medio de forma ronda 0,52 en la evaluación, lo que implica que una parte sustancial de los glifos generados no coincide con precisión con el original y requiere revisión humana.
- Truncamiento: el presupuesto de tokens por glifo (900 por defecto) puede cortar dibujos complejos, que puntúan 0 en la evaluación (94 a 95 de 5.758 glifos en ambos modelos).
- Dependencia de las referencias: los caracteres de `--refs` deben existir en la fuente y tener contornos; la calidad del resto depende de la elección de referencias.
- Cobertura limitada: el modelo está entrenado sobre fuentes tipográficas concretas; el rendimiento en alfabetos o estilos alejados de la distribución de entrenamiento no está caracterizado.
- Sin benchmarks de texto: no es un modelo de lenguaje y no debe evaluarse ni desplegarse como tal.
- Documentación incompleta: la model card no detalla composición del dataset, sesgos ni idiomas; estos datos figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myssss/fontgpt-v2
- Modelo predecesor v1.5: https://huggingface.co/tenzer0/fontgpt-v1.5
- Repositorio de assets y gráficas: https://huggingface.co/tenzer0/fontgpt-v2/resolve/main/assets/logo.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
