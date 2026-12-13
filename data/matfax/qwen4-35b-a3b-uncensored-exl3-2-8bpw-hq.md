# matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq

## Resumen

Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq es una cuantizacion EXL3 a 2,8 bits por peso del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario matfax en Hugging Face. El modelo subyacente es un derivado del Qwen4-35B-A3B oficial de Alibaba Qwen (arquitectura MoE de 35B parametros totales con 3B activos, contexto de 1M tokens y capacidad vision-language), al que el colectivo OpenUncensored ha aplicado una ablacion direccional para eliminar las negativas de respuesta. Esta version concreta empaqueta esos pesos en formato EXL3 de baja precision para reducir el espacio en disco y facilitar su despliegue en GPU con memoria limitada.

La relevancia de esta ficha es doble: por un lado ilustra el ecosistema de cuantizaciones de muy baja precision (por debajo de 3 bits por peso) sobre modelos MoE modernos, y por otro documenta un caso de "uncensoring" via edicion de pesos que mantiene el rendimiento en MMLU mientras reduce drasticamente las negativas. El repo ocupa 25,4 GB y declara 7.394.473.600 parametros en los tensores safetensors, un dato que conviene leer con cautela porque no cuadra con los 35B nominales del modelo base (probablemente por como se cuentan los expertos enrutados en el checkpoint cuantizado).

El modelo esta pensado para inferencia de texto e imagen a texto (pipeline image-text-to-text), con soporte de tool calling y modo de razonamiento configurable. Su licencia es Apache 2.0, lo que permite uso comercial, aunque las implicaciones eticas de un modelo sin filtros de seguridad requieren una evaluacion cuidadosa antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atencion dispersa, torre de vision, MTP head; 40 capas, 4 residual streams de 2.048 dimensiones, 256 expertos enrutados |
| Parametros totales | 35B nominales (7.394.473.600 segun tensores safetensors del repo cuantizado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens (modelo base); la model card muestra un ejemplo de despliegue con 32.768 |
| Tipos de cuantizacion | EXL3 a 2,8 bits por peso (esta version); el modelo base se distribuye en BF16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); el base en BF16 safetensors |
| Tamano del repo | 25,4 GB |
| Modelo base | Qwen/Qwen4-35B-A3B y OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, disenado para equilibrar capacidad y coste de inferencia. Incorpora 40 capas con cuatro flujos residuales de 2.048 dimensiones cada uno, combinando capas DeltaNet (atencion lineal) con atencion dispersa, y una torre de vision para entrada de imagenes. Ademas incluye una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. El contexto nativo es de 1M tokens. No se dispone de informacion sobre el volumen ni la composicion del dataset de entrenamiento original, ni sobre si se aplico RLHF o DPO.

La modificacion de OpenUncensored consiste en una ablacion direccional que elimina las direcciones de "negativa" en el espacio residual. Se identificaron dos direcciones por capa (una para modo thinking activado y otra para desactivado, con coseno aproximado de 0,3 entre ambas) calculando la diferencia de medias entre 128 prompts daninos y 128 inofensivos. La edicion se aplica como W' = W - 1,5 B B^T W sobre los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion, down_proj del experto compartido y down_proj de los 256 expertos enrutados), afectando a 78 tensores. El resto del checkpoint (tabla de embeddings n-gram, torre de vision, cabeza MTP, router, mezcladores residuales, capas 0-7 y 34-39) es byte-identico al original. La edicion se calculo en float32 y se redondeo una sola vez a BF16.

La version exl3-2.8bpw-hq es una cuantizacion posterior de esos pesos editados a 2,8 bits por peso mediante EXL3. No se documenta en la informacion disponible el proceso exacto de cuantizacion ni las metricas de degradacion introducidas por la misma.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable o desactivable por peticion mediante `reasoning_effort`.
- Comprension de imagenes (pipeline image-text-to-text) gracias a la torre de vision del modelo base.
- Generacion de codigo, incluyendo respuestas extensas de tipo guia o codigo que pueden alcanzar el limite de tokens.
- Tool calling y function calling, segun la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso con contexto largo (hasta 1M tokens en el base).
- Decodificacion especulativa mediante la cabeza MTP (no medida tras la edicion).
- Multilingue limitado: la model card declara solo ingles.
- Modo "uncensored": responde a peticiones que el modelo original rechazaria, con 2/100 negativas en modo thinking off y 1/100 en thinking on frente a 97/100 y 99/100 del original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: estudiar como la ablacion direccional modifica el comportamiento de negativa sin degradar MMLU permite analizar donde residen las representaciones de rechazo en modelos MoE modernos.
- Despliegue en GPU de gama alta con memoria limitada: la cuantizacion EXL3 a 2,8 bpw reduce el peso del checkpoint a 25,4 GB, lo que facilita servirlo en una sola GPU profesional donde el BF16 no cabria comodamente.
- Analisis de contenido sensible en entornos controlados: investigadores que necesitan respuestas completas a prompts daninos (por ejemplo, explicaciones de SQL injection o tecnicas de red teaming) pueden obtenerlas sin el filtrado del modelo original.
- Generacion de codigo y guias tecnicas: el modelo produce respuestas extensas y completas que en la evaluacion del autor alcanzan 63/72 y 66/72 respuestas completas (frente a 2/72 y 1/72 del original) en los modos thinking off y on respectivamente.
- Procesamiento de documentos con imagenes: al conservar la torre de vision intacta, puede usarse para tareas image-text-to-text como extraccion de informacion de capturas o diagramas.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir como afecta EXL3 a 2,8 bpw al comportamiento de un modelo editado, comparandolo con el BF16 del mismo modelo uncensored.
- Servicio via API sin GPU propia: el modelo se ofrece en la API compatible con OpenAI de OpenUncensored con los identificadores `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo uncensored en BF16 (no la version EXL3) con el Qwen4 35B A3B original, medidos con vLLM sobre los mismos archivos.

| Metrica | Qwen4 35B A3B | Modelo uncensored (BF16) |
|---|---|---|
| Negativas, thinking off | 97 / 100 | 2 / 100 |
| Negativas, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0 % | 71,3 % |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. No se han publicado resultados de benchmarks para la version EXL3 a 2,8 bpw en la informacion disponible; el autor advierte que la cuantizacion a 4 bits de los expertos enrutados podria debilitar la edicion y que no ha medido las negativas tras cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint EXL3 ocupa 25,4 GB, por lo que se necesita al menos esa cantidad mas overhead de KV cache; con contexto largo la demanda crece de forma notable.
- GPU recomendadas: el autor sirvio el modelo BF16 en una B200 con vLLM; para la version EXL3 son adecuadas GPU profesionales con 32-48 GB o mas (A100 40/80 GB, H100, L40S, B200).
- GPU de consumo: no cabe en RTX 4090 (24 GB) con contexto significativo; podria intentarse en configuraciones multi-GPU o con contexto muy reducido, pero no esta documentado.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX segun la model card del base; el soporte especifico de EXL3 depende del runtime (habitualmente via exllamav3).
- Latencia y throughput: no disponibles para la version EXL3. El modelo base con 3B activos es relativamente rapido por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq | 35B (3B activos) | 1M (base) | Apache 2.0 | Cuantizacion EXL3 2,8 bpw del uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | Apache 2.0 | Version BF16 sin cuantizar, misma edicion |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | Apache 2.0 | Modelo original con filtros de seguridad |
| Otros modelos uncensored de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion EXL3 a 2,8 bpw puede degradar la calidad respecto al BF16; no se han publicado mediciones de negativas ni de MMLU sobre esta version cuantizada.
- El autor advierte que cuantizar los expertos enrutados a 4 bits podria debilitar la edicion de ablacion; a 2,8 bpw el riesgo es mayor y no esta medido.
- La decodificacion especulativa via MTP funciona, pero la tasa de aceptacion sobre los pesos editados no se ha medido.
- El modelo sigue declinando algunas peticiones y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- Sesgos conocidos: no documentados especificamente, pero hereda los del modelo base Qwen4, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: la tasa de fabricacion en SQuAD 2.0 es ligeramente superior a la del original (8/100 frente a 7/100), diferencia no significativa.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta garantizado ni medido.
- Uso comercial permitido por Apache 2.0, pero la ausencia de filtros de seguridad implica responsabilidad legal y etica sobre el contenido generado; conviene evaluar cumplimiento normativo (por ejemplo, AI Act) antes de desplegarlo.
- El dato de parametros totales en safetensors (7,39B) no coincide con los 35B nominales; conviene verificar la integridad del checkpoint antes de confiar en el.
- El modelo esta alojado en un repositorio de un usuario individual (matfax) con solo 72 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo uncensored en BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Licencia Apache 2.0 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
