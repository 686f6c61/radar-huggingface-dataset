# CMSManhattan/JiRackTernaryPrecision-2B

## Resumen

JiRackTernaryPrecision-2B es un modelo de generación de texto desarrollado por CMSManhattan, derivado del modelo base JiRackUltra_1b y ajustado para operar en precisión ternaria (1,58 bits), una técnica inspirada en BitNet que sustituye los pesos de coma flotante por valores en {-1, 0, +1}. Con aproximadamente 2.008 millones de parámetros totales, el modelo se distribuye tanto en formato GGUF como en safetensors y está pensado para inferencia eficiente en CPU y GPUs de gama baja mediante llama.cpp.

El modelo se presenta con capacidades declaradas de function calling, uso de herramientas, razonamiento multi-paso orientado a agentes y generación de código. Su relevancia radica en la combinación de un tamaño compacto (2B) con cuantización ternaria extrema, lo que reduce drásticamente los requisitos de memoria frente a modelos de precisión completa del mismo orden de magnitud.

No obstante, la información pública es muy limitada: el repositorio está restringido (gated), la licencia es propietaria (jirack-proprietary), no se declaran idiomas soportados ni se han publicado resultados de benchmarks, por lo que la evaluación independiente del modelo queda pendiente de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (tag `qwen2`), pesos ternarios (1,58 bits) |
| Parametros totales | 2.008.299.008 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits) nativa; distribucion en GGUF y safetensors |
| Idiomas soportados | no disponible (tag `en` sugiere ingles) |
| Licencia | jirack-proprietary (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con etiqueta `qwen2`, lo que sugiere una estructura basada en Qwen2 (atención con RoPE, normalización RMSNorm y capas feed-forward convencionales), aunque no se detalla la configuración exacta de capas, dimensión oculta ni número de cabezas de atención. La innovación principal es la cuantización ternaria de pesos (1,58 bits), que codifica cada peso en uno de tres valores {-1, 0, +1} y permite operaciones de multiplicación-acumulación enteras o de bajo coste, reduciendo el consumo de memoria y acelerando la inferencia en hardware sin unidades de coma flotante de alto rendimiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre técnicas adicionales como decodificación especulativa o atención lineal. El modelo base declarado es JiRackUltra_1b, del que tampoco hay documentación pública disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto.
- Function calling y tool use, según los tags del repositorio.
- Orientado a flujos de agentes y razonamiento multi-paso (tag `agents`).
- Generación de código (tag `coding`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecutable mediante llama.cpp en formato GGUF.
- Capacidades multilingües: no confirmadas; el tag `en` apunta a inglés como idioma principal.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional ligero en local: con 2B parámetros en precisión ternaria, el modelo puede desplegarse en portátiles o mini-PC para chat multi-turno sin GPU dedicada, usando llama.cpp como runtime.
- Automatización de agentes con tool calling: su soporte declarado de function calling permite integrarlo en orquestadores de agentes que invocan APIs externas (calendario, correo, búsqueda) en entornos con recursos limitados.
- Generación de código en editores y CLI: puede emplearse como autocompletado o generador de snippets en herramientas de desarrollo, con latencia baja gracias al reducido coste computacional de los pesos ternarios.
- Enrutamiento y clasificación de intenciones en pipelines de atención al cliente: un modelo de 2B es adecuado para tareas de clasificación y extracción de entidades previas a un modelo mayor, reduciendo coste por consulta.
- Prototipado rápido de aplicaciones LLM en hardware de consumo: sirve para validar prompts, flujos de agentes y esquemas de herramientas antes de migrar a modelos mayores.
- Inferencia en el borde (edge computing): su huella de memoria reducida permite desplegarlo en dispositivos con restricciones de RAM, como Raspberry Pi de gama alta o routers con NPU, para tareas de resumen o respuesta a comandos.
- Experimentación académica con cuantización ternaria: útil para estudiar el impacto de BitNet-style quantization en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos ternarios de 1,58 bits, los 2.008 millones de parámetros ocupan aproximadamente 0,4 GB en el mejor caso teórico; en la práctica, el formato GGUF ternario suele ocupar entre 0,5 y 1 GB incluyendo metadatos y tensores no cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama si se importa el GGUF, y potencialmente vLLM o TGI si se dispone de soporte para pesos ternarios (no confirmado).
- Latencia y throughput: no disponibles; se espera un throughput alto en CPU gracias a las operaciones de bajo coste, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-2B | 2,0B | no disponible | Ternaria 1,58 bits + GGUF | Propietaria (gated) | Restringida |
| Qwen2.5-1.5B | 1,5B | 32K (tipico en la familia) | FP16, GGUF, AWQ | Apache 2.0 | Abierta |
| Llama 3.2 1B | 1,2B | 128K | FP16, GGUF | Llama Community License | Abierta con condiciones |
| BitNet b1.58 2B4T (Microsoft) | 2,4B | 4K | Ternaria 1,58 bits | MIT | Abierta |

La comparativa con Qwen2.5-1.5B, Llama 3.2 1B y BitNet b1.58 2B4T es orientativa: no se dispone de datos de rendimiento del modelo JiRack que permitan una comparación cuantitativa. La principal diferencia frente a las alternativas abiertas es su licencia propietaria y el acceso restringido, que limita la reproducibilidad y el uso comercial sin autorización explícita.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que dificulta la auditoría y el uso en producción sin aprobación del autor.
- Licencia propietaria (jirack-proprietary): no se garantiza el uso comercial, la redistribución ni la modificación sin permiso expreso; revisar los términos antes de cualquier despliegue.
- Sin benchmarks publicados: no hay evidencia independiente de su calidad en razonamiento, código o function calling.
- Idiomas no declarados: el tag `en` sugiere un enfoque en inglés; el rendimiento en castellano es incierto.
- Riesgo de alucinación: como todo modelo generativo de 2B parámetros, puede producir información falsa con alta confianza, especialmente en tareas de razonamiento complejo.
- Cuantización ternaria agresiva: la precisión de 1,58 bits puede degradar tareas que requieren matices finos (matemáticas, código complejo) en comparación con pesos FP16.
- Contexto desconocido: sin ventana de contexto publicada, no se recomienda para tareas de documento largo sin validación previa.
- Sin información sobre sesgos: no se documentan evaluaciones de sesgo ni mitigaciones.
- Modelo base poco documentado: JiRackUltra_1b carece de información pública en la búsqueda realizada, lo que impide trazar el linaje de entrenamiento.

## Enlaces

- [Hugging Face: CMSManhattan/JiRackTernaryPrecision-2B](https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-2B)
- [Modelo base: CMSManhattan/JiRackUltra_1b](https://huggingface.co/CMSManhattan/JiRackUltra_1b)
- [Repositorio llama.cpp](https://github.com/ggerganov/llama.cpp)
- [Paper BitNet b1.58 (referencia de cuantizacion ternaria)](https://arxiv.org/abs/2402.17764)
