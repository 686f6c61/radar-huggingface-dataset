# agentex-ai/SonicDecision-Pro

## Resumen

SonicDecision-Pro es un modelo de enrutamiento de decisiones (decision routing) y clasificación de texto de la línea SonicDecision, desarrollado por agentex-ai. Se distribuye como un paquete compacto de 200,2 MiB en FP16 (135,25 MiB en WASM Q4) y propone un enfoque de arquitectura JEPA (Joint Embedding Predictive Architecture) pura, sin decodificación autorregresiva: las opciones candidatas se codifican una sola vez en una hiperesfera unitaria y el modelo predice el latente objetivo en un único pase encoder–predictor.

El modelo está pensado para sustituir a cabezas de decisión basadas en LLM causales en pipelines de agentes y sistemas de enrutamiento, eliminando la generación de tokens, la deriva de esquemas JSON y la latencia asociada. Declara una ventana de contexto de 256K mediante RoPE, soporte nativo multimodal y una precisión agregada del 83,75% en una suite de 24.245 elementos, con 11,48 ms de latencia P50 en A100-80GB (bs=1, `torch.compile`) y 527,9 QPS con bs=32.

Su relevancia actual radica en la combinación de tamaño reducido (apto para edge y autoalojamiento), licencia Apache 2.0, probabilidades calibradas y un mecanismo de escalado automático hacia un modelo de System-2 cuando la confianza es baja, lo que permite desplegar enrutamiento de decisiones a coste cero de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA pura (encoder–predictor, sin decodificacion autorregresiva); cabezas ligeras con ProtoMoE y compuerta `MenuFamiliarityGate` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE clasico; usa expertos residuales ProtoMoE enchufables de 0,9–2,3 MiB en Q8_0) |
| Longitud de contexto | 256K (mediante RoPE) |
| Tipos de cuantizacion | FP16, Q4 (WASM 135,25 MiB), Q8_0 (expertos y puente visual), GGUF q8_0 |
| Idiomas soportados | ingles, chino y multilingue (etiqueta multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`backbone.safetensors`, `heads.safetensors`, `vision_bridge.safetensors`), carpeta `fp16/`, ONNX (`onnx/heads.onnx`, `onnx/backbone.onnx` en Nano y Ultra), GGUF (`gguf/backbone-q8_0.gguf`) |

Tamaño del repositorio: 1,6 GB. Librería declarada: `sonicdecision`. Pipeline: `text-classification`.

## Arquitectura y entrenamiento

SonicDecision-Pro abandona la generación autorregresiva y adopta un esquema JEPA: los menús de decisiones candidatas se codifican offline una única vez sobre una hiperesfera unitaria ($Z_C$), de modo que en inferencia solo se ejecuta un pase de encoder y predictor para estimar el latente objetivo. El autor declara un escalado en tiempo constante de 2 a 255 opciones y una mejora de hasta 512× en velocidad de CPU frente a cabezas de decisión basadas en LM causal.

Sobre el backbone congelado se añaden expertos residuales ProtoMoE de 0,9–2,3 MiB por nivel, activados mediante una compuerta de familiaridad por similitud coseno: cuando la similitud cae por debajo de 0,70, el sistema recurre al backbone congelado sin adaptadores. Los expertos se entrenaron exclusivamente con particiones oficiales de entrenamiento públicas y con datos financieros sin solapamiento con Financial PhraseBank, con validación temprana 85/15. El modelo incorpora temperaturas de calibración por nivel (`T_opt=1,265` en Pro, umbral `tau=0,06325`) y un mecanismo de escalado calibrado (`needs_escalation=True`) que intercepta el 99,6% de los elementos fuera de capacidad (WinoGrande) con `p_max < 0,60`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto y enrutamiento de decisiones entre un menú de opciones predefinido.
- Codificación de menús candidatos una sola vez y reutilización de la caché $Z_C$ entre peticiones.
- Probabilidades calibradas por nivel con temperatura óptima y umbral de escalado.
- Escalado automático a un modelo de System-2 cuando la confianza es insuficiente.
- Multilingüe con foco declarado en inglés y chino.
- Capacidades multimodales nativas: 91,0% en CIFAR-10, 71,5% en CIFAR-100 y 91,0% en vídeo de 4 fotogramas.
- Puente visual opcional congelado DINOv2-small Q8_0 de vocabulario abierto (123k).
- Contexto de 256K mediante RoPE.
- Ejecución en navegador vía WASM y exportación ONNX.
- SDKs en Python, Go, TypeScript, Rust y C++.
- Soporte declarado para modelo orientado a agentes y edge-AI.
- No se indica soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Enrutamiento de peticiones en agentes multiherramienta: el modelo elige entre un menú de herramientas o expertos sin generar JSON, eliminando la deriva de esquemas; con 256K de contexto puede considerar el historial completo de la conversación.
- Clasificación de tickets y triaje de soporte: uso como clasificador multi-clase sobre categorías predefinidas con probabilidades calibradas, lo que permite umbralizar la derivación a un modelo mayor cuando `needs_escalation` se activa.
- Puerta de seguridad y moderación en tiempo real: a 11,48 ms P50 en A100 y con una versión Q4 de 135,25 MiB en WASM, sirve para filtrar contenido en el navegador del cliente antes de enviar la petición al backend.
- Enrutamiento de consultas financieras: los expertos ProtoMoE entrenados con datos financieros públicos permiten clasificar consultas y noticias dentro de este dominio con probabilidades calibradas (ECE-15 de 0,0616 en Pro).
- Clasificación de imágenes y vídeo en edge: el soporte multimodal nativo (91,0% CIFAR-10, 71,5% CIFAR-100) permite etiquetado de contenido en dispositivos con recursos limitados.
- Gestión de costes de API en plataformas de terceros: al resolver localmente la mayoría de las decisiones de System-1 y escalar solo los casos dudosos, se reduce el volumen de llamadas a modelos en la nube (el autor cita 0,042 USD por millón de tokens como referencia de coste de APIs cerradas).
- Despliegue en aplicaciones de escritorio o extensiones de navegador: los artefactos ONNX y GGUF, junto con la librería `sonicdecision`, permiten inferencia local sin GPU.

## Benchmarks y rendimiento

| Metrica | Regimen | Valor (Pro) |
|---|---|---|
| Suite agregada de 24.245 elementos | Supervisado con expertos ProtoMoE | 83,75% |
| Zero-shot sobre datos no vistos (OOD) | Sin LoRA ni expertos | 87,67% (dato de linea, nivel Ultra) |
| CIFAR-10 | Multimodal nativo | 91,0% |
| CIFAR-100 | Multimodal nativo | 71,5% |
| Video de 4 fotogramas | Multimodal nativo | 91,0% |
| Latencia P50 (bs=1, `torch.compile`) | A100-80GB, $Z_C$ en cache | 11,48 ms |
| Latencia P95 (bs=1, `torch.compile`) | A100-80GB | 11,79 ms |
| Latencia P50/P95 (eager, bs=1) | A100-80GB | 61,52 ms / 63,17 ms |
| Throughput (bs=32) | A100-80GB, Triton RoPE | 527,9 QPS (1,89 ms/peticion) |
| Calibracion | `T_opt=1,265`, `tau=0,06325` | NLL 0,715 -> 0,6937; ECE-15 0,0671 -> 0,0616; sel50 89,96% |
| Intercepcion fuera de capacidad (WinoGrande) | Escalado calibrado | 99,6% con `p_max < 0,60` |

La comparativa publicada por el autor frente a Jev 1.14 (~92 ms en API en la nube) se presenta en gráficos de radar y Pareto incluidos en la model card, pero los valores numéricos de esa comparativa no están completos en la información disponible, por lo que no se reproducen.

## Requisitos de hardware

- Inferencia en CPU viable: la variante WASM Q4 ocupa 135,25 MiB y el modelo declara mejoras de hasta 512× frente a cabezas basadas en LM causal en CPU.
- Peso en FP16: 200,2 MiB, por lo que cabe holgadamente en cualquier GPU de consumo con más de 1 GB de VRAM; los expertos ProtoMoE añaden entre 0,9 y 2,3 MiB cada uno en Q8_0.
- GPU recomendadas: A100-80GB es la plataforma de referencia para las cifras publicadas (11,48 ms P50); no se proporcionan mediciones en H100 ni en RTX 4090.
- Cabe en GPU de consumo, incluidas RTX 3060, RTX 4070 y RTX 4090, aunque el autor no publica latencias para esos modelos.
- Opciones de despliegue: runtime propio `sonicdecision` con los cinco SDKs (Python, Go, TypeScript, Rust, C++), ONNX Runtime (`onnx/heads.onnx` y en Nano/Ultra `onnx/backbone.onnx`), llama.cpp o runtimes GGUF para las variantes `gguf/backbone-q8_0.gguf`, y ejecución en navegador mediante WASM. No se mencionan vLLM, Ollama ni TGI en la documentación disponible.
- Throughput de referencia: 527,9 QPS con bs=32 en A100-80GB para Pro (frente a 3.567,4 QPS en Nano y 785,9 QPS en Ultra).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Precisión declarada | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SonicDecision-Pro | 200,2 MiB FP16 / 135,25 MiB WASM Q4 | 256K | 83,75% suite (Pro) | Si, nativa | Apache 2.0 | Hugging Face, ModelScope, ONNX, GGUF |
| SonicDecision-Nano | 63,5 MiB | no disponible | 82,11% Hyb | Opcional (puente DINOv2 +23,1 MiB) | Apache 2.0 | Hugging Face, ModelScope |
| SonicDecision-Ultra | 327,3 MiB | 32K | 85,95% Hyb / 87,67% OOD | Opcional (puente DINOv2 +23,7 MiB) | Apache 2.0 | Hugging Face, ModelScope |
| Jev 1.14 | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible | API en la nube (~92 ms) |

La comparativa con modelos de la misma categoría (enrutadores de decisión basados en JEPA o clasificadores de texto ligeros) no está disponible más allá de las referencias internas de la propia familia SonicDecision y su mención a Jev 1.14.

## Limitaciones y advertencias

- Modelo especializado en clasificación y enrutamiento; no genera texto libre ni código, por lo que no sirve como sustituto general de un LLM.
- El rendimiento reportado (83,75%) se obtiene con expertos ProtoMoE entrenados en dominio; el régimen zero-shot sin adaptadores es más bajo y depende del umbral de familiaridad 0,70.
- La ventana de 256K hace referencia a RoPE y no se documentan pruebas de recuperación de contexto largo en la información disponible.
- Los datos multilingües se limitan a inglés y chino; para otros idiomas no hay evidencia publicada de calidad.
- Existe riesgo de alucinación de etiqueta cuando la entrada queda fuera de la distribución del menú candidato; el mecanismo `needs_escalation` mitiga el caso de baja confianza (`p_max < 0,60`) pero no lo elimina.
- Las cifras de latencia y throughput corresponden a A100-80GB con $Z_C$ precodificada y, en el caso de 527,9 QPS, con la optimización Triton RoPE; sin esa caché o en hardware inferior los valores serán distintos.
- No hay documentación sobre sesgos demográficos o lingüísticos; con 75 descargas y 0 me gusta en el momento de redactar esta ficha, la validación por terceros es prácticamente inexistente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo Berto/DINOv2 subyacente del puente visual opcional puede tener términos propios que conviene revisar antes de redistribuir.
- Se recomienda revisar el README completo sobre "Zero-Shot vs. Supervised Adapter Routing": las cifras de la suite agregada y las de OOD no son comparables entre sí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agentex-ai/SonicDecision-Pro
- SonicDecision-Nano: https://huggingface.co/agentex-ai/SonicDecision-Nano
- SonicDecision-Ultra: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- Organizacion en ModelScope: https://modelscope.cn/organization/agentex
- Demo en ModelScope: https://modelscope.cn/studios/agentex/SonicDecision-Demo
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/agentex-ai/SonicDecision-Demo
- Documentacion: https://sonicdecision-docs.vercel.app
