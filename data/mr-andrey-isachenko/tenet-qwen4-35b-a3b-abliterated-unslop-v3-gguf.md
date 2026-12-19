# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, publicada por mr-andrey-isachenko, del modelo Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, un fine-tune quirurgico del modelo base Qwen/Qwen4-35B-A3B. El autor lo describe como un ajuste de tipo "de-refusal / de-slop" realizado con su motor Lancet, orientado a reducir rechazos innecesarios y a limpiar la verbosidad del modelo original, manteniendo capacidades conversacionales, de codigo, agenticas y de uso de herramientas.

El modelo es un Mixture-of-Experts (MoE) con MTP (multi-token prediction) y decodificacion especulativa, y soporta entrada de imagen y texto (pipeline image-text-to-text). Se distribuye en formato GGUF para ejecucion en llama.cpp, Ollama, LM Studio y Jan, con cuantizaciones de precision mixta "protegidas por CKA" en lugar de un paso uniforme de llama-quantize. El repositorio ocupa 254,5 GB e incluye multiples variantes de cuantizacion.

Es relevante porque ofrece una alternativa cuantizada y ejecutable localmente de un MoE de gran tamano con vision, tool calling y modo agente, bajo licencia Apache-2.0, con benchmarks declarados por el autor en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con MTP y decodificacion especulativa; entrada image-text-to-text |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (variantes tipo Q4_K_M, entre otras) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo original no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con aproximadamente 35B parametros totales y 3B activos por token, e incorpora MTP (multi-token prediction), lo que habilita decodificacion especulativa. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto. Los tags del repositorio confirman soporte de vision, tool-use, modo agentico y decodificacion especulativa.

Sobre ese base, el autor aplica lo que denomina motor Lancet para un ajuste "de-refusal / de-slop" en version v3, y despues genera las cuantizaciones GGUF con una receta de precision mixta protegida por CKA en lugar de un paso uniforme de llama-quantize. El autor referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo y tareas de programacion (tag "coding").
- Matematicas y resolucion de problemas numericos (benchmarks MATH-500 y GSM8K).
- Uso de herramientas y function calling (tag "tool-use").
- Modo agentico y razonamiento multi-paso (tag "agentic").
- Capacidades multimodales de vision: entrada de imagen y texto (pipeline image-text-to-text).
- Soporte multilingue en ingles, chino y ruso.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Ajuste orientado a reducir rechazos ("de-refusal") y verbosidad ("de-slop").

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con function calling para consultar sistemas internos (pedidos, tickets) y responder en ingles, chino o ruso; el ajuste de de-refusal reduce respuestas evasivas ante consultas legitimas.
- Generacion de codigo en produccion: con soporte de tool calling y modo agentico, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores con llamadas a herramientas.
- Agentes autonomos multi-paso: el tag "agentic" y la decodificacion especulativa por MTP permiten desplegar agentes que planifican y ejecutan tareas con varias llamadas a herramientas, acelerando la generacion de tokens.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas de pantalla, facturas o diagramas junto con texto para extraer informacion estructurada.
- Asistencia matematica y tecnica: con 86,8% en MATH-500 y 94,9% en GSM8K (datos del autor), es adecuado para tutoria o resolucion de problemas cuantitativos en entornos educativos o de ingenieria.
- Ejecucion local en estaciones de trabajo: al distribuirse en GGUF para llama.cpp, Ollama, LM Studio y Jan, permite desplegar el modelo en equipos con GPU de consumo o Apple Silicon sin depender de la nube.
- Procesamiento de consultas SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en tareas de SQL y analisis de incidentes, util para asistentes de bases de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,7856 |
| IFEval | Instruction-level Strict Accuracy | 0,8501 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,8544 |
| GSM8K | Accuracy | 0,9492 |
| GSM8K | Flexible Extract | 0,9492 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,6970 |
| MMLU-Pro | Accuracy | 0,7649 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El repositorio ocupa 254,5 GB en total, lo que refleja el conjunto de todas las cuantizaciones; cada variante individual ocupa una fraccion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor menciona en el README builds v4 mas ligeros (por ejemplo 16-24 GB de GPU con split CPU PLE/Engram), pero no se especifica el requisito de esta version v3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan. Ejemplo de ejecucion con Ollama: `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`.
- Latencia y throughput: no disponible; se menciona decodificacion especulativa via MTP como mecanismo de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun identificador) | no disponible | no disponible | Hugging Face |
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face (tenet-lab) |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (segun identificador) | no disponible | no disponible | GGUF, 10,1 GiB GPU (tenet-lab) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; deben interpretarse con cautela.
- El ajuste "de-refusal" reduce rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o de cumplir solicitudes que un modelo alineado rechazaria; requiere filtros adicionales en produccion.
- El ajuste "de-slop" modifica el estilo del modelo base; puede afectar a la fidelidad respecto al Qwen original en algunas tareas.
- Cobertura de idiomas limitada a ingles, chino y ruso; no se declara soporte de espanol.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.
- El autor comercializa un "AppSec Pro Pack" de pago y promociona versiones v4; conviene revisar la licencia Apache-2.0 y las condiciones de los datasets propios antes de uso comercial.
- El repositorio de 254,5 GB contiene multiples cuantizaciones; es necesario seleccionar la variante adecuada al hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo original (fine-tune): https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Tenet v4 Qwen4-35B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Tenet v4 Qwen4-16B-A3B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Tenet v4 Qwen4-12B-A3B UltraCompact: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
