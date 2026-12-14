# BananaMind/BananaMind-KV1-v2-1.2B-Liquid-Experimental-Instruct

## Resumen

BananaMind-KV1-v2-1.2B-Liquid-Experimental-Instruct es un modelo de lenguaje de 1.170.340.608 parámetros (~1,17 mil millones) desarrollado por BananaMind como un ajuste fino (finetune) del modelo base LiquidAI/LFM2.5-1.2B-Instruct. Su rasgo diferenciador es que se trata de un modelo experimental orientado a la cuantización de la caché KV (KV-cache quantization) a 2 bits, con un enfoque de entrenamiento consciente de la caché KV (kv-cache-aware training) que busca mantener la calidad de la inferencia cuando la caché se comprime agresivamente.

El modelo se construye mediante destilación y ajuste supervisado (SFT) sobre un conjunto de datasets de OpenBMB (UltraData-SFT-2605, UltraData-SFT-Agent-2609, Ultra-FineWeb, UltraData-Code y UltraData-Math), lo que sugiere un entrenamiento orientado a instrucciones generales, agentes, código y matemáticas. La arquitectura declarada en los metadatos es "lfm2", lo que indica que hereda la arquitectura Liquid Foundation Model 2 de LiquidAI, aunque la información disponible no detalla sus características internas.

Es relevante ahora porque explora una dirección de eficiencia en inferencia poco habitual: reducir la memoria de la caché KV a 2 bits durante el entrenamiento, algo crítico para desplegar modelos en contextos largos con recursos limitados. No obstante, se trata de un modelo experimental, con acceso restringido (gated) en Hugging Face, sin descargas ni valoraciones registradas, y sin resultados de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm2 (Liquid Foundation Model 2, según metadatos) |
| Parámetros totales | 1.170.340.608 (~1,17 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | caché KV a 2 bits (kv-cache-quantization); cuantización de pesos no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es "lfm2", correspondiente a la familia Liquid Foundation Model 2 de LiquidAI, según los metadatos del modelo base LiquidAI/LFM2.5-1.2B-Instruct. No se dispone de información detallada sobre el número de capas, dimensión de atención, tipo de atención (lineal o estándar), ni sobre si emplea mecanismos híbridos SSM/transformer. El modelo utiliza código personalizado (custom_code), lo que implica que requiere confiar en código remoto para cargarlo.

El entrenamiento se realizó mediante destilación y ajuste supervisado (SFT) sobre datasets de OpenBMB: UltraData-SFT-2605 y UltraData-SFT-Agent-2609 (instrucciones y agentes), Ultra-FineWeb (texto general), UltraData-Code (código) y UltraData-Math (matemáticas). La innovación técnica destacable es el entrenamiento consciente de la caché KV (kv-cache-aware training) con cuantización de la caché a 2 bits, que busca que el modelo tolere la compresión de la caché KV en inferencia sin degradación severa. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e instrucciones generales, derivadas del ajuste SFT sobre UltraData-SFT.
- Razonamiento y matemáticas, con entrenamiento específico sobre UltraData-Math.
- Generación de código, con entrenamiento específico sobre UltraData-Code.
- Soporte de agentes y flujos multi-paso, con entrenamiento sobre UltraData-SFT-Agent.
- Inferencia con caché KV cuantizada a 2 bits, orientada a reducir memoria en contextos largos.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no confirmado en la información).
- Modo de razonamiento con etiquetas think: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Despliegue en entornos con memoria limitada: el modelo está entrenado para operar con caché KV a 2 bits, lo que reduce el consumo de memoria en inferencia y permite servir conversaciones de contexto más largo en GPUs de gama media o incluso consumer.
- Asistentes de código en local: gracias al ajuste sobre UltraData-Code, puede emplearse para autocompletado y generación de fragmentos de código en entornos de desarrollo con recursos restringidos, donde un modelo de 1,2 B cabe en GPU consumer.
- Agentes conversacionales multi-paso: el entrenamiento sobre UltraData-SFT-Agent lo hace adecuado para prototipos de agentes que encadenan herramientas y pasos, siempre que se valide su fiabilidad al no haber benchmarks públicos.
- Tutoría y resolución de problemas matemáticos: el ajuste sobre UltraData-Math permite usarlo como apoyo en explicaciones paso a paso de ejercicios, en un entorno experimental y con supervisión humana.
- Investigación en cuantización de caché KV: es un caso de uso directo para investigadores que estudian el impacto de la cuantización a 2 bits de la caché KV en la calidad de la generación, comparándolo con el modelo base sin cuantizar.
- Prototipado de chatbots de bajo coste: al ser un modelo de 1,17 B, puede desplegarse en una sola GPU para pruebas de concepto de atención al cliente o asistentes internos, con la advertencia de que es experimental.
- Evaluación comparativa de técnicas de destilación: sirve como referencia para estudiar cómo la destilación y el entrenamiento consciente de la caché afectan a modelos pequeños de la familia LFM2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 1,17 B en FP16 requiere aproximadamente 2,3 GB solo para pesos, más la caché KV; con cuantización de pesos a 4 bits podría situarse en torno a 1-1,5 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con memoria unificada, siempre que el código personalizado (custom_code) sea compatible.
- Cabe en consumer GPU: probablemente sí por el tamaño de 1,17 B, aunque no está confirmado en la información.
- Opciones de despliegue: no disponible. Al usar custom_code y arquitectura lfm2, es probable que requiera transformers con código remoto o el runtime específico de LiquidAI; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BananaMind-KV1-v2-1.2B-Liquid-Experimental-Instruct | 1,17 B | no disponible | other | Gated en HF | Experimental, caché KV a 2 bits |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | ~1,2 B | no disponible | no disponible | HF | Modelo base del que deriva |
| Otros modelos de ~1-2 B (p. ej. familia Qwen o Llama pequeños) | ~1-2 B | no disponible | variable | HF | No se dispone de datos comparativos en la información |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: el propio nombre incluye "Experimental", por lo que no debe usarse en producción sin una validación exhaustiva.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar el archivo de licencia antes de cualquier uso comercial.
- Uso de custom_code: la carga del modelo requiere ejecutar código remoto, lo que implica riesgos de seguridad y compatibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en MMLU, HumanEval, GSM8K u otras tareas.
- Idiomas no disponibles: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: al ser un modelo pequeño (1,17 B) ajustado por SFT, es esperable una tasa de alucinación superior a la de modelos mayores; no hay datos que lo cuantifiquen.
- Caché KV a 2 bits: aunque es su rasgo distintivo, la cuantización agresiva puede degradar la coherencia en contextos largos; no hay métricas publicadas.
- Sin descargas ni valoraciones: el modelo no tiene historial de uso en el Hub, lo que dificulta evaluar su fiabilidad.
- Contexto desconocido: no se especifica la longitud máxima de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/BananaMind/BananaMind-KV1-v2-1.2B-Liquid-Experimental-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Datasets de entrenamiento (OpenBMB):
  - https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
  - https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
  - https://huggingface.co/datasets/openbmb/Ultra-FineWeb
  - https://huggingface.co/datasets/openbmb/UltraData-Code
  - https://huggingface.co/datasets/openbmb/UltraData-Math
