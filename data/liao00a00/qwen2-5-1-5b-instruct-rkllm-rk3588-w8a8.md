# Liao00a00/Qwen2.5-1.5B-Instruct-RKLLM-RK3588-W8A8

## Resumen

Qwen2.5-1.5B-Instruct-RKLLM-RK3588-W8A8 es una conversión del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen al formato RKLLM, optimizado para ejecutarse en el NPU del SoC Rockchip RK3588 con cuantización W8A8 (pesos y activaciones de 8 bits). Lo publica el usuario Liao00a00 en Hugging Face y su propósito es permitir la inferencia local de un LLM de 1.500 millones de parámetros en placas embebidas basadas en RK3588 (como Orange Pi 5, Radxa Rock 5 o Firefly RK3588) sin necesidad de GPU dedicada.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de la familia Qwen2.5, entrenado para seguir instrucciones y con soporte de contexto largo (hasta 32.768 tokens en la versión original). Esta conversión concreta está pensada para despliegues en el borde (edge computing), robótica, asistentes locales y aplicaciones IoT donde el consumo energético y el coste por unidad son críticos.

Su relevancia radica en que demuestra que es viable ejecutar modelos de lenguaje de calidad razonable en hardware de menos de 100 euros, usando el NPU de 6 TOPS del RK3588 mediante el toolkit RKLLM de Rockchip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), convertido a RKLLM |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en esta conversión (el modelo base soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta inglés y chino principalmente, con capacidades multilingües parciales) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKLLM (formato propietario de Rockchip para su NPU) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso de 1.500 millones de parámetros desarrollado por Alibaba Qwen. Fue entrenado con un corpus masivo de tokens (el informe técnico de Qwen2.5 indica 18 billones de tokens para la familia completa, aunque no se detalla la cifra exacta para el modelo de 1.5B) y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO) para alinearse con instrucciones de usuario.

Esta versión concreta no ha sido reentrenada: es una conversión del checkpoint original mediante el RKLLM Toolkit 1.3.1, realizada en una GPU NVIDIA Tesla V100-SXM2 de 16 GB. La cuantización W8A8 reduce el tamaño de los pesos a 8 bits y cuantiza también las activaciones, lo que permite ejecutar el modelo en el NPU del RK3588 con un consumo de memoria reducido (el repositorio ocupa 2,1 GB). La innovación principal no está en el modelo sino en el pipeline de conversión, que permite mapear las operaciones del transformer a las unidades de cómputo del NPU de Rockchip.

## Capacidades

- Generación de texto en inglés y chino (capacidades multilingües limitadas en el modelo base).
- Razonamiento básico y respuesta a instrucciones conversacionales.
- Generación de código en lenguajes comunes (Python, JavaScript, C, etc.) con calidad moderada para su tamaño.
- Resolución de problemas matemáticos sencillos.
- Soporte de tool calling / function calling (heredado del modelo base Qwen2.5-Instruct).
- Capacidad de seguir instrucciones multi-turno en conversaciones.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Ejecución en el NPU del RK3588 mediante la librería RKLLM.

## Casos de uso

- Asistente local en placas RK3588: el modelo puede ejecutarse íntegramente en el NPU de una Orange Pi 5 o Radxa Rock 5 para ofrecer un chatbot offline sin conexión a internet, útil en entornos con requisitos de privacidad.
- Automatización de atención al cliente en dispositivos embebidos: permite gestionar conversaciones multi-turno en quioscos o terminales de bajo coste, con la ventaja de no depender de la nube.
- Generación de código asistida en el borde: integrado en un IDE ligero o en un entorno de desarrollo sobre RK3588 para autocompletar fragmentos de código sin enviar datos a servidores externos.
- Robótica y sistemas autónomos: el modelo puede interpretar comandos en lenguaje natural y generar llamadas a funciones (tool calling) que controlen actuadores o sensores conectados al SoC.
- Procesamiento de documentos locales: resumen y extracción de información de textos en dispositivos con recursos limitados, aprovechando la cuantización W8A8 para mantener el consumo por debajo de los 10 W.
- Educación y prototipado: ideal para estudiantes e investigadores que quieran experimentar con LLMs en hardware embebido sin invertir en GPUs, usando el RKLLM Toolkit para desplegar y medir latencias reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2 GB de memoria (el repositorio ocupa 2,1 GB en cuantización W8A8); el modelo se carga en la memoria del NPU y del sistema del RK3588.
- GPU recomendadas: no requiere GPU; está diseñado para el NPU del Rockchip RK3588 (6 TOPS de cómputo INT8).
- Compatibilidad con GPU de consumo: no aplica, el formato RKLLM es específico para NPUs de Rockchip. Para ejecutar el modelo base en GPU de consumo se necesitaría el checkpoint original en safetensors/GGUF.
- Opciones de despliegue: RKLLM Runtime (librería oficial de Rockchip) sobre RK3588; el modelo base Qwen2.5-1.5B-Instruct puede desplegarse con llama.cpp, Ollama, vLLM o TGI si se usa el checkpoint original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Hardware |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-RKLLM-RK3588-W8A8 | 1.5B | No disponible (base: 32.768) | Apache 2.0 | RKLLM / NPU RK3588 |
| Qwen2.5-1.5B-Instruct (original) | 1.5B | 32.768 | Apache 2.0 | safetensors / GPU, CPU |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF / GPU, CPU |
| Gemma 2 2B IT | 2.6B | 8.192 | Gemma Terms of Use | safetensors, GGUF / GPU, CPU |

La principal diferencia frente a los modelos comparables es el formato: esta versión solo es ejecutable en NPU RK3588 mediante RKLLM, mientras que las alternativas se despliegan en GPU o CPU con formatos estándar. En cuanto a licencia, Apache 2.0 es más permisiva que las licencias de Llama 3.2 y Gemma 2.

## Limitaciones y advertencias

- El formato RKLLM es propietario de Rockchip y solo funciona en SoCs compatibles (RK3588, RK3576, etc.); no es portable a GPU NVIDIA, AMD o CPU x86 sin reconvertir el modelo base.
- La cuantización W8A8 introduce pérdida de precisión respecto al modelo original en fp16/bf16, especialmente en tareas de razonamiento complejo y matemáticas.
- El modelo base de 1.5B tiene capacidad limitada para razonamiento profundo, código complejo y tareas que requieren conocimiento factual extenso; es propenso a alucinaciones en dominios especializados.
- El soporte multilingüe del modelo base está sesgado hacia inglés y chino; el rendimiento en castellano es inferior al de modelos más grandes.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del RKLLM Toolkit y del firmware de Rockchip para despliegues en producto.
- No se han publicado métricas de latencia, throughput ni benchmarks en la información disponible; se recomienda medir el rendimiento real en el hardware objetivo antes de usarlo en producción.
- El repositorio tiene muy pocas descargas (4) y ningún like, lo que sugiere que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Liao00a00/Qwen2.5-1.5B-Instruct-RKLLM-RK3588-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- RKLLM Toolkit (Rockchip): no disponible en la información proporcionada
- Informe técnico de Qwen2.5: no disponible en la información proporcionada
