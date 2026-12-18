# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen3-32B de Alibaba, desarrollado por el usuario mr-andrey-isachenko dentro del proyecto Tenet Lab. Se trata de una variante orientada a razonamiento con modo de pensamiento, uso de herramientas (tool calling), generacion de codigo y comportamiento conversacional, con un enfasis declarado en la reduccion de "slop" (salidas genericas o de baja calidad) y en la integridad del razonamiento interno.

El modelo parte de la arquitectura transformer de Qwen3-32B (32.762.123.264 parametros totales) y se distribuye en formatos safetensors (BF16/FP8) y GGUF, incluyendo una receta de cuantizacion CKA-Q4_K_M. El autor publica resultados propios de evaluacion (IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro) obtenidos con su suite Tenet OpenEvals sobre vLLM, con metricas no verificadas de forma independiente.

Su relevancia actual radica en que ofrece una alternativa abierta bajo licencia Apache-2.0 para despliegues de razonamiento y agentes en un tamano de 32B, con soporte declarado para vLLM, OpenRouter y formatos GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, GGUF (F16 y CKA-Q4_K_M, 4.952 bpw de receta / 4.896 bpw reales) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-32B, un transformer denso de 32.762.123.264 parametros con soporte nativo de modo de pensamiento (etiquetas think). Sobre esa base, el autor aplica una combinacion de tecnicas que denomina Tenet v2 (etiquetas internas H15, H16, H14+ y H17), orientadas a preservar la integridad del razonamiento en cadena (CoT), reducir salidas genericas y mejorar el comportamiento en tareas agenticas y de uso de herramientas.

El entrenamiento se apoya en tres datasets publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La nomenclatura y las etiquetas del modelo indican el uso de GRPO (Group Relative Policy Optimization) como metodo de aprendizaje por refuerzo, asi como datos especificos de SQL de solo lectura para escenarios de incidentes. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de DPO o RLHF clasico.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos (GSM8K, MATH-500).
- Soporte de tool calling y function calling, con orientacion a flujos agenticos.
- Razonamiento agentico multi-paso, segun las etiquetas del modelo (agentic, tool-use).
- Capacidades multilingues declaradas en ingles, chino y ruso.
- Comportamiento conversacional con reduccion declarada de "slop" (respuestas genericas).
- Capacidades especificas de SQL de solo lectura para analisis de incidentes (segun el dataset Tenet-Incident-SQL-RLVR).
- Compatibilidad con endpoints y despliegue via vLLM y OpenRouter.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo de pensamiento y comportamiento conversacional depurado, reduciendo respuestas genericas gracias al ajuste "unslop".
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerencias de codigo, revision y generacion de pruebas, con la ventaja de un tamano de 32B que cabe en una GPU de 80 GB en FP8.
- Analisis de incidentes con SQL: el ajuste especifico sobre Tenet-Incident-SQL-RLVR lo hace adecuado para consultas de solo lectura sobre bases de datos durante investigaciones de incidentes, evitando escrituras.
- Agentes autonomos multi-paso: su soporte de razonamiento agentico y tool calling permite construir flujos que encadenan llamadas a herramientas y razonamiento intermedio.
- Asistencia matematica y educativa: con un 92,19 % de precision en GSM8K y 74,8 % en MATH-500 segun el autor, es util para tutoria y resolucion de problemas paso a paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF (F16 y CKA-Q4_K_M) permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos con GPU consumer de gama alta o Apple Silicon.
- Evaluacion de instrucciones y cumplimiento de formatos: con 84,47 % de precision estricta a nivel de prompt en IFEval, es adecuado para tareas que exigen seguir instrucciones de formato.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy | 0,40404 |
| GPQA Diamond | Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

El autor reporta ademas metricas internas de su suite (Crest=4,3593, FP8 re-leakage=2,5579 %, 100 % de integridad de CoT y 6/6 en SQL de solo lectura), que no corresponden a benchmarks estandar y no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 65 GB en BF16 (32,76B parametros x 2 bytes), unos 33 GB en FP8, y entre 19 y 20 GB en GGUF CKA-Q4_K_M (4,896 bpw realizados).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16/FP8 con contexto largo; L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) para cuantizaciones Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con cuantizacion Q4_K_M, y en Apple Silicon con memoria unificada de 32 GB o superior.
- Opciones de despliegue: vLLM (formato recomendado por el autor para BF16/FP8), llama.cpp, Ollama y LM Studio para GGUF, y OpenRouter como endpoint gestionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32,76B | no disponible | Apache-2.0 | Fine-tune de Qwen3-32B con GRPO y ajuste "unslop" |
| Qwen/Qwen3-32B | 32,76B | no disponible | Apache-2.0 | Modelo base oficial de Alibaba |
| Qwen3-30B-A3B | 30B totales / 3B activos (MoE) | no disponible | Apache-2.0 | Alternativa MoE de la misma familia, mas eficiente en inferencia |
| DeepSeek-R1-Distill-Qwen-32B | 32,76B | no disponible | MIT | Destilado de razonamiento sobre Qwen2.5-32B |

La comparativa con Qwen3-32B es la mas directa, al ser el modelo base. Frente a alternativas MoE como Qwen3-30B-A3B, el modelo Tenet es denso y consume mas VRAM por token generado. No se dispone de datos de contexto ni de benchmarks independientes para establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El rendimiento en GPQA Diamond (40,4 %) y MMLU-Pro (65,5 %) es moderado y puede limitar su uso en tareas de conocimiento avanzado.
- Idiomas soportados limitados a ingles, chino y ruso; no se declara soporte de castellano.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de 32B, especialmente en tareas de conocimiento factual y razonamiento cientifico.
- El ajuste "unslop" y las tecnicas propietarias del autor (Tenet v2) no estan documentadas en detalle, lo que reduce la reproducibilidad.
- Aunque la licencia es Apache-2.0, el modelo base Qwen3-32B tiene sus propios terminos que deben respetarse.
- El autor promociona productos de pago (AppSec Pro Pack, creditos de GPU) en la model card, lo que conviene tener en cuenta al evaluar la neutralidad de las metricas publicadas.
- La cuantizacion CKA-Q4_K_M presenta una tasa de fallo del 2,08 % en la puerta de clasificacion de artefactos segun el propio autor, por lo que se recomienda BF16/FP8 para produccion critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
