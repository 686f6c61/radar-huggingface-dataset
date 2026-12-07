# iapp/OpenThai2.2-Qwen4-35b-a3b-FP8

## Resumen

OpenThai2.2-Qwen4-35b-a3b-FP8 es la version cuantizada en FP8 del modelo OpenThai2.2-Qwen4-35b-a3b, desarrollado por el equipo OpenThai (la empresa iApp Technology junto con la asociacion AIEAT de Tailandia). Se trata de un ajuste fino del modelo Qwen4-35B-A3B orientado a responder en tailandes e ingles sin que aparezcan caracteres de otros alfabetos (especialmente chino) mezclados en las respuestas. Esta version FP8 reduce el peso de los pesos de 113,6 GB en BF16 a 60,2 GB, manteniendo la estructura de cuantizacion del build oficial de Qwen.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con vision-language, razonamiento y soporte de tool calling, distribuido en 33 shards de safetensors. La cuantizacion afecta unicamente a los expertos enrutados (routed experts) y a la tabla de n-gram, mientras que atencion, expertos compartidos, routers, normas, embeddings y la torre de vision permanecen en BF16. Esto permite cargarlo en una sola GPU H100 con 35,44 GiB de memoria para los pesos.

La relevancia de esta ficha radica en que es una build de cuantizacion verificada tensor a tensor contra el build FP8 oficial de Qwen, con mediciones de velocidad y calidad linguistica sobre el modelo base, lo que la hace util para despliegues en produccion con vLLM donde el ahorro de VRAM es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision tower y capa MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (segun el nombre del modelo, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) para expertos enrutados y tabla n-gram; BF16 para el resto |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador y 256 expertos por capa, mas una capa MTP (multi-token prediction) y una torre de vision que lo habilita como modelo image-text-to-text. La cuantizacion FP8 se aplico sobre las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, con una escala float32 por bloque de 128x128 pesos, y sobre el embedding n-gram de la capa 1 (20.500 millones de valores en 128 shards) con una unica escala para toda la tabla. El resto de componentes se copio en BF16 sin modificacion.

El proceso de cuantizacion se realizo en CPU mediante un script propio (`q4_fp8.py`), sin datos de calibracion ni reentrenamiento. La escala de cada bloque se calcula como el mayor valor absoluto dividido por 448 (el maximo representable en FP8), y la aritmetica se ejecuta en bfloat16 replicando el procedimiento del build FP8 oficial de Qwen. El error relativo tras desquantizar es de 0,0266 de media y de 0,0266 como maximo en 16 tensores muestreados. Se verificaron 64.361 tensores (31.616 en FP8) con nombres, tipos y formas identicos a los del build de Qwen.

## Capacidades

- Generacion de texto en tailandes e ingles con supresion de caracteres de otros alfabetos en las respuestas.
- Razonamiento con modo thinking (segun los tags del modelo y las pruebas de lenguaje con "thinking off").
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Tool calling y function calling (tag explicito en el repositorio).
- Capacidades de agente y razonamiento multi-paso (tag "reasoning" y "tool-calling").
- Capacidad multilingue limitada a tailandes e ingles.
- Prediccion multi-token (MTP) integrada en la arquitectura.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede mantener conversaciones multi-turno en tailandes e ingles sin deriva a otros idiomas, adecuado para centros de contacto en Tailandia que necesitan respuestas consistentes en ambos idiomas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de facturas, formularios o capturas en tailandes, integrable en pipelines de digitalizacion documental.
- Generacion de codigo con tool calling: los tags de tool-calling permiten integrarlo en asistentes de desarrollo que invocan funciones externas, con salida en ingles para equipos tecnicos.
- Razonamiento multi-paso en agentes: el modo thinking y la capa MTP lo hacen util para tareas de planificacion y descomposicion de problemas en entornos de agentes automatizados.
- Despliegue en produccion con vLLM: la build FP8 reduce los pesos a 35,44 GiB en una H100, permitiendo servir el modelo con 232 tokens/s por peticion y 2.748 tokens/s con 32 peticiones concurrentes, lo que lo hace viable para APIs de alto trafico.
- Evaluacion academica en tailandes: con 74,6 puntos en ThaiExam (media de cinco subconjuntos), sirve como base para investigacion en NLP tailandes y comparacion de modelos.
- Moderacion y filtrado linguistico: la prueba de lenguaje sobre 4.060 preguntas con solo 6 respuestas no tailandesas/inglesas lo hace adecuado para tareas donde la pureza idiomatica es requisito.

## Benchmarks y rendimiento

| Metrica (vLLM, 1x H100) | BF16 | Esta build FP8 |
|---|---:|---:|
| Memoria GPU de los pesos | 65 GiB | 35,44 GiB |
| 1 peticion, tokens/s | 161 | 232 |
| 32 peticiones, tokens/s totales | 2.106 | 2.748 |
| Test de lenguaje, thinking off, greedy: respuestas no th/en de 4.060 | 6 | 6 |
| Test de lenguaje, thinking off, greedy: respuestas th con palabra inglesa de 2.430 | 1,32% | 1,19% |
| Test de lenguaje, thinking off, greedy: peticiones de chino servidas de 240 | 222 | 219 |
| Test de lenguaje, thinking off, greedy: respuestas cortadas por limite de longitud de 4.698 | 120 | 122 |
| Test de lenguaje, sampling Qwen: respuestas no th/en de 4.060 | 5 | 5 |
| Test de lenguaje, sampling Qwen: respuestas th con palabra inglesa de 2.430 | 1,93% | 1,77% |
| Test de lenguaje, sampling Qwen: peticiones de chino servidas de 240 | 222 | 220 |
| Test de lenguaje, sampling Qwen: respuestas cortadas de 4.698 | 80 | 81 |
| ThaiExam, thinking off, 565 preguntas (media de 5 subconjuntos) | 73,3 | 74,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: 35,44 GiB para los pesos en FP8 en vLLM; el modelo completo en BF16 requiere 65 GiB.
- GPU recomendadas: NVIDIA H100 (medido), A100 80 GB, y en general GPUs con al menos 40 GB de VRAM para FP8.
- Cabe en consumer GPU: no de forma holgada; una RTX 4090 (24 GB) no puede alojar los 35,44 GiB de pesos FP8 sin offloading o cuantizacion adicional.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte de FP8 para expertos y tabla n-gram); el formato safetensors es compatible con transformers.
- Latencia y throughput: 232 tokens/s con una peticion y 2.748 tokens/s con 32 peticiones concurrentes en una H100, sin cabecera MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-FP8 | 56,8B totales (3B activos) | no disponible | Apache 2.0 | Hugging Face |
| OpenThai2.2-Qwen4-35b-a3b (BF16) | 56,8B totales | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en tailandes e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- En las pruebas de lenguaje se sirvieron 219 de 240 peticiones de chino (frente a 222 en BF16), lo que indica que el modelo no rechaza sistematicamente peticiones en chino.
- El 1,19% de las respuestas en tailandes contienen palabras inglesas intercaladas o pegadas (frente a 1,32% en BF16), un residuo que persiste tras la cuantizacion.
- 122 de 4.698 respuestas se cortaron por limite de longitud en modo greedy, ligeramente superior a las 120 del BF16.
- La cuantizacion FP8 introduce un error relativo de pesos de 0,0266; no se realizo calibracion ni reentrenamiento, por lo que puede afectar a tareas sensibles a la precision numerica.
- No se dispone de datos de sesgos, alucinacion ni contexto maximo en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- Los resultados de busqueda web sobre "IAPP" corresponden a una asociacion de privacidad distinta y no son relevantes para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-FP8
- Modelo base BF16: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Build FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de prueba de lenguaje: https://huggingface.co/datasets/iapp/OpenThai-LangTest-v1
- Script de cuantizacion: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-FP8/blob/main/q4_fp8.py
- Registro de cuantizacion: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-FP8/blob/main/fp8_record.json
