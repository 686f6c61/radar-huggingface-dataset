# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF en formato llama.cpp del modelo Tenet-4B-Qwen3-Unslop-v2, un fine-tune del Qwen/Qwen3-4B de Alibaba publicado por el autor independiente mr-andrey-isachenko. El ajuste se presenta como una "abliteracion" (eliminacion selectiva de mecanismos de rechazo) combinada con un proceso denominado Unslop, orientado a reducir respuestas genericas y mejorar el seguimiento de instrucciones en tareas conversacionales, de codigo y agenticas.

El modelo conserva la arquitectura y el tamano del Qwen3-4B original (4.022.468.096 parametros, aproximadamente 4B) y se distribuye en cuantizaciones GGUF mediante una receta de precision mixta protegida con CKA, en lugar de una cuantizacion uniforme con `llama-quantize`. El repositorio ocupa 15,6 GB e incluye multiples variantes de cuantizacion, con 7.972 descargas registradas en el Hub.

Su relevancia practica reside en que permite ejecutar un modelo de 4B ajustado para instrucciones y uso con herramientas en GPU de consumo (Ollama, LM Studio, Jan, llama.cpp) bajo licencia Apache-2.0, con soporte declarado de ingles, chino y ruso. No obstante, se trata de un modelo derivado de terceros con evaluaciones no verificadas, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida con CKA (variantes concretas no listadas; la model card menciona Q4_K_M como ejemplo de ejecucion) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre esa base, el autor aplica un proceso propio denominado Lancet, descrito como un fine-tune quirurgico de "de-refusal" y "de-slop": por un lado reduce los rechazos del modelo base (abliteracion) y por otro penaliza respuestas genericas o de relleno (unslop). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Los datasets referenciados en los metadatos son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR; este ultimo sugiere entrenamiento con refuerzo verificable (RLVR) en tareas de SQL sobre incidentes. La cuantizacion no es un `llama-quantize` uniforme, sino una receta de precision mixta con proteccion CKA (analisis de similitud de representaciones) para preservar capas sensibles. No se han publicado detalles sobre decodificacion especulativa ni innovaciones de atencion.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas aritmeticos con cadena de pensamiento (los benchmarks GSM8K y MATH-500 se evaluan en modo CoT).
- Generacion y asistencia de codigo, segun los tags `coding` y el dataset de SQL RLVR.
- Soporte de tool calling / function calling y uso en flujos agenticos (tags `agentic`, `tool-use`).
- Modo de razonamiento con etiquetas think, heredado de la familia Qwen3 (la model card menciona etiquetas think en la variante v4 de la coleccion).
- Capacidad de seguir instrucciones complejas con formato estricto (evaluada con IFEval).
- Ejecucion local en entornos de escritorio mediante Ollama, LM Studio, Jan y llama.cpp.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino o ruso y seguir instrucciones de formato estrictas (IFEval strict a nivel de prompt del 80,6 %), lo que facilita respuestas estructuradas y consistentes en un chatbot de soporte desplegado con Ollama.
- Asistente de programacion en local: con soporte de tool calling y el ajuste orientado a codigo, puede integrarse en editores o pipelines para generar fragmentos, explicar codigo y llamar a herramientas de compilacion o test sin salir de la maquina del desarrollador.
- Agentes de automatizacion de tareas: los tags `agentic` y `tool-use` indican que el modelo esta pensado para razonamiento multi-paso con invocacion de funciones, por ejemplo orquestar consultas a APIs internas o ejecutar acciones encadenadas en un flujo de trabajo.
- Analisis de incidentes con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL sobre datos de incidentes, util para asistentes que redactan consultas de diagnostico o resumenes operativos a partir de registros.
- Tutoria matematica y resolucion de problemas: con un 78,0 % de acierto en GSM8K y un 70,2 % en MATH-500, es adecuado para generar explicaciones paso a paso de problemas de nivel escolar y preuniversitario en un entorno educativo con supervision humana.
- Prototipado rapido de aplicaciones de IA en GPU de consumo: al ser un GGUF de 4B ejecutable en Ollama con un solo comando, sirve para validar prompts, flujos de herramientas y evaluaciones antes de migrar a modelos mayores.
- Procesamiento de texto multilingue en entornos aislados: al soportar en, zh y ru y ejecutarse localmente, puede usarse para clasificacion, resumen o extraccion en despliegues sin conexion a internet.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fuente: Tenet OpenEvals con vLLM; metricas no verificadas de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,805915 |
| IFEval | Instruction-level Strict Accuracy | 0,859712 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match (CoT) | 0,88931 |
| GSM8K | Accuracy | 0,780136 |
| GSM8K | Flexible Extract (CoT) | 0,780136 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,343434 |
| MMLU-Pro | Accuracy | 0,563492 |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval o MMLU clasico) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo de 4B en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 2,5-3 GB de pesos, y las de 8 bits en torno a 4-5 GB, mas el overhead de contexto KV. El repositorio completo ocupa 15,6 GB por incluir varias cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y en Apple Silicon con memoria unificada; tambien en A100 o H100, aunque son sobredimensionadas para 4B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando cuantizacion de 4 bits.
- Opciones de despliegue: Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), llama.cpp, LM Studio, Jan; la evaluacion del autor se realizo con vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF | ~4B | no disponible | GSM8K 78,0 %; MATH-500 70,2 %; IFEval strict 80,6 %; MMLU-Pro 56,3 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF (mismo autor, v4) | ~4B | no disponible | no disponible | no disponible | GGUF (2,44-4,29 GiB) en Hugging Face |

No se dispone de datos verificados de benchmarks del Qwen3-4B base ni de otros modelos de 4B comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo del modelo base: puede producir contenido inapropiado o inseguro ante solicitudes sensibles, por lo que requiere filtros externos en produccion.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben interpretarse con cautela.
- GPQA Diamond con 34,3 % de acierto indica un razonamiento cientifico avanzado limitado, coherente con un modelo de 4B.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del Qwen3-4B original sin comprobarla.
- Solo se declaran idiomas en, zh y ru; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de conocimiento factual y matematicas de nivel avanzado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un derivado de terceros sin auditoria independiente; conviene revisar los terminos del modelo base Qwen3-4B.
- El autor recomienda una version posterior (Tenet v4, Qwen3.5-4B) en su organizacion tenet-lab, lo que sugiere que esta version puede quedar sin mantenimiento.
- El repositorio incluye varias cuantizaciones (15,6 GB); verificar que la variante descargada corresponde al hardware disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo sin cuantizar (Tenet-4B-Qwen3-Unslop-v2): https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Version v4 recomendada: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Datasets de entrenamiento: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
