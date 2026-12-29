# LZYYuBai/furina-2b

## Resumen

Furina-2B es un modelo de 2.000 millones de parametros derivado de Qwen/Qwen3.5-2B y ajustado por el usuario LZYYuBai para tareas de chat y roleplay en chino. Se distribuye como cuantizaciones GGUF listas para usarse con llama.cpp y se publica bajo una licencia personalizada denominada mitnc-1.0. El repositorio es de acceso restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

El modelo hereda la arquitectura de su base Qwen3.5-2B (familia Qwen), con 1.881.825.088 parametros segun los metadatos del Hub y un tamano de repositorio de 3,3 GB, compatible con inferencia en hardware de consumo. Su proposito principal es la generacion de conversaciones orientadas a personaje y asistente en chino, con formato de pesos GGUF para despliegue local.

La relevancia practica de este modelo es limitada: el repo tiene 2 descargas y 1 like en la fecha de actualizacion, y la informacion publicada no incluye detalles de entrenamiento, datos de ajuste ni evaluaciones. Se trata de un fine-tune comunitario de nicho mas que de un modelo de referencia. Quien lo evalue debe asumir la falta de documentacion y proceder con la base Qwen3.5-2B como principal fuente de especificaciones arquitectonicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen/Qwen3.5-2B (transformer; detalles no disponibles) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No disponible (no es MoE, segun los datos publicados) |
| Longitud de contexto | No disponible en la ficha del modelo; se debe consultar Qwen/Qwen3.5-2B |
| Tipos de cuantizacion | GGUF (variantes exactas no disponibles) |
| Idiomas soportados | Chino (zh) |
| Licencia | mitnc-1.0 (personalizada; acceso gated) |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Pipeline | text-generation |
| Tamano del repositorio | 3,3 GB |

## Arquitectura y entrenamiento

Furina-2B es un fine-tune de Qwen/Qwen3.5-2B. No se ha publicado informacion sobre el proceso de ajuste: ni el numero de tokens de entrenamiento, ni la composicion del dataset de roleplay, ni si se empleo RLHF, DPO u otro metodo de alineacion. Tampoco se detallan innovaciones tecnicas del ajuste (decodificacion especulativa, atencion lineal, etc.). Los tags del repositorio indican uso conversacional y de roleplay en chino, y la etiqueta, base_model:quantized:Qwen/Qwen3.5-2B, sugiere que el ajuste o la distribucion se realizo sobre una cuantizacion del modelo base.

Dado que la informacion del ajuste es escasa, la arquitectura efectiva del modelo coincide con la de Qwen3.5-2B en configuracion estándar de transformer. Cualquier criterio de calidad, contexto o rendimiento debe contrastarse directamente con la model card de Qwen/Qwen3.5-2B, no con las etiquetas de este fork.

## Capacidades

- Generacion de texto conversacional en chino, orientada a dialogos de roleplay y chat.
- Capacidad multilingue: el repositorio declara unicamente zh; no se garantiza espanol ni ingles.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Personaje conversacional local en chino: el modelo se distribuye en GGUF y puede servirse con llama.cpp para mantener un asistente o personaje de rol en un dispositivo con GPU de consumo, sin depender de API externas.
- Prototipado de chatbots de nicho en chino: ideal para validar prompts de personaje y flujos multi-turno antes de invertir en modelos mayores, gracias a su tamano de 1,88 miles de millones de parametros.
- Aplicaciones offline en portatiles: la cuantizacion GGUF permite ejecutar el modelo en CPU o GPU integrada, util en escenarios sin conectividad o con restricciones de privacidad.
- Evaluacion de tecnicas de prompting y system prompts en chino: su especializacion en roleplay lo convierte en un sujeto de prueba para comparar estilos de instruccion en conversacion.
- Integracion en entornos llama.cpp / servidores compatibles con la API de OpenAI: al llevar el tag endpoints_compatible, puede conectarse a frameworks de chat existentes y servir como ventana conversacional.
- Experimentos de investigacion sobre fine-tunes comunitarios: comparar el comportamiento de este ajuste frente a la base Qwen3.5-2B en tareas de dialogo, como referencia para medir el efecto del ajuste de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Estimacion de VRAM: no disponible por cuantizacion oficial. Como referencia, para un modelo de 1,88 miles de millones de parametros caben esperarse rangos aproximados de 2-4 GB en cuantizaciones de 4-8 bits, pero este dato no consta en el repositorio.
- GPU recomendadas: no especificadas. Por tamano, compatible con RTX 3060, RTX 4060, RTX 4090 y hardware Apple Silicon en la mayoria de cuantizaciones GGUF.
- GPU de consumo: si, encaja previsiblemente en GPUs de consumo con 4-8 GB de VRAM, aunque no hay fichas confirmadas en el repo.
- Opciones de despliegue: llama.cpp (formato declarado). No se documentan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Furina-2B | 1,88 B | No disponible | mitnc-1.0 (gated) | GGUF, acceso restringido |
| Qwen/Qwen3.5-2B | 2 B | Ver model card del base | Ver licencia del base | Público |
| No disponible | — | — | — | — |

Alternativas comparables adicionales no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un fine-tune de roleplay sin fichas de evaluacion, existe riesgo de respuestas sesgadas o de personaje no controladas.
- Riesgo de alucinacion: no medido; los modelos de 2B con ajuste conversacional muestran tipicamente mayor propension a alucinar que modelos mayores, sin datos aqui para acotarlo.
- Limitacion idiomatica: solo declarado zh; no se garantiza calidad en espanol ni ingles.
- Acceso restringido: el repositorio es gated; es obligatorio aceptar condiciones en Hugging Face antes de descargar.
- Licencia: mitnc-1.0 (personalizada); hay que leer los terminos del repositorio antes de uso comercial, ya que la licencia no es estandar y sus restricciones no estan detalladas en la informacion disponible.
- Advertencia de produccion: repo con 2 descargas y 1 like; sin documentacion de entrenamiento ni benchmarks, no es recomendable como dependencia de produccion sin evaluacion previa propia.
- No se documentan mecanismos adicionales de seguridad (filtros, aligning, mitigaciones de jailbreak).

## Enlaces

- Hugging Face: https://huggingface.co/LZYYuBai/furina-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
