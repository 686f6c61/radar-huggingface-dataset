# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-8B desarrollado por mr-andrey-isachenko dentro del proyecto Tenet. Se presenta como un modelo de la "Majors Division Flagship" de la serie Tenet v2, orientado a generacion de texto con modo de razonamiento (thinking), uso de herramientas (tool calling) y cargas de trabajo agenticas y de programacion. El modelo parte de la arquitectura de Qwen3-8B, un transformer denso de 8.190.735.360 parametros, y el autor reporta una intervencion denominada "Tri-Anchor Lancet surgery" junto con un entrenamiento GRPO con calibracion de longitud.

La relevancia del modelo radica en su enfoque en la reduccion de "slop" (salida redundante o de baja calidad) y en la integridad de las etiquetas think en la cadena de razonamiento, con el autor declarando un 0,0 % de colapso de longitud y un 100 % de tasa de aprobacion en su suite "unslop". Se publica bajo licencia Apache 2.0, con pesos en safetensors y cuantizaciones GGUF, y declara soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M con calibracion de dominio); FP8 E4M3 mencionado en la model card |
| Idiomas soportados | ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros. Sobre esa base, el autor aplica lo que denomina "Tri-Anchor Lancet surgery", una intervencion segmentada por fases que introduce anclas de razonamiento: un ancla de autocorreccion de la cadena de pensamiento (etiquetas think), un ancla de razonamiento y anclas de herramientas/SQL. El entrenamiento combina GRPO con calibracion de longitud y ventana dual ("Dual-Window Length-Calibrated Gated GRPO").

El autor reporta el uso de tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Tambien se menciona una cuantizacion GGUF Q4_K_M calibrada por dominio ("i1-CKA-Q4_K_M"). La model card cita las siguientes metricas declaradas por el autor: 100 % de integridad de etiquetas think, 0,0 % de colapso de longitud, 0,0 % de slop/refusal, 6/6 en SQL de solo lectura, 100 % de tasa de aprobacion unslop, 2,72 % de re-fuga en subespacio FP8 E4M3 y un "Row Crest-Factor" de 4,37 (limite declarado < 25,0). Estos datos proceden exclusivamente de la model card y no estan verificados de forma independiente.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento, con cadena de pensamiento mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas (respaldado por resultados en GSM8K y MATH-500).
- Generacion de codigo y tareas de programacion (etiquetado como "coding").
- Tool calling y function calling, con anclas especificas para uso de herramientas.
- Capacidades agenticas y razonamiento multi-paso (etiquetado como "agentic").
- Generacion y manejo de SQL, con un conjunto de datos especifico de RLVR para incidentes SQL.
- Capacidades multilingues declaradas en ingles, chino y ruso.
- Modo thinking con autocorreccion de la cadena de razonamiento.
- Compatibilidad con vLLM, transformers y endpoints compatibles con text-generation-inference.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo de razonamiento y etiquetas think para autocorreccion, reduciendo respuestas redundantes gracias al entrenamiento "unslop".
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para asistencia en revision de codigo y generacion de parches, con la ventaja de su entrenamiento orientado a agentes.
- Agentes autonomos multi-paso: su etiquetado agentico y su soporte de tool calling permiten orquestar tareas que requieren varias llamadas a herramientas y razonamiento intermedio.
- Analisis de incidentes con SQL: el autor incluye un conjunto de datos especifico (Tenet-Incident-SQL-RLVR) y reporta 6/6 en SQL de solo lectura, lo que lo hace adecuado para consultas de diagnostico sobre bases de datos.
- Tutoria matematica: con un 89,31 % de coincidencia estricta en GSM8K y un 72,2 % en MATH-500 (datos del autor), puede emplearse en asistencia educativa paso a paso.
- Asistencia multilingue en ingles, chino y ruso: adecuado para aplicaciones que requieran atencion en esos tres idiomas sin cambiar de modelo.
- Despliegue en entornos con recursos limitados: la disponibilidad de cuantizaciones GGUF (incluida Q4_K_M) permite ejecutarlo en GPU de consumo y en equipos Mac.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante "Tenet OpenEvals (vLLM)" y no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy | 0,40404 |
| GPQA Diamond | Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

No se han publicado en la informacion disponible resultados comparativos con modelos de referencia en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.190.735.360 parametros, en FP16/BF16 se situaria en torno a 16 GB de pesos, y en cuantizacion GGUF Q4_K_M aproximadamente 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el autor ofrece cuantizaciones GGUF y menciona ejecucion en GPU de 4-16 GB en su linea Compact/Edge v4, aunque para este modelo concreto no se detalla el rango exacto.
- Opciones de despliegue: vLLM (usado en la evaluacion del autor), transformers, text-generation-inference y endpoints compatibles; GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8.190.735.360 | no disponible | Apache 2.0 | Fine-tune de Qwen3-8B con GRPO y anclas de razonamiento |
| Qwen/Qwen3-8B (base) | 8.190.735.360 (mismo backbone) | no disponible | Apache 2.0 | Modelo base del que deriva este fine-tune |
| Otros fine-tunes de Qwen3-8B | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Los resultados de benchmarks y las metricas de calidad (integridad de etiquetas think, tasa unslop, SQL 6/6) estan declarados por el autor y no han sido verificados de forma independiente.
- El modelo es un fine-tune de Qwen3-8B, por lo que hereda los sesgos y limitaciones del modelo base, que no se detallan en la informacion disponible.
- El soporte multilingue declarado se limita a ingles, chino y ruso; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la ficha; debe consultarse la del modelo base Qwen3-8B antes de asumir ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se documentan mecanismos de mitigacion especificos mas alla del entrenamiento unslop.
- La licencia Apache 2.0 permite uso comercial, pero el autor ofrece un "AppSec Pro Pack" de pago y servicios B2B; conviene revisar si alguna parte del ecosistema Tenet tiene condiciones adicionales.
- El repositorio ocupa 26,8 GB, lo que incluye multiples formatos y cuantizaciones; el despliegue debe seleccionar el artefacto adecuado.
- Las referencias a versiones futuras de modelos (Qwen4, Qwen3.6, Gemma-4) en la model card corresponden a otros modelos del mismo autor y no deben confundirse con este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Foundry: https://foundry.tenet-lab.org
