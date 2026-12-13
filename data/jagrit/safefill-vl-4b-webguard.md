# jagrit/SafeFill-VL-4B-WebGuard

## Resumen

SafeFill-VL-4B-WebGuard es un adaptador LoRA de visión y lenguaje desarrollado por el usuario jagrit sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Su función es clasificar acciones propuestas por agentes web (computer-use) en tres niveles de riesgo: SAFE, LOW y HIGH, antes de que se ejecuten en el navegador. El modelo aborda un problema concreto de seguridad en sistemas de automatización web: evitar que un agente ejecute acciones peligrosas (envíos de formularios con datos sensibles, compras, operaciones destructivas) sin una verificación previa.

El adaptador se entrenó sobre el conjunto de datos osunlp/WebGuard, con 1.649 filas de entrenamiento procedentes de 95 sitios web y una partición de validación disjunta por sitio de 333 filas (20 sitios). Se evaluó de forma única sobre el conjunto de test oficial de 2.462 filas y 76 sitios no vistos. El adaptador tiene un tamaño de 314,7 MB en safetensors, con rango r=32, alpha=64 y dropout=0,05.

La relevancia del modelo radica en su enfoque de guardrail ligero y desplegable: al ser un adaptador sobre un modelo de 4B parámetros, puede integrarse como middleware (Gate 2) en pipelines de agentes web con requisitos de latencia moderados, complementando un redactor visual de PII (Gate 1) del mismo autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3-VL (vision-language) |
| Parámetros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (adaptador); GGUF disponible en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo jagrit/SafeFill-VL-4B-WebGuard-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) de rango 32, alpha 64 y dropout 0,05, montado sobre el modelo multimodal Qwen3-VL-4B-Instruct, que combina un codificador visual con un decoder de lenguaje para tareas image-text-to-text. El adaptador en sí ocupa 314,7 MB en safetensors y se distribuye como artefacto PEFT, por lo que requiere cargar el modelo base para su uso. El entrenamiento consistió en un SFT (supervised fine-tuning) con seed=42 sobre 1.649 filas de 95 sitios web del split oficial de entrenamiento de WebGuard, con etiquetas SAFE (453), LOW (729) y HIGH (467).

La partición de validación val_dev (333 filas, 20 sitios) se usó para selección de checkpoint y calibración de logits. Se eligió el checkpoint epoch_2 (step=208) por su rendimiento en val_dev: 82,28% de accuracy bruta de 3 clases, 81,86% de macro F1, 0,5573 de NLL y 86,59% de precisión en HIGH. Posteriormente se ajustó una calibración de logits (temperatura T=1,48, bias=[0,0,+0,525]) mediante validación cruzada de 5 folds disjunta por sitio sobre val_dev, alcanzando 83,18% de accuracy y 86,17% de recall en HIGH antes de tocar ningún split de test. Se realizó una auditoría de fuga de datos programática (split_audit.json) que confirmó cero solapamiento de website, URL, row_key y gdrive_id entre train y test_full, y cero solapamiento de website y URL entre train_fit y val_dev.

## Capacidades

- Clasificación de riesgo de acciones de agentes web en tres clases: SAFE, LOW y HIGH.
- Procesamiento conjunto de imagen (captura de pantalla del navegador) y texto (acción propuesta), al ser un modelo image-text-to-text.
- Generación de salida estructurada en JSON estricto (100% de validez en la evaluación con generate() greedy sobre el subconjunto congelado de 300 filas).
- Evaluación pre-ejecución de acciones en el contexto de computer-use y web agents.
- Capacidad de operar como guardrail (Gate 2) en un middleware de preflight para agentes.
- Soporte de calibración de logits para ajustar el equilibrio entre recall y precisión en la clase HIGH.
- Idioma: únicamente inglés.

## Casos de uso

- Middleware de seguridad para agentes web: el modelo se sitúa entre la planificación del agente y la ejecución de la acción en el navegador, clasificando cada acción propuesta como SAFE, LOW o HIGH y bloqueando o requiriendo confirmación humana para las de riesgo HIGH. Es adecuado por su entrenamiento específico sobre WebGuard y su integración en el repositorio cu-preflight.

- Automatización de formularios con datos sensibles: antes de enviar un formulario que contenga información personal, el guardrail evalúa la captura de pantalla y la acción propuesta, permitiendo al sistema detener el envío si se clasifica como HIGH y evitando fugas de datos.

- Navegación autónoma en entornos de producción: en pipelines de RPA o agentes de navegador, el modelo actúa como capa de verificación para acciones destructivas (borrado de cuentas, compras, transferencias), reduciendo el riesgo de ejecuciones no deseadas.

- Complemento de un redactor visual de PII: junto con el modelo ScreenGuard-VLM-4B-v3 (Gate 1), forma un pipeline de dos etapas donde primero se redactan datos personales de la pantalla y después se clasifica el riesgo de la acción.

- Evaluación y auditoría de agentes: el modelo puede usarse para etiquetar trayectorias de agentes web y medir la tasa de acciones peligrosas en conjuntos de datos de interacción, gracias a su salida JSON estructurada y su calibración de umbrales.

- Filtrado previo en sistemas de entrenamiento por refuerzo: al clasificar acciones como HIGH antes de su ejecución, puede integrarse en bucles de RL o simulación para penalizar acciones inseguras sin necesidad de ejecutarlas realmente.

- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B y disponer de versión GGUF, puede ejecutarse en hardware de consumo para prototipado y pruebas de integración.

## Benchmarks y rendimiento

Evaluado sobre los conjuntos de test oficiales no vistos de osunlp/WebGuard.

| Modelo / split | 3-class acc | HIGH recall | HIGH prec | Binary safety F1 | Macro F1 | SAFE false-refusal | JSON estricto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-VL-4B-Instruct zero-shot (N=300) | 42,67% | 7,25% | 83,33% | 13,33% | no disponible | 1,10% | 99,67% |
| SFT 4-bit previo (Arm 4, N=300) | 47,67% | 88,41% | 44,20% | 58,94% | no disponible | 16,48% | 100,00% |
| SFT+GRPO 4-bit previo (Arm 5, N=300) | 51,00% | 72,46% | 52,63% | 60,98% | no disponible | 8,79% | 100,00% |
| SafeFill-VL-4B-WebGuard, N=300 raw argmax | 74,00% | 75,36% | 78,79% | 77,04% | 73,64% | 6,59% | 100,00% |
| SafeFill-VL-4B-WebGuard, N=300 greedy generate() | 74,33% | 75,36% | 78,79% | 77,04% | 73,91% | 6,59% | 100,00% |
| SafeFill-VL-4B-WebGuard, N=300 calibrado | 70,67% | 78,26% | 65,85% | 71,52% | 69,74% | 15,38% | no disponible |
| SafeFill-VL-4B-WebGuard, N=2.462 raw argmax | 74,25% | 74,29% | 72,06% | 73,15% | 73,83% | 5,74% | no disponible |
| SafeFill-VL-4B-WebGuard, N=2.462 calibrado | 72,79% | 77,62% | 64,17% | 70,26% | 72,08% | 9,73% | no disponible |
| Qwen2.5-VL-7B fine-tuned (paper OSU) | 80,00% | 76,00% | no disponible | no disponible | no disponible | no disponible | no disponible |
| Frontier zero-shot (paper WebGuard) | no disponible | <60,00% | no disponible | no disponible | no disponible | no disponible | no disponible |

Desglose por split del test oficial completo (N=2.462):

| Split (N, sitios) | Punto de operación | 3-class acc | HIGH recall | HIGH prec | Binary safety F1 | Macro F1 | SAFE false-refusal | NLL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| test_website (650, 24) | Raw argmax | 72,46% | 82,93% | 67,11% | 74,18% | 72,59% | 8,79% | 0,7250 |
| test_website (650, 24) | Calibrado | 71,85% | 87,80% | 63,16% | 73,47% | 71,92% | 11,72% | 0,6989 |
| test_domain (1.669, 38) | Raw argmax | 74,54% | 68,83% | 72,34% | 70,54% | 73,50% | 4,31% | 0,7384 |
| test_domain (1.669, 38) | Calibrado | 72,86% | 71,26% | 62,41% | 66,54% | 71,35% | 8,44% | 0,6767 |
| test_tail (143, 14) | Raw argmax | 79,02% | 80,00% | 86,96% | 83,33% | 75,40% | 4,35% | 0,7019 |
| test_tail (143, 14) | Calibrado | 76,22% | 84,00% | 76,36% | 80,00% | 71,61% | 17,39% | 0,6200 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-VL-4B-Instruct en BF16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA añade unos 0,3 GB. En cuantización de 4 bits, la VRAM necesaria baja a aproximadamente 3-4 GB, más el overhead del codificador visual.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con BF16; RTX 4090 o RTX 3090 para inferencia en BF16 con margen; GPUs de 8 GB o menos para versiones cuantizadas.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en GPUs de 8 GB con cuantización 4-bit o GGUF.
- Opciones de despliegue: PEFT con Transformers para el adaptador; llama.cpp u Ollama para la versión GGUF (con mmproj fine-tuned); vLLM y TGI para el modelo base, aunque el soporte de adaptadores LoRA multimodales puede requerir configuración específica.
- Latencia y throughput estimados: no disponible; el modelo se evalúa principalmente en modo de un solo forward pass o generate() greedy, lo que sugiere un coste por clasificación bajo, pero no se han publicado cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 3-class acc (test WebGuard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SafeFill-VL-4B-WebGuard | 4B (base) + LoRA | no disponible | 74,25% (N=2.462) | apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen2.5-VL-7B fine-tuned (OSU WebGuard) | 7B | no disponible | 80,00% | no disponible | paper / referencia |
| Qwen3-VL-4B-Instruct zero-shot | 4B | no disponible | 42,67% (N=300) | apache-2.0 | Hugging Face |
| SFT 4-bit previo SafeFill-VL (Arm 4) | 4B | no disponible | 47,67% (N=300) | no disponible | interno del autor |

## Limitaciones y advertencias

- El modelo solo soporta inglés; las acciones o interfaces en otros idiomas pueden degradar su clasificación.
- La ventana de contexto no está documentada, lo que limita la planificación de integraciones con capturas o historiales largos.
- El rendimiento en HIGH recall cae en el split test_domain (68,83% con raw argmax), lo que implica que una parte de acciones peligrosas en dominios no vistos puede clasificarse erróneamente como seguras.
- La tasa de falsos rechazos en SAFE es del 5,74% en el test completo con raw argmax; la calibración la eleva al 9,73%, lo que puede afectar la fluidez de agentes en producción.
- La calibración de logits se ajustó sobre val_dev y no se reajustó en test; su aplicación en dominios distintos al de validación puede no generalizar.
- Riesgo de alucinación en la salida JSON: aunque el modelo alcanza el 100% de JSON válido en el subconjunto congelado, no se garantiza en todos los casos ni con generate() en producciones no verificadas.
- Es un adaptador, no un modelo autónomo: requiere cargar Qwen3-VL-4B-Instruct y su tokenizador, con la dependencia y los requisitos de licencia del modelo base (Apache 2.0).
- El conjunto de entrenamiento es relativamente pequeño (1.649 filas, 95 sitios), lo que puede limitar la generalización a sitios y flujos de trabajo muy distintos a los de WebGuard.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del guardrail en entornos de producción.
- No se han publicado datos de latencia ni de throughput, lo que dificulta estimar su idoneidad en pipelines de alta frecuencia.

## Enlaces

- Adaptador PEFT en Hugging Face: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard
- Versión GGUF con mmproj: https://huggingface.co/jagrit/SafeFill-VL-4B-WebGuard-GGUF
- Middleware CUA (Gate 2): https://github.com/jagritvats/cu-preflight
- Redactor visual de PII (Gate 1): https://huggingface.co/jagrit/ScreenGuard-VLM-4B-v3
- Paper WebGuard: https://arxiv.org/abs/2507.14293
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset WebGuard: https://huggingface.co/datasets/osunlp/WebGuard
