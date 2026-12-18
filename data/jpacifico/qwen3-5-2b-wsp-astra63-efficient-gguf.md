# jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient-GGUF es la version cuantizada en Q4_K_M del modelo jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient, una variante de Qwen/Qwen3.5-2B obtenida mediante weight-space programming (WSP) sin entrenamiento adicional. El autor, jpacifico, aplico la herramienta WSP-Harness impulsada por GPT-6.3 Astra para modificar unicamente cuatro neuronas de la capa final, alterando 24.567 pesos (0,00108 % del total del modelo). El objetivo es reducir la verbosidad del razonamiento en modo thinking manteniendo la precision.

El modelo base tiene 1.881.825.088 parametros y una ventana de contexto maxima de 262.144 tokens segun la model card. Esta version GGUF esta pensada para inferencia local con llama.cpp y herramientas compatibles, y es solo de texto: no incluye el proyector de vision del modelo original. Segun las mediciones del autor en BF16, la edicion reduce un 71 % los tokens generados en GSM8K con precision comparable, un 76 % la energia de GPU por cada 1.000 respuestas y mejora 19 puntos porcentuales la precision en MATH-500 (de 63,1 % a 82,1 %).

Es relevante ahora porque demuestra que una intervencion minima en el espacio de pesos puede mejorar la eficiencia del razonamiento en modelos pequenos sin reentrenar, y porque la version cuantizada Q4_K_M hace viable ejecutar un modelo de 2B con razonamiento extendido en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles de capas no disponibles) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo en llama.cpp; el autor recomienda -c 16384 para los razonamientos evaluados) |
| Tipos de cuantizacion | Q4_K_M (sin importance matrix); otros niveles en el repositorio de mradermacher |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde BF16 con convert_hf_to_gguf.py y cuantizado con llama-quantize) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros, y no ha recibido entrenamiento adicional. La modificacion se realizo con weight-space programming mediante WSP-Harness: GPT-6.3 Astra edito cuatro neuronas de la capa final, cambiando 24.567 pesos (0,00108 % del modelo). No se especifica en la informacion disponible la composicion del dataset original de Qwen3.5-2B ni si hubo RLHF o DPO en su entrenamiento.

La innovacion tecnica destacable es el propio metodo WSP aplicado a un modelo pequeno para mejorar la eficiencia del razonamiento: con thinking activado, el modelo genera menos tokens en problemas matematicos y, segun el autor, obtiene mejor precision en MATH-500. La edicion cambia valores de pesos, no su numero, por lo que el consumo de memoria a igual contexto es identico al del Qwen3.5-2B original en Q4_K_M. La cuantizacion se hizo con llama-quantize en Q4_K_M sin importance matrix; la model card no indica el build o commit exacto de llama.cpp utilizado.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento con modo thinking activable mediante `--reasoning on` en llama.cpp.
- Resolucion de problemas matematicos (GSM8K, MATH-500) con menos tokens de razonamiento que el modelo base.
- Generacion de codigo: no se documenta de forma especifica en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking permite cadenas de razonamiento, pero no se detallan capacidades de agente.
- Capacidades multilingues limitadas a en y fr segun los metadatos.
- Vision: no incluida en esta GGUF (el proyector de vision esta en el repositorio de mradermacher).
- Contexto largo de hasta 262.144 tokens, aunque el autor recomienda 16.384 para los casos evaluados.

## Casos de uso

- Inferencia local en portatil o sobremesa: con 1,6 GB de pesos cargados y unos 1,93 GB de pico a 4.096 tokens de contexto en CPU, el modelo cabe en equipos con 8-16 GB de RAM y permite razonamiento matematico sin GPU dedicada.
- Servidor local compatible con OpenAI: mediante `llama-server` se puede exponer una API chat completions para prototipos, integraciones con clientes existentes y pruebas de pipelines de agentes en local.
- Tutoria de matematicas en ingles: el modo thinking con menos tokens por respuesta reduce el coste por consulta y la latencia percibida, adecuado para aplicaciones educativas con muchas peticiones.
- Evaluacion de tecnicas de edicion de pesos: como referencia reproducible para investigadores que quieran comparar WSP frente a fine-tuning o destilacion en modelos de 2B.
- Procesamiento de documentos largos en ingles o frances: la ventana de hasta 262.144 tokens permite resumen y extraccion sobre textos extensos, siempre que se ajuste `-c` al presupuesto de memoria.
- Chat conversacional multilingue en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, es apto para despliegues donde los datos no pueden salir de la infraestructura.
- Base para cuantizaciones alternativas: el repositorio de mradermacher ofrece otros niveles GGUF y el proyector de vision, util si se necesita vision o menor huella de memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (BF16 salvo donde se indique):

| Benchmark | Modelo | Resultado |
|---|---|---|
| GSM8K (tokens generados) | WSP Astra63 vs Qwen3.5-2B | -71 % de tokens con precision comparable |
| GSM8K (energia GPU por 1.000 respuestas) | WSP Astra63 vs Qwen3.5-2B | -76 % |
| MATH-500 (precision) | Qwen3.5-2B | 63,1 % |
| MATH-500 (precision) | WSP Astra63 | 82,1 % (+19 pp) |
| GSM8K, muestra de 64 preguntas (Q4_K_M) | WSP Astra63 GGUF | 84,4 % de acierto, 1.079 tokens por respuesta de media |
| GSM8K, subconjunto de 39 preguntas con respuesta completa | WSP Astra63 GGUF vs Qwen3.5-2B BF16 | 36 aciertos ambos; 1.086 vs 3.372 tokens de media (-68 %) |

Memoria y velocidad medidas por el autor en Apple M4 (16 GB), solo CPU (`-ngl 0`), pesos cargados en RAM sin mmap, llama.cpp build 13368:

| Contexto (`-c`) | Memoria pico |
|---:|---:|
| 4.096 | 1,93 GB |
| 16.384 | 2,08 GB |
| 32.768 | 2,29 GB |

Velocidad: aproximadamente 44 tokens por segundo en esa CPU, igual que el Qwen3.5-2B original; la mejora esta en la reduccion del numero de tokens generados. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: unos 1,6 GB de pesos cargados; pico de 1,93 GB con contexto de 4.096, 2,08 GB con 16.384 y 2,29 GB con 32.768 (medido en CPU con llama.cpp build 13368).
- Crecimiento por contexto: aproximadamente 12 MB por cada 1.000 tokens reservados al cargar el modelo.
- GPU recomendadas: no se especifican en la informacion disponible; el autor indica que `-ngl 99` habilita GPU (Metal en Apple silicon, CUDA en otras plataformas).
- Cabe en GPU de consumo: si, por el tamano de pesos (1,6 GB en Q4_K_M), cualquier GPU con 4 GB o mas de VRAM deberia poder alojarlo; no hay mediciones publicadas en GPU de consumo concretas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por formato GGUF es compatible con herramientas derivadas como Ollama o LM Studio, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: unos 44 tokens por segundo en CPU Apple M4 (16 GB) con un prompt; no hay datos de throughput en GPU.
- Ajuste de contexto: si no se especifica `-c`, llama.cpp usa el maximo de 262.144 tokens y reserva varios GB adicionales; el autor recomienda `-c 16384` para los razonamientos evaluados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-WSP-Astra63-Efficient-GGUF (este) | 1,88 B | 262.144 tokens | -71 % tokens en GSM8K, MATH-500 82,1 % (BF16) | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-2B | 1,88 B (aprox.) | 262.144 tokens (segun la model card) | MATH-500 63,1 %; referencia base | Apache 2.0 | Hugging Face |
| mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF | 1,88 B | no disponible | Mismo modelo base en otras cuantizaciones, incluye proyector de vision | Apache 2.0 | GGUF en Hugging Face |
| jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient (BF16) | 1,88 B | 262.144 tokens | Evaluacion completa en BF16; MATH-500 82,1 % | Apache 2.0 | Pesos BF16 en Hugging Face |

No se dispone de comparativas con otros modelos de 2B (Llama, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks principales se obtuvieron en BF16; la GGUF Q4_K_M solo se comprobo con una muestra de 64 preguntas de GSM8K, no con una evaluacion completa.
- Las limitaciones de la edicion WSP se heredan: ganancias limitadas en frances, bucles persistentes en problemas dificiles en ingles, una unica trayectoria de edicion y dependencia del presupuesto de generacion y de los ajustes de muestreo.
- El modelo no incluye proyector de vision; es solo de texto.
- Idiomas soportados limitados a ingles y frances segun los metadatos; no se garantiza calidad en castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 2B, es esperable en tareas abiertas.
- La evaluacion de la cuantizacion excluyo 25 de las 64 respuestas del modelo original (24 cortadas por secuencia de parada del script y 1 que alcanzo el limite de 16.384 tokens), por lo que la comparativa de tokens se basa en 39 preguntas.
- Las mediciones de memoria y velocidad corresponden a una sola maquina (Apple M4, 16 GB, CPU) y un solo prompt; variaran con hardware, contexto y ajustes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- La model card no indica el build o commit exacto de llama.cpp usado para cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Modelo base (BF16): https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Otras cuantizaciones y proyector de vision: https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Articulo: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Codigo WSP-Harness: https://github.com/jpacifico/wsp-harness
- llama.cpp: https://github.com/ggml-org/llama.cpp
