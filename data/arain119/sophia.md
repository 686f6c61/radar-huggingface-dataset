# Arain119/sophia

## Resumen

Sophia es un modelo de lenguaje conversacional de aproximadamente 1.000 millones de parametros, desarrollado por Arain119 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un proyecto de entrenamiento desde cero ("from scratch") realizado integramente en una unica GPU NVIDIA RTX 5090 de 32 GB, lo que lo convierte en un caso poco habitual de modelo fundacional entrenado con recursos de consumo. El pipeline completo incluye preentrenamiento sobre 20.000 millones de tokens con inicializacion aleatoria, seguido de un ajuste supervisado (SFT) y una fase de optimizacion por preferencias (DPO).

La arquitectura es un decoder denso hibrido de 28 capas que alterna bloques KDA (Kimi Delta Attention, una variante de atencion lineal) con bloques Gated-MLA (Multi-head Latent Attention con compuerta), y prescinde de codificaciones posicionales explicitas (NoPE). La longitud de contexto es de 4.096 tokens. El modelo esta orientado principalmente al chino y emplea un tokenizador propio con plantilla de chat integrada.

Su relevancia actual reside en dos factores: por un lado, demuestra que es viable entrenar y alinear un modelo de ~1B parametros con hardware de gama alta de consumo; por otro, la documentacion adjunta es inusualmente transparente, con informes de evaluacion estadisticamente controlados, resultados negativos publicados (experimentos RFT y GRPO que no superaron el umbral) y evidencia de paridad entre implementaciones (transformers, runtime nativo y llama.cpp/GGUF). Todo ello lo hace util como referencia metodologica ademas de como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso hibrido de 28 capas: `[KDA, KDA, KDA, Gated-MLA] × 7`, sin codificacion posicional (NoPE) |
| Parametros totales | 1.113.293.776 (segun safetensors); 1.012.630.480 segun la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (~685 MB) y BF16 (~2,1 GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Chino (principal); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 (pesos y codigo) |
| Formato de pesos | safetensors, PyTorch (`sophia.pt`), GGUF |

## Arquitectura y entrenamiento

El modelo sigue una disposicion repetitiva de cuatro bloques por ciclo: tres capas KDA seguidas de una capa Gated-MLA, repetida siete veces hasta completar 28 capas. KDA es un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas; Gated-MLA introduce atencion latente con compuerta para preservar capacidad expresiva. La ausencia de RoPE u otra codificacion posicional explicita (NoPE) delega la informacion de orden en los propios mecanismos de atencion y en el estado recurrente de KDA. En GPU se recomienda el backend `flash-linear-attention` (>= 0.5.2) para los nucleos fusionados de KDA; sin el, el modelo recurre a una implementacion de referencia mas lenta pero funcional.

El preentrenamiento partio de inicializacion aleatoria y consumio 20.000 millones de tokens en 15.259 pasos con semilla 42, en precision BF16 y con una combinacion de optimizadores Muon y AdamW. Sobre esa base se aplico SFT con 88.267 filas durante 3 epocas (seleccionando la epoca 3) y posteriormente DPO con 1.953 pares de preferencia, beta 0.1 y 500 pasos. La fase de DPO incorpora una "constitucion de personalidad" en un fichero independiente (`configs/sft/sophia_persona.md`) que fija reglas de comportamiento, como dar la respuesta en la primera frase ante preguntas cerradas o registrar restricciones a lo largo del turno. Se documentan tambien experimentos posteriores de RFT (104 pasos) y GRPO con un segundo DPO que no superaron los criterios de aceptacion y no se publicaron.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, con plantilla de chat propia aplicada de forma automatica en llama.cpp.
- Razonamiento adaptativo con etiquetas think: el modelo decide por si mismo en cada turno si genera un borrador de razonamiento, con una tasa espontanea de aproximadamente el 5 %. Segun el informe, en esta escala el modo think perjudica el rendimiento en matematicas y codigo.
- Ajuste de comportamiento mediante constitucion de personalidad: respuestas directas, sin evasivas del tipo "no tengo sentimientos", y seguimiento de restricciones declaradas por el usuario.
- Capacidades matematicas y de codigo basicas, aunque limitadas por el tamano del modelo y por los resultados de evaluacion disponibles.
- Soporte de cuantizacion GGUF para ejecucion en CPU.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en chino para entornos con hardware limitado: con la version Q4_K_M (~685 MB) puede ejecutarse en CPU o en GPUs de gama baja, cubriendo dialogos multi-turno dentro de una ventana de 4.096 tokens.
- Despliegue en el borde o en dispositivos sin GPU: el formato GGUF y el runtime llama.cpp con el parche de pre-tokenizer permiten servir el modelo en portatiles o servidores modestos.
- Prototipado e investigacion de arquitecturas hibridas: al incluir pesos de preentrenamiento (`sophia_base.pt`), SFT (`sophia_sft.pt`) y DPO (`sophia.pt`), sirve como banco de pruebas para estudiar el efecto de cada etapa de alineacion.
- Evaluacion metodologica y docencia: el paquete incluye conjuntos de evaluacion por muestra (134 preguntas x 16 muestras x 2 modelos) y 30 conversaciones reales de 6 turnos, utiles para reproducir analisis estadisticos con tests t pareados.
- Generacion de respuestas breves y directas en aplicaciones de FAQ o atencion al cliente en chino, aprovechando la constitucion de personalidad que fuerza respuestas en la primera frase.
- Base para ajuste fino propio: al ser Apache 2.0 y estar disponible el checkpoint de preentrenamiento, equipos con un solo GPU pueden partir de el para SFT o DPO en dominios especificos.
- Referencia para implementar atencion lineal en produccion: el codigo y el parche de llama.cpp documentan como integrar KDA en un runtime de inferencia estandar.

## Benchmarks y rendimiento

Los resultados proceden de la evaluacion propia del autor (SophiaBenchmark, 134 preguntas, 16 muestras por pregunta, juez claude-haiku-4-5, error estandar de +-1,1). No se mezclan valores oficiales de terceros.

| Metrica | Sophia | Llama3.2-1B | Qwen2.5-0.5B |
|---|---|---|---|
| Puntuacion media del juez (SophiaBenchmark) | 51,25 | 48,09 | 50,35 |
| judge_mean en sonda powered n16 | 51,37 | no disponible | no disponible |
| pass_70 | 0,352 | no disponible | no disponible |
| hit_eos | 0,975 | no disponible | no disponible |
| distinct4 | 0,928 | no disponible | no disponible |
| IFEval | 12,2 % | no disponible | no disponible |
| NIAH | 62,5 % | no disponible | no disponible |
| judge_mean en dialogo profundo multi-turno | 27,93 | no disponible | no disponible |

La mejora de Sophia sobre su modelo padre SFT es de +2,10 puntos (t = +3,71, p < 0,001). En la comparativa del propio banco de pruebas ocupa la cuarta posicion de su categoria. Los benchmarks de opcion multiple (MMLU, CMMLU por verosimilitud) se situan cerca del azar, atribuido por el autor a un sesgo posicional hacia los simbolos ABCD en modelos de 1B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para pesos BF16; en torno a 0,7 GB para la cuantizacion Q4_K_M. El repo completo ocupa 11,7 GB por incluir varios checkpoints y artefactos de evaluacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para BF16; el entrenamiento original se realizo en una RTX 5090 de 32 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, runtime nativo (`python -m ml.cli.chat`), llama.cpp/llama-server con el parche de pre-tokenizer incluido, y backend FLA para aceleracion en GPU.
- Latencia y throughput: no se publican cifras concretas. El autor indica que la ruta de referencia de KDA sin FLA es notablemente mas lenta que la ruta con nucleos fusionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion en SophiaBenchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophia | ~1,1B | 4.096 | 51,25 | Apache 2.0 | Hugging Face, ModelScope, GGUF |
| Llama3.2-1B | ~1,2B | 128K (segun version) | 48,09 | Llama Community License | Meta / Hugging Face |
| Qwen2.5-0.5B | ~0,5B | 32K | 50,35 | Apache 2.0 | Hugging Face, ModelScope |

La comparativa se limita a los tres modelos evaluados por el autor con la misma tuberia. No se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- IFEval de 12,2 %: rendimiento sistematicamente inferior a las lineas base de su categoria en seguimiento de instrucciones verificables.
- NIAH de 62,5 % con degradacion segun la profundidad: la recuperacion de informacion en contextos largos es fragil pese a la ventana de 4.096 tokens.
- Dialogo profundo multi-turno: judge_mean de 27,93, identificado como el segmento mas debil; el modelo pierde coherencia en conversaciones largas.
- Benchmarks de opcion multiple cercanos al azar, con sesgo posicional hacia las opciones A/B/C/D.
- El modo de razonamiento con etiquetas think no garantiza fidelidad respecto al proceso interno; el propio autor lo advierte.
- Idiomas: entrenado principalmente en chino; el rendimiento en castellano u otras lenguas no esta documentado y previsiblemente sera bajo.
- Licencia: pesos y codigo son Apache 2.0, pero los datos de preentrenamiento incluyen fuentes de investigacion no comerciales; su uso esta sujeto a las restricciones del repositorio de datos (`Arain119/Sophia-dataset`).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 1B, la fiabilidad factografica es limitada.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de desplegarlo en produccion.
- El runtime llama.cpp necesita un parche especifico del pre-tokenizer; la version estandar puede no tokenizar correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arain119/sophia
- Repositorio de codigo fuente en GitHub: https://github.com/Arain119/Sophia
- Dataset de entrenamiento en ModelScope: https://modelscope.cn/models/Arain119/Sophia-dataset
- Modelo en ModelScope: https://modelscope.cn/models/Arain119/sophia
- Descarga de pesos: https://sophia.org.cn/download/
