# BinceQu/robocoder-27b

## Resumen

RoboCoder-27B es un agente de codificación robótica multimodal (image-text-to-text) de 27 356 728 560 parámetros, desarrollado por BinceQu en el marco del proyecto RoboHarness ("RoboHarness: Minimal Coding Harness, General Robot Agents", arXiv:2610.14018). El modelo parte de Qwen3.8-27B y se afina mediante SFT sobre una mezcla de aproximadamente 200 millones de tokens que abarca tres encarnaciones robóticas heterogéneas (R1 Pro, ARX X5 y Panda) y cinco particiones de espacio de trabajo, con el objetivo de generar código de control de robots a partir de instrucciones e imágenes.

El problema que aborda es la generalización entre cuerpos robóticos y entre arneses de ejecución (*harnesses*): en lugar de entrenar un modelo específico por robot, RoboCoder-27B se entrena de forma cruzada para que un único agente pueda escribir código de política para humanoides, brazos dobles de sobremesa y brazos únicos móviles. Los resultados publicados en la model card muestran mejoras sustanciales frente a alternativas como π₀.₅, RLC, G0.5, OpenWAM-α, RoboRSI-27B, GR00T N1.5 u OpenRUA + Opus 5 en BEHAVIOR, RoboDojo y RoboCasa365.

Es relevante ahora porque demuestra que el escalado de datos entre encarnaciones y arneses (de una a cinco particiones) aporta ganancias medibles (+14,0 puntos en RoboCasa365 y +7,5 puntos en RoboDojo frente al SFT de una sola partición), y porque se distribuye con licencia Apache 2.0, ventana de contexto de 262 144 tokens y soporte de tool calling compatible con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), inicializada desde Qwen3.8-27B; tag de familia `qwen3_5` |
| Parámetros totales | 27 356 728 560 (27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

RoboCoder-27B es un modelo de lenguaje y visión basado en la familia Qwen3.8-27B (etiqueta `qwen3_5`), por lo que hereda una arquitectura transformer con torre visual para entrada image-text-to-text. El pipeline declarado es `image-text-to-text` y el modelo se sirve con decodificación autoregresiva estándar; la model card no detalla innovaciones de atención (linear attention, SSM o híbridas), por lo que no se puede confirmar ninguna.

El entrenamiento consiste en un SFT sobre una mezcla de aproximadamente 200 millones de tokens, cross-embodiment y cross-harness, que cubre tres robots (R1 Pro humanoide de manipulación móvil en BEHAVIOR; ARX X5 de doble brazo de sobremesa en RoboDojo, puertos Agent-dev y URA; Panda de brazo único móvil en RoboCasa365, puertos Agent-dev y HexaShell) y cinco particiones de espacio de trabajo. Las ablaciones publicadas indican que el SFT con las cinco particiones supera al SFT de una sola partición: en RoboCasa365 (Panda, HexaShell) pasa de 0,20 a 0,34 (+14,0 puntos sobre el SFT de dominio único y desde 0,15 en el modelo base); en RoboDojo (ARX X5, Agent-dev, sin skill/prompt) pasa de 0,151 a 0,226 (+7,5 puntos sobre el SFT de dominio único y desde 0,100 en el base). No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores al SFT.

## Capacidades

- Generación de código de control robótico a partir de instrucciones en lenguaje natural e imágenes (pipeline image-text-to-text).
- Agente de codificación multi-paso con razonamiento (*thinking mode*) habilitado, tal como se configura en el servidor vLLM con `--reasoning-parser qwen3`.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder` en vLLM.
- Generalización cross-embodiment: políticas para humanoide bimanual (R1 Pro), doble brazo de sobremesa (ARX X5) y brazo único móvil (Panda).
- Generalización cross-harness: funciona con distintos arneses de ejecución (Agent-dev, URA, HexaShell) y particiones de espacio de trabajo.
- Capacidad de visión para interpretar observaciones del entorno robótico (entrada image-text-to-text).
- Capacidades multilingües: no disponible en la información proporcionada.
- Otras capacidades especiales (audio, vídeo): no disponible.

## Casos de uso

- **Generación de políticas para humanoides en BEHAVIOR-1K**: el modelo escribe código de control para R1 Pro (manipulación móvil bimanual) y se evalúa con el lanzador `scripts/run_robocoder-27b_behavior.sh`; es adecuado porque fue entrenado específicamente sobre esa encarnación y alcanza 43,27% en evaluación estricta held-out.
- **Automatización de tareas de doble brazo en RoboDojo**: para ARX X5 (42 tareas × 3 semillas) el modelo genera código de política que se ejecuta en el puerto Agent-dev o URA; su 31,64% held-out lo sitúa por delante de π₀.₅ (11,44%) y RoboRSI-27B (26,13%).
- **Manipulación móvil de brazo único en RoboCasa365**: con 50 tareas OOD × 2 instancias y el puerto HexaShell, el modelo produce código de control que logra 46,0%; útil para prototipar políticas antes de desplegar en hardware real.
- **Agente de codificación con tool calling en pipelines de robótica**: gracias a la ventana de 262 144 tokens y al soporte de function calling en vLLM, puede integrarse en un bucle agente que consulte APIs del simulador, lea observaciones y emita acciones en múltiples pasos.
- **Transferencia entre encarnaciones (cross-embodiment)**: un mismo checkpoint sirve para tres robots distintos, lo que reduce el coste de mantener modelos separados por plataforma y facilita adaptar políticas de un cuerpo a otro.
- **Investigación reproducible en evaluación de agentes robóticos**: el repositorio RoboHarness incluye lanzadores y arneses de evaluación reproducibles para BEHAVIOR, RoboDojo y RoboCasa365, lo que permite comparar nuevas políticas contra este baseline con protocolo estricto held-out.
- **Prototipado rápido de tareas con razonamiento**: el modo thinking y la configuración de muestreo recomendada (`temperature=1.0`, `top_p=0.95`, `top_k=20`) permiten generar y depurar código de robot en un endpoint compatible con OpenAI.

## Benchmarks y rendimiento

Evaluación estricta held-out publicada en la model card:

| Benchmark | Encarnación | RoboCoder-27B | Comparativas |
|---|---|---|---|
| BEHAVIOR | R1 Pro (humanoide móvil bimanual) | 43,27% | π₀.₅ 28,08%; RLC 31,63%; G0.5 34,84% |
| RoboDojo | ARX X5 (doble brazo de sobremesa, 42 tareas × 3 semillas) | 31,64% | π₀.₅ 11,44%; OpenWAM-α 17,18%; G0.5 20,23%; RoboRSI-27B 26,13% |
| RoboCasa365 | Panda (brazo único móvil, 50 tareas OOD × 2 instancias) | 46,0% | π₀.₅ 16,9%; GR00T N1.5 23,9%; OpenRUA + Opus 5 39,4% |

Ablaciones de escalado cross-embodiment y cross-harness (held-out):

| Benchmark | Modelo base | SFT una partición | SFT cinco particiones |
|---|---|---|---|
| RoboCasa365 (Panda, HexaShell) | 0,15 | 0,20 | 0,34 |
| RoboDojo (ARX X5, Agent-dev, sin skill/prompt) | 0,100 | 0,151 | 0,226 |

No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa, un modelo de 27,36 B parámetros en safetensors ocupa aproximadamente 54,7 GB en precisión de 16 bits (tamaño del repo), por lo que requiere al menos ese espacio más overhead de activaciones y caché KV.
- La configuración de referencia de vLLM usa `--tensor-parallel-size 2`, lo que implica servir el modelo repartido en al menos 2 GPUs.
- GPU recomendadas: no especificadas; por tamaño, el despliegue en 16 bits encaja en configuraciones multi-GPU tipo A100/H100. Para GPU de consumo (p. ej. RTX 4090 de 24 GB) sería necesaria cuantización, cuyos formatos no se detallan en la información disponible.
- Opciones de despliegue: vLLM con endpoint compatible con OpenAI (configuración documentada con `--max-model-len 262144`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3`). No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BEHAVIOR | RoboDojo | RoboCasa365 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| RoboCoder-27B | 27,36 B | 262 144 | 43,27% | 31,64% | 46,0% | Apache 2.0 | Hugging Face (BinceQu/robocoder-27b) |
| RoboRSI-27B | no disponible | no disponible | no disponible | 26,13% | no disponible | no disponible | no disponible |
| π₀.₅ | no disponible | no disponible | 28,08% | 11,44% | 16,9% | no disponible | no disponible |
| G0.5 | no disponible | no disponible | 34,84% | 20,23% | no disponible | no disponible | no disponible |

Otras referencias citadas en la evaluación: RLC (31,63% en BEHAVIOR), OpenWAM-α (17,18% en RoboDojo), GR00T N1.5 (23,9% en RoboCasa365) y OpenRUA + Opus 5 (39,4% en RoboCasa365). No se dispone de sus parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está especializado en generación de código de control robótico; no se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K), por lo que su rendimiento como LLM genérico es desconocido.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento multilingüe fuera del inglés sin evaluación adicional.
- Riesgo de alucinación: como agente de codificación, puede generar código de política sintácticamente válido pero semánticamente incorrecto; la evaluación held-out estricta mitiga parcialmente este riesgo, pero no lo elimina en producción.
- Dependencia del arnés: el rendimiento cross-harness se ha medido en puertos concretos (Agent-dev, URA, HexaShell); otros arneses o particiones de espacio de trabajo pueden degradar los resultados.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución; conviene revisar los términos del modelo base Qwen3.8-27B del que se inicializa.
- Requisitos de despliegue elevados: 54,7 GB de pesos en el repo y configuración de referencia con tensor parallelism 2; no apto para GPU de consumo sin cuantización, cuyos formatos no se detallan.
- Reproducibilidad: los benchmarks requieren los lanzadores y arneses de RoboHarness; los resultados no son directamente comparables sin ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/BinceQu/robocoder-27b
- Paper (arXiv:2610.14018): https://arxiv.org/abs/2610.14018
- Página del proyecto RoboHarness: https://roboharness-lab.github.io/
- Resumen del paper: https://roboharness-lab.github.io/paper/
- Código y benchmarks (GitHub): https://github.com/BinceQu/RoboHarness
- Assets y trayectorias (Hugging Face Datasets): https://huggingface.co/datasets/BinceQu/RoboHarness-assets
- DOI: https://doi.org/10.48550/arXiv.2610.14018
