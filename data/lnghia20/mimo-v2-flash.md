# LNghia20/MiMo-V2-Flash

## Resumen

MiMo-V2-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Xiaomi, con 309.000 millones de parametros totales y 15.000 millones activos por token. Esta disenado especificamente para razonamiento de alta velocidad y flujos de trabajo agenticos, combinando una arquitectura de atencion hibrida con prediccion multi-token (MTP) para reducir costes de inferencia manteniendo un rendimiento competitivo.

El modelo se entrena sobre 27 billones de tokens en precision mixta FP8 con una longitud de secuencia nativa de 32.000 tokens, y soporta una ventana de contexto de hasta 256.000 tokens. Su arquitectura intercala atencion de ventana deslizante (SWA) y atencion global (GA) en proporcion 5:1 con una ventana agresiva de 128 tokens, lo que reduce el almacenamiento de cache KV casi 6 veces.

La relevancia actual de MiMo-V2-Flash radica en su eficiencia: con solo 15.000 millones de parametros activos compite con modelos MoE mucho mayores como Kimi-K2 (32B activos / 1043B totales) o DeepSeek-V3.1 (37B activos / 671B totales) en benchmarks generales, de matematicas y de agentes. La version disponible en este repositorio es un espejo comunitario (LNghia20/MiMo-V2-Flash) del modelo oficial de Xiaomi, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (SWA + GA, ratio 5:1) y Multi-Token Prediction (MTP) |
| Parametros totales | 309B |
| Parametros activos | 15B |
| Longitud de contexto | 256k tokens (entrenamiento nativo a 32k) |
| Tipos de cuantizacion | FP8 (entrenamiento e inferencia en precision mixta); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 313,1 GB) |

## Arquitectura y entrenamiento

MiMo-V2-Flash emplea una arquitectura MoE con atencion hibrida que intercala atencion de ventana deslizante (Sliding Window Attention, SWA) y atencion global (Global Attention, GA) en una proporcion 5:1, con una ventana deslizante de solo 128 tokens. Esta combinacion reduce el almacenamiento de cache KV en aproximadamente 6 veces respecto a atencion global pura, manteniendo el rendimiento en contextos largos mediante un sesgo de attention sink aprendible. Ademas, incorpora un modulo ligero de Multi-Token Prediction (MTP) de 0,33B parametros por bloque con FFNs densas, que triplica la velocidad de salida durante la inferencia y acelera el rollout en entrenamiento por refuerzo.

El preentrenamiento se realizo sobre 27 billones de tokens en precision mixta FP8 con longitud de secuencia nativa de 32.000 tokens, extendiendo la ventana hasta 256.000 tokens. El postentrenamiento combina destilacion on-policy multi-profesor (MOPD) y RL agentico a gran escala, lo que explica su rendimiento destacado en SWE-Bench y tareas de razonamiento complejo. Xiaomi tambien ha liberado los pesos de la capa MTP de 3 capas para fomentar la investigacion comunitaria.

## Capacidades

- Generacion de texto conversacional y razonamiento complejo en contextos de hasta 256k tokens.
- Razonamiento matematico avanzado (GSM8K 92,3; MATH 71,0 en configuracion base).
- Capacidades agenticas: entrenado con RL agentico a gran escala, con rendimiento destacado en SWE-Bench (ingenieria de software).
- Razonamiento de conocimiento general y cientifico (MMLU 86,7; GPQA-Diamond 55,1; MMLU-Pro 73,2).
- Multi-Token Prediction que acelera la generacion en inferencia (hasta 3x velocidad de salida).
- Compatible con endpoints y pipeline de text-generation en transformers.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ingenieria de software asistida y resolucion de incidencias: el modelo se entrena con RL agentico y obtiene buenos resultados en SWE-Bench, por lo que es adecuado para agentes que navegan repositorios, editan codigo y ejecutan pruebas en pipelines de CI/CD.
- Agentes autonomos multi-paso: su ventana de 256k tokens y su entrenamiento en flujos agenticos permiten mantener estado de tareas largas con muchas llamadas a herramientas y pasos intermedios.
- Razonamiento matematico y cientifico en produccion: con GSM8K de 92,3 y MATH de 71,0, sirve para tutoria automatizada, verificacion de calculos y generacion de explicaciones paso a paso.
- Analisis de documentos extensos: la ventana de 256k tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin fragmentacion agresiva.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y razonamiento sobre historial de cliente, gracias a la ventana extendida y a la eficiencia de la cache KV reducida.
- Generacion de codigo en produccion: integrable en asistentes de IDE o pipelines de revision de codigo; la prediccion multi-token acelera la generacion en escenarios de alta demanda.
- Investigacion sobre arquitecturas hibridas y MoE: la liberacion de los pesos MTP de 3 capas y la licencia MIT facilitan experimentos academicos y de la comunidad.

## Benchmarks y rendimiento

Resultados del modelo base (MiMo-V2-Flash-Base) comparados con otros modelos MoE de referencia:

| Categoria | Benchmark | Setting | MiMo-V2-Flash Base | Kimi-K2 Base | DeepSeek-V3.1 Base | DeepSeek-V3.2 Exp Base |
|---|---|---|---|---|---|---|
| Parametros | Activos / Totales | - | 15B / 309B | 32B / 1043B | 37B / 671B | 37B / 671B |
| General | BBH | 3-shot | 88,5 | 88,7 | 88,2 | 88,7 |
| General | MMLU | 5-shot | 86,7 | 87,8 | 87,4 | 87,8 |
| General | MMLU-Redux | 5-shot | 90,6 | 90,2 | 90,0 | 90,4 |
| General | MMLU-Pro | 5-shot | 73,2 | 69,2 | 58,8 | 62,1 |
| General | DROP | 3-shot | 84,7 | 83,6 | 86,3 | 86,6 |
| General | ARC-Challenge | 25-shot | 95,9 | 96,2 | 95,6 | 95,5 |
| General | HellaSwag | 10-shot | 88,5 | 94,6 | 89,2 | 89,4 |
| General | WinoGrande | 5-shot | 83,8 | 85,3 | 85,9 | 85,6 |
| General | TriviaQA | 5-shot | 80,3 | 85,1 | 83,5 | 83,9 |
| General | GPQA-Diamond | 5-shot | 55,1 | 48,1 | 51,0 | 52,0 |
| General | SuperGPQA | 5-shot | 41,1 | 44,7 | 42,3 | 43,6 |
| General | SimpleQA | 5-shot | 20,6 | 35,3 | 26,3 | 27,0 |
| Math | GSM8K | 8-shot | 92,3 | 92,1 | 91,4 | 91,1 |
| Math | MATH | 4-shot | 71,0 | 70,2 | no disponible | no disponible |

Nota: los datos de la tabla provienen de la model card oficial; la informacion disponible se corta en la fila MATH, por lo que no se recogen el resto de resultados de matematicas ni los de la version instruct/chat.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 313,1 GB en safetensors (FP8), lo que da una referencia del almacenamiento de pesos, pero no se proporciona una estimacion oficial de VRAM ni se debe inferir de ese tamano.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa transformers con codigo personalizado (custom_code) y etiqueta endpoints_compatible; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el modulo MTP triplica la velocidad de salida durante la inferencia segun la model card, pero no se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros activos / totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2-Flash | 15B / 309B | 256k | MIT | Hugging Face (oficial y espejo comunitario) |
| Kimi-K2 | 32B / 1043B | no disponible | no disponible | Hugging Face |
| DeepSeek-V3.1 | 37B / 671B | no disponible | no disponible | Hugging Face |
| DeepSeek-V3.2 Exp | 37B / 671B | no disponible | no disponible | Hugging Face |

MiMo-V2-Flash destaca por activar menos de la mitad de parametros que sus competidores (15B frente a 32B y 37B) manteniendo resultados comparables en BBH, MMLU, DROP, ARC-Challenge y GSM8K, y superandolos en MMLU-Pro (73,2 frente a 69,2 de Kimi-K2 y 58,8 de DeepSeek-V3.1) y GPQA-Diamond (55,1 frente a 48,1 y 51,0). En cambio, queda por detras en HellaSwag, TriviaQA y SimpleQA.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: SimpleQA de 20,6 (frente a 35,3 de Kimi-K2) indica una fiabilidad limitada en conocimiento factual puntual; conviene verificar hechos en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; la ventana de 256k puede degradar el rendimiento en contextos muy largos segun la tarea.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia; el repositorio es un espejo comunitario (LNghia20) con 0 descargas y 0 likes, por lo que conviene contrastar con el repositorio oficial de XiaomiMiMo.
- Caveats para produccion: el modelo requiere codigo personalizado en transformers (custom_code); no se publican requisitos de VRAM ni guias de despliegue en la informacion disponible; los datos de benchmark corresponden a la version base, no a la version conversacional/instruct.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face (espejo comunitario): https://huggingface.co/LNghia20/MiMo-V2-Flash
- Repositorio oficial en Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash
- Modelo base oficial: https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash-Base
- Informe tecnico (PDF): https://github.com/XiaomiMiMo/MiMo-V2-Flash/blob/main/paper.pdf
- Blog oficial: https://mimo.xiaomi.com/blog/mimo-v2-flash
- Repositorio GitHub: https://github.com/XiaomiMiMo/MiMo-V2-Flash
- Xiaomi MiMo Studio (demo): https://aistudio.xiaomimimo.com
- Plataforma API de Xiaomi MiMo: https://platform.xiaomimimo.com/
