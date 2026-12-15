# IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 (W4A16, con escalas E8M0 calibradas por error cuadrático medio) del modelo DeepSeek-R1-Distill-Qwen-32B de DeepSeek. Lo publica IteraCompute, un proyecto independiente que produce builds cuantizados verificables de modelos abiertos. El modelo resuelve el problema del despliegue en una única GPU de 24 GB: reduce el checkpoint BF16 original de 61,03 GiB a 18,34 GiB, una compresión del 69,9 %, manteniendo una fidelidad media de SQNR de 18,903 dB.

La arquitectura subyacente es Qwen2 (transformer denso, 32B parámetros, no MoE), destilado de DeepSeek-R1 para tareas de razonamiento. El contexto, los idiomas y la licencia (MIT) heredan del modelo base. Es relevante porque es la primera build pública en formato estándar OCP MXFP4 de este modelo, con soporte cruzado entre ecosistemas NVIDIA (Marlin, Blackwell) y AMD ROCm, y con pipeline de cuantización y verificación abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso) |
| Parametros totales | 32B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0 MSE), W4A16; capas sensibles en BF16 |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 1.219 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen2 de 32B parámetros, destilado por DeepSeek a partir de DeepSeek-R1 para transferir capacidades de razonamiento. Esta build no reentrena el modelo: aplica una cuantización post-entrenamiento en formato OCP MXFP4 con `group_size=32` y escalas E8M0 calibradas por MSE sobre las 448 capas lineales densas de los 64 bloques del transformer. La fidelidad obtenida es de 18,903 dB de SQNR medio (mínimo 16,50 dB, RMSE ≈ 11,35 %).

Las capas sensibles se preservan íntegramente en BF16: `embed_tokens` (152K), `lm_head`, los 192 sesgos de atención QKV y las 129 RMSNorms. La build se generó desde el commit fijado `711ad2ea6aa40cfca18895e8aca02ab92df1a746` del modelo base, con verificación estructural previa, `SHA256SUMS` bit-exacto y `quantization-run.json` para trazabilidad. No se dispone de datos sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso (destilado de DeepSeek-R1, con modo de pensamiento basado en etiquetas think).
- Resolución de problemas matemáticos y lógicos.
- Generación y comprensión de código.
- Capacidades multilingües (inglés, chino y otros idiomas heredados del base).
- Soporte de tool calling y function calling heredado del formato Qwen2 (no verificado específicamente en esta build).
- Uso en agentes y razonamiento encadenado.
- Inferencia optimizada con vLLM y kernels Marlin para pesos W4A16.

## Casos de uso

- Despliegue en una única GPU de 24 GB: el checkpoint de 18,34 GiB cabe en RTX 4090, RTX 5090 o una A100 de 40 GB, permitiendo servir un modelo de razonamiento de 32B en hardware de consumo o de gama media sin recurrir a multi-GPU.
- Asistente de razonamiento en producción: para pipelines de análisis donde se requiere traza de pensamiento estructurada (etiquetas think) y respuestas verificables paso a paso.
- Generación de código asistida: integrable en entornos de desarrollo o CI/CD mediante vLLM con API compatible con OpenAI, aprovechando la capacidad de razonamiento para depuración y refactorización.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés y chino con contexto heredado del modelo base (longitud exacta no disponible).
- Evaluación de cuantización en investigación: la build incluye SQNR por capa y pipeline abierto, útil para estudiar el impacto de MXFP4 frente a NVFP4 o BF16 en tareas de razonamiento.
- Despliegue en infraestructura AMD ROCm: la build soporta ROCm además de Marlin y Blackwell, habilitando inferencia en GPUs AMD con el mismo checkpoint.
- Sistemas de agentes con tool calling: uso en orquestadores que requieren un modelo de 32B con razonamiento y soporte de llamadas a herramientas en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento publicada es la fidelidad de cuantización: SQNR medio de 18,903 dB (mínimo 16,50 dB) frente al modelo base BF16, y una reducción de tamaño del 69,9 % (61,03 GiB → 18,34 GiB).

## Requisitos de hardware

- VRAM de inferencia: el checkpoint pesa 18,34 GiB (19,70 GB); con overhead de KV cache y activaciones, se recomienda una GPU de 24 GB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB, vía Marlin), RTX 5090 y RTX PRO 6000 (Blackwell), A100 (40/80 GB), H100, y GPUs AMD con soporte ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 (24 GB o más).
- Opciones de despliegue: vLLM (librería declarada, con kernels Marlin y `compressed-tensors`), ecosistema Blackwell y ROCm. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño checkpoint | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (BF16) | 32B | no disponible | 61,03 GiB | Referencia | MIT | Hugging Face |
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B | no disponible | 19,25 GiB | 20,477 dB | MIT | Hugging Face |
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4 (este) | 32B | no disponible | 18,34 GiB | 18,903 dB | MIT | Hugging Face |

Frente a la build NVFP4 hermana, MXFP4 es ~0,9 GiB más pequeña y ofrece compatibilidad cruzada con Marlin, Blackwell y AMD ROCm, a costa de ~1,5 dB menos de SQNR lineal (NVFP4 usa `group_size=16` y escalas FP8-E4M3). Frente al BF16 original, la compresión es del 69,9 % con una pérdida de fidelidad medida.

## Limitaciones y advertencias

- La cuantización W4A16 introduce error numérico (RMSE ≈ 11,35 % en capas lineales); el impacto en tareas de razonamiento no está medido en benchmarks públicos.
- El modelo base es un destilado de DeepSeek-R1: puede heredar sesgos del dataset original y mostrar alucinaciones en dominios fuera de su distribución de entrenamiento.
- Longitud de contexto no documentada en esta build; el despliegue debe validarse con la configuración real de vLLM.
- Soporte multilingüe declarado como "multilingual", pero solo inglés y chino están explícitamente listados; el rendimiento en otros idiomas no está verificado.
- Licencia MIT permisiva para uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales no detalladas aquí.
- El recuento de parámetros del repo está marcado como sin verificar; no debe inferirse VRAM adicional a partir de él.
- Requiere kernels específicos (Marlin, Blackwell o ROCm) para aprovechar el formato MXFP4; en hardware no soportado el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
