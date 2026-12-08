# doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw` es una cuantizacion asimetrica y calibrada con informacion de Hessiana del modelo `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580. El modelo base es un transformer hibrido tipo MoE con arquitectura `GDN + QSA + 4-Stream Hyper-Connection + PLE + MTP` y un codificador visual ViT de 27 capas, con pesos originales en BF16 que ocupan 113,68 GB. Esta version comprime el modelo a 30,75 GB (28,64 GiB) mediante una cuantizacion trellis de ventana de 16 estados (`L = 16`) en formato de contenedor `TFP5` v5 / `PWV5` v5, disenado para Tensor Cores.

La innovacion principal es la asignacion asimetrica de bits entre las tres matrices del bloque SwiGLU (`gate_proj` a 2,50 bpw, `up_proj` a 3,00 bpw y `down_proj` a 3,50 bpw), de forma que las proyecciones que mas afectan a la fidelidad reciben mas presupuesto. El resto de subespacios criticos (embeddings, `lm_head`, atencion hibrida, routers MoE, expertos compartidos, trunk MTP y el ViT completo) se mantienen en BF16 sin cuantizar, mientras que la tabla PLE de 128 dimensiones se cuantiza a 4,50 bpw en NVFP4.

El resultado es una compresion de 3,70x respecto a BF16, un 34,5% mas pequena que la alternativa NVFP4 de RadixArk, con una perplejidad en held-out de 6,1763 (0,0848 por debajo del BF16 de referencia) y una tasa de acuerdo top-1 del 90,28%. Esta pensada para desplegarse en hardware Blackwell (GB10) y para escenarios donde el ahorro de memoria y el rendimiento en inferencia son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet (GDN) + 10 capas Sparse QSA full-attention, 4-Stream Hyper-Connection, PLE de 128 dim, MTP nativo, ViT de 27 capas |
| Parametros totales | 3.325.242.003 (segun safetensors del repo cuantizado; el modelo base se describe como 35B) |
| Parametros activos | no disponible (top-8 enrutados por capa, segun la model card) |
| Longitud de contexto | 1M tokens (segun las capas QSA descritas) |
| Tipos de cuantizacion | TFQ5 asimetrico (trellis de 16 estados, `L = 16`), NVFP4 para PLE, BF16 para subespacios criticos |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor `TFP5` v5 / `PWV5` v5) |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion lineal recurrente Gated DeltaNet (30 capas) con capas de atencion completa Sparse QSA (10 capas) capaces de manejar contextos de 1M tokens. Sobre esa columna vertebral se anaden mixers de 4 flujos de hyper-connection, una tabla de embeddings por capa (PLE) de 128 dimensiones, un trunk denso MTP y un ViT de 27 capas para entrada de imagen. La capa MoE usa SwiGLU con top-8 expertos enrutados por capa, mas un experto compartido con compuerta.

La cuantizacion de esta ficha sigue el marco de SealKV (Yang, Dao, Netravali, Saha y Balin, 2026), que asigna bits de forma no lineal segun la sensibilidad de cada matriz. En concreto, `gate_proj` recibe 2,50 bpw porque su salida pasa por SiLU, que amortigua exponencialmente las preactivaciones negativas; `up_proj` recibe 3,00 bpw por su entrada lineal; y `down_proj` recibe 3,50 bpw por proyectar productos bilineales de cola pesada directamente al residual. La calibracion se hace con informacion de Hessiana en dos etapas (Stage-2 post-quantization `H_down`) y se verifica con hash XXH64 en las 31.488 matrices de expertos cuantizadas. El corpus de calibracion es de 384 secuencias de 1.024 tokens (393.216 tokens), sin solapamiento de 32-gramas con el conjunto de evaluacion.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto, segun el pipeline `image-text-to-text`.
- Razonamiento multi-paso con modo de pensamiento nativo (etiquetas think en el formato del modelo base).
- Generacion y edicion de codigo, con soporte para tool calling en XML `<tool_call>`.
- Razonamiento matematico (evaluado sobre GSM8K en la calibracion).
- Soporte de function calling y agentes mediante el formato de herramientas del modelo base.
- Capacidades multilingues limitadas a ingles, chino y codigo.
- Vision integrada mediante ViT de 27 capas en BF16 (sin cuantizar).
- Contexto largo de hasta 1M tokens gracias a las capas QSA.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo coherencia en sesiones largas sin truncar contexto.
- Generacion de codigo en produccion: soporta tool calling en XML y puede integrarse en pipelines de CI/CD para autocompletar, revisar y parchear codigo, con la ventaja de que el formato cuantizado reduce el coste de servir el modelo en GPU Blackwell.
- Agentes autonomos multi-paso: el modo de pensamiento y el soporte de herramientas permiten construir agentes que planifican, invocan APIs y verifican resultados dentro de un unico contexto largo.
- Analisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de datos y resumen de informes.
- Razonamiento matematico asistido: util para tutoria o validacion de pasos intermedios en problemas de GSM8K, con la ventaja de que el modo de pensamiento explicita el razonamiento.
- Despliegue en un unico nodo GB10: al ocupar 30,75 GB y estar disenado para Tensor Cores Blackwell, permite servir el modelo en una sola GPU de 128 GiB con margen para el contexto y el codificador visual.
- Prototipado e investigacion: la licencia Apache 2.0 y el formato safetensors facilitan experimentos reproducibles con cuantizacion asimetrica en entornos academicos.

## Benchmarks y rendimiento

Resultados de fidelidad en held-out (248.320 tokens de vocabulario, FP64, 64 secuencias de 1.024 tokens, 65.472 predicciones) frente al BF16 de referencia:

| Metrica | Asym-TFQ5-3.00bpw | BF16 (referencia) | Delta |
|---|---|---|---|
| Perplejidad (PPL) | 6,1763 | 6,2611 (implícito) | -0,0848 |
| KL(T=1.0) | 0,11060 nats | 0 | no aplica |
| KL(T=0.7) | 0,15587 nats | 0 | no aplica |
| Acuerdo top-1 | 90,28% | 100% | -9,72 pp |

Comparativa dentro de la propia familia de cuantizaciones del autor:

| Repo | bpw medio | Tamano | PPL | KL(T=1.0) | Top-1 |
|---|---|---|---|---|---|
| Asym-TFQ5-4.00bpw | 4,00 | 34,88 GB | 6,2198 | 0,07273 | 92,51% |
| Asym-TFQ5-3.33bpw | 3,33 | 32,13 GB | 6,2206 | 0,09584 | 91,15% |
| **Asym-TFQ5-3.00bpw** | **3,00** | **30,75 GB** | **6,1763** | **0,11060** | **90,28%** |
| Asym-TFQ5-2.67bpw | 2,68 | 29,48 GB | 6,1134 | 0,14763 | 88,74% |
| Asym-TFQ5-2.33bpw | 2,37 | 28,17 GB | 6,1805 | 0,17015 | 87,80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30,75 GB de pesos mas overhead de contexto y activaciones; con contexto largo y el ViT conviene reservar 40-60 GB.
- GPU recomendadas: NVIDIA GB10 (128 GiB) como plataforma objetivo, por el soporte de Tensor Cores Blackwell y el contenedor TFP5/PWV5.
- Cabe en GPU consumer de gama alta con 48 GB o mas (por ejemplo, RTX 6000 Ada o A6000); en GPUs de 24 GB no cabe en su formato nativo.
- Opciones de despliegue: al usar `library_name: custom` y un formato de contenedor propio, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; requiere el runtime del autor. La model card menciona la opcion `--ple-offload ssd` para descargar la tabla PLE a disco.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Asym-TFQ5-3.00bpw | 3.325.242.003 (repo) / 35B (base) | 1M | 30,75 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B | 1M | 113,68 GB | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B | 1M | 46,92 GB | no disponible | Hugging Face |
| Asym-TFQ5-4.00bpw (misma familia) | 35B | 1M | 34,88 GB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: 9,72 puntos de acuerdo top-1 y KL de 0,11 nats a temperatura 1,0 respecto al BF16.
- El formato de pesos es propietario (`TFP5` v5 / `PWV5` v5) y la libreria es `custom`, por lo que no funciona con los runners estandar del ecosistema (vLLM, llama.cpp, Ollama, TGI) sin adaptacion.
- El modelo esta disenado para Tensor Cores Blackwell; en GPUs no Blackwell puede no haber soporte o rendimiento degradado.
- Idiomas limitados a ingles, chino y codigo; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La tabla PLE en NVFP4 (4,50 bpw) es el componente mas agresivamente comprimido y puede afectar a la calidad en tareas que dependan fuertemente de esos embeddings.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El numero de parametros reportado en safetensors (3.325.242.003) no coincide con la denominacion 35B del modelo base; probablemente refleja solo una parte de los tensores o un conteo parcial, lo que conviene tener en cuenta al planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
- Familia Asym-TFQ5-4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Familia Asym-TFQ5-3.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Familia Asym-TFQ5-2.67bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Familia Asym-TFQ5-2.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
