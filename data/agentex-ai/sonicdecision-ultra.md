# agentex-ai/SonicDecision-Ultra

## Resumen

SonicDecision-Ultra es un modelo de enrutamiento de decisiones (decision routing) y clasificacion de texto desarrollado por agentex-ai. Pertenece a una familia de tres niveles (Nano, Pro y Ultra) disenada para ejecutarse en local o en el borde (edge-ai) con un coste minimo, sustituyendo las llamadas a APIs de modelos generativos para tareas de seleccion entre opciones. Se apoya en una arquitectura "Pure JEPA" de codificador-predictor que proyecta un menu de decisiones candidato sobre una hiperesfera unitaria y predice el latente objetivo en una sola pasada, sin decodificacion autorregresiva.

El modelo esta pensado para la llamada "System-1 routing": decidir rapidamente entre un conjunto cerrado de opciones (hasta 255 opciones segun la model card) y delegar en un LLM tipo System-2 cuando no hay confianza suficiente. La version Ultra, segun los datos del repositorio, tiene 596.049.920 parametros de pesos completos y un tamano de repo de 7,1 GB, con pesos en safetensors, cabeceras ONNX y un backbone en GGUF Q8_0. Segun la model card, alcanza un 83,27% en un suite de 24.245 elementos y un 85,95% en regimen hibrido, con 87,67% en OOD no visto.

Es relevante ahora porque propone un patron de despliegue alternativo a los LLM cerrados para clasificacion y enrutamiento calibrado: coste de API cero, latencia de decenas de milisegundos en CPU/GPU y escalado de tiempo constante con el numero de opciones del menu. La model card reporta 40,83 ms de latencia P50 y 785,9 QPS con lote 32 en una A100-80GB para Ultra, definitivamente mas economico que generar texto con un LM causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pure JEPA (encoder-predictor) con cabeceras ligeras ProtoMoE y puente de vision congelado DINOv2-small |
| Parametros totales | 596.049.920 (metadatos del Hub; la model card cita versiones cuantizadas de 327,3 MiB en Q4_g64 y 299,03 MiB en WASM Q4) |
| Parametros activos | No disponible (no es MoE en el sentido clasico; se describen expertos residuales ProtoMoE enchufables de 0,9-2,3 MiB) |
| Longitud de contexto | 32K (RoPE) en Ultra segun la model card; Pro dispone de 256K RoPE |
| Tipos de cuantizacion | FP16, ONNX (cabeceras y backbone), GGUF Q8_0 (backbone), Q4 / Q4_g64 (WASM y activos) |
| Idiomas soportados | Ingles y chino de forma principal; etiqueta multilingual en metadatos (niveles Nano/Pro/Ultra difieren) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone, cabeceras, vision_bridge), ONNX, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un JEPA (Joint Embedding Predictive Architecture) puro, sin decodificacion autorregresiva: el modelo codifica offline cada menu candidato de decisiones sobre una hiperesfera unitaria (Z_C) y, en una sola pasada de encoder-predictor, predice el latente objetivo. Esto controla el coste de inferencia de forma constante respecto al numero de opciones del menu, desde 2 hasta 255, y elimina el riesgo de deriva de esquemas JSON propio de las cabeceras de decision basadas en LM causales. La model card menciona un checkpoint base Harrier-0.6B en la version Q4_g64 de Ultra y una integracion opcional de un puente de vision congelado DINOv2-small Q8_0 (23,7 MiB, 123k con vocabulario abierto) para tareas multimodales.

El entrenamiento combina una fase congelada del backbone y cabeceras de decision ligeras condicionadas por prototipos mediante ProtoMoE. Los expertos residuales ProtoMoE se entrenaron segun la model card exclusivamente con splits publicos oficiales de `train`, con un esquema de validacion interno 85/15 y sin filtraciones hacia test, eval ni OOD. La model card indica calibracion de probabilidades por nivel con temperatura optima T_opt=1,171 en Ultra y umbrales tau: ECE-15 baja de 0,0743 a 0,0599 y NLL de 0,6084 a 0,6011. El regimen no supervisado (sin LoRA ni expertos activados) se separa del supervisado (con adaptadores ProtoMoE) para que la comparativa con modelos generales sea honesta. Existe un mecanismo MenuFamiliarityGate que, con similitud coseno menor que 0,70, devuelve la prediccion al backbone congelado sin adaptar, y un sistema de escalada calibrada hacia un LLM System-2 marcada con needs_escalation=True.

## Capacidades

- Clasificacion y enrutamiento de decisiones sobre menus cerrados de hasta 255 opciones, con prediccion directa del objetivo latente y sin generacion autoregresiva.
- Probabilities calibradas (T_opt por nivel, ECE-15 de 0,0599 en Ultra) para soportar decisiones afinadas y umbrales.
- Comprension de etiquetas think y capacidades de razonamiento de tipo "thinking mode" solo segun la model card del autor para el regimen JEPA no autoregresivo; no hay detalle adicional disponible.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; el modelo se orienta a routing de llamadas, no a generacion de argumentos.
- Uso en agentes y flujos multi-paso mediante escalada calibrada a un modelo de System-2 cuando la confianza es baja (la model card cita interceptar el 99,6% de items WinoGrande fuera de capacidad con p_max < 0,60).
- Capacidades multilingues para ingles y chino, con etiqueta multilingual en metadatos que sugiere cobertura adicional en niveles Pro.
- Capacidades multimodales opcionales con DINOv2-small congelado (123k vocabulario abierto) que la model card reporta con 96,6% en CIFAR-10, 88,2% en CIFAR-100 y 99,0% en video de 4 fotogramas para Ultra.
- Despliegue en entorno local y en el borde: WASM Q4 (299,03 MiB), Q4_g64 (327,3 MiB), ONNX y GGUF Q8_0.
- SDK en cinco lenguajes segun la model card: Python, Go, TypeScript, Rust y C++.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente automatizada: el modelo clasifica la intencion del usuario entre un menu de hasta 255 categorias en una sola pasada, lo que permite derivar al agente humano o al flujo adecuado sin generar texto y con decenas de milisegundos de latencia.
- Clasificacion de incidencias y tickets en produccion: con probabilidades calibradas y ECE-15 de 0,0599, se pueden fijar umbrales de confianza y escalar a un LLM System-2 solo los casos con needs_escalation=True, reduciendo el coste frente a un clasificador generativo.
- Router de herramientas en pipelines agénticos: el modelo elige cual de un conjunto de herramientas o APIs invocar antes de que un LLM de System-2 redacte los argumentos, eliminando la deriva de esquemas JSON y el coste de codificar el esquema en cada peticion.
- Deteccion de toxicidad y moderacion en redes sociales en el borde: su tamano (63,5-327,3 MiB en cuantizacion) permite desplegarlo en dispositivos locales y usar la salida calibrada para bloquear, revisar o escalar, sin depender de la nube.
- Filtrado de finanzas y analisis de sentimiento: la model card usa `twitter-financial` y `FiQA-2018` para los expertos ProtoMoE, lo que hace del modelo un candidato directo para clasificacion de noticias financieras con etiquetas predefinidas.
- Vision y video de bajo consumo en el borde: con el puente DINOv2-small Q8_0 opcional, el modelo clasifica imagenes (96,6% CIFAR-10, 88,2% CIFAR-100) y video de 4 fotogramas (99,0%) en un despliegue de ~350 MiB, adecuado para camaras o dispositivos IoT.
- Enrutamiento en lotes de alta concurrencia: los 785,9 QPS con lote 32 y 1,27 ms por consulta en A100-80GB lo habilitan para sistemas de decision a gran escala donde cada milisegundo cuenta.
- Clasificacion zero-shot en dominios nuevos: el regimen sin adaptadores, con 87,67% en OOD no visto segun la model card, permite usar el modelo como base para taxonomias nuevas con MenuFamiliarityGate activo.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados. No se han publicado comparativas completas con MMLU, HumanEval, GSM8K ni otros benchmarks genericos en la informacion disponible; las cifras se refieren al suite interno de 24.245 elementos y a tareas de clasificacion/multimodalidad.

| Benchmark | Regimen | Nano (63,5 MiB, EN+ZH) | Pro (200,2 MiB, ML+MM) | Ultra (327,3 MiB, Q4 32K) |
|---|---|---|---|---|
| Suite interna (24.245 items) | Hibrido | 82,11% | 83,75% | 85,95% |
| Suite interna | Zero-shot / OOD | no disponible | no disponible | 87,67% |
| Financial PhraseBank (zero-shot) | Zero-shot | no disponible | no disponible | 80,04% |
| CIFAR-10 (con puente DINOv2-small Q8_0) | Multimodal | 96,5% | 91,0% nativo | 96,6% |
| CIFAR-100 (con puente DINOv2-small Q8_0) | Multimodal | 87,5% | 71,5% nativo | 88,2% |
| Video (4 fotogramas) | Multimodal | 97,0% | 91,0% nativo | 99,0% |
| WinoGrande (fuera de capacidad, interceptado) | Escalado calibrado | no disponible | no disponible | 99,6% interceptado con p_max < 0,60 |

Metricas de calibracion reportadas por la model card:

| Metric | Nano | Pro | Ultra |
|---|---|---|---|
| T_opt | 1,093 | 1,265 | 1,171 |
| tau | 0,05465 | 0,06325 | 0,05855 |
| NLL | 0,7405 -> 0,7382 | 0,715 -> 0,6937 | 0,6084 -> 0,6011 |
| ECE-15 | 0,0712 | 0,0671 -> 0,0616 | 0,0743 -> 0,0599 |
| sel50 | no disponible | 89,96% | 87,09% |

La comparativa publicada en la model card frente a Jev 1.14 (API cerrada, ~92 ms) solo incluye cifras agregadas en los graficos (assets/product_benchmark.png y similares) que no aparecen completas en el texto proporcionado, por lo que no se reproduce una tabla comparativa detallada.

## Requisitos de hardware

- VRAM estimada: 327,3 MiB en Q4_g64; 299,03 MiB en WASM Q4; el backbone Q8_0 y los safetensors en FP16 ocupan mas, pero no se han publicado cifras exactas de VRAM en la informacion disponible.
- GPU recomendadas: la model card publica latencias y throughput en A100-80GB (40,83 ms P50 / 43,53 ms P95 con lote 1 y 785,9 QPS con lote 32 para Ultra; 527,9 QPS para Pro). No hay datos publicados para H100 ni para RTX 4090.
- GPU de consumo: por el tamano de los pesos (menos de 0,5 GB en Q4), cabe con holgura en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090); la model card no publica cifras concretas por modelo.
- Opciones de despliegue: ONNX Runtime (cabeceras y backbone), llama.cpp con el GGUF Q8_0 del backbone, WASM Q4 para navegador, y los SDK de Python, Go, TypeScript, Rust y C++ que la model card menciona. vLLM, TGI y Ollama no aparecen citados en la informacion disponible.
- Latencia y throughput: P50 de 40,83 ms y P95 de 43,53 ms con lote 1 en A100-80GB para Ultra; P50 de 11,48 ms y P95 de 11,79 ms para Pro con torch.compile (61,52 / 63,17 ms en modo eager); P50 de 9,35 ms y P95 de 9,79 ms para Nano. Throughput con lote 32: 785,9 QPS en Ultra, 527,9 QPS en Pro y 3.567,4 QPS en Nano.
- Requisito de CPU: no se han publicado cifras de latencia en CPU para Ultra; la model card solo cita WASM Q4 y cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicDecision-Ultra | 596.049.920 pesos completos; 327,3 MiB en Q4_g64 | 32K (RoPE) | 85,95% hibrido; 87,67% OOD; 80,04% FPB zero-shot | Apache 2.0 | Hugging Face, ModelScope, demo en navegador |
| SonicDecision-Pro | 200,2 MiB | 256K RoPE | 83,75% hibrido; multilingue y multimodal nativo | Apache 2.0 | Hugging Face, ModelScope |
| SonicDecision-Nano | 63,5 MiB | no disponible | 82,11% hibrido; EN+ZH | Apache 2.0 | Hugging Face, ModelScope |
| Jev 1.14 | no disponible | no disponible | ~92 ms por peticion (API cerrada); resultados detallados solo en graficos | no disponible | API cerrada |

SonicDecision-Ultra comparte familia con Pro y Nano del mismo autor, con los que la comparativa es directa. Frente a Jev 1.14, la informacion disponible solo permite confirmar la latencia media (~92 ms por peticion en Jev frente a 40,83 ms P50 para Ultra en A100-80GB) y el modelo cerrado frente a los pesos abiertos bajo Apache 2.0; el resto de la comparativa requiere consultar los graficos no incluidos en el texto.

## Limitaciones y advertencias

- El rendimiento reportado (85,95% hibrido, 87,67% OOD) procede de un suite interno del autor; no hay evaluacion independiente en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.
- La comparativa de regimen zero-shot y regimen con adaptadores ProtoMoE es deliberadamente separada por el autor; las cifras de 85,95% corresponden a regimen hibrido, no a zero-shot puro.
- El dominio de los expertos ProtoMoE se limita a los splits publicos usados por el autor (incluidos `twitter-financial` y `FiQA-2018`); en dominios nuevos el modelo cae al backbone congelado via MenuFamiliarityGate (coseno < 0,70), lo que puede reducir la precision.
- Idiomas principales: ingles y chino; el soporte multilingue adicional no se detalla en la informacion proporcionada y no hay garantia de calidad fuera de esos dos idiomas.
- El modelo no es un LM generativo: no produce texto ni argumentos de tool calling; solo clasifica y enruta. No es adecuado para tareas de generacion.
- Riesgo de alucinacion: al no generar texto, el riesgo tipico se traslada a errores de enrutamiento. La model card recomienda la escalada calibrada (needs_escalation=True) para mitigarlo.
- El escalado de calibracion con T_opt y tau esta ajustado por nivel; los umbrales deben revalidarse por dominio antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datos de entrenamiento citados por el autor (`twitter-financial`, `FiQA-2018`).
- El repo ocupa 7,1 GB por incluir multiples formatos (safetensors, fp16, ONNX, GGUF) y el puente de vision opcional; es necesario descargar selectivamente.
- Las cifras de latencia y throughput solo estan publicadas para A100-80GB; no hay garantia de que se mantengan en otras GPU ni en CPU.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- Documentacion: https://sonicdecision-docs.vercel.app
- Demo en vivo (ModelScope): https://modelscope.cn/studios/agentex/SonicDecision-Demo
- Demo en navegador (HF Static): https://huggingface.co/spaces/agentex-ai/SonicDecision-Demo
- SonicDecision-Nano: https://huggingface.co/agentex-ai/SonicDecision-Nano
- SonicDecision-Pro: https://huggingface.co/agentex-ai/SonicDecision-Pro
- Organizacion en ModelScope: https://modelscope.cn/organization/agentex
