# jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO

## Resumen

CinLM-1B-A200M-Chat-V5-ACT-DPO es un checkpoint de investigacion abierta desarrollado por el autor independiente jhse. Se trata de un modelo de lenguaje de 1.008 millones de parametros totales con 204 millones de parametros activos por token, disenado especificamente para portugues de Brasil (PT-BR) y para trabajo en interpretabilidad mecanicista. Combina tres innovaciones arquitectonicas: atencion hibrida (ventana deslizante de 256 tokens en 15 capas y atencion causal global en 5 capas), memoria condicional Engram basada en tablas hash de n-gramas, y una capa MoE dispersa con activacion ReLU al cuadrado.

El modelo se posiciona explicitamente como una plataforma de investigacion y no como un chatbot de produccion. Segun la model card, en su benchmark sellado de 80 casos conversacionales en PT-BR mejora la puntuacion macro del 15,3 % (base SFT V0) al 21,2 % (mejora relativa del 38,6 %), manteniendo el BPB practicamente intacto (0,8782 frente a 0,8790 sobre 313 KB de Wikipedia en PT-BR). Su relevancia actual reside en que cabe en GPUs de consumo (aproximadamente 1,9-2,0 GB en BF16) y en que su receta de post-entrenamiento con LoRA selectiva por expertos y DPO on-policy es reproducible y de bajo coste.

La ventana de contexto es de 2048 tokens, el vocabulario cubre portugues e ingles, y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque el propio autor advierte de que el rendimiento absoluto es modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion SWA/global 3:1, memoria Engram y MoE dispersa ReLU al cuadrado |
| Parametros totales | 1.008.261.120 (1,01B) |
| Parametros activos | 203.976.448 (204,0M) por token |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia de referencia en BF16) |
| Idiomas soportados | Portugues de Brasil (pt-BR) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

El backbone consta de 20 capas con d_model=768, 12 cabezas de atencion y 2 cabezas KV (GQA), RoPE con theta=100.000, QK-RMSNorm y longitud maxima de secuencia de 2048 tokens. La atencion es hibrida en proporcion 3:1: 15 capas usan ventana deslizante de 256 tokens y 5 capas usan atencion causal global. La memoria condicional Engram se inserta en las capas 1 y 7 mediante una tabla hash de n-gramas de 33,58 millones de parametros con una puerta de contexto escalar alfa en (0,1). La capa MoE dispersa cuenta con 1 experto compartido y 16 expertos enrutados con top-2, usando balanceo por sesgo sin perdida auxiliar.

El entrenamiento de preentrenamiento uso 2.000 millones de tokens, segun la model card, sobre los datasets Polygl0t/gigaverbo-v2, Polygl0t/gigaverbo-v2-synth, Polygl0t/gigaverbo-v2-sft y HuggingFaceFW/fineweb-edu. La receta de post-entrenamiento V5_ACT_DPO parte del checkpoint CinLM-1B-SFT (paso 2000), aplica un SFT con LoRA selectiva por expertos (top-4 de 16 expertos enrutados por capa, 0,65 % de los pesos) y finaliza con DPO on-policy ACT sobre 84 pares verificados (0,29 % de pesos LoRA, 0,94 % de pesos actualizados en union). La innovacion destacable es la actualizacion selectiva por expertos, que permite ajustar el modelo con un coste computacional minimo.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento basico de multiples pasos en el dominio conversacional, limitado por el tamano del modelo.
- Soporte de formato de chat con etiquetas especiales im_start, im_end, system, user y assistant.
- Memoria condicional Engram para recuperacion de patrones n-grama a nivel de contexto.
- Capacidades multilingues limitadas a portugues e ingles.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de vision, audio ni modo thinking explicito.
- Orientado a experimentacion en interpretabilidad mecanicista: inspeccion de expertos, puertas Engram y patrones de atencion.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: el modelo expone expertos enrutados y tablas Engram inspeccionables, lo que permite analizar que experto se activa por token y como la puerta alfa modula la memoria de n-gramas en las capas 1 y 7.
- Experimentacion academica con arquitecturas hibridas de atencion: sirve para comparar el comportamiento de la ventana deslizante de 256 tokens frente a la atencion global en tareas de dependencia a larga distancia dentro de 2048 tokens.
- Prototipado de asistentes conversacionales en PT-BR: con 204 millones de parametros activos y 2 GB en BF16, permite iterar rapidamente en local sobre respuestas conversacionales en portugues de Brasil.
- Docencia y formacion: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para cursos de entrenamiento de modelos de lenguaje en GPUs de consumo, incluyendo recetas LoRA y DPO.
- Pruebas de recetas de post-entrenamiento de bajo coste: la actualizacion selectiva por expertos (0,65 % de pesos en SFT y 0,29 % en DPO) es replicable en hardware modesto para estudiar el efecto de DPO on-policy con pocos pares.
- Evaluacion de sesgos y robustez en PT-BR: util como banco de pruebas para medir alucinacion y sesgos en un modelo pequeno antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: inferencia en una unica GPU de consumo para demos internas, siempre que no se requiera calidad de produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark conversacional sellado de 80 casos en PT-BR y la metrica BPB sobre Wikipedia en PT-BR.

| Metrica | V0 (SFT base) | V5_ACT_DPO | Variacion |
|---|---|---|---|
| Puntuacion macro (80 casos PT-BR) | 15,3 % | 21,2 % | +38,6 % relativo |
| BPB (313 KB Wikipedia PT-BR) | 0,8790 | 0,8782 | sin degradacion medible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9-2,0 GB en BF16 para los pesos, segun la model card; el pico de inferencia con cache KV para 2048 tokens anade una cantidad no especificada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento con LoRA selectiva, una RTX 4090 o A100 acelera las iteraciones.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con 4 GB o mas.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo de referencia documentado); el repositorio de GitHub del autor incluye un servidor Web Chat y una API compatible con OpenAI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| CinLM-1B-A200M-Chat-V5-ACT-DPO | 1,01B | 204M | 2048 | pt, en | Apache 2.0 |
| Qwen2.5-0.5B | 0,5B | denso | 32.768 | multilingue | Apache 2.0 |
| SmolLM2-1.7B | 1,7B | denso | 8192 | en (principalmente) | Apache 2.0 |
| TinyLlama-1.1B | 1,1B | denso | 2048 | en (principalmente) | Apache 2.0 |

Los modelos comparables no ofrecen soporte nativo de PT-BR ni arquitecturas hibridas con memoria Engram, pero cuentan con contextos mas largos y, en el caso de SmolLM2 y Qwen2.5, con benchmarks publicados y ecosistema de despliegue ampliamente soportado. No hay datos de rendimiento comparativo directo entre CinLM y estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El propio autor lo describe como checkpoint de investigacion abierta, no como chatbot de produccion; la puntuacion absoluta del 21,2 % en su benchmark conversacional es modesta.
- Ventana de contexto de solo 2048 tokens, insuficiente para tareas de contexto largo.
- Cobertura linguistica limitada a portugues de Brasil e ingles; el rendimiento en otras lenguas no esta documentado.
- Riesgo de alucinacion elevado por el reducido numero de parametros activos y los 2.000 millones de tokens de preentrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda evaluacion propia antes de cualquier uso.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegar.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo no es adecuada para produccion sin validacion exhaustiva.
- El ecosistema de despliegue es limitado: no hay conversion documentada a GGUF ni soporte de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO
- Codigo fuente, benchmark de 200 casos, informe tecnico IEEE y servidor Web Chat / API OpenAI: https://github.com/Jshebb/CinLM
- Dataset de preentrenamiento: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset sintetico: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-synth
- Dataset de SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-sft
- Dataset complementario: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
