# agentex-ai/SonicDecision-Nano

## Resumen

SonicDecision-Nano es el modelo de menor tamano de la familia SonicDecision, una linea de modelos de enrutamiento de decisiones (decision routing) desarrollada por agentex-ai y disenada para ejecutarse en local y en el borde. A diferencia de los modelos causales habituales, no genera texto token a token: codifica una vez de forma offline un menu de opciones candidatas sobre una hiperesfera unitaria y predice el latente objetivo en una sola pasada encoder-predictor, con arquitectura JEPA pura (sin decodificacion autorregresiva).

El modelo se distribuye como clasificador de texto con etiquetas multilingues (ingles, chino y multilingue), pesos en safetensors y ONNX, y un peso de 63,5 MiB en cuantizacion Q4 (30 MiB en WASM) o 58 MiB en Q8. Su propuesta es sustituir llamadas a APIs cerradas de decision por un router autoalojado de coste nulo, con latencia P50 de 9,35 ms y 3.567 QPS en A100-80GB con la matriz de candidatos cacheada, escalando de forma constante de 2 a 255 opciones.

Es relevante ahora porque propone un patron de "System-1" rapido y calibrado (con umbrales `T_opt` y `tau` propios) que delega automaticamente en un LLM "System-2" cuando la confianza es baja, evitando deriva de esquemas JSON y coste por peticion en tareas de enrutamiento de alta frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA pura (encoder-predictor sobre hiperesfera unitaria, sin decodificacion autorregresiva); tags: bert, jepa, pure-jepa, proto-moe, decision-routing |
| Parametros totales | no disponible (el repo indica 63,5 MiB Q4 / 58 MiB Q8 / 30,0 MiB WASM Q4; no se publica el numero de parametros) |
| Parametros activos | no disponible (los tags mencionan ProtoMoE con 6 expertos residuales enchufables de 0,9-2,3 MiB Q8_0 por tier, pero no se da el recuento activo) |
| Longitud de contexto | no disponible para Nano (Pro indica 256K RoPE y Ultra 32K RoPE) |
| Tipos de cuantizacion | Q4 (63,5 MiB), Q8 (58 MiB), WASM Q4 (30,0 MiB), Q8_0 (expertos y vision bridge) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone.safetensors, heads.safetensors, vision_bridge.safetensors opcional), fp16/, ONNX (heads.onnx y backbone.onnx) |

## Arquitectura y entrenamiento

SonicDecision-Nano emplea una arquitectura JEPA pura (Joint Embedding Predictive Architecture) con un backbone congelado y cabezas ligeras de decision. El menu de decisiones candidatas se codifica una sola vez de forma offline en una hiperesfera unitaria (`Z_C`), de modo que en inferencia la peticion solo atraviesa un encoder y un predictor que estiman el latente objetivo. Segun la model card, esto elimina la generacion autoregresiva multi-segundo, la deriva de esquemas JSON y la codificacion cruzada del esquema en cada peticion, con un escalado en tiempo constante de 2 a 255 opciones.

Sobre el backbone se anaden cabezas de enrutamiento con expertos residuales "ProtoMoE" de 0,9-2,3 MiB en Q8_0, entrenados estrictamente sobre particiones oficiales de train publicas con parada temprana 85/15 y sin fuga a los conjuntos de test, evaluacion o OOD. La model card separa explicitamente dos regimenes de evaluacion: zero-shot/OOD estricto (sin LoRA ni expertos; un `MenuFamiliarityGate` con similitud coseno `< 0.70` devuelve el backbone congelado sin modificar) y los expertos residuales ProtoMoE en dominio. La calibracion se hace con temperatura optima por tier: `T_opt=1.093`, `tau=0.05465`, NLL de 0.7405 a 0.7382 y ECE-15 de 0.0712. Ademas, el modelo puede activar escalado calibrado hacia un LLM de System-2 (`needs_escalation=True`), que intercepta el 99,6 % de los items de WinoGrande fuera de capacidad con `p_max < 0.60`. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se uso RLHF o DPO; estos datos no estan disponibles.

## Capacidades

- Enrutamiento de decisiones y clasificacion de texto, con puntuacion calibrada por opcion sobre un menu de candidatos.
- Regimen zero-shot/OOD frente a expertos residuales ProtoMoE en dominio, con compuerta de familiaridad por similitud coseno.
- Escalado automatico y calibrado hacia un modelo de System-2 mediante una senal `needs_escalation`.
- Capacidades multilingues: ingles, chino y multilingue declarado en la model card.
- Capacidades multimodales opcionales mediante un puente vision `DINOv2-small` Q8_0 congelado de 123k clases open-vocabulary (+23,1 MiB): 96,5 % en CIFAR-10, 87,5 % en CIFAR-100 y 97,0 % en video de 4 fotogramas.
- Despliegue en borde: ejecucion local desde 63,5 MiB, incluidas variantes WASM Q4 de 30,0 MiB y ONNX.
- SDKs en cinco lenguajes: Python, Go, TypeScript, Rust y C++.
- no disponible: soporte de tool calling o function calling como tal, capacidades de generacion de codigo, matematicas o razonamiento multi-paso (al no existir decodificacion generativa, estas capacidades extremo a extremo no vienen declaradas).

## Casos de uso

- Enrutamiento de peticiones en una pasarela de API: elegir entre 2 y 255 modelos o herramientas en tiempo constante (cada opcion se codifica una vez offline) y activar el escalado a System-2 cuando `needs_escalation=True`.
- Clasificacion de intenciones en atencion al cliente multilingue (ingles y chino): rutas de un router con latencia P50 de 9,35 ms y 3.567 QPS por A100, ejecutable en local sin coste de API.
- Puerta de decision en agentes de produccion: interceptar las solicitudes de baja confianza (`p_max < 0.60` en WinoGrande se intercepta en el 99,6 % de los casos) para no emitir respuestas inseguras.
- Clasificacion de documentos y noticias financieras en Streaming: Uso del aparejo en los encabezados del layout donde se ha añadido la precisión en umbrales calibrados y del calibrado ECE-15 de 0,0712 en Nano.
- Despliegue en el borde y en navegador: variante WASM Q4 de 30 MiB para filtrar o enrutar peticiones en dispositivos con recursos ajustados antes de enviar al modelo grande.
- Filtrado multimodal opcional: router visual para clasificacion rapida de imagenes o video de 4 fotogramas con el puente DINOv2-small de 123k clases (CIFAR-10 96,5 %, CIFAR-100 87,5 %).
- Control de calidad en pipelines de datos: clasificar y etiquetar lotes masivos en Go, TypeScript o Rust usando los SDKs oficiales sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica datos parciales (segun la informacion disponible):

| Metrica | Valor |
|---|---|
| Precision en suite de 24.245 items | 76,27 % |
| Hyb (hibrido, Nano) | 82,11 % |
| Unseen OOD (familia) | 87,67 % |
| Latencia P50 / P95 (Nano, A100-80GB bs=1) | 9,35 ms / 9,79 ms |
| Throughput (Nano, bs=32) | 3.567,4 QPS (0,28 ms/peticion) |
| Calibracion (Nano) | `T_opt=1.093`, `tau=0.05465`, NLL 0.7405→0.7382, ECE-15 0.0712 |
| Puente vision DINOv2-small (Nano) | 96,5 % CIFAR-10 / 87,5 % CIFAR-100 / 97,0 % video 4 fotogramas |
| Intercepcion de escalado (WinoGrande) | 99,6 % de items fuera de capacidad con `p_max < 0.60` |

La model card incluye ademas una comparativa con "Jev 1.14" (API en la nube, ~92 ms) y matrices de benchmark de la linea completa, pero los valores de esa tabla no se muestran completos en la informacion proporcionada. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el peso total en disco es de 63,5 MiB en Q4 y 58 MiB en Q8 (30,0 MiB en WASM Q4), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU de referencia en las mediciones: A100-80GB para los datos de latencia y throughput; no se publican mediciones en RTX 4090, H100 ni otras.
- Cabe en GPU consumer y en CPU: asi se deduce del tamano de 58-63,5 MiB y de la existencia de variante WASM Q4; no se detallan modelos concretos.
- Opciones de despliegue: ONNX (heads.onnx y backbone.onnx), safetensors, GGUF (backbone-q8_0.gguf, indicado en Ultra), libreria propietaria `sonicdecision` y SDKs en Python, Go, TypeScript, Rust y C++. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: P50 9,35 ms / P95 9,79 ms con bs=1 y 3.567,4 QPS con bs=32 en A100-80GB con la matriz `Z_C` cacheada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicDecision-Nano | 63,5 MiB Q4 / 58 MiB Q8 | no disponible | 76,27 % suite 24.245 items; 82,11 % Hyb; P50 9,35 ms | Apache 2.0 | Hugging Face, ModelScope |
| SonicDecision-Pro | 200,2 MiB | 256K RoPE | 83,75 % Hyb; P50 11,48 ms (torch.compile) | Apache 2.0 | Hugging Face, ModelScope |
| SonicDecision-Ultra | 327,3 MiB | 32K RoPE | 85,95 % Hyb; 87,67 % OOD; 80,04 % zero-shot FPB | Apache 2.0 | Hugging Face, ModelScope |
| Jev 1.14 | no disponible | no disponible | linea base zero-shot citada en la comparativa | no disponible | API en la nube (~92 ms) |

Alternativas de la misma categoria: no disponible en la informacion proporcionada, aparte del modelo comparado en la propia model card.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso por si mismo; cualquier tarea fuera del enrutamiento o la clasificacion debe escalarse a un LLM de System-2.
- Riesgo de alucinacion no aplicable en el sentido clasico, pero si riesgo de enrutamiento erroneo: las instancias fuera de capacidad se derivan al LLM solo si el umbral calibrado (`p_max < 0.60`) lo detecta.
- Los percentiles de precision dependen del regimen: la model card mezcla resultados zero-shot/OOD con resultados de expertos ProtoMoE en dominio; las comparativas han de hacerse dentro del mismo regimen.
- Idiomas: solo ingles y chino declarados de forma explicita, mas una etiqueta generica "multilingual"; el rendimiento en otros idiomas, incluido espanol, no esta documentado.
- Multimodalidad: el puente de vision es opcional, congelado y anade 23,1 MiB; los datos de imagen son CIFAR-10/CIFAR-100 y video de 4 fotogramas, no escenarios de vision generales.
- Depende de la matriz de candidatos `Z_C` precalculada offline; si cambia el menu, hay que recodificarlo (la model card no detalla tiempos de recodificacion).
- Licencia Apache 2.0: sin restricciones comerciales declaradas; debe conservarse el aviso de licencia.
- Tamano del repo de 1,0 GB frente a pesos de 58-63,5 MiB: el repositorio incluye fp16, ONNX, vision bridge y otros artefactos; la descarga completa es considerablemente mayor que el peso de inferencia.
- Parte del material de la model card esta en ingles y algunos artefactos de la linea (GGUF del backbone) solo se citan para Ultra, no para Nano.

## Enlaces

- Hugging Face: https://huggingface.co/agentex-ai/SonicDecision-Nano
- Documentacion: https://sonicdecision-docs.vercel.app
- Demo en vivo (ModelScope): https://modelscope.cn/studios/agentex/SonicDecision-Demo
- Demo en navegador (HF Spaces): https://huggingface.co/spaces/agentex-ai/SonicDecision-Demo
- SonicDecision-Pro: https://huggingface.co/agentex-ai/SonicDecision-Pro
- SonicDecision-Ultra: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- Organizacion en ModelScope: https://modelscope.cn/organization/agentex
- README en chino: https://huggingface.co/agentex-ai/SonicDecision-Nano/blob/main/README_zh.md
