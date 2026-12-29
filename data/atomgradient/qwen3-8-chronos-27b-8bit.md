# AtomGradient/Qwen3.8-Chronos-27B-8bit

## Resumen

Qwen3.8-Chronos-27B-8bit es un paquete de modelo cuantizado a 8 bits publicado por AtomGradient bajo el marco Chronos v0.8.0. Incluye un "puente" de manifold de roles continuo firmado de 256 dimensiones (`.v9rk` / `.v9pp`) y se distribuye como artefacto listo para su uso con las librerías `chronos-learn` y `chronos-infer` en su versión 0.8.0. El nombre sugiere una base derivada de la familia Qwen3.8, aunque la model card no aporta detalles del modelo original.

El paquete está orientado a inferencia en dispositivo (on-device) a través de múltiples backends: Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, con enrutamiento automático declarado por debajo de 2 ms. Chronos añade una capa de arbitraje denominada VSP1 sin texto (Tier-2) y un mecanismo de relay Path B, lo que apunta a un sistema de orquestación de roles o agentes más que a un modelo convencional aislado. El autor también etiqueta el proyecto con "continual-learning".

Su relevancia actual radica en que propone un formato de distribución de modelos cuantizados con metadatos de enrutamiento y licencia personalizada, no en una mejora demostrada de capacidades del modelo base. El repositorio ocupa 28,6 GB y acumula 60 descargas y 0 "likes" en el momento de la ficha, con actualizaciones recientes (28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.8 (según nombre y tag `qwen3_5`); arquitectura exacta no disponible |
| Parametros totales | No disponible (el recuento "27B" del nombre no está verificado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (único formato publicado) |
| Idiomas soportados | No disponibles |
| Licencia | MITNC-1.1 + addendum "No Claude" (`SPDX: LicenseRef-MITNC-1.1-NoClaude`); source-available, no OSI |
| Formato de pesos | safetensors, más los artefactos de puente `.v9rk` / `.v9pp` |
| Tamaño del repositorio | 28,6 GB |
| Backends de inferencia declarados | Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD |
| Publisher | AtomGradient |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra etapa de alineamiento. El nombre del paquete y el tag `qwen3_5` apuntan a una adaptación de la familia Qwen3.8, pero el autor no documenta qué modificaciones, destilación o ajuste fino ha aplicado sobre ella.

Lo que sí detalla la model card es la capa Chronos v0.8.0 que acompaña al modelo: un "puente de manifold de roles continuo firmado de 256 dimensiones" con artefactos `.v9rk` y `.v9pp`, enrutamiento `AUTO` entre los cinco backends declarados con latencia inferior a 2 ms, arbitraje Tier-2 de VSP1 sin texto y un mecanismo de relay Path B. El package se describe como "lockless" y el conjunto de etiquetas incluye `continual-learning` y `on-device`. No se aportan métricas de entrenamiento ni detalles de cómo se construyó el puente.

## Capacidades

- Generación de texto genérica, en la medida en que la herede del modelo base Qwen3.8; no se documentan capacidades específicas.
- Enrutamiento automático entre backends de ejecución (Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD) con latencia declarada por el autor inferior a 2 ms.
- Orquestación de roles mediante el puente de manifold continuo firmado de 256 dimensiones.
- Arbitraje VSP1 en modo Tier-2 sin texto.
- Relay Path B, presumiblemente para encadenar etapas o agentes; el autor no lo explica.
- Soporte de tool calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido: no documentado.
- Visión y audio: no disponibles.

## Casos de uso

- **Inferencia en dispositivo con backend adaptable**: el paquete selecciona automáticamente entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, lo que permite desplegarlo en portátiles con GPU discreta, equipos Apple Silicon o incluso servidores sin acelerador sin reescribir el código de carga.
- **Orquestación de agentes con roles múltiples**: el puente de manifold de roles continuo de 256 dimensiones permite asignar roles distintos (por ejemplo, planificador, ejecutor, crítico) sin concatenar largas instrucciones de sistema si el flujo interno de Chronos lo explota como sugiere la descripción.
- **Prototipado de arbitraje de decisiones**: el mecanismo VSP1 Tier-2 sin texto ofrece una vía para elegir entre salidas candidatas sin enviar prompts adicionales al modelo, útil en pipelines donde la latencia de un segundo pase no es asumible.
- **Aprendizaje continuo a nivel de sistema**: la etiqueta `continual-learning` sugiere que el paquete está pensado para actualizar el puente de roles a medida que cambian las tareas, sin reentrenar los pesos.
- **Distribución de modelos con licencia personalizada**: organizaciones que quieran excluir a partes concretas del derecho de uso (en este caso Anthropic y productos Claude) pueden servirse de este formato y su licencia como plantilla de gobernanza.
- **Evaluación comparativa de backends**: con cinco backends soportados y selección automática, el paquete sirve para medir latencia y throughput de un mismo modelo 8-bit sobre distintos entornos hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 28,6 GB; con cuantización de 8 bits las estimaciones rondan 30–35 GB de VRAM si se carga completo en memoria, más overhead del contexto. El autor no publica cifras oficiales.
- **GPU recomendadas**: A100 40 GB, H100, L40S o RTX A6000 (48 GB) encajan sin esfuerzo. La RTX 4090 (24 GB) probablemente no permite cargar el paquete completo en FP8/INT8 a menos que el enrutado Chronos offloadée capas, algo no confirmado.
- **Consumer GPU**: el paquete de 28,6 GB excede 24 GB; laptops con GPU de 16 GB no son viables con el bundle tal cual. En Apple Silicon, los Mac con 32 GB o más de memoria unificada son la opción razonable.
- **Despliegue**: el autor recomienda `chronos-infer==0.8.0` con backends Metal, CUDA, OpenVINO, Vulkan y CPU SIMD. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no está documentada.
- **Latencia y throughput**: el único dato publicado es el del enrutado `AUTO`, inferior a 2 ms; no hay cifras de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.8-Chronos-27B-8bit | No verificado | No disponible | MITNC-1.1 + No Claude | HF, repo de 28,6 GB | No disponible |
| Qwen3 27B (referencia familiar) | No aplica como comparación exacta: no disponible en esta búsqueda | No disponible | Variable según la familia Qwen | No disponible | No disponible |
| Otros paquetes 8-bit de calidad similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparaciones publicadas en la información proporcionada. La única referencia indirecta es la que sugiere el nombre del paquete; no se ofrecen cifras.

## Limitaciones y advertencias

- **Arquitectura opaca**: no se documentan parámetros reales, longitud de contexto ni idiomas; cualquier decisión de producción requiere validar estos datos contra los pesos y la configuración del repo.
- **Tamaño no verificado**: Hugging Face advierte explícitamente de que el recuento de parámetros no está verificado. No usar los "27B" del nombre como dato fiable.
- **Licencia no OSI**: MITNC-1.1 prohibe explícitamente el uso por parte de Anthropic PBC, Claude, Claude Code, ClaudeBot y "cualquier laboratorio de IA que practique restricciones asimétricas de investigación o VIP gating". Es una licencia source-available con cláusula subjetiva; conviene revisión legal antes de uso comercial.
- **Atribución del modelo base**: el autor dice preservar los términos del modelo original en `NOTICE.md` y `LICENSE-weights.txt`. Si la licencia de Qwen3.8 impone condiciones adicionales, aplican también.
- **Sin benchmarks**: no hay evidencia pública de calidad (MMLU, HumanEval, GSM8K, etc.); la afirmación "< 2 ms" se refiere al enrutado, no a la generación.
- **Ecosistema propietario**: la inferencia se apoya en librerías `chronos-learn` / `chronos-infer` mantenidas por el autor, lo que crea dependencia de un stack joven y poco adoptado (60 descargas).
- **Riesgo de alucinación**: desconocido; no hay evaluación publicada.
- **Modelo no verificado por la comunidad**: 0 "likes" y escasa actividad en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-8bit
- Licencia: `LICENSE` en el repositorio (enlace relativo a la página de HF).
- Aviso de atribución: `NOTICE.md` y `LICENSE-weights.txt` en el repositorio.
- Librerías `chronos-learn` y `chronos-infer`, versión 0.8.0 (pypi no verificada en esta ficha).
