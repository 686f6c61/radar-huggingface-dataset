# IteraCompute/cellgemma-e4b-MXFP4

## Resumen

CellGemma-E4B-MXFP4 es una cuantización en precisión mixta MXFP4 del modelo google/cellgemma-e4b, desarrollado originalmente por Google DeepMind para predicción de perturbaciones en transcriptómica de célula única. IteraCompute es el autor de esta build cuantizada, que emplea el formato abierto OCP MXFP4 mediante la librería compressed-tensors y está pensada para servirse con vLLM. El modelo base resuelve el problema de predecir cómo responde la expresión génica de una célula ante una perturbación (fármaco, knockout, etc.), una tarea central en biología computacional y descubrimiento de fármacos.

La build cuantizada reduce el checkpoint total de 14,40 GiB (BF16) a 9,08 GiB, un 37,0% menos, comprimiendo las 258 matrices lineales activas del transformer de 42 capas de 7,11 GiB a 1,93 GiB. Preserva intactos en precisión nativa el vocabulario de 282.240 símbolos génicos, la tabla de lookup PLE por capa y los 13 decodificadores de expresión de la etapa 2. El resultado es un modelo de 7.730.531.370 parámetros totales que cabe en GPUs consumer de 24 GB y que ofrece compatibilidad cruzada con Blackwell (W4A4 nativo), Ampere/Ada/Hopper (Marlin W4A16) y ROCm.

La relevancia actual radica en que permite ejecutar screening de perturbaciones de alto throughput en hardware asequible sin renunciar a los módulos biológicos críticos, manteniendo un SQNR medio de 18,931 dB (RMSE aproximado del 11,31% en los pesos lineales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (gemma4_text), 42 capas |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración de servido recomendada; contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), compressed-tensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 de 42 capas con 7.730.531.370 parámetros, orientado a la predicción de expresión génica en transcriptómica de célula única. Incluye módulos específicos de dominio: un vocabulario de 282.240 símbolos génicos (model.embed_tokens con lm_head atado), una tabla de lookup per-layer (model.embed_tokens_per_layer de 282.240 × 10.752), proyecciones per_layer_*, RMSNorms y 13 decodificadores de expresión preentrenados de la etapa 2 (tahoe, l1000, emeraldbay, sciplex, vcc, norman, parse, dong, tisch, hepg2, jurkat, k562, rpe1). Los detalles sobre el número de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

Esta build de IteraCompute aplica cuantización MXFP4 solo a las 258 matrices lineales activas del transformer, dejando en precisión nativa BF16 todos los módulos biológicos (embeddings, PLE, decodificadores). La innovación técnica clave es una optimización de escala E8M0 por bloque: cada bloque de 32 elementos evalúa una búsqueda de 3 candidatos de exponente para minimizar el error cuadrático de reconstrucción de pesos, alcanzando un SQNR medio de 18,931 dB. La build está fijada al commit upstream google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76 y ha pasado validación estructural y verificación de integridad SHA256.

## Capacidades

- Predicción de perturbaciones en transcriptómica de célula única: estima cambios en expresión génica ante fármacos, knockouts u otras perturbaciones.
- Manejo de un vocabulario de 282.240 símbolos génicos con embeddings preservados en precisión nativa.
- Decodificación de expresión mediante 13 decodificadores de etapa 2 específicos por dominio (líneas celulares y datasets como tahoe, l1000, norman, parse, etc.).
- Generación de texto (pipeline text-generation) en inglés.
- Integración con vLLM para servido de alto throughput con prefix caching.
- Compatibilidad con CUDA (Blackwell W4A4, Ampere/Ada/Hopper W4A16 Marlin) y AMD ROCm.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Screening virtual de perturbaciones: ejecutar predicciones de expresión génica para grandes paneles de compuestos o knockouts sobre GPUs de 24 GB, aprovechando la reducción del 37% del checkpoint para aumentar el throughput por GPU.
- Descubrimiento de fármacos preclínico: usar los decodificadores específicos (por ejemplo l1000 o tahoe) para estimar respuestas transcripcionales a candidatos antes de validación experimental.
- Análisis de líneas celulares: emplear los decodificadores jurkat, k562, hepg2 o rpe1 para predecir respuestas en líneas concretas dentro de pipelines de biología computacional.
- Investigación académica en hardware consumer: servir el modelo en RTX 4090 o RTX 5090 mediante Marlin W4A16 o W4A4 nativo, permitiendo experimentación sin acceso a clústeres de A100/H100.
- Despliegue en infraestructura AMD: usar ROCm para servir el modelo en Instinct, diversificando el hardware frente a dependencias exclusivas de NVIDIA.
- Integración en pipelines de análisis genómico: combinar la generación de texto con los módulos de expresión para producir informes interpretables de perturbaciones en flujos automatizados con vLLM y prefix caching.
- Prototipado de modelos biológicos en producción: validar arquitecturas de inferencia con cuantización MXFP4 antes de escalar a versiones de mayor fidelidad como la NVFP4.

## Benchmarks y rendimiento

| Metrica | BF16 (base) | NVFP4 (IteraCompute) | MXFP4 (esta build) |
|---|---:|---:|---:|
| Tamano checkpoint | 14,40 GiB | 9,19 GiB | 9,08 GiB |
| Reduccion vs BF16 | baseline | -36,2% | -37,0% |
| Pesos lineales activos | 7,11 GiB (BF16) | 2,04 GiB (NVFP4) | 1,93 GiB (MXFP4) |
| SQNR medio lineal | referencia | 20,465 dB (RMSE ≈ 9,48%) | 18,931 dB (RMSE ≈ 11,31%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,08 GiB de pesos más overhead de activaciones y KV cache; con --gpu-memory-utilization 0.90 y contexto de 16.384 tokens se recomienda un mínimo de 16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090) para W4A4 nativo con FlashInfer; RTX 3090, RTX 4090, A100, L40S y H100 mediante Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU consumer: sí, en RTX 3090, RTX 4090 y RTX 5090 (24 GB o más); también en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: vLLM (recomendado, con --enable-prefix-caching), formato compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / fidelidad | Licencia | Hardware |
|---|---:|---|---:|---|---|---|
| google/cellgemma-e4b (BF16) | 7.730.531.370 | no disponible | 14,40 GiB | referencia | apache-2.0 | 24 GB+ GPU |
| IteraCompute/cellgemma-e4b-NVFP4 | 7.730.531.370 | no disponible | 9,19 GiB | 20,465 dB | apache-2.0 | NVIDIA Blackwell |
| IteraCompute/cellgemma-e4b-MXFP4 | 7.730.531.370 | 16.384 (servido) | 9,08 GiB | 18,931 dB | apache-2.0 | Blackwell, Ampere/Ada/Hopper, ROCm |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre otros modelos de predicción de perturbaciones en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción de pesos con RMSE aproximado del 11,31% en las matrices lineales, superior al de la variante NVFP4 (9,48%); puede afectar a la fidelidad de predicciones sensibles.
- El modelo solo soporta inglés (en), lo que limita su uso en otros idiomas.
- Riesgo de alucinación en la generación de texto inherente al modelo base; las predicciones biológicas deben validarse experimentalmente.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base google/cellgemma-e4b antes de uso comercial.
- El rendimiento W4A4 nativo solo está disponible en Blackwell; en otras arquitecturas se recurre a Marlin W4A16, con posible variación de latencia.
- La longitud de contexto máxima real del modelo base no está documentada; la configuración de 16.384 tokens es la recomendada para servido, no necesariamente el límite del modelo.
- La build está fijada a un commit concreto del modelo base; cambios upstream no se reflejan automáticamente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/cellgemma-e4b-MXFP4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Variante NVFP4: https://huggingface.co/IteraCompute/cellgemma-e4b-NVFP4
- Toolkit abierto de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio web de IteraCompute: https://iteracompute.com/
- Commit upstream fijado: google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76
