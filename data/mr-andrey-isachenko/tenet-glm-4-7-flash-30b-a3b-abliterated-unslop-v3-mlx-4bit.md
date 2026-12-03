# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión a 4 bits en formato MLX del fine-tune Tenet-30B-A3B-GLM4.7-Unslop-v3, que a su vez deriva del modelo base zai-org/GLM-4.7-Flash. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigación unipersonal, y su objetivo es doble: por un lado, aplicar una cirugía de "de-refusal" y "de-slop" (eliminación de rechazos y de respuestas de relleno) sobre el modelo original; por otro, ofrecer una receta de cuantización mixta denominada Strata-MLX que preserva la precisión en las partes sensibles del checkpoint.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 29.943.393.920 parámetros totales (aproximadamente 30B) y unos 3B activos por token, según indica el sufijo A3B del nombre. Incluye además componentes de decodificación especulativa (MTP) y una torre de visión congelada en BF16, lo que sugiere capacidad multimodal aunque no se detalla su alcance en la información disponible. Los idiomas declarados son inglés, chino y ruso.

Su relevancia actual radica en que demuestra un flujo de trabajo completo para Apple Silicon: cuantización mixta con routers y capas quirúrgicas a mayor precisión, integración con mlx-lm y LM Studio, y una escalera de cuantizaciones GGUF paralela para CUDA, Linux y Windows. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones de la modificación "abliterated" merecen cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo glm4_moe_lite) con MTP y decodificacion especulativa; torre de vision congelada en BF16 |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B (segun el sufijo A3B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixto (Strata-MLX): routers MoE y shared_expert en BF16/8-bit, capas quirurgicas CKA en 6-bit, expertos frios en 4-bit; existe escalera GGUF oficial en repo separado |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx); GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer con capas de mezcla de expertos (MoE), y esta version conserva esa estructura con aproximadamente 30B parametros totales y unos 3B activos por token. El checkpoint incorpora modulos de prediccion multi-token (MTP) y soporte de decodificacion especulativa, lo que permite acelerar la generacion. La model card menciona tambien una torre de vision y un proyector multimodal que se mantienen en BF16 durante la conversion, aunque no se especifica el numero de tokens de entrenamiento ni la composicion del dataset original.

Sobre el modelo base se aplico un fine-tune quirurgico denominado Lancet, orientado a eliminar rechazos (de-refusal) y respuestas de relleno (de-slop), calibrado con los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La conversion a MLX utiliza la receta Strata-MLX de precision mixta: los routers MoE (ffn_gate_inp) y los pesos shared_expert permanecen sin cuantizar para que los logits de enrutamiento sean identicos a los del checkpoint quirurgico; las capas cuyas activaciones portan el subespacio de de-refusal se mantienen en 6 bits; y el resto de expertos y MLP se comprimen a 4 bits. El tamano total convertido es de 18,382 GB. No se detalla si hubo RLHF o DPO en el entrenamiento original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico: resuelve problemas de MATH-500 y GSM8K con resultados declarados del 72,2 % y 84,8 % respectivamente.
- Instrucciones complejas: IFEval estricto de 0,776 a nivel de prompt y 0,843 a nivel de instruccion.
- Generacion de SQL y tool calling: la model card incluye ejemplos de llamadas a herramientas DuckDB para consultas de logs.
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA Diamond con 31,3 % de acierto.
- Capacidades multilingues en ingles, chino y ruso.
- Soporte de decodificacion especulativa mediante MTP.
- Posible capacidad multimodal por la torre de vision congelada, aunque no se documenta su alcance.

## Casos de uso

- Generacion de SQL en produccion: el modelo puede producir llamadas a herramientas DuckDB para consultas analiticas, como se muestra en el ejemplo de la model card sobre logins fallidos, integrándose en pipelines de datos.
- Asistente conversacional sin rechazos: gracias al fine-tune de de-refusal, es adecuado para entornos donde el modelo debe responder sin evasivas, como soporte tecnico interno o documentacion de seguridad.
- Razonamiento matematico asistido: con un 84,8 % en GSM8K y un 72,2 % en MATH-500, sirve para tutoria de problemas de secundaria y bachillerato o para verificacion de calculos en hojas de calculo.
- Ejecucion local en Apple Silicon: al estar en formato MLX 4-bit con 18,4 GB, permite desplegar un modelo de 30B en Macs con memoria unificada suficiente, sin depender de la nube.
- Prototipado de agentes con tool calling: el soporte de llamadas a funciones y la decodificacion especulativa lo hacen util para agentes multi-paso en entornos de desarrollo.
- Atencion al cliente multilingue: cubre ingles, chino y ruso en conversaciones multi-turno, util para empresas con clientela en esos mercados.
- Evaluacion de modelos "abliterated": sirve como referencia para investigadores que estudian el efecto de la eliminacion de rechazos sobre el rendimiento en benchmarks.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre y retenidos en la conversion 4-bit dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GPQA Diamond | Accuracy (zero-shot) | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 18,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 4 bits.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada de 24 GB o mas) para la version MLX; para CUDA se debe usar la version GGUF del repo hermano.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) mediante la version GGUF.
- Opciones de despliegue: mlx-lm, LM Studio, mlx-vlm; para CUDA/Linux/Windows, llama.cpp u Ollama con la version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B (este) | ~30B totales, ~3B activos | no disponible | Apache 2.0 | MLX 4-bit, GGUF | Fine-tune abliterated sobre GLM-4.7-Flash |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | safetensors | Modelo original sin modificaciones |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (padre FP8) | ~30B totales | no disponible | Apache 2.0 | FP8 | Checkpoint quirurgico antes de la conversion MLX |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- El fine-tune "abliterated" elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o inseguras en dominios sensibles; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la eliminacion de rechazos, que puede reducir la cautela del modelo ante preguntas inciertas.
- El rendimiento en GPQA Diamond (31,3 %) y MMLU-Pro (58,3 %) indica limitaciones en razonamiento cientifico avanzado y conocimiento experto.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- La cuantizacion 4-bit puede degradar tareas que requieren precision fina, aunque el autor afirma que se mantiene dentro del ruido de medida.
- Es un proyecto de una sola persona; el soporte y las actualizaciones pueden ser limitados.
- La capacidad multimodal no esta documentada en detalle, por lo que no debe asumirse su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
