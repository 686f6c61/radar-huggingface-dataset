# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un fine-tune del modelo base thinkingmachines/Inkling-2-Mini. El autor, mr-andrey-isachenko, aplica sobre el modelo base un proceso quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos excesivos y de respuestas genericas de relleno) mediante su pipeline Tenet Lancet, y despues lo convierte a MLX con la receta de precision mixta Strata-MLX en lugar de una conversion uniforme a 4 bits con mlx_lm.convert.

El modelo es un Mixture of Experts (MoE) de 26B parametros totales y 3B activos (segun la nomenclatura A3B del nombre), con capacidad de vision (pipeline image-text-to-text) y arquitectura inkling2_loop. Esta pensado para ejecutarse de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, y es compatible con LM Studio. Su relevancia actual radica en que ofrece un modelo MoE multimodal de gran tamano en un formato de ~19,6 GB de repositorio que cabe en equipos con memoria unificada de Apple Silicon de gama alta, con licencia Apache-2.0 y soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo inkling2_loop, transformer con capacidad de vision |
| Parametros totales | 26B (segun nomenclatura del nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (receta Strata-MLX de precision mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 19,6 GB |
| Pipeline | image-text-to-text |
| Descargas | 1492 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y conserva su arquitectura MoE de tipo inkling2_loop, con 26B parametros totales y 3B activos. La naturaleza MoE permite que, aunque el modelo completo ocupe un espacio de memoria considerable, solo se active una fraccion de parametros por token, lo que reduce el coste computacional de la inferencia. El tag "vision" y el pipeline image-text-to-text indican que el modelo procesa tanto texto como imagenes.

El autor aplica un fine-tune propio denominado Unslop-v3 mediante el motor Lancet, orientado a eliminar rechazos innecesarios y respuestas genericas. Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere etapas de contraste, evaluacion de estilos conversacionales y refuerzo con RLVR sobre tareas de SQL. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La conversion final a 4 bits emplea la receta Strata-MLX de precision mixta, que asigna precisiones distintas a distintas capas en lugar de aplicar un 4-bit uniforme, lo que suele preservar mejor la calidad en capas sensibles.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos (evidenciado por resultados en GSM8K y MATH-500).
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline image-text-to-text).
- Seguimiento de instrucciones (evaluado con IFEval).
- Conocimiento general y de dominio cientifico (evaluado con MMLU-Pro y GPQA Diamond).
- Capacidad de ejecucion nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm.
- Compatibilidad con LM Studio.
- Fine-tune orientado a reducir rechazos y respuestas genericas ("de-refusal" y "de-slop").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta de forma nativa con mlx en equipos Apple Silicon con memoria unificada suficiente, lo que permite desplegar un asistente privado sin enviar datos a la nube gracias a su licencia Apache-2.0 y su formato optimizado para Apple Silicon.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir una imagen y generar descripciones, resumenes o respuestas sobre su contenido, util en flujos de accesibilidad o catalogacion de imagenes en local.
- Resolucion de problemas matematicos de nivel escolar: con un 89,9% de accuracy en GSM8K, es adecuado para tutoria automatica de aritmetica y problemas verbales en entornos educativos o de prototipado.
- Generacion de codigo SQL asistida: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en tareas de SQL, por lo que puede emplearse para generar consultas, explicar esquemas o asistir en tareas de analisis de datos sobre bases de datos.
- Evaluacion de instrucciones en pipelines de agentes: su rendimiento en IFEval (62,3% prompt-level strict) lo hace util como componente de sistemas que requieren seguir formatos y restricciones concretas en las respuestas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con mlx y tener licencia Apache-2.0, encaja en escenarios donde no se permite el envio de datos a APIs externas, como prototipos internos o investigacion academica.
- Prototipado multimodal en investigacion: investigadores que trabajan en Apple Silicon pueden usar este modelo para experimentar con modelos MoE multimodales de 26B sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (fuente: Tenet OpenEvals (vLLM), no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,622921 |
| IFEval | Instruction-level Strict Accuracy | 0,615108 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match | 0,797574 |
| GSM8K | Accuracy | 0,899166 |
| GSM8K | Flexible Extract | 0,899166 |
| GPQA Diamond | Accuracy | 0,419192 |
| GPQA Diamond | Zero-shot Accuracy | 0,419192 |
| MMLU-Pro | Accuracy | 0,619048 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 19,6 GB en cuantizacion 4-bit, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, mas margen para el contexto y el overhead de ejecucion (estimacion practica de 22-26 GB).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M-series con memoria unificada de 32 GB o superior). No es un formato directamente ejecutable en GPUs NVIDIA o AMD sin conversion.
- Cabe en consumer GPU: no en el sentido tradicional; esta orientado a Mac con memoria unificada. En Apple Silicon, equipos con 32 GB o mas de memoria unificada pueden ejecutarlo.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm y LM Studio. No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI para este formato MLX concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit | 26B totales / 3B activos (MoE) | no disponible | Apache-2.0 | MLX 4-bit | Fine-tune de Inkling-2-Mini con vision, para Apple Silicon |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26B totales / 3B activos (MoE) | no disponible | no disponible | safetensors | Modelo base sin fine-tune Unslop ni cuantizacion MLX |
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26B totales / 3B activos (MoE) | no disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo fine-tune |
| Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF | 14B totales / 3B activos (MoE) | no disponible | no disponible | GGUF | Version Compact v4 mas ligera (<10 GiB) del mismo linaje |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta; los benchmarks no verificados (marcados como "verified": false) deben tratarse con cautela.
- Sesgos conocidos: no se ha publicado informacion sobre sesgos especificos del modelo base ni del fine-tune.
- Limitaciones de idioma: solo se declaran ingles, chino y ruso; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini debe verificarse por separado, ya que su licencia no se detalla en la informacion disponible.
- Fine-tune "de-refusal": el proceso de eliminacion de rechazos puede reducir las salvaguardas del modelo frente a solicitudes sensibles, lo que supone un riesgo en produccion si no se anaden capas de moderacion externas.
- Formato MLX: no es portable a GPUs NVIDIA/AMD sin conversion previa; limita el despliegue a ecosistema Apple Silicon o a herramientas que soporten MLX.
- Resultados de benchmarks no verificados: todos los valores del model-index tienen "verified": false y provienen del propio autor, por lo que no han sido validados de forma independiente.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos sin conocer la ventana de contexto.
- Popularidad baja: 1492 descargas y 1 like indican una adopcion limitada, con menor probabilidad de soporte comunitario o correccion de errores.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Version Compact v4 GGUF: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Foundry: https://foundry.tenet-lab.org
