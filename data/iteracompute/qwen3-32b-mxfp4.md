# IteraCompute/Qwen3-32B-MXFP4

## Resumen

IteraCompute/Qwen3-32B-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo Qwen/Qwen3-32B, desarrollada por IteraCompute. El modelo base es un transformer denso de 64 capas y 32.000 millones de parámetros con licencia Apache 2.0, orientado a razonamiento, generación de código y conversación multilingüe (inglés y chino principalmente). La cuantización reduce el checkpoint de 61,02 GiB en BF16 a 18,34 GiB, un 70,0 % menos, lo que permite desplegarlo en una única GPU de 24 GB.

La propuesta técnica se apoya en el formato abierto OCP MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas mediante búsqueda MSE entre tres candidatos por bloque, alcanzando un SQNR medio de 18,922 dB. Las 448 proyecciones lineales densas están cuantizadas, mientras que los embeddings, la cabeza de salida, las 128 QK-Norms y las 129 RMSNorms se mantienen en BF16 nativo. El modelo está pensado para servir con vLLM sobre NVIDIA Blackwell, Hopper/Ampere mediante Marlin W4A16 y AMD ROCm.

Su relevancia radica en que ofrece una alternativa abierta y verificable (SHA256SUMS, script de validación estructural) para ejecutar un modelo de 32B en hardware de consumo o en GPUs de 24 GB, con compatibilidad cruzada entre fabricantes, algo poco habitual en cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3, 64 capas |
| Parametros totales | 32B (modelo base Qwen/Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa max-model-len 32768) |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, group_size=32, MSE) via compressed-tensors; W4A16 con Marlin; BF16 nativo en embeddings, lm_head y normas |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 1.155 tensores, 18,34 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-32B original, un transformer denso de 64 capas con proyecciones de atención (q, k, v, o) y MLP (gate, up, down). No se ha entrenado desde cero: IteraCompute parte del commit fijado 9216db5781bf21249d130ec9da846c4624c16137 del modelo base y aplica cuantización post-entrenamiento. Las 448 matrices lineales densas se comprimen a MXFP4 con bloques de 32 pesos y escalas E8M0 elegidas por búsqueda MSE entre tres exponentes candidatos por bloque (E_base-1, E_base, E_base+1), lo que produce un SQNR medio de 18,922 dB (mínimo 18,10 dB, RMSE aproximado del 11,32 %).

La innovación principal es la preservación en BF16 nativo de los componentes sensibles a la precisión: los 152K embeddings sin atar, la cabeza lm_head, las 128 QK-Norms y las 129 RMSNorms. El layout exacto del checkpoint combina 15,44 GiB de capas MXFP4 y 2,90 GiB de tensores BF16 preservados. El artefacto incluye verificación estructural previa (scripts/validate_artifact.py), SHA256SUMS bit-exacto y un fichero quantization-run.json. No se dispone de información sobre el proceso de entrenamiento del modelo base (datos, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino, con soporte multilingüe declarado.
- Razonamiento y modo de pensamiento (thinking mode) heredados de Qwen3, con etiquetas think en la salida.
- Generación de código y tareas de programación, según los tags del repositorio (coding, reasoning).
- Capacidades matemáticas y de razonamiento multi-paso propias de la familia Qwen3.
- Soporte de tool calling y function calling heredado del modelo base (no detallado explícitamente en la model card).
- Uso en agentes y razonamiento multi-paso, coherente con el perfil de Qwen3.
- Despliegue optimizado para vLLM con prefix caching y KV cache en FP8.
- Compatibilidad con NVIDIA Blackwell, Hopper/Ampere (Marlin W4A16) y AMD ROCm (MI350X/MI355X).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés y chino con una ventana de contexto configurable (el ejemplo de despliegue usa 32.768 tokens), lo que permite mantener historial extenso de cliente sin superar los 24 GB de VRAM.
- Generación de código en producción: al estar cuantizado a 18,34 GiB y servirse con vLLM, puede integrarse en pipelines de CI/CD o asistentes de código que requieran baja huella de memoria en una única GPU de 24 GB.
- Asistentes de razonamiento en local: el modo de pensamiento de Qwen3 permite resolver problemas matemáticos y de lógica en estaciones de trabajo con RTX 5090 o GPUs de 24 GB, sin depender de servicios en la nube.
- Despliegue en clústeres AMD: la compatibilidad con ROCm (MI350X/MI355X) permite servir el modelo en infraestructura AMD con el mismo checkpoint, útil para entornos con hardware heterogéneo.
- Evaluación de cuantizaciones en investigación: el repositorio incluye SQNR, SHA256SUMS y scripts de validación, lo que lo convierte en un caso de estudio reproducible para comparar MXFP4 frente a NVFP4 o BF16.
- Servicio de chat multilingüe para mercados hispanohablantes y asiáticos: aunque los idiomas declarados son inglés y chino, el soporte multilingüe del modelo base permite atender consultas en otros idiomas con calidad variable.
- Prototipado de agentes con tool calling: el modelo puede orquestar llamadas a herramientas en flujos multi-paso, aprovechando el prefix caching de vLLM para reducir latencia en sesiones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,922 dB |
| SQNR minimo | 18,10 dB |
| RMSE aproximado | 11,32 % |
| Tamano del checkpoint | 18,34 GiB (19,69 GB) |
| Reduccion frente a BF16 | -70,0 % (61,02 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,34 GiB de pesos más overhead de KV cache y activaciones; el ejemplo de vLLM usa gpu-memory-utilization 0.90 sobre una GPU de 24 GB con KV cache en FP8.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090), Hopper/Ampere mediante Marlin W4A16 (A100, H100), y AMD ROCm (MI350X/MI355X).
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB o en GPUs de 24 GB con margen ajustado; el modelo base en BF16 requeriría 80 GB o dos GPUs de 48 GB.
- Opciones de despliegue: vLLM (librería declarada), con tensor-parallel-size 1, prefix caching y KV cache FP8. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-32B (BF16) | 32B | No disponible | 61,02 GiB | Referencia BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen3-32B-MXFP4 | 32B | No disponible | 18,34 GiB | 18,922 dB SQNR | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen3-32B-NVFP4 | 32B | No disponible | 19,25 GiB | 20,466 dB SQNR | Apache 2.0 | Hugging Face |

La variante NVFP4 ofrece mayor fidelidad (group_size=16 con escalas FP8-E4M3) pero está orientada a NVIDIA Blackwell; la MXFP4 prioriza compatibilidad cruzada NVIDIA/AMD y un tamaño ligeramente menor. No se dispone de comparativas con otras cuantizaciones de Qwen3-32B en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: SQNR medio de 18,922 dB y RMSE aproximado del 11,32 %, lo que puede degradar tareas sensibles a precisión numérica o razonamiento complejo.
- El modelo base Qwen3-32B puede presentar sesgos de idioma y cultura; los idiomas declarados son inglés y chino, y el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos generativos de 32B, no mitigado por la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-32B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El despliegue en GPUs de 24 GB requiere ajustar gpu-memory-utilization y usar KV cache en FP8; con contextos largos puede no caber.
- La compatibilidad con llama.cpp, Ollama o TGI no está confirmada; el formato compressed-tensors está orientado a vLLM.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos de esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-32B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-32B-NVFP4
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
