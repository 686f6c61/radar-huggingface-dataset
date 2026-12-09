# istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 es una conversión no oficial de la comunidad de un modelo Qwen3.8-27B modificado por llmfan46 (build Heretic, sin censura) al formato Q4NX de FastFlowLM, empaquetado por el usuario istitov. El modelo original es un transformer denso de 27.000 millones de parámetros con cabeza de predicción multi-token (MTP) y capacidad multimodal de entrada (texto e imagen). Esta conversión concreta no entrena nada: solo recuantiza y reempaqueta los pesos para que se ejecuten en las NPU AMD XDNA 2 integradas en los procesadores Ryzen AI 300 y posteriores.

La relevancia de este repositorio es acotada pero específica: permite ejecutar localmente un modelo de 27B en la NPU de un portátil Ryzen AI, sin GPU dedicada ni servicio en la nube, algo que el catálogo oficial de FastFlowLM no cubre porque solo incluye modelos estándar. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama; depende exclusivamente del runtime FastFlowLM en Linux.

El modelo base incorpora las modificaciones de "abliteración" de llmfan46, que suprimen parte de los rechazos del modelo original editando los pesos sin reentrenamiento. Según las cifras del autor del modelo base (medidas antes de la conversión), los rechazos bajan de 91/100 en el Qwen3.8 estándar a 3/100 en esta variante, con una divergencia KL de 0,0244 y un MMLU de 82,8 % frente al 83,4 % del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de predicción multi-token (MTP), multimodal de entrada |
| Parámetros totales | 27 000 millones (27B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 probados; FastFlowLM documenta hasta 16.377 desde la versión 1.0.13 |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM, aproximadamente 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors |
| Tamaño de descarga | 18,1 GB |
| Runtime | FastFlowLM 1.0.15 o superior (probado en Linux con NPU AMD XDNA 2) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B parámetros de la familia Qwen3.8, con una cabeza MTP que genera borradores de tokens para decodificación especulativa. La variante Heretic de llmfan46 aplica edición de pesos (abliteración) para reducir los rechazos, sin reentrenamiento ni ajuste fino adicional. Esta conversión de istitov no modifica los pesos más allá de la recuantización a Q4NX y el reempaquetado para los kernels estándar de FastFlowLM correspondientes a la familia `qwen3.8-mtp`.

En el plano técnico, la innovación relevante es el uso de la cabeza MTP dentro de FastFlowLM: desde la versión 1.0.14, los borradores de tokens se validan con muestreo especulativo estándar, de modo que la salida muestreada sigue la distribución propia del modelo. La conversión se apoya en los kernels precompilados (xclbin) del modelo estándar Qwen3.8-27B para NPU2, y FastFlowLM advierte que no puede verificar que los archivos coincidan con esos kernels. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia de Qwen3.8 gestionada por FastFlowLM.
- Entrada multimodal: acepta texto e imágenes (pipeline image-text-to-text).
- Modo de razonamiento: el registro de FastFlowLM marca el modelo como modelo de pensamiento (thinking), con etiquetas think en la plantilla.
- Decodificación especulativa mediante la cabeza MTP conservada, con verificación por muestreo especulativo desde FastFlowLM 1.0.14.
- Reducción de rechazos: el modelo base acepta solicitudes que el Qwen3.8 estándar declina con frecuencia (3/100 frente a 91/100 según el autor del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Ryzen AI: ejecutar un modelo de 27B en la NPU XDNA 2 sin GPU dedicada ni conexión a la nube, útil para entornos con requisitos de privacidad o sin acceso a servicios externos.
- Trabajo de seguridad y análisis de vulnerabilidades: el modelo base reduce los rechazos ante solicitudes legítimas que se parecen a peticiones dañinas, lo que facilita tareas de análisis de malware o red teaming, siempre con las salvaguardas adecuadas.
- Documentación técnica y redacción especializada en medicina o derecho: escenarios donde los modelos estándar suavizan o rechazan contenido legítimo por su apariencia sensible.
- Escritura de ficción con temáticas adultas o controvertidas: el modelo puede producir narrativa que otros modelos declinan, con la moderación a cargo del despliegue.
- Procesamiento de documentos con imágenes en local: al aceptar entrada image-text-to-text, puede extraer y comentar contenido de capturas o páginas escaneadas en un flujo offline.
- Prototipado de asistentes conversacionales en hardware de consumo: con contexto de 4.096 a 8.192 tokens y decodificación de 2,5 a 3,8 tokens/s, es viable para demos interactivas y pruebas de concepto en un Ryzen AI 9 HX 370.
- Evaluación de técnicas de abliteración: investigar el efecto de la edición de pesos sobre la tasa de rechazos y la calidad (MMLU 82,8 % frente a 83,4 %) en un entorno de inferencia reproducible en NPU.

## Benchmarks y rendimiento

| Métrica | Este modelo (Heretic) | Qwen3.8 estándar |
|---|---|---|
| MMLU | 82,8 % | 83,4 % |
| Rechazos (sobre 100) | 3/100 | 91/100 |
| Divergencia KL | 0,0244 | Referencia |

Cifras aportadas por llmfan46, medidas antes de la conversión a Q4NX; la cuantización puede alterarlas en cualquier dirección. Rendimiento de decodificación medido en el runtime: 2,5–3,8 tokens/s con FastFlowLM 1.0.15 y 1,4–2,7 tokens/s con 1.0.7, sobre un Ryzen AI 9 HX 370. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: procesadores Ryzen AI 300 y posteriores. No funciona en GPU ni CPU convencionales.
- VRAM: no aplica; el modelo se ejecuta en la NPU. La descarga ocupa 18,1 GB en disco.
- GPU recomendadas: ninguna; el runtime no soporta aceleración por GPU para este formato.
- Cabe en hardware de consumo: sí, en portátiles con Ryzen AI 300 (probado en Ryzen AI 9 HX 370).
- Sistema operativo: Linux. Windows no fue probado según la model card.
- Despliegue: exclusivamente FastFlowLM 1.0.15 o superior, con `flm run` o `flm serve`; para versiones anteriores o instalaciones registradas, la herramienta `flm-add` (PyPI) gestiona la instalación. No compatible con vLLM, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: 2,5–3,8 tokens/s de decodificación en FastFlowLM 1.0.15; 1,4–2,7 tokens/s en 1.0.7. Contexto probado de 8.192 tokens; 4.096 por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (istitov, Q4NX) | 27B denso | 4.096–16.377 | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | Solo Linux, solo NPU AMD Ryzen AI 300+ |
| Qwen3.8-27B estándar (Qwen) | 27B denso | No disponible | Safetensors, GGUF, etc. | Apache 2.0 | Modelo original sin modificar; rechaza con más frecuencia (91/100) |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27B denso | No disponible | GGUF y otros formatos del autor | Apache 2.0 | Modelo base de esta conversión; sirve en llama.cpp y runtimes convencionales |
| Conversiones NPU2 Heretic de istitov (otras series) | Varios | Varios | Q4NX / FastFlowLM | Apache 2.0 | Misma colección; mismo enfoque de recuantización para NPU |

## Limitaciones y advertencias

- Contenido dañino: el modelo base fue modificado para rechazar menos y puede producir material ofensivo, falso o perjudicial. La responsabilidad de moderación recae en el despliegue.
- Los rechazos están reducidos, no eliminados; las cifras de rechazo son del autor del modelo base y la cuantización puede alterarlas.
- Efectos desconocidos sobre capacidades: la model card indica que el impacto más amplio de la abliteración en el rendimiento no está caracterizado.
- Compatibilidad muy restringida: solo FastFlowLM en Linux sobre NPU XDNA 2; no carga en Transformers, llama.cpp, Ollama ni vLLM, y no fue probado en Windows.
- Verificación de kernels: FastFlowLM no puede comprobar que los archivos coincidan con los kernels xclbin estándar; la ruta de `--model-dir` se probó con la conversión v2 de la misma serie, no con los archivos de este repositorio.
- Rendimiento bajo: 2,5–3,8 tokens/s de decodificación limita su uso a interacción ligera, no a producción de alto throughput.
- Contexto efectivo modesto: 4.096 tokens por defecto y 8.192 probados, insuficiente para documentos largos.
- Idiomas soportados no documentados en esta ficha; consultar la model card de Qwen para el modelo original.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas hace necesario añadir capas de moderación propias.
- Conversión no oficial: sin afiliación ni respaldo de Qwen, llmfan46, AMD o el proyecto FastFlowLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- FastFlowLM (GitHub): https://github.com/ROCm/FastFlowLM
- Herramienta flm-add (PyPI): https://pypi.org/project/flm-add/
- Colección FastFlowLM NPU2 Heretic conversions: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
