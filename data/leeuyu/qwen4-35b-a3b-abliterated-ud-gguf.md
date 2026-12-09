# leeuyu/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario leeuyu (identificado en la model card como SC117). Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas quirurgicamente del flujo residual para reducir las negativas del modelo ante peticiones que el modelo base rechazaria. El autor aplica lo que denomina "tensor transplant": modifica exactamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 y re-cuantiza esas tensores con la matriz de importancia (imatrix) oficial de Unsloth, manteniendo los 834 tensores restantes byte-identicos al modelo oficial.

El modelo base es un MoE (mixture-of-experts) de 35B parametros totales con 3B activos por token, e incluye componentes adicionales: un modulo PLE (per-layer n-gram embeddings) de 20,5B, vision y MTP (multi-token prediction). La ficha tecnica del autor menciona contexto largo, capacidades de razonamiento y pipeline image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto.

La relevancia de esta publicacion es doble: por un lado, ofrece una version "uncensored" orientada a red-teaming y evaluacion de seguridad; por otro, el enfoque de abliteracion quirurgica con auditoria blake2b y sincronizacion de pesos MTP resulta interesante tecnicamente para quien quiera entender como se modifica un modelo sin romper su estructura de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y MTP; PLE (per-layer n-gram embeddings) |
| Parametros totales | 35B (MoE) + 20,5B PLE; el dato de safetensors indica 34.531.328 |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamico (UD, Unsloth Dynamic); 9 tiers publicados; variantes GSQ-RCO (12-16 GB) y Basalt NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total. Incorpora un modulo PLE (per-layer n-gram embeddings) de 20,5B parametros, vision para entrada image-text-to-text y MTP (multi-token prediction), segun la model card del autor. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion de esta publicacion concreta es el proceso de abliteracion: se identifican 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas x 3 writers) y se modifican directamente desde BF16 sin perdida, re-cuantizando despues con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los 834 tensores restantes de 912 quedan byte-identicos al modelo oficial, y el autor documenta una auditoria blake2b con 0 errores. Ademas, se sincronizaron los pesos MTP oficiales (blk.40.*) mediante injerto in-place, con 30/30 tensores MTP coincidentes y delta de 0 bytes.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento multi-paso y modo "thinking" (la model card menciona reasoning; el modelo base Qwen4 incorpora etiquetas think).
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Capacidad de contexto largo segun la model card (sin cifra concreta).
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones que el modelo base declinaria, orientado a red-teaming.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante concreta.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar defensas y medir la robustez de filtros de moderacion, ya que su abliteracion reduce los rechazos y permite explorar respuestas que el modelo base bloquearia.
- Investigacion sobre alineacion: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B oficial permite estudiar que comportamientos dependen de las direcciones de rechazo eliminadas en L8-L33.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF dinamicas y la variante GSQ-RCO (12-16 GB) permiten ejecutar un MoE de 35B en GPUs consumer mediante llama.cpp u Ollama.
- Generacion de texto en ingles y chino: util para aplicaciones bilingues de redaccion, resumen o traduccion asistida en esos dos idiomas.
- Procesamiento de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse en tareas de captioning o extraccion de informacion de imagenes, siempre que el pipeline GGUF elegido soporte el proyector visual.
- Experimentacion con decodificacion especulativa: el componente MTP permite probar tecnicas de multi-token prediction en entornos de investigacion de inferencia.
- Fine-tuning posterior sobre la base abliterated: el autor publica una LoRA rank-2 y variantes adicionales, lo que facilita adaptaciones especificas sobre esta base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF elegido. La variante GSQ-RCO ocupa 12-16 GB; el resto de tiers dinamicos de Unsloth van desde cuantizaciones bajas hasta cercanas a BF16, por lo que el requisito puede oscilar entre menos de 16 GB y decenas de GB. No se dispone de cifras exactas por tier en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explicita. Por tamano, un MoE de 35B con 3B activos puede ejecutarse en GPUs consumer de gama alta (RTX 4090, 24 GB) en cuantizaciones bajas, y en A100/H100 para tiers altos o contexto largo.
- Cabe en GPU consumer: si, en los tiers bajos y en la variante GSQ-RCO (12-16 GB), segun el autor.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y otros runners compatibles con GGUF. vLLM y TGI no estan confirmados para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| leeuyu/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B + 20,5B PLE | 3B | no disponible | apache-2.0 | GGUF | Abliterated, vision, MTP |
| unsloth/Qwen4-35B-A3B-GGUF | 35B + 20,5B PLE | 3B | no disponible | apache-2.0 | GGUF | Base oficial sin abliterar |
| Qwen/Qwen4-35B-A3B | 35B + 20,5B PLE | 3B | no disponible | apache-2.0 | safetensors | Modelo original de Alibaba Qwen |

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo, lo que puede producir contenido inapropiado, danino o legalmente problematico; no es apta para produccion orientada al publico general sin filtros adicionales.
- Riesgo de alucinacion inherente al modelo base; la modificacion de tensores puede alterar el comportamiento en tareas sensibles y degradar la coherencia en dominios delicados.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; conviene revisar las condiciones del modelo base Qwen4.
- El proceso de abliteracion afecta a 78 tensores de 912; aunque el autor documenta integridad byte-identica del resto, no se han publicado evaluaciones independientes de la calidad tras la modificacion.
- El contexto largo se menciona sin cifra concreta; no se puede planificar su uso en produccion sin verificar el limite real.
- El repo ocupa 272,4 GB, lo que implica requisitos de almacenamiento considerables si se descargan todos los tiers.
- No hay datos de benchmarks ni de latencia/throughput, por lo que la evaluacion de rendimiento queda pendiente de pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/leeuyu/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
