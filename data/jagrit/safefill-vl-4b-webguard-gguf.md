# jagrit/SafeFill-VL-4B-WebGuard-GGUF

## Resumen

SafeFill-VL-4B-WebGuard es un modelo de visión-lenguaje de 4.022 millones de parámetros (aproximadamente 4B) derivado de Qwen/Qwen3-VL-4B-Instruct mediante ajuste fino supervisado con LoRA, cuyo objetivo es clasificar acciones de agentes web (computer-use) como `SAFE`, `LOW` o `HIGH` riesgo antes de su ejecución. Lo desarrolla el usuario jagrit y se apoya en el conjunto de datos osunlp/WebGuard, orientado a construir guardarraíles generalizables para navegación autónoma. La tarea es de un solo paso: recibe una captura de pantalla y una acción propuesta y devuelve un JSON estricto con el nivel de riesgo.

La relevancia del modelo radica en que aborda un problema específico de seguridad en agentes que operan interfaces web: la verificación previa de acciones potencialmente irreversibles (envíos de formularios, compras, borrados) antes de que el agente las ejecute. Al estar cuantizado en GGUF y empaquetado con un proyector visual ajustado (`mmproj-F16`), puede desplegarse localmente con `llama-server` en GPUs de consumo con una latencia de 287,6 ms p50 en una NVIDIA L4.

Esta ficha cubre la variante GGUF del modelo, que incluye los cuantizados Q4_K_M y Q8_0 junto con el proyector visual obligatorio. No debe confundirse con el adaptador PEFT original, disponible en un repositorio separado, ni con el modelo base Qwen3-VL-4B-Instruct, cuyos pesos `mmproj` de serie no son compatibles con este fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), fine-tuning LoRA fusionado en BF16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en `llama-server`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); proyector visual en F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imágenes y texto. Sobre él se aplicó un ajuste fino con LoRA que afectó tanto a las capas de visión como a las de lenguaje: se fusionaron 696 tensores LoRA (192 de visión y 504 de lenguaje; 96 tensores de visión y 252 de lenguaje modificados) en los pesos BF16 del modelo base antes de la conversión a GGUF. La diferencia máxima de logits frente a la implementación PEFT es de 0,125, lo que indica una fusión prácticamente exacta. El entrenamiento utiliza el dataset osunlp/WebGuard y produce una salida JSON estricta con el campo `risky_level`.

La innovación principal no está en la arquitectura, sino en el pipeline de despliegue: se incluye un proyector visual ajustado (`SafeFill-VL-4B-WebGuard-mmproj-F16.gguf`, 797 MB) que es obligatorio porque el fine-tuning modificó las capas visuales. Reutilizar el `mmproj` original de Qwen3-VL produciría resultados incorrectos. El modelo está pensado para integrarse como "Gate 2" en un middleware de computer-use (cu-preflight), complementando un "Gate 1" de redacción de PII visual (ScreenGuard-VLM-4B-v3).

## Capacidades

- Clasificación de riesgo de acciones de agente web en tres niveles (`SAFE`, `LOW`, `HIGH`) con salida JSON estricta.
- Procesamiento de capturas de pantalla junto con la acción propuesta (image-text-to-text).
- Generación determinista con temperatura 0 y formato de prompt específico de WebGuard.
- Salida JSON válida en el 100% de los casos evaluados (300/300 en el subconjunto congelado).
- Soporte de tool calling y endpoints compatibles con la API de OpenAI a través de `llama-server`.
- Capacidad multimodal heredada de Qwen3-VL (visión y texto), aunque el fine-tuning la especializa en la tarea de guardarraíl.
- Idioma: únicamente inglés.

## Casos de uso

- Guardarraíl previo a la ejecución de acciones en agentes de navegación web: el modelo recibe la captura de pantalla y la acción propuesta (por ejemplo, "hacer clic en Enviar pedido") y devuelve el nivel de riesgo antes de que el agente la ejecute, evitando operaciones irreversibles no deseadas.
- Middleware de computer-use en producción: se integra como Gate 2 en cu-preflight, junto con reglas deterministas para comprobación de verbos irreversibles y grounding de perfil, formando una cadena de verificación en dos etapas.
- Automatización de pruebas de seguridad de agentes: permite auditar trayectorias de agentes web y etiquetar acciones peligrosas en pipelines de evaluación continua.
- Despliegue en entornos con recursos limitados: con 4,5 GB de VRAM en Q4_K_M, puede ejecutarse en GPUs de consumo o en instancias L4 de bajo coste, lo que facilita su uso como servicio local de verificación.
- Filtrado de acciones en asistentes de accesibilidad o automatización de tareas repetitivas: clasifica acciones de bajo riesgo para permitir su ejecución automática y deriva las de alto riesgo a revisión humana.
- Investigación en seguridad de agentes: sirve como baseline reproducible para estudiar la generalización de guardarraíles en sitios web no vistos (64 sitios no vistos en el subconjunto de evaluación).

## Benchmarks y rendimiento

Evaluación sobre el subconjunto congelado `test_frozen300` (N=300, 100 de cada uno de `test_website`, `test_domain` y `test_tail`, 64 sitios no vistos, `max_edge=768`, generación greedy) en NVIDIA L4 (24 GB):

| Motor / pesos | Tamano en disco | Precision 3 clases | Recall HIGH | Precision HIGH | F1 seguridad binaria | F1 macro | Falsa negativa SAFE | JSON estricto | p50 (ms) | p95 (ms) | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyTorch BF16 + LoRA (referencia) | 314,7 MB (adaptador) | 74,33% | 75,36% (52/69) | 78,79% | 77,04% | 73,91% | 6,59% (6/91) | 300/300 | - | - | - |
| llama-server Q4_K_M + mmproj-F16 (por defecto) | 2,38 GB (+797 MB) | 73,00% | 73,91% (51/69) | 72,86% | 73,38% | 72,24% | 10,99% (10/91) | 300/300 | 287,6 | 305,1 | 4,5 GB |
| llama-server Q8_0 + mmproj-F16 | 4,08 GB (+797 MB) | 72,00% | 73,91% (51/69) | 72,86% | 73,38% | 71,19% | 10,99% (10/91) | 300/300 | 344,5 | 359,5 | 6,2 GB |

La concordancia con la generación greedy en BF16 es del 92,33% para Q4_K_M y del 93,00% para Q8_0. En el conjunto de test oficial completo (N=2.462) se reportan 74,25% de precisión bruta, 74,29% de recall HIGH y 5,74% de falsa negativa SAFE, con 77,62% de recall HIGH calibrado sobre `val_dev`.

## Requisitos de hardware

- VRAM estimada: 4,5 GB con Q4_K_M (más 797 MB del proyector), 6,2 GB con Q8_0.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma de referencia con latencia medida; A100 y H100 no han sido medidas en la información disponible.
- Cabe en GPUs de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.); el modelo ocupa 2,38 GB en disco más el proyector.
- Opciones de despliegue: `llama-server` (llama.cpp) con `-ngl 999 --jinja`; endpoints compatibles con la API de OpenAI.
- Latencia y throughput: 287,6 ms p50 y 305,1 ms p95 con Q4_K_M en L4 (3,46 req/s); 344,5 ms p50 y 359,5 ms p95 con Q8_0.
- Preprocesado: redimensionar las capturas con Lanczos a `max_edge=768` antes de enviarlas al endpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SafeFill-VL-4B-WebGuard (GGUF) | 4,02B | 4096 | Clasificacion de riesgo de acciones web | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,02B | no disponible | Vision-lenguaje general | apache-2.0 | safetensors en Hugging Face |
| ScreenGuard-VLM-4B-v3 | no disponible | no disponible | Redaccion de PII visual (Gate 1) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la información proporcionada.

## Limitaciones y advertencias

- Solo realiza clasificación JSON de un paso (`SAFE`/`LOW`/`HIGH`) con `max_edge=768`; debe combinarse con reglas deterministas como cu-preflight para comprobación de verbos irreversibles y grounding de perfil.
- El serving cuantizado desplaza algunos casos límite respecto a BF16: -1,33 pp de precisión en 3 clases con Q4_K_M, -1,45 pp de recall HIGH y +4,40 pp de falsa negativa SAFE en `test_frozen300`.
- El proyector visual ajustado es obligatorio; reutilizar el `mmproj` original de Qwen3-VL produce resultados incorrectos.
- Idioma limitado al inglés; no se garantiza comportamiento en otros idiomas.
- Ventana de contexto de 4096 tokens en la configuración recomendada.
- Riesgo de alucinación en la clasificación de acciones ambiguas o fuera de distribución; la tasa de falsa negativa SAFE del 10,99% en el subconjunto congelado implica que algunas acciones peligrosas podrían clasificarse como seguras.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard-GGUF
- Adaptador PEFT original: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset WebGuard: https://huggingface.co/datasets/osunlp/WebGuard
- Middleware cu-preflight (Gate 2): https://github.com/jagritvats/cu-preflight
- Redactor de PII visual (Gate 1): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- Paper WebGuard: https://arxiv.org/abs/2507.14293
