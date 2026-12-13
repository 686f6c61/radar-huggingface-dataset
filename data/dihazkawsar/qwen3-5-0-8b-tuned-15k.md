# dihazkawsar/qwen3.5-0.8b-tuned-15k

## Resumen

Qwen3.5-0.8B Tuned on Master 15K Unified Refined SFT es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario dihazkawsar en Hugging Face. El modelo parte de una arquitectura Qwen3.5 de aproximadamente 853 millones de parametros y ha sido entrenado sobre las 14.964 trayectorias completas del dataset dihazkawsar/master-sft-15k-refined-v1, un conjunto orientado a razonamiento y conversacion multimodal.

El ajuste se realizo mediante rsLoRA de alto rango (r=64, alpha=128) aplicado sobre las 12 proyecciones lineales del bloque language_model, que combina capas Gated DeltaNet, atencion completa y MLP. El tower de vision (model.visual.*, 153 tensores) se mantuvo congelado y se verifico bit a bit mediante SHA-256 tras la fusion de pesos, lo que preserva las capacidades visuales del modelo base. Los pesos resultantes se publican en BF16 fusionado y tambien en formato GGUF con proyector multimodal mmproj.

Su relevancia practica es la de un modelo pequeno (sub-1B) con capacidades de razonamiento y vision, licencia Apache 2.0 y pesos listos para ejecucion local. Esto lo hace util para prototipado rapido, despliegue en hardware de consumo y experimentacion con pipelines multimodales sin coste de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (Gated DeltaNet + atencion completa + MLP), con tower de vision |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados publicados); GGUF disponible en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF con mmproj para vision |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del modelo base, que combina capas Gated DeltaNet (un mecanismo de estado lineal recurrente) con capas de atencion completa y bloques MLP. El ajuste fino se aplico exclusivamente sobre el bloque language_model: las 12 proyecciones lineales (Gated DeltaNet, atencion completa y MLP) recibieron adaptadores rsLoRA de rango 64 con alpha 128, un rango considerable para un modelo de este tamano, lo que sugiere un ajuste agresivo sobre el comportamiento del modelo.

El entrenamiento uso el 100% de las 14.964 trayectorias del dataset master-sft-15k-refined-v1, descrito como trayectorias "spotless" (limpias) y orientado a razonamiento y SFT. La perdida final reportada es 1.5718. El tower de vision se mantuvo congelado y se verifico su integridad bit a bit (SHA-256) tras fusionar los adaptadores, de modo que las capacidades visuales deberian coincidir con las del modelo base. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el dataset de entrenamiento esta etiquetado como orientado a reasoning, por lo que se espera un refuerzo de comportamiento de razonamiento paso a paso.
- Capacidades de vision: el tower visual del modelo base se conserva intacto, por lo que el modelo mantiene entrada de imagenes y respuesta multimodal.
- Ajuste conversacional mediante SFT sobre trayectorias de dialogo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el entrenamiento sobre trayectorias podria favorecerlo, pero no hay confirmacion.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales en local: al ser un modelo sub-1B con vision y licencia Apache 2.0, permite montar un asistente que reciba imagenes y texto en una maquina de consumo sin coste de licencia.
- Clasificacion y descripcion de imagenes en pipelines de preprocesado: el tower visual congelado permite extraer descripciones o etiquetas de imagenes dentro de un flujo por lotes.
- Razonamiento ligero en el borde (edge): su tamano reducido facilita desplegarlo en dispositivos con poca VRAM o incluso CPU con cuantizacion GGUF.
- Generacion de texto asistida en herramientas de escritorio: integrable como modelo local en editores o asistentes de codigo basicos donde la latencia importa mas que la profundidad.
- Experimentacion academica con SFT y rsLoRA: sirve como referencia reproducible de un ajuste fino de alto rango sobre un modelo Qwen3.5 pequeno, con dataset y pesos publicos.
- Evaluacion de tecnicas de fusion de adaptadores: el autor documenta la verificacion SHA-256 del tower congelado, lo que lo convierte en un caso de estudio para validar pipelines de merge de LoRA.
- Filtrado y resumen de conversaciones: con contexto suficiente (no documentado) podria resumir hilos de soporte, aunque sin datos de ventana conviene validarlo antes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida final de entrenamiento (final_loss: 1.5718), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: en BF16, los 853 M de parametros ocupan aproximadamente 1,7 GB de pesos; con overhead de activaciones y cache KV, un despliegue realista requiere del orden de 3-4 GB de VRAM en BF16 y 1-2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien en CPU mediante GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (con mmproj para vision), vLLM o TGI para safetensors en servidor, y transformers para uso directo en Python.
- Latencia y throughput: no disponibles; al ser un modelo sub-1B se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Tuned (este) | 853 M | no disponible | Si | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-0.8B (base) | 853 M | no disponible | Si | Apache 2.0 | Hugging Face |
| Otros modelos sub-1B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base Qwen/Qwen3.5-0.8B, del que este ajuste hereda arquitectura y tower visual.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos de lenguaje pequenos; el ajuste SFT no elimina este comportamiento y puede reforzar estilos del dataset de entrenamiento.
- Sesgos: no documentados; al entrenar sobre un dataset propio del autor, pueden aparecer sesgos de dominio y de estilo no evaluados.
- Idiomas: no se declaran idiomas soportados; el rendimiento fuera del idioma o idiomas del dataset de entrenamiento es incierto.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar conversaciones largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset de entrenamiento antes de produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas; no se recomienda para produccion sin validacion propia.
- Capacidades de agentes y tool calling no confirmadas: no hay evidencia de que el ajuste las haya reforzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k
- GGUFs y mmproj de vision: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/dihazkawsar/master-sft-15k-refined-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
