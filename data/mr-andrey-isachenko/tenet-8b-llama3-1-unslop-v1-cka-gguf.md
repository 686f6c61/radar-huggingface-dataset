# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-8B-Llama3.1-Unslop-v1, un fine-tune del checkpoint meta-llama/Llama-3.1-8B-Instruct desarrollado por mr-andrey-isachenko dentro del proyecto Tenet Lab. El modelo aplica un proceso de "de-refusal" y "de-slop" quirurgico mediante el motor Lancet, orientado a reducir negativas innecesarias y texto de relleno en generacion conversacional, manteniendo un comportamiento util para tareas de codigo, agentes y tool calling.

La arquitectura subyacente es un transformer denso de 8.030 millones de parametros con ventana de contexto de 128.000 tokens heredada de Llama 3.1. Esta variante concreta ha sido cuantizada con una receta mixta "CKA-protected" en lugar de un pase uniforme de llama-quantize, de modo que las capas mas sensibles mantienen mayor precision. El repositorio pesa 10,6 GB y esta pensado para ejecucion local con llama.cpp, Ollama, LM Studio y Jan.

La relevancia actual radica en que ofrece un checkpoint de 8B con licencia Apache-2.0, ejecutable en GPU de consumo, con soporte declarado para ingles, chino y ruso y con etiquetas de tool-use y comportamiento agentico, lo que lo hace candidato para despliegues privados y air-gapped sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | GGUF con receta mixta CKA-protected; se menciona Q4_K_M en el ejemplo de Ollama; escalera completa no detallada |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer denso con atencion por grupos (GQA) y RoPE, de 8.030 millones de parametros. Sobre esa base se aplica el pipeline Tenet Lancet, descrito por el autor como un "de-refusal / de-slop fine-tune quirurgico": en lugar de una abliteracion ingenua de las direcciones de rechazo, se interviene de forma selectiva para reducir negativas y muletillas sin degradar instrucciones ni razonamiento matematico. La model card reporta una evaluacion de tres brazos (Base vs Abliteracion ingenua vs Tenet) que muestra que Tenet conserva mejor las metricas de instruccion y matematicas que la abliteracion naiva.

Los datasets asociados declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere datos de contraste para calibracion de rechazo, un banco de evaluacion de "slop" y un conjunto RLVR orientado a SQL de incidentes. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset ni si hubo RLHF o DPO. La cuantizacion GGUF emplea una receta mixta "CKA-protected" (probablemente basada en analisis de representaciones CKA) que preserva con mayor precision las capas criticas frente a un pase uniforme de llama-quantize; el autor afirma que la escalera cuantizada retiene los resultados del checkpoint BF16 dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K).
- Seguimiento de instrucciones complejas con restricciones de formato (evaluado en IFEval).
- Generacion de codigo y comportamiento de programacion, segun las etiquetas "coding" del repositorio.
- Tool calling y function calling, segun las etiquetas "tool-use" y "agentic".
- Razonamiento multi-paso orientado a agentes.
- Reduccion de rechazos y de texto de relleno ("unslop"), con tasa reportada de 0,0 en la metrica Slop & Refusal Rate de EQ-Bench Creative Writing.
- Soporte de cuantizacion GGUF para ejecucion local en llama.cpp, Ollama, LM Studio y Jan.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno con un tono menos restrictivo gracias al proceso de de-refusal, y desplegarse en Ollama o llama.cpp dentro de infraestructura propia sin enviar datos a terceros.
- Generacion de codigo en pipelines internos: las etiquetas "coding" y "tool-use" permiten integrarlo como asistente que invoca herramientas (ejecucion de tests, lectura de ficheros) en flujos de CI/CD o entornos de desarrollo air-gapped.
- Agentes de automatizacion de operaciones: el entrenamiento con Tenet-Incident-SQL-RLVR sugiere uso en tareas de analisis de incidentes y consultas SQL, donde el modelo puede encadenar pasos de diagnostico y generar queries.
- Asistentes multilingues para mercados de Europa del Este y China: al declarar soporte de ingles, chino y ruso, es adecuado para soporte tecnico o documentacion en esos idiomas con un unico checkpoint.
- Generacion creativa y redaccion sin muletillas: la metrica Slop & Refusal Rate de 0,0 en EQ-Bench Creative Writing indica que el modelo evita formulas repetitivas y rechazos innecesarios, util para copywriting y guiones.
- Evaluacion y prototipado de investigacion en seguridad de LLM: al ser un fine-tune de de-refusal con evaluacion de tres brazos publicada, sirve como referencia para estudiar el compromiso entre supresion de rechazos y degradacion de capacidades.
- Despliegue en estaciones de trabajo con GPU de consumo: el formato GGUF y el tamano de 8B permiten ejecutar el modelo en tarjetas de 8-12 GB con cuantizacion Q4_K_M, adecuado para prototipos y demos locales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (medidos sobre el checkpoint BF16 padre con Tenet OpenEvals sobre vLLM; el autor indica que la escalera cuantizada CKA los retiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos publicada en la model card (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs Abliteracion |
|---|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 | -0,07 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 | -0,04 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 | -0,07 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 | -0,10 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni MATH-500, aunque la model card menciona que las evaluaciones se midieron tambien sobre esos conjuntos sin incluir los valores en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con cuantizacion Q4_K_M (el ejemplo oficial de Ollama usa Q4_K_M); en torno a 8-9 GB con Q8_0 y aproximadamente 16 GB en BF16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M; tambien en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint BF16 padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03 B | No disponible (base 128k) | Apache-2.0 | Fine-tune de-refusal/de-slop con cuantizacion CKA-protected |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Modelo base sin de-refusal; IFEval strict 0,63 y GSM8K CoT 0,67 segun la comparativa del autor |
| Abliteracion ingenua de Llama-3.1-8B | 8,03 B | 128.000 tokens | Depende de la receta | IFEval strict 0,67 y GSM8K CoT 0,77-0,83 segun la comparativa del autor, con mayor riesgo de degradacion |

No se dispone de comparaciones con otros modelos de 8B (Qwen, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de de-refusal, puede producir respuestas ante solicitudes que el modelo base rechazaria; el operador debe anadir sus propias capas de moderacion si el caso de uso lo requiere.
- Riesgo de alucinacion estandar de un modelo de 8B, no cuantificado en la informacion disponible.
- Idiomas declarados limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 aplica a este repositorio, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar ambas antes de uso comercial.
- Los benchmarks del model-index estan marcados como "verified: false" y proceden de evaluaciones del propio autor sobre el checkpoint BF16, no sobre el GGUF cuantizado.
- La model card incluye enlaces promocionales y de pago (Foundry, AppSec Pro Pack) que no forman parte de la evaluacion tecnica del modelo.
- El contexto maximo efectivo del GGUF no se detalla; en la practica dependera de la configuracion de llama.cpp y de la VRAM disponible.
- La cuantizacion mixta CKA-protected no publica la asignacion exacta de bits por capa, lo que dificulta reproducir la receta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Modelo padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion Hugging Face Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
