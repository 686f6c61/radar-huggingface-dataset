# JasonYANG170/Qwen3.5-9B-RKLLM

## Resumen
Qwen3.5-9B-RKLLM es una conversión cuantizada del modelo base Qwen/Qwen3.5-9B, publicada por el usuario JasonYANG170, pensada para ejecutar la parte de lenguaje del modelo sobre los NPU (NPU/VPU de Rockchip) de los SoC RK3576 y RK3588. El repositorio aporta dos conjuntos de pesos en formato RKLLM (W4A16 G128 para RK3576 y W8A8 para RK3588), las bibliotecas de ejecución para Linux ARM64 y scripts de la librería rkllm para la inferencia y la verificación.

El objetivo es el inferencia local "offline/edge" en placas de desarrollo: no requiere conexión a Internet, PyTorch ni una reconversión en la placa, y está orientada a respuestas de texto de un solo turno (preguntas y respuestas) para tareas como Preguntas y respuestas (QA), resumen o generación de prompts. Se descarta la parte de visión del modelo base: solo se incluye la torre/lenguaje y los scripts indican un contexto de 2048 tokens y un modo no-thinking.

Es relevante por el despliegue desatendido de LLM en hardware de bajo coste y bajo consumo. Sin embargo, la propia model card advierte de que la conversión se ha validado únicamente en un entorno de simulación ARM64 (cabeceras, versiones, SHA-256, carga de librerías en simulación), y **no se ha probado la inferencia, el rendimiento ni el consumo de memoria en placas reales**. Además, la cuantización se ha calibrado con un conjunto pequeño用例-ejemplo de prompts de ingeniería e ilustración, sin evaluación detallada de precisión en tareas generales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (familia Qwen3.5; exportada como Qwen3_5ForCausalLM con RKLLM-Toolkit 2.0.0); el repositorio solo incluye la parte de lenguaje, sin encoder de visión |
| Parametros totales | 9B (según el nombre del modelo base, no detallado en el repo) |
| Parametros activos | No aplica (modelo denso, no se indica MoE) |
| Longitud de contexto | 2048 tokens (según la model card del repositorio) |
| Tipos de cuantizacion | RK3576: W4A16 G128; RK3588: W8A8; ambos con parámetros de cuantización `normal` y sin ajuste posterior |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 (cabeceras y `librkllmrt.so` sujetos a licencia propietaria de Rockchip; ver `licenses/RKLLM.txt`) |
| Formato de pesos | Formato propietario RKLLM (`model.rkllm`) + bibliotecas `librkllmrt.so` / `libprompt.so` y runtime Linux ARM64; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-9B (transformer causal de ~9B parámetros), pero el repositorio no documenta el detalle del entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO u otros ajustes posteriores): esos datos **no están disponibles**. Lo que sí se especifica es el proceso de conversión: se exporta `Qwen3_5ForCausalLM` mediante RKLLM-Toolkit 2.0.0 y se cuantiza a RKLLM.

Los pasos de cuantización son distintos para cada chip: RK3576 usa cuantización de pesos (W4A16 G128) con nivel de optimización 0; RK3588 usa W8A8 con nivel de optimización 1 y una pequeña calibración en chino e inglés incluida en el repositorio (`conversion/calibration.json`). El proceso de verificación cubre la cabecera y las marcas de versión de los pesos, la lista SHA-256 y la carga de bibliotecas dinámicas en emulación ARM64. No se reporta ningún entrenamiento adicional (solo transformación de formato y cuantización), y la precisión en tareas generales queda sin evaluar.

Otros detalles de diseño en la model card: la inferencia se plantea en modo "no-thinking" y en una sola intervención por ejecución. El script de chat (`rk_chat.py`) fija un máximo de 192 tokens por defecto, ampliable a 512 con `--max-tokens 512` y con techo de 1024; el modelo no ofrece por ahora batching ni gestión de contexto largo más allá de los 2048 tokens del runtime.

## Capacidades

- Generación de texto de un solo turno orientada a preguntas y respuestas (QA), resumen y generación de prompts.
- Conversación simple en chino e inglés (sin plantillas de contexto largo más allá de lo indicado).
- Soporte de ejecución en NPU Rockchip RK3576 (3 cores, W4A16) y RK3588 (3 cores, W8A8), sin PyTorch, sin Internet y sin reconstrucción en la placa.
- Scripts de verificación de integridad y carga (`verify.py`) y de chat (`rk_chat.py`) incluidos.
- Exposición de una biblioteca nativa `libprompt.so` compilada contra `librkllmrt.so`, que permite integrar la inferencia en aplicaciones C/C++ propias.
- Sin capacidades de visión (encoder descartado), sin tool calling, sin modo de agentes, sin audio ni otras modalidades declaradas.

## Casos de uso

- Asistentes conversacionales para placas de desarrollo: con la VPU/NPU integrada y el modelo cuantizado (6,30 GB en RK3576 o 10,03 GB en RK3588), la placa puede ejecutar un chatbot de uso general en local, sin red, sobre Raspberry/Rockchip de bajo consumo.
- Resumen de texto en cajas de borde: el modelo puede recibir correos o notas cortas y emitir un resumen con hasta 1024 tokens de salida (el límite de contexto de 2048 tokens lo hace apto para documentos cortos).
- Generación de prompts y plantillas: su calibración incluye prompts de ingeniería e ilustración, por lo que es útil en herramientas de construcción de prompts en placas embebidas.
- QA técnica local sin nube: por la calibración de `conversion/calibration.json`, cubre preguntas cortas en chino e inglés relacionadas con ingeniería; encaja en documentación o ayuda a desarrolladores en un dispositivo aislado.
- Pruebas de integración en sistemas embebidos: el repositorio sirve para validar la pila RKLLM en un proyecto antes de comprar definitivamente placas o diseñar un pipeline de edge AI.
- Despliegue de inferencia detrás de una aplicación C/C++: la librería `libprompt.so` que enlaza contra `librkllmrt.so` permite integrar el chat y la gestión de prompts dentro de un ejecutable propio de la placa.
- Reproducción y auditoría de conversiones: la lista SHA-256 y los scripts de verificación permiten comprobar la integridad de los pesos descargados y de las bibliotecas en entornos de construcción ARM64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/ RAM estimada: los pesos ocupan 6,30 GB (RK3576, W4A16 G128) o 10,03 GB (RK3588, W8A8); hay que sumar caché de KV y memoria de trabajo, que la model card no cuantifica. Si la RAM disponible es menor que el archivo del modelo, recomienda usar un modelo más pequeño o una placa con más memoria.
- GPU o aceleradores recomendados: NPU integrado en Rockchip RK3576 (2 núcleos) y RK3588 (3 núcleos); no se ha validado en GPU (A100, H100, RTX 4090) ni se reportan resultados en ellas.
- En placa de consumo o placa de desarrollo: no hay pruebas en placa física; solo se ha comprobado la carga en emulación ARM64.
- Plataforma de software: Linux ARM64 de 64 bits (Debian 12 o compatible recomendado), Python 3.9+, `libstdc++6` y `libgomp1`, con permisos sobre `/dev/dri` y driver RKNPU adaptado por el fabricante. Hay que mantener la estructura del directorio `runtime` y no reemplazar archivos 2.0 con el runtime 1.x.
- Opciones de despliegue: scripts propios del repositorio (`rk_chat.py`, `verify.py`) y bibliotecas RKLLM (`librkllmrt.so`, `libprompt.so`). No se indican compatibilidades con vLLM, llama.cpp, Ollama, TGI ni similar.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo, latencia por turno ni consumo eléctrico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RKLLM (este repo) | 9B (según nombre) | 2048 (según model card) | RKLLM, NPU RK3576/RK3588 | Apache-2.0 (runtime Rockchip aparte) | Cuantizado; verificación en emulación ARM64, sin pruebas en placa real |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la información dada | Modelo original (no especificado aquí) | No disponible en la información dada | Incluye la parte de visión no presente en la conversión |
| Otros formatos RKLLM de la misma familia (p. ej. cuantizaciones de Qwen3.5 u otros 9B en RKLLM) | 9B aprox. | Similar | RKLLM, NPU Rockchip | Apache-2.0 o similar | No encontrados en la información disponible; no comparables con datos concretos |

## Limitaciones y advertencias

- Inferencia, rendimiento y consumo de memoria **no se han probado en placas reales**; solo se ha verificado la carga de librerías en simulación ARM64 y las cabeceras/SHA-256. Riesgo de comportamiento imprevisible en despliegue real.
- La cuantización se ha calibrado sobre un conjunto pequeño (`conversion/calibration.json`) con sesgo hacia prompts de ingeniería e ilustración; la precisión en tareas generales no está evaluada.
- Sin parte de visión: el modelo no admite imágenes, audio ni otras modalidades.
- Sin tool calling, function calling ni modo de agentes multi-paso; la API del repositorio expone generación de texto de un solo turno.
- Contexto limitado a 2048 tokens según la model card; el límite de salida es de 1024 tokens con `--max-tokens`, 192 por defecto.
- Idiomas solo chino e inglés; no hay evaluación en castellano ni cobertura multilingüe declarada.
- Requiere RKNPU del fabricante y permisos `/dev/dri`; el runtime `librkllmrt.so` está bajo licencia de Rockchip, distinta de Apache-2.0. Hay que revisar `licenses/RKLLM.txt` antes de redistribuir o empaquetar en productos comerciales.
- Riesgo de alucinación típico de modelos cuantizados sin evaluación documentada; conviene validar frente a casos reales antes de usarlo en producción.
- No se debe mezclar con librerías 1.x: la model card advierte de que el reemplazo de archivos 2.0 con el runtime 1.x rompe la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-9B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- RKLLM-Toolkit / `rknn-llm` (airockchip): https://github.com/airockchip/rknn-llm
- Archivos del repositorio: `rk3576/model.rkllm`, `rk3588/model.rkllm`, `conversion/calibration.json`, `licenses/RKLLM.txt`, `release-manifest.json`, `verify.py`, `rk_chat.py`, `rkllm/generate.cpp`
