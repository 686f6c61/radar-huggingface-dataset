# hellokaton/SiftJev-4B-GGUF

## Resumen

SiftJev-4B-GGUF es una adaptación en formato GGUF del modelo base Qwen/Qwen3.5-4B, desarrollada por hellokaton, orientada especificamente a tareas de clasificacion y decision de "sistema 1" (inferencia rapida, sin generacion autoregresiva). En lugar de producir texto libre, el modelo realiza una lectura de logits tras un unico prefill, por lo que no genera tokens de salida y actua como clasificador calibrado o modelo de decision.

El modelo esta entrenado con LoRA de rango completo en 32 capas (r=32, alpha=64; 64,93 M parametros entrenables, un 1,41% del base) sobre un objetivo compuesto de proper scoring (Cross-Entropy + Brier + Ordinal RPS + KL), y los adaptadores se fusionaron en pesos GGUF independientes para inferencia local con llama.cpp, Ollama o LM Studio. El enfasis del autor esta en la calibracion (predicciones calibradas, ECE de 0,0200 en uno de sus benchmarks) y en el coste cero por llamada con cero trafico externo.

Es relevante para desarrolladores que necesitan decisiones locales (enrutado, moderacion, scoring de relevancia, prediccion de categorias) sin depender de APIs de pago, y que quieren comparar contra APIs comerciales de decision como gemini-decision-2 o jev. La licencia es Apache 2.0, con idiomas chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B con LoRA fusionado en 32 capas) |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | Entrenamiento: 1024 tokens (`--max-length 1024`); serving por defecto: 4096 tokens (`-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB), Q8_0 (4,18 GiB) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parametros, sobre el que se aplica LoRA de rango completo en las 32 capas con r=32 y alpha=64, lo que supone 64,93 M parametros entrenables (1,41% del base). Los adaptadores se fusionan y exportan a GGUF para inferencia local. El objetivo de entrenamiento no es el cross-entropy autoregresivo estandar, sino una combinacion de proper scoring: Cross-Entropy + Brier + Ordinal RPS + KL, orientada a la calibracion de las probabilidades resultantes.

Los detalles concretos sobre tokens de entrenamiento, composicion exacta del dataset y si hubo fases de RLHF o DPO no estan disponibles en la informacion proporcionada. El autor cita inspiracion en los repositorios SimpleJev/JevAny e inclusionAI/AReno para las recetas de entrenamiento. El pipeline es de clasificacion de texto; la inferencia se limita a una lectura de logits tras un unico prefill, sin generacion de tokens de salida, lo que permite watch latencias subsegundo en hardware local.

## Capacidades

- Clasificacion y decision binaria o multiclase calibrada (interfaces `noul`, `choice` y `score` segun la model card).
- Prediccion de categorias, etiquetas de seguridad, tier de engagement, relevance scoring y tareas de enrutado.
- Deteccion de spam, promociones y contenido de seguridad (promo/ad/safety guard con 92,00% en el subset n=150).
- Clasificacion bilingue chino e ingles (multi-platform ZH social y ZH/EN safety).
- Inferencia rapida sin generacion de texto (single prefill, zero output tokens).
- Integracion con herramientas externas a traves del SDK siftkit (gateway `/v1beta/decisions`, router de escalada Split Conformal y companion de seguridad Qwen3Guard-0.6B).
- No soporta vision (sin proyector mmproj), ni generacion libre de texto, codigo o matematicas (el autor lo indica explicitamente).
- No soporta tool calling ni razonamiento multi-paso general: es un clasificador de una sola pasada.

## Casos de uso

- Moderacion de contenido en redes sociales: el modelo clasifica posts en categorias de seguridad y spam con un FPR de 0/18 en benigs y recall 18/18 en casos dificiles sobre el subset de seguridad n=70, sin salida de texto y con latencias de ~600 ms en local.
- Enrutado de decisiones en pipelines internos: usar la interfaz `score` o `choice` para decidir si una peticion se envia a un modelo grande, a un cache o a una cola de revision humana; el router Split Conformal de siftkit ofrece escalada en zonas grises.
- Prediccion de relevancia en buscadores o feeds: clasificar documentos y consultas en niveles de relevancia usando el logit readout calibrado y el contexto de 4096 tokens de serving.
- Scoring de calidad de respuestas generadas por otros modelos: usar SiftJev como juez ligero de una sola pasada (score de 0 a 1 con ECE 0,0200 en el benchmark Business V1) sin coste por token de salida.
- Clasificacion de intenciones en asistentes conversacionales: sustituir un LLM completo en la fase de routing de intenciones (por ejemplo, decidir si derivar a agente humano, a FAQ o a soporte tecnico), reduciendo latencia y coste por llamada a $0 en local.
- Filtros previos a LLM en pipelines RAG: descartar fragmentos irrelevantes con un clasificador rapido antes de pasar el prompt a un modelo mayor, usando Q4_K_M (~3,7 GB de RAM en local) en CPU o GPU integrada.
- Analisis de negocio y prediccion de categorias en lotes: procesar texto clasificado en dominios de negocio con Q8_0 para mayor precision (92,86% en el benchmark empresarial V1) en entornos sin salida a red (zero external egress).
- Prediccion de engagement en textos cortos: el autor advierte que la prediccion de tier de engagement (0..3) desde texto puro alcanza ~30% para todos los modelos; usar solo como senal debil complementaria.

## Benchmarks y rendimiento

Suite blindada bloqueada (890 items, sin solapamiento de autor, hash o ID; reproducida en AMD Radeon 890M con Vulkan, llama.cpp b13710):

| Suite | SiftJev-4B Q4_K_M | SiftJev-4B Q8_0 | Base Qwen3.5-4B | jev-1.16.0 | gemini-decision-2 |
|---|---|---|---|---|---|
| Multi-platform ZH Social (n=450) | 68,22% (#1, 627 ms) | 67,33% | 67,11% | 63,11% (502 ms) | 65,56% (1,382 ms) |
| ↳ Promo/Ad/Safety Guard (n=150) | 92,00% | — | 84,67% | 82,67% | 82,67% |
| Generalista no visto + Safety ZH/EN (n=160) | 95,63% (595 ms) | 95,00% | 91,25% | 95,00% (520 ms) | 96,25% (1,208 ms) |
| ↳ Zero-forgetting esquemas no vistos (n=90) | 94,44% | — | 90,00% | 93,33% | — |
| ↳ Safety benign FPR / hard recall (n=70) | 0/18 / 18/18 | 0/18 / 18/18 | — | 97,14% | 97,14% |
| Cross-domain Business V1 (n=280) | 90,71% (ECE 0,0200) | 92,86% (597 ms) | 86,43% | 90,00% | 93,21% |

Slice cronologico real V1 (100 items): Q4_K_M 74,0% frente a 81,0% de gemini-decision-2; Q8_0 llega a 81,0%, empatando con Gemini.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,7 GB de RAM para Q4_K_M (2,55 GiB de pesos mas overhead) y aproximadamente 5-6 GB para Q8_0 (4,18 GiB de pesos mas overhead).
- GPU recomendadas: el autor valida con AMD Radeon 890M (integrada, Vulkan) a ~600 ms por peticion; cabe en GPUs de consumo como RTX 4060, RTX 4070 o superiores, y tambien en CPU con `-ngl 0`.
- Cabe en GPU de consumo mediante Q4_K_M o Q8_0 con llama.cpp, Ollama o LM Studio; no se publican requisitos para CUDA especificos.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096 --parallel 1 -ngl 99`), Ollama, LM Studio, y el gateway `siftkit` (`/v1beta/decisions`) con `Qwen3Guard-0.6B` opcional.
- Latencia observada: ~595-627 ms en Q4_K_M segun suite; el base Qwen3.5-4B y jev rondan 500-520 ms en el mismo entorno.
- Throughput: no disponible de forma explicita; la model card recomienda `--parallel 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento suite generalista (n=160) | Disponibilidad |
|---|---|---|---|---|---|
| SiftJev-4B (Q4_K_M) | 4B (base Qwen3.5-4B + LoRA) | 1024 entrenamiento / 4096 serving | Apache 2.0 | 95,63% | Hugging Face, local |
| Base Qwen3.5-4B | 4B | No disponible | Sujeto a licencia Qwen | 91,25% | Hugging Face |
| jev-1.16.0 | No disponible | No disponible | No disponible | 95,00% | API de pago |
| gemini-decision-2 | No disponible | No disponible | No disponible | 96,25% | API de pago |

No se dispone de informacion comparable sobre arquitectura, contexto o licencia de los modelos de pago citados.

## Limitaciones y advertencias

- Solo texto: no incluye proyector de vision `mmproj`; las tareas de imagen o video deben enrutarse a una API multimodal.
- No es un modelo generativo: la salida es una lectura de logits; no sirve para redaccion libre, codigo ni matematicas (el autor lo indica explicitamente).
- Contexto de entrenamiento limitado a 1024 tokens; para HTML largo, el autor recomienda extraer prosa con `siftdom` (~5 ms) antes de clasificar.
- El rendimiento en prediccion de tier de engagement (~30% desde texto puro) es debil por diseno y arrastra la media del benchmark n=450.
- Brecha en datos cronologicos reales: Q4_K_M obtiene 74,0% frente al 81,0% de gemini-decision-2 en la slice V1; Q8_0 iguala a Gemini (81,0%).
- En zonas grises de seguridad, el autor recomienda combinar con escalada Split Conformal (`sift-router`) y con Qwen3Guard-Gen-0.6B.
- Licencia Apache 2.0 pero sujeta a los terminos del modelo base Qwen/Qwen3.5-4B; revisar terminos de Qwen antes de uso comercial.
- Solo chino e ingles; no hay evaluacion en espanol.
- No hay datos publicados sobre sesgos; el autor no los documenta.
- Recuento de parametros sin verificar: no se infiere del tamano de pesos. El repo ocupa 2,7 GB pero esto no debe usarse como referencia de VRAM sin comprobar los archivos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/hellokaton/SiftJev-4B-GGUF
- Repositorio siftkit: https://github.com/hellokaton/siftkit
- Inspiracion de recetas: https://github.com/SimpleJev/JevAny
- Inspiracion de recetas: https://github.com/inclusionAI/AReno
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
