# brian920128/Muse-Glimmer-1.5-30B-W3-Mixed-3.7bit-QAD

## Resumen

Muse-Glimmer-1.5-30B-W3-Mixed-3.7bit-QAD es una cuantización de precisión mixta no oficial del modelo de texto y visión meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario brian920128. No está producida ni respaldada por Meta. El modelo comprime las lineales de las capas decodificadoras del transformer de texto a una media de 3,7 bits por peso, lo que reduce los 25,2B pesos de esas matrices a 11,6 GB y sitúa el repositorio completo en 20,9 GB.

La distribución no es uniforme: 210 matrices usan un formato W3 de 3,25 bits basado en el codebook Lloyd-Max de 8 niveles de sharar, 102 matrices de `q/gate/o_proj` y del MLP se elevan a NVFP4 (4,5 bits) y las 104 matrices `k_proj` y `v_proj` se mantienen en FP8 (8 bits). Embeddings, normas, `lm_head` y la torre de visión permanecen en BF16 sin cambios.

Es relevante porque demuestra que una cuantización agresiva combinada con destilación consciente de la cuantización (QAD) permite conservar casi por completo el rendimiento del BF16 en razonamiento, código y matemáticas, manteniendo una divergencia KL de 0,0280 nats por token. La contrapartida principal es operativa: el formato W3 no tiene kernel en transformers ni en vLLM, por lo que hay que reconstruir un checkpoint BF16 antes de ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 30B en el modelo base; 25,2B pesos cuantizados en las lineales de las capas decodificadoras |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3 (3,25 bits/peso, codebook Lloyd-Max de 8 niveles, escala E4M3 por cada 32 pesos, escala FP32 por fila), NVFP4 (4,5 bits/peso, códigos E2M1, escala E4M3 por cada 16 pesos, una escala FP32) y FP8 (8 bits/peso, E4M3 con escala FP32 por fila); media de 3,7 bits/peso |
| Idiomas soportados | no disponible de forma explícita; hay evaluaciones en inglés y en chino tradicional |
| Licencia | Apache 2.0, sujeta además a la Muse Glimmer 1.5 Usage Policy del modelo base |
| Formato de pesos | safetensors empaquetados en `w3/layer_NN.safetensors` y tensor BF16 restantes en `rest/*.safetensors`; requiere de-cuantización a BF16 para ejecutarse |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador de texto y torre de visión, de aproximadamente 30B parámetros. En esta versión solo se cuantizan las lineales de las capas decodificadoras del texto; la torre de visión, los embeddings, las normas y `lm_head` conservan su precisión BF16 original. La cuantización se aplica en tres grupos: W3 con el codebook de 8 niveles Lloyd-Max de sharar para 210 matrices, NVFP4 para 102 matrices entre `q/gate/o_proj` y el MLP, y FP8 para la totalidad de `k_proj` y `v_proj` (104 matrices). El criterio de asignación fue ordenar los grupos por cuánto cae la divergencia KL por byte adicional al restaurarlos a BF16.

El proceso de entrenamiento se desarrolla en tres fases. Primero se generó un modelo todo-3-bit mediante GPTQ seguido de destilación consciente de la cuantización (QAD). Después se subieron a NVFP4 las matrices más sensibles, aplicando GPTQ desde los pesos originales, hasta alcanzar una media de 3,7 bits. Por último se ejecutó una segunda QAD sobre 50,4 millones de tokens de respuesta (45,0M de conversaciones excluidas de la primera QAD y 5,5M en chino tradicional), en 1.226 pasos de 32 secuencias de hasta 4.096 tokens. En esta fase solo se entrenaron las matrices W3 mediante un estimador straight-through con escalas de grupo fijas y ganancias por fila, con AdamW a una tasa de aprendizaje de 2e-5 (1e-4 para las ganancias), 20 pasos de calentamiento y decaimiento coseno hasta el 10%. Las matrices NVFP4 y FP8 permanecieron congeladas: un intento previo de entrenar también las NVFP4 hizo subir la KL de entrenamiento de 0,033 a 0,083 en 570 pasos. El entrenamiento consumió 1 hora y 45 minutos en 16 GPU H200 con FSDP2, y solo cambió el 0,38% de los códigos W3.

## Capacidades

- Generación de texto y razonamiento de alto nivel, con modo de razonamiento ajustable (`reasoning effort`) desde bajo hasta muy alto.
- Resolución de problemas de matemáticas, tanto en inglés (GSM8K) como en contexto multilingüe (MGSM, 11 idiomas evaluados).
- Generación y razonamiento sobre código, evaluado con LiveCodeBench v6 y HumanEval.
- Conocimiento científico y de dominio, evaluado con GPQA.
- Seguimiento de instrucciones complejas, evaluado con IFBench.
- Comprensión y generación en chino tradicional, con evaluación específica en TMMLU+.
- Capacidad multimodal de entrada mediante la torre de visión heredada del modelo base, mantenida en BF16.
- Soporte multilingüe parcial: las métricas publicadas cubren inglés y chino tradicional, y MGSM abarca 11 idiomas.

## Casos de uso

- Evaluación de razonamiento científico de alta exigencia: el modelo mantiene el 88,4% de GPQA igual que el BF16, por lo que sirve para prototipos de asistencia en investigación sin necesidad de GPU de gran memoria durante la inferencia tras de-cuantizar.
- Generación de código en pipelines de revisión: con un 84,0% en LiveCodeBench v6, ligeramente por encima del BF16, es adecuado para tareas de resolución de problemas algorítmicos y revisión automatizada dentro de un flujo de integración continua.
- Asistencia matemática educativa multilingüe: mantiene el 92,8% en MGSM en 11 idiomas, igual que el BF16, lo que permite desplegarlo en escenarios de resolución de problemas con cobertura idiomática amplia.
- Atención en chino tradicional: conserva un 85,1% en TMMLU+, con una caída de solo 0,5 puntos frente al BF16, y una mejor alineación de distribución (KL de 0,0585 frente a 0,1176 del modelo todo-3-bit), lo que lo hace viable para aplicaciones localizadas en Taiwán, Hong Kong u otras regiones de chino tradicional.
- Procesamiento multimodal ligero: la torre de visión permanece en BF16 sin cambios, de modo que el modelo conserva la capacidad de describir imágenes y extraer información visual del modelo base.
- Investigación sobre cuantización y destilación: el repositorio incluye `report.json`, `eval_kl.json`, `eval_kl_zh.json` y `eval_kl_untrained.json` con la configuración completa, el formato de cada matriz, estadísticas y la KL por paso, útiles para reproducir o extender el método.
- Base para obtener variantes de menor tamaño: los pesos W3 con codebook de 8 niveles pueden servir de punto de partida para experimentos de cuantización más agresiva o de ajuste con el estimador straight-through.

## Benchmarks y rendimiento

Cercanía al BF16, con teacher forcing sobre 256 conversaciones retenidas de salidas del propio modelo BF16 (444.764 tokens de respuesta) y otras 256 en chino tradicional (293.830 tokens):

| Metrica | Todo 3-bit QAD | Mixto sin entrenar | Mixto + QAD (este modelo) |
|---|---:|---:|---:|
| KL(BF16 ‖ cuantizado), nats/token | 0,0551 | 0,0315 | 0,0280 |
| Coincidencia top-1 | 92,7% | 94,4% | 94,8% |
| KL en chino tradicional | 0,1176 | 0,0719 | 0,0585 |
| Coincidencia top-1 en chino tradicional | 88,6% | 91,1% | 92,0% |

Benchmarks difíciles, con muestreo a temperatura 1,0, esfuerzo de razonamiento xhigh y límite de 32.768 tokens, media de dos semillas:

| Tarea | n | BF16 | Todo 3-bit QAD | Mixto sin entrenar | Este modelo | Diferencia vs. BF16 |
|---|---:|---:|---:|---:|---:|---:|
| GPQA | 198 | 88,4% | 86,6% | 86,9% | 88,4% | 0,0 [−2,7, +2,7] |
| IFBench | 300 | 80,3% | 75,5% | 79,8% | 77,5% | −2,8 [−5,6, −0,1] |
| LiveCodeBench v6 | 175 | 83,1% | 80,3% | 80,9% | 84,0% | +0,9 [−1,5, +3,2] |
| Conjunto agregado | 673 | 83,4% | 80,0% | 82,2% | 82,4% | −1,0 [−2,6, +0,6] |

Benchmarks más fáciles, con decodificación greedy, esfuerzo de razonamiento low y una sola ejecución:

| Tarea | n | BF16 | Mixto sin entrenar | Este modelo | Diferencia vs. BF16 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 300 | 97,0% | 97,7% | 97,3% | +0,3 [−1,1, +1,8] |
| HumanEval | 164 | 95,7% | 93,9% | 92,7% | −3,0 [−6,2, +0,1] |
| MGSM (11 idiomas) | 264 | 92,8% | 93,6% | 92,8% | 0,0 [−1,5, +1,5] |
| TMMLU+ (chino tradicional) | 1005 | 85,6% | 86,0% | 85,1% | −0,5 [−2,2, +1,2] |

La segunda QAD acercó el modelo al BF16 pero no cambió de forma medible la puntuación agregada en los benchmarks difíciles (+0,2 puntos [−1,4, +1,8]).

## Requisitos de hardware

- Tamaño del repositorio: 20,9 GB. Los pesos W3 de las capas decodificadoras ocupan 11,6 GB; el resto de tensores permanece en BF16.
- Ejecución directa: el repositorio no es cargable en transformers ni en vLLM porque estos motores no tienen kernels para el formato W3. Es imprescindible ejecutar `dequantize_w3.py` para reconstruir un checkpoint BF16 de aproximadamente 60 GB, proceso que tarda unos minutos en una GPU.
- Memoria tras de-cuantizar: el checkpoint reconstruido ocupa el tamaño completo y reproduce las salidas del modelo cuantizado, pero no sus ahorros de memoria. Para inferencia en BF16 se recomienda hardware con al menos 64 GB de memoria, como A100 80 GB, H100 o H200.
- Precisión y despliegue: una vez reconstruido el BF16, puede usarse exactamente como el modelo base con los motores que lo soporten; no hay datos publicados sobre soporte en llama.cpp, Ollama o TGI para este repositorio.
- Entrenamiento del proceso de QAD: 16 GPU H200 con FSDP2 durante 1 hora y 45 minutos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros cuantizados | Bits por peso | Formato | KL vs. BF16 (nats/token) | GPQA | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (W3 mixed QAD) | 25,2B | 3,7 (media) | W3 + NVFP4 + FP8 | 0,0280 | 88,4% | Apache 2.0 |
| Muse-Glimmer-1.5-30B-W3-QAD (todo 3-bit) | no disponible | 3,0 | W3 | 0,0551 | 86,6% | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | 16 | BF16 | referencia | 88,4% | Apache 2.0 |

Frente al modelo todo-3-bit del mismo autor, esta versión mejora la KL de 0,0551 a 0,0280 nats/token y gana 1,8 puntos en GPQA y 4,2 puntos en IFBench, a cambio de un mayor tamaño de repositorio. Frente al BF16 original, queda a −1,0 puntos en el agregado de benchmarks difíciles, dentro del intervalo de confianza.

## Limitaciones y advertencias

- No es un modelo oficial de Meta y no cuenta con su respaldo; ante cualquier discrepancia, prevalece la documentación del modelo base.
- El formato W3 no tiene kernels en transformers ni en vLLM, de modo que el uso práctico requiere de-cuantización previa a BF16, con lo que se pierde el ahorro de memoria que motivaba la cuantización.
- Tras de-cuantizar, el checkpoint ocupa unos 60 GB, por lo que no cabe en GPU de consumo doméstico sin estrategias adicionales no documentadas.
- Caída medible en IFBench: −2,8 puntos frente al BF16, con el intervalo de confianza [−5,6, −0,1] excluyendo el cero. También hay un descenso de 3,0 puntos en HumanEval, aunque su intervalo incluye el cero.
- La licencia Apache 2.0 del base se complementa con la Muse Glimmer 1.5 Usage Policy, que puede imponer restricciones adicionales de uso; conviene revisarla antes de un despliegue comercial.
- Los idiomas soportados no están documentados de forma explícita; las evaluaciones publicadas se limitan a inglés y chino tradicional, con MGSM cubriendo 11 idiomas en tareas matemáticas.
- Los benchmarks difíciles se midieron con esfuerzo de razonamiento xhigh y un límite de 32.768 tokens, lo que implica un coste de inferencia elevado; los resultados con esfuerzo bajo no se publican.
- Riesgo de alucinación y sesgos: no hay evaluación específica en la información disponible; al ser una cuantización de 3,7 bits, la fidelidad a la distribución del BF16 es alta (94,8% de coincidencia top-1) pero no total.
- La ventana de contexto del modelo base no se detalla en la información disponible, pese a que el entrenamiento de QAD usó secuencias de hasta 4.096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brian920128/Muse-Glimmer-1.5-30B-W3-Mixed-3.7bit-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante todo 3-bit QAD: https://huggingface.co/brian920128/Muse-Glimmer-1.5-30B-W3-QAD
- Dataset de salidas propias para evaluación: https://huggingface.co/datasets/brian920128/Muse-Glimmer-1.5-30B-QAD-SelfOutputs
- Repositorio sharar (codebook Lloyd-Max): https://github.com/abdelfattah-lab/sharar
- Política de uso del modelo base: USAGE_POLICY.md en el repositorio de Hugging Face
