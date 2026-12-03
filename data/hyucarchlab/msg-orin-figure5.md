# HYUCarchLab/MSG-Orin-Figure5

## Resumen

MSG-Orin-Figure5 es un paquete de artefactos de ejecución precompilados (engines TensorRT y un encoder ONNX) publicado por HYUCarchLab para desplegar un sistema de generación aumentada por recuperación (RAG) sobre NVIDIA Jetson Orin Nano Super. No se trata de un modelo de lenguaje entrenado desde cero, sino de una distribución de pesos ya convertidos y optimizados para el stack concreto L4T R39.2.1, CUDA 13.2, TensorRT 10.16.2 y TensorRT Edge-LLM 0.10.1. El repositorio incluye dos engines en cuantización W4A16 (directorios `bb/` y `pf/`) y un encoder Contriever en FP16 exportado a ONNX dentro de `contriever/`.

El sistema se apoya en tres modelos base declarados: Qwen2.5-3B-Instruct y Qwen2.5-0.5B-Instruct como generadores, y facebook/contriever-msmarco como recuperador denso. La propuesta resuelve el problema de llevar un pipeline RAG bilingüe a hardware de borde con recursos limitados, evitando al desarrollador la compilación manual de engines TensorRT y la conversión de formatos. Es relevante para quienes despliegan asistentes documentales en dispositivos Jetson, donde el consumo energético y la memoria unificada son restricciones críticas.

El repositorio ocupa 3,1 GB y acumula 158 descargas. La licencia se declara como "other", con componentes sujetos a Qwen Research License, Apache 2.0 y CC BY-NC 4.0, lo que condiciona el uso comercial. No se publican resultados de benchmarks ni especificaciones detalladas de contexto o idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) para generación; encoder denso (Contriever) para recuperación; empaquetado como engines TensorRT |
| Parametros totales | 3B (generador principal) y 0,5B (generador secundario); encoder Contriever no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 en los engines de lenguaje; FP16 en el encoder ONNX |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Research License, Apache 2.0 y CC BY-NC 4.0 según componente) |
| Formato de pesos | Engines TensorRT (`.engine`/`.plan`) y ONNX FP16 |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: distribuye artefactos derivados de Qwen2.5-3B-Instruct y Qwen2.5-0.5B-Instruct, ambos transformers decoder-only con atención completa, junto con el encoder bi-encoder Contriever-msmarco para recuperación de pasajes. Los engines se compilan para TensorRT 10.16.2 con cuantización de pesos a 4 bits y activaciones en 16 bits (W4A16), una configuración habitual para reducir el ancho de banda de memoria en GPUs de borde como la iGPU Ampere del Jetson Orin Nano.

El README no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden a los modelos base originales de Qwen y no se reproducen aquí. La innovación técnica del repositorio es el empaquetado reproducible: engines precompilados para un stack de software exacto (L4T R39.2.1, CUDA 13.2, TensorRT 10.16.2, TensorRT Edge-LLM 0.10.1), con sumas de verificación SHA256SUMS y avisos de atribución en NOTICE. La carpeta `contriever/` contiene el encoder FP16 ONNX y su tokenizer, lo que permite ejecutar la fase de recuperación fuera de TensorRT si se prefiere.

## Capacidades

- Generación de texto conversacional mediante los modelos Qwen2.5-3B-Instruct y 0.5B-Instruct.
- Recuperación densa de pasajes con Contriever-msmarco para pipelines RAG.
- Ejecución optimizada en Jetson Orin Nano Super mediante engines TensorRT W4A16.
- Soporte de instrucciones y formato chat heredado de Qwen2.5-Instruct (no verificado en esta distribución).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; los modelos base Qwen2.5-Instruct no incluyen estas capacidades.

## Casos de uso

- Asistente documental en dispositivo de borde: el par generador + Contriever permite responder preguntas sobre corpus locales sin conexión a la nube, aprovechando los engines TensorRT ya compilados para el Jetson Orin Nano.
- Despliegue en robótica móvil: un robot con Jetson Orin Nano puede ejecutar el pipeline RAG completo de forma local para consultar manuales técnicos durante la operación, con consumo energético contenido.
- Kiosco de consulta en entornos sin conectividad: el paquete precompilado reduce el tiempo de puesta en marcha en instalaciones aisladas donde no se puede descargar ni compilar toolchains de TensorRT.
- Prototipado rápido de RAG en hardware NVIDIA embebido: los desarrolladores pueden validar la latencia y el consumo de un pipeline de dos etapas (recuperación + generación) antes de invertir en modelos mayores.
- Evaluación comparativa de cuantización W4A16: el repositorio sirve como referencia reproducible para medir la pérdida de calidad de Qwen2.5-3B al pasar a 4 bits en una iGPU Ampere.
- Base para sistemas de ayuda al operario en fábrica: el generador de 0,5B puede gestionar respuestas cortas y el de 3B consultas complejas, seleccionando el engine según la carga del dispositivo.
- Reproducibilidad de investigación: útil en entornos académicos que necesitan un artefacto fijo y verificable (SHA256SUMS) para comparar resultados entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 3,1 GB en disco; en ejecución, el engine W4A16 de 3B requiere aproximadamente 2-3 GB de memoria y el de 0,5B en torno a 0,5-1 GB, más el encoder Contriever FP16. Estas cifras son estimaciones, no datos publicados.
- GPU objetivo: NVIDIA Jetson Orin Nano Super (iGPU Ampere, memoria unificada LPDDR5).
- Stack de software obligatorio: L4T R39.2.1, CUDA 13.2, TensorRT 10.16.2 y TensorRT Edge-LLM 0.10.1.
- No es compatible directamente con GPUs de escritorio (RTX 4090, A100, H100) sin recompilar los engines para la arquitectura y versión de TensorRT correspondientes.
- Opciones de despliegue: TensorRT Edge-LLM como runtime principal; el encoder Contriever puede ejecutarse con ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-Orin-Figure5 | 3B + 0,5B + Contriever | no disponible | TensorRT W4A16 + ONNX | other (Qwen Research, Apache 2.0, CC BY-NC 4.0) | Hugging Face, 158 descargas |
| Qwen2.5-3B-Instruct (original) | 3B | 32 768 tokens (según model card oficial de Qwen) | safetensors, GGUF | Qwen Research License | Hugging Face, ampliamente adoptado |
| Qwen2.5-0.5B-Instruct (original) | 0,5B | 32 768 tokens (según model card oficial de Qwen) | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Contriever-msmarco (original) | ~110M | 512 tokens | PyTorch | CC BY-NC 4.0 | Hugging Face |

La comparativa se limita a los modelos base declarados, ya que no se han identificado paquetes equivalentes de engines TensorRT precompilados para Jetson con licencia y alcance comparables en la información disponible.

## Limitaciones y advertencias

- La licencia "other" combina Qwen Research License, Apache 2.0 y CC BY-NC 4.0; el componente Contriever está bajo CC BY-NC 4.0, lo que restringe el uso comercial del pipeline completo.
- Los engines están compilados para una versión exacta de TensorRT, CUDA y L4T; cualquier actualización del stack invalida los artefactos y obliga a recompilar.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad para esta distribución concreta.
- El contexto máximo no se especifica en el repositorio; debe consultarse la model card de Qwen2.5 para el límite teórico, pero el engine TensorRT puede imponer un límite menor.
- Los idiomas soportados no se declaran; la cobertura multilingüe depende de los modelos base y no está verificada.
- El repositorio tiene 0 likes y 158 descargas, sin evidencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-01) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad y procedencia antes de usarlo en producción.
- No se incluye información sobre tool calling, agentes o razonamiento multi-paso en esta distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Orin-Figure5
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Contriever-msmarco: https://huggingface.co/facebook/contriever-msmarco
- TensorRT Edge-LLM: no disponible enlace directo en la información proporcionada
- Paper de Contriever: no disponible enlace directo en la información proporcionada
