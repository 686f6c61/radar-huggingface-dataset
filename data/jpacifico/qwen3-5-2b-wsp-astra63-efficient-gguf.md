# jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient-GGUF es la version cuantizada en Q4_K_M del modelo jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient, un Qwen3.5-2B de 1.881.825.088 parametros pesos modificado mediante weight-space programming sin entrenamiento adicional. El autor, jpacifico, aplico el harness WSP-Harness con GPT-6.3 Astra para alterar solo cuatro neuronas de la capa final, lo que supone cambiar 24.567 pesos (0,00108 % del total del modelo).

El objetivo de la edicion es la eficiencia del razonamiento: con el modo thinking activado, el modelo en BF16 reduce un 71 % los tokens generados en GSM8K con precision comparable, recorta un 76 % la energia de GPU por cada 1.000 respuestas y mejora 19 puntos porcentuales en MATH-500 (de 63,1 % a 82,1 %). Esta variante GGUF traslada esas ganancias a inferencia local con llama.cpp, con un peso de aproximadamente 1,6 GB en memoria y soporte de contexto de hasta 262.144 tokens.

Es relevante porque demuestra que una intervencion quirurgica sobre los pesos de un modelo pequeno puede mejorar de forma medible la eficiencia del razonamiento sin reentrenar, y porque ofrece una distribucion practica en GGUF para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (maximo del modelo en llama.cpp); 16.384 tokens recomendados para los razonamientos evaluados |
| Tipos de cuantizacion | Q4_K_M (sin importance matrix); otros niveles disponibles en mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde BF16 con convert_hf_to_gguf.py y cuantizado con llama-quantize, commit 7b923e60a) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1.880 millones de parametros. No se ha realizado entrenamiento adicional: la modificacion consiste en weight-space programming, es decir, editar directamente los valores de los pesos. Concretamente, GPT-6.3 Astra, a traves de WSP-Harness, cambio cuatro neuronas de la capa final, lo que afecta a 24.567 pesos (0,00108 % del modelo). La edicion no altera el numero de parametros, por lo que el consumo de memoria a igual contexto es identico al del Qwen3.5-2B original en Q4_K_M.

Los pesos BF16 originales se convirtieron a GGUF con convert_hf_to_gguf.py y se cuantizaron con llama-quantize en Q4_K_M sin importance matrix, usando el commit 7b923e60a de llama.cpp. El GGUF resultante es solo texto: no incluye el vision projector, que esta disponible por separado en el repositorio de mradermacher. No se dispone de datos sobre el dataset de entrenamiento original de Qwen3.5-2B ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento con modo thinking activable mediante la opcion --reasoning on de llama.cpp.
- Razonamiento matematico: mejora de 19 puntos porcentuales en MATH-500 en BF16 (de 63,1 % a 82,1 %) y reduccion del 71 % de tokens en GSM8K.
- Eficiencia computacional: menos tokens generados y menos energia por respuesta en tareas de razonamiento.
- Contexto largo de hasta 262.144 tokens, aunque los razonamientos evaluados caben en 16.384 tokens.
- Inferencia local con llama.cpp y servidor compatible con OpenAI (llama-server).
- No incluye capacidades de vision en esta version GGUF (el vision projector no esta incluido).
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico local: el modelo resuelve problemas de GSM8K y MATH-500 con menos tokens de razonamiento que el Qwen3.5-2B original, lo que permite ejecutarlo en portatiles o equipos de consumo sin GPU dedicada y con menor consumo energetico.
- Asistente conversacional en ingles y frances: con 1,6 GB de pesos en memoria y contexto de 16.384 tokens, cabe en equipos con 8 GB de RAM y ofrece respuestas de texto en dos idiomas.
- Servidor local compatible con OpenAI: llama-server expone una API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento de documentos largos: el contexto de hasta 262.144 tokens permite analizar documentos extensos, aunque el consumo de memoria crece unos 12 MB por cada 1.000 tokens adicionales.
- Evaluacion de tecnicas de weight-space programming: el modelo sirve como caso de estudio reproducible para investigadores que quieran verificar como una edicion minima de pesos sobrevive a la cuantizacion Q4_K_M.
- Prototipado de aplicaciones de razonamiento en entornos con recursos limitados: la reduccion del 68 % de tokens en la muestra cuantizada de GSM8K (1.086 frente a 3.372 de media en las 39 preguntas comparadas) reduce latencia y coste computacional.
- Despliegue en Apple Silicon: medido en un Apple M4 de 16 GB con CPU a unos 44 tokens por segundo y 1,93 GB de memoria pico con contexto de 4.096 tokens.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo en BF16 (modelo completo), no al GGUF cuantizado, salvo la muestra indicada.

| Benchmark | Modelo | Resultado |
|---|---|---|
| GSM8K (BF16, thinking activado) | Qwen3.5-2B-WSP-Astra63-Efficient | 71 % menos tokens generados, precision comparable |
| GSM8K (BF16) | Qwen3.5-2B-WSP-Astra63-Efficient | 76 % menos energia de GPU por 1.000 respuestas |
| MATH-500 (BF16) | Qwen3.5-2B-WSP-Astra63-Efficient | 82,1 % (frente a 63,1 % del original, +19 pp) |
| GSM8K, muestra de 64 preguntas (Q4_K_M) | Qwen3.5-2B-WSP-Astra63-Efficient-GGUF | 84,4 % de acierto, 1.079 tokens por respuesta de media |
| GSM8K, 39 preguntas comparables (Q4_K_M vs BF16 original) | Ambos | 36 aciertos cada uno; el cuantizado uso 68 % menos tokens (1.086 frente a 3.372 de media) |

Nota: la comparacion en Q4_K_M se realizo sobre una muestra pequena (64 preguntas del split de entrenamiento), no sobre el conjunto de test completo. El autor indica que una evaluacion mas completa del modelo cuantizado esta pendiente.

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos ocupan aproximadamente 1,6 GB una vez cargados. Memoria pico medida en CPU con llama.cpp build 13368: 1,93 GB con contexto de 4.096 tokens, 2,08 GB con 16.384 y 2,29 GB con 32.768. El consumo crece unos 12 MB por cada 1.000 tokens de contexto.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que se puede usar -ngl 99 para ejecutar en GPU (Metal en Apple silicon, CUDA en el resto).
- GPU de consumo: cabe en cualquier GPU con al menos 2-3 GB de VRAM libre en Q4_K_M, incluidas GTX 1650, RTX 3050, RTX 4060 y similares, aunque no se han publicado mediciones especificas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y herramientas compatibles con GGUF como Ollama o LM Studio (no verificadas en la informacion disponible).
- Latencia y throughput: aproximadamente 44 tokens por segundo en CPU de un Apple M4 (16 GB), con -ngl 0 y pesos cargados en RAM sin mmap. No se han publicado cifras para GPU.
- Contexto por defecto: si no se especifica -c, llama.cpp usa el maximo de 262.144 tokens y reserva varios gigabytes adicionales; se recomienda -c 16384 para los razonamientos evaluados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-WSP-Astra63-Efficient-GGUF (este) | 1.881.825.088 | Hasta 262.144 tokens | MATH-500 82,1 % en BF16; 71 % menos tokens en GSM8K | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | 1.881.825.088 (aprox.) | Hasta 262.144 tokens | MATH-500 63,1 % en BF16 (referencia del autor) | Apache 2.0 | Hugging Face |
| jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient (BF16) | 1.881.825.088 | Hasta 262.144 tokens | MATH-500 82,1 %; 71 % menos tokens en GSM8K | Apache 2.0 | Hugging Face |
| mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF | 1.881.825.088 | Hasta 262.144 tokens | No disponible | Apache 2.0 | Multiples niveles de cuantizacion y vision projector |

El modelo comparte arquitectura y numero de parametros con Qwen3.5-2B; la diferencia es la edicion de pesos que mejora la eficiencia del razonamiento. Frente a la version BF16, el GGUF Q4_K_M reduce el tamano a aproximadamente 1,6 GB en memoria a costa de una evaluacion menos completa.

## Limitaciones y advertencias

- Los benchmarks del modelo completo se obtuvieron en BF16; el GGUF Q4_K_M solo se verifico en una muestra de 64 preguntas de GSM8K, no en una evaluacion completa.
- Las ganancias de la edicion son limitadas en frances, segun el autor.
- Se observan bucles residuales en problemas dificiles en ingles.
- La edicion se basa en una unica trayectoria de edicion, lo que limita la generalidad de los resultados.
- El rendimiento depende del presupuesto de generacion y de los ajustes de muestreo (el autor usa temp 0.6, top-p 0.95, top-k 20, presence-penalty 1.5).
- Las mediciones de memoria y velocidad se hicieron en una sola maquina (Apple M4, 16 GB, CPU) y con un solo prompt; variaran segun hardware, contexto y ajustes.
- El GGUF es solo texto: no incluye el vision projector.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- El contexto maximo de 262.144 tokens exige reservar varios gigabytes adicionales de memoria si no se limita con -c.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Modelo base en BF16: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Otras cuantizaciones y vision projector: https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Articulo del autor: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Codigo WSP-Harness: https://github.com/jpacifico/wsp-harness
- llama.cpp: https://github.com/ggml-org/llama.cpp
