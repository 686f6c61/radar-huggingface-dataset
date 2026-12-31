# EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 es una cuantización de precisión mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por EliovpAI. El autor declara que los pesos han sido obtenidos con un proceso propio de GPTQ sobre el checkpoint de 16 bits (revisión 4bc2b405) y que el resultado ocupa 18,5 GB, con una media de 3,59 bits por peso (escalas incluidas): se etiqueta como "4-bit" porque parte de las matrices feed-forward usan 3 bits, mientras que las activaciones se sirven en 8 bits (W4A8, con mezcla internas de 4 y 3 bits).

El objetivo es ejecutar un modelo de aproximadamente 30B parámetros en una única GPU AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, gfx1201) mediante el contenedor Paiton sobre vLLM con ROCm. La model card reporta 262.144 tokens de contexto por defecto, ampliables a 1.048.576, y describe soporte de texto y de imagen cuando el servidor se arranca con la opción `--vision` (la torre de visión se mantiene en BF16, 3,8 GB). Es relevante ahora porque permite desplegar un modelo multimodal de contexto largo en hardware AMD de gama profesional, con decodificación acelerada por un drafter externo (decodificación especulativa) y métricas publicadas de calidad y latencia frente al modelo de 16 bits.

No se facilita información sobre el número exacto de parámetros totales ni activos del modelo base; el recuento de parámetros del repositorio figura como "sin verificar" y el autor avisa explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base transformer, con torre de visión en BF16; la model card no especifica si es denso o MoE) |
| Parametros totales | No disponible (nombre del modelo indica 30B; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens por defecto; hasta 1.048.576 |
| Tipos de cuantizacion | W4A8 con precisión mixta: 4 bits y 3 bits en pesos (media de 3,59 bits por peso, escalas incluidas), activaciones 8 bits; GPTQ con transformada de Hadamard; existe además un conjunto de 3 bits (W3A8) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propietario de Paiton; el autor indica que otros programas no pueden cargarlo); visión en `vision.safetensors` (BF16, 3,8 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (si es transformer denso o MoE, número de capas, anchura, ni mecanismo de atención). Sí indica que se trata de una cuantización del checkpoint de 16 bits de Meta (meta-models/Muse-Glimmer-1.5-30B, revisión 4bc2b405) realizada con un proceso propio de GPTQ y transformada de Hadamard, con precisión mixta: parte de las matrices feed-forward se cuantizan a 3 bits y el resto a 4, con activaciones en 8 bits. El autor aclara que la denominación "4-bit" se aplica al conjunto pese a la media de 3,59 bits por peso.

Respecto al entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO), no hay información en la model card disponible; solo se mencionan parámetros de muestreo recomendados por Meta (temperatura 1.0, top-p 0.95, top-k 64) y distintos niveles de esfuerzo de razonamiento (`reasoning_effort`: low, medium, high, xhigh). En la cuantización destaca el uso de un drafter separado (repositorio Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4) para decodificación especulativa que acelera la generación, así como un conjunto de 3 bits alternativo que sacrifica algo de fidelidad (KL 0,052 frente a 0,048 de este) a cambio de más espacio para caché KV.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo ajustables (`reasoning_effort`: low, medium, high, xhigh, por defecto xhigh).
- Razonamiento matemático: la model card reporta 2.559 aciertos de 2.638 en GSM8K (dos ejecuciones), frente a 2.564 del modelo de 16 bits.
- Generación de código: 321 de 328 en HumanEval y 143 de 175 en LiveCodeBench v6, frente a 322 y 146 del modelo de 16 bits.
- Conocimiento y razonamiento general: 824 de 1.000 en MMLU-Pro, frente a 838 del modelo de 16 bits.
- Procesamiento de imágenes: la torre de visión (BF16, 3,8 GB) se activa con `--vision` en el servidor; el autor reporta 3.119 aciertos de 4.000 preguntas sobre imágenes.
- Contexto largo: ventana por defecto de 262.144 tokens, ampliable hasta 1.048.576; el autor reporta 715.959 tokens disponibles para caché KV con visión y 1.279.705 sin ella en la versión r2.
- Decodificación especulativa mediante drafter externo (DFlash2, cuantizado también a W4A8).
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto por defecto (ampliable a 1M), el modelo puede mantener conversaciones multi-turno o hilos de soporte con historiales muy extensos; el servidor Paiton reporta primer token de 0,14 s para la siguiente pregunta detrás de 128.000 tokens de contexto (versión r2), lo que lo hace viable para chats largos con baja latencia inicial.
- Análisis documental de gran volumen: el contexto de hasta 1.048.576 tokens permite procesar libros, expedientes o contratos completos en una sola petición; el autor reporta 3.176 tokens/s de lectura de prompt con 47.000 tokens en una R9700.
- Revisión y asistencia de código en entornos con hardware AMD: los resultados en HumanEval (321/328) y LiveCodeBench v6 (143/175) lo sitúan cerca del modelo original de 16 bits; puede integrarse en un servidor vLLM con ROCm para autocompletado y revisión de código en equipos con Radeon AI PRO R9700.
- Razonamiento matemático con modo de razonamiento configurable: los niveles de `reasoning_effort` permiten ajustar el coste de cómputo según la tarea, desde respuestas rápidas (medium/low) hasta problemas complejos (xhigh), con 2.559/2.638 en GSM8K como referencia.
- Asistente multimodal con entrada de imagen: arrancando el servidor con `--vision`, el modelo puede responder preguntas sobre capturas, diagramas o documentos escaneados; el autor reporta 3.119 aciertos de 4.000 preguntas sobre imágenes, con 715.959 tokens de caché KV disponibles.
- Despliegue on-premise en hardware no NVIDIA: es la aplicación principal de la cuantización; el conjunto ocupa 18,5 GB y se ejecuta en una única Radeon AI PRO R9700 (32 GB) mediante vLLM+ROCm, con 244,7 tok/s en decodificación con un solo request (con razonamiento) y 863,4 tok/s agregados con 8 requests concurrentes.
- Prototipado de pipeline de decodificación especulativa: el drafter DFlash2 independiente permite evaluar técnicas de especulación en hardware RDNA4 con throughput documentado (221,6 / 393,0 / 621,4 / 863,4 tok/s en total con 1/2/4/8 peticiones).

## Benchmarks y rendimiento

Todos los datos proceden de la model card; el autor indica que las pruebas de calidad (KL y respuestas) se ejecutaron en una AMD Instinct MI355X, no en la R9700, y que las de velocidad usaron una R9700 a 300 W con la imagen de vLLM indicada.

| Benchmark | Modelo 16 bits | Este modelo (r2) |
|---|---|---|
| GSM8K (2 ejecuciones, de 2.638) | 2.564 | 2.559 |
| HumanEval (2 ejecuciones, de 328) | 322 | 321 |
| MMLU-Pro (de 1.000) | 838 | 824 |
| LiveCodeBench v6 (de 175) | 146 | 143 |
| Total de los cuatro (de 4.141) | 3.870 | 3.847 |
| MMLU-Pro, 2.000 preguntas extra a temperatura 0 (vs r1 4-bit / 3-bit) | no disponible | 1.691 (r1: 1.713; 3-bit: 1.719) |
| Las mismas 2.000 a temperatura 1.0 | no disponible | 1.722 (r1: 1.730; 3-bit: 1.701) |

| Métrica de fidelidad | Valor |
|---|---|
| KL a 16 bits en 127 textos de test (mismo token más probable) | 0,048 (92,2 %) |
| KL en 359 textos de razonamiento (mismo token más probable) | 0,030 (93,5 %) |

| Rendimiento (1 x Radeon AI PRO R9700, 300 W) | Valor |
|---|---|
| Decodificación ponderada, 1 petición, con / sin razonamiento | 244,7 / 273,8 tok/s |
| Total, 1 / 2 / 4 / 8 peticiones concurrentes | 221,6 / 393,0 / 621,4 / 863,4 tok/s |
| Lectura de prompt, 47K tokens | 3.176 tok/s |
| Primer token con prompt de 1,7K / 6,1K / 12K / 24K / 47K / 64K tokens | 0,47 / 1,71 / 3,35 / 7,00 / 14,74 / 21,22 s |
| Primer token con prompt de 128K / 256K / 512K tokens | 50,0 / 132 / 391 s |
| Siguiente pregunta detrás de 128K / 256K / 512K tokens | 0,14 / 0,21 / 0,33 s |
| Decodificación con contexto de 128K / 256K / 512K tokens | 131 / 113 / 85 tok/s |

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ocupa 18,5 GB; la torre de visión en BF16 añade 3,8 GB cuando se activa `--vision`. Con todo ello, una GPU de 32 GB aloja el modelo más 1.279.705 tokens de caché KV en modo texto (715.959 con visión, según la model card en r2).
- GPU recomendada: 1 x AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB); los resultados de velocidad se midieron en esa tarjeta a 300 W. El software está pensado para ROCm sobre gfx1201 según las etiquetas del repositorio.
- Compatibilidad con GPU consumer y NVIDIA: no disponible; la model card solo describe ejecución en RDNA4 con Paiton y advierte de que otros programas no pueden cargar este formato.
- Despliegue: exclusivamente vLLM con el plugin/contenedor Paiton (bash models/Muse-Glimmer-1.5-30B/run-muse-glimmer.sh --weights 4bit-r2). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 0,47 s con 1,7K tokens de prompt y 391 s con 512K; decodificación de 244,7 tok/s (una petición, con razonamiento) a 863,4 tok/s totales con 8 peticiones simultáneas; decodificación de 85 tok/s con 512K tokens de contexto.
- Requiere también descargar el drafter de decodificación especulativa desde su repositorio independiente (el launcher lo hace automáticamente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W4A8-mixto, r2) | 30B nominales (sin verificar); pesos 18,5 GB | 262.144 por defecto, hasta 1.048.576 | 3.847/4.141 en la suma de GSM8K, HumanEval, MMLU-Pro y LiveCodeBench v6 | Apache 2.0 | Hugging Face, ejecución solo con Paiton/vLLM sobre ROCm gfx1201 |
| Muse-Glimmer-1.5-30B (16 bits) | 30B nominales (sin verificar) | no disponible en esta ficha | 3.870/4.141 en los mismos cuatro benchmarks | no disponible | meta-models/Muse-Glimmer-1.5-30B |
| Este modelo, revisión r1 (4 bits uniformes) | 30B nominales; pesos 19,5 GB | no disponible | KL 0,032; 1.713/1.730 en 2.000 preguntas difíciles (temp 0 / 1.0) | Apache 2.0 | Hugging Face (mismo repositorio, conjunto r1) |
| Variante 3 bits (W3A8) | 30B nominales | no disponible | KL 0,052; 1.719/1.701 en las mismas 2.000 preguntas | Apache 2.0 | EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 |

No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: 3.847 frente a 3.870 aciertos del modelo de 16 bits en la suma de los cuatro benchmarks, y 1,6 puntos menos en MMLU-Pro. La revisión r1 (4 bits uniformes) obtiene 0,75 puntos más que r2 en 2.000 preguntas difíciles; el autor recomienda r1 si se prioriza precisión en preguntas difíciles.
- El formato es propietario de Paiton: la model card advierte explícitamente de que otros programas no pueden cargarlo. No hay soporte documentado para llama.cpp, Ollama, TGI ni vLLM estándar sin el plugin.
- Restricción de hardware: solo se documenta ejecución en RDNA4 (gfx1201) con ROCm; las métricas de calidad se midieron en una MI355X, no en la R9700, por lo que el rendimiento de calidad en la tarjeta objetivo no está verificado de forma independiente.
- Las imágenes de 24 y 25 de diciembre solo funcionan con la revisión r1; la imagen del 28 de diciembre soporta ambas mediante `--vision`.
- Riesgo de alucinación: no cuantificado en la model card; se recomienda tratar las respuestas con el mismo escrutinio que el modelo base de 16 bits.
- Idiomas soportados no disponibles: la model card no documenta cobertura multilingüe, por lo que el rendimiento fuera del inglés no está garantizado.
- Los resultados de los benchmarks se obtuvieron con el nivel de razonamiento por defecto (xhigh), es decir, con el coste de cómputo más alto; el autor indica que no ha ejecutado el resto de pruebas de QualityBench con este conjunto.
- Pese a la licencia Apache 2.0 del repositorio, el modelo base es de Meta y el autor declara no tener afiliación ni respaldo de Meta; conviene revisar la licencia del modelo base, que no figura en la información disponible.
- El recuento de parámetros no está verificado y el tamaño real del modelo base no está confirmado como denso o MoE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante de 3 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Drafter de decodificación especulativa: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del modelo en GitHub: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Nombres de los conjuntos de pesos: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/muse-glimmer-1.5-30b-rocm10-vllm033-20261228-r2/models/Muse-Glimmer-1.5-30B/README.md#the-sets-and-their-names
- Instrucciones para enviar imágenes: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B#pictures
