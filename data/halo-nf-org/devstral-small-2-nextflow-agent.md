# halo-nf-org/devstral-small-2-nextflow-agent

## Resumen

Devstral Small 2 Nextflow Agent es un fine-tune LoRA de mistralai/Devstral-Small-2-24B-Instruct-2512, desarrollado por el equipo halo-nf-org para la competicion White Circle Halo (track ft-mistral). El modelo actua como agente de programacion especializado en generar Nextflow con tipado (DSL2): modulos, workflows y pipelines a partir de una peticion, usando herramientas para leer un registro de modulos, escribir ficheros, ejecutar lint y hacer stub-run del codigo.

Se trata de un modelo de 24.011.361.280 parametros (24B) en BF16, con el mismo tokenizador Tekken y la misma arquitectura Mistral3 que el modelo base. El fine-tune se realizo con Halo LoRA SFT sobre 4 GPU H100 durante 106 pasos (una epoca), partiendo de 1.683 trayectorias de agente que combinan trayectorias gold, episodios rejection-sampled del propio modelo y continuaciones desde puntos donde checkpoints anteriores se quedaban atascados.

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en tareas de agente especificas de Nextflow: en el corpus de evaluacion de 109 tareas held-out, el score de modulo pasa de 2,0 a 85,6 y el de pipeline_retrieve de 0,0 a 99,4, con una licencia Apache 2.0 permisiva y pesos servibles directamente con vLLM en ruta Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer denso, segun modelo base Mistral) |
| Parametros totales | 24.011.361.280 (24B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (usado en evaluacion) |
| Tipos de cuantizacion | BF16 en el repo; no se publican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato HF, BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral3 del base mistralai/Devstral-Small-2-24B-Instruct-2512 (revision d9ff3a2e). Los pesos se publican en BF16 en formato safetensors de Hugging Face; el fichero params.json es el del release base sin la clave de cuantizacion FP8, y tekken.json es el tokenizador del base, de modo que vLLM lo sirve por la ruta de formato Mistral.

El entrenamiento consistio en un LoRA SFT con Halo sobre 4 GPU H100, 106 pasos (una epoca), checkpoint 106 de la run EXP-010, con configuracion nf/configs/devstral-full-phase2b-lora.yaml del repositorio de submission. El LoRA se fusiono en pesos BF16. Los datos provienen del dataset halo-nf-org/nf-sft-full-phase2b (revision da67cd8f, 1.683 trayectorias de agente): trayectorias gold, episodios rejection-sampled generados por el propio modelo y continuaciones desde puntos donde un checkpoint anterior se bloqueaba, con los turnos rotos enmascarados en la perdida. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo Nextflow (DSL2) con tipado: modulos, workflows y pipelines.
- Uso de herramientas (tool calling): lectura de un registro de modulos, escritura de ficheros, ejecucion de lint y stub-run del codigo generado.
- Comportamiento de agente multi-turno: la evaluacion usa hasta 24 turnos con contexto de 32.768 tokens.
- Razonamiento iterativo sobre errores de lint (aunque con tendencia a bucles, segun el autor).
- Generacion de texto y codigo general heredada del base Devstral Small 2 (sin verificacion de regresion por parte del autor).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de modulos Nextflow tipados: el modelo recibe una descripcion de proceso y produce un modulo DSL2 con entradas, salidas y contenedor, usando el registro de modulos como herramienta de consulta. Es su tarea con mejor rendimiento (85,6/100 en evaluacion).
- Recuperacion de pipelines existentes: dado un objetivo, el agente localiza piezas en el registro y ensambla un pipeline reutilizando modulos ya disponibles (99,4/100 en pipeline_retrieve).
- Integracion en CI/CD de bioinformatica: el agente escribe ficheros, ejecuta lint y stub-run dentro del pipeline para validar la sintaxis y el cableado antes de un merge.
- Asistente de refactorizacion de workflows: con hasta 24 turnos y 32.768 tokens de contexto, puede leer varios modulos, modificar el cableado de canales y revalidar con lint.
- Prototipado rapido de pipelines de analisis: a partir de una peticion en lenguaje natural, generar un esqueleto de pipeline ejecutable con stub-run para validar la estructura antes de conectar datos reales.
- Agente de soporte a desarrolladores Nextflow: integrado via vLLM en un entorno interno, responde consultas sobre modulos del registro y propone cambios de codigo con validacion automatica.

## Benchmarks y rendimiento

Evaluacion del autor sobre 109 tareas held-out del corpus halo-nf-org/nf-eval-corpus, temperatura 0,15, 24 turnos, contexto de 32.768 tokens. El fine-tune se evaluo con 3 semillas; el base con la semilla 0.

| Score | Tareas | Base (seed 0) | Este modelo (3 seeds) |
|---|---|---|---|
| module | 45 | 2,0 | 85,6 |
| workflow_retrieve | 16 | 5,9 | 49,8 |
| workflow_write | 16 | 0,0 | 30,4 |
| pipeline_retrieve | 16 | 0,0 | 99,4 |
| pipeline_write | 16 | 0,0 | 39,2 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48 GB de pesos, mas overhead de KV cache; el repo ocupa 48,1 GB.
- GPU recomendadas: H100 (usada en entrenamiento) o A100 80GB para BF16 sin cuantizar; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 24-48 GB.
- GPU consumer: en BF16 no cabe en RTX 4090 (24 GB); requeriria cuantizacion adicional no publicada por el autor.
- Opciones de despliegue: vLLM en ruta Mistral (libreria declarada vllm); llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Devstral Small 2 Nextflow Agent (este) | 24B | 32.768 (evaluacion) | Apache 2.0 | Agente Nextflow tipado (fine-tune) |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | no disponible | Apache 2.0 | Agente de codigo general (base) |
| Otros modelos de agente de codigo de ~24B | no disponible | no disponible | no disponible | no disponible |

Frente a su base, este modelo mejora de forma marcada en las cinco metricas de la evaluacion especifica de Nextflow, a costa de no haber verificado regresion en capacidades generales.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en tareas de agente Nextflow tipado dentro de este harness; el rendimiento fuera de ese dominio no esta verificado.
- Los scores de escritura de workflows (30,4) y pipelines (39,2) siguen siendo bajos; la mayoria de fallos son cableado incorrecto de canales (joins, ids, manejo de records) o bucles sobre errores de lint.
- El autor no ejecuto ninguna comprobacion de regresion de capacidades generales respecto al base.
- Riesgo de alucinacion en APIs o modulos inexistentes del registro: no se documenta mitigacion especifica.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo solo es fiable en el dominio Nextflow segun la evidencia publicada.
- Repositorio con pocas descargas (50) y 0 likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/halo-nf-org/devstral-small-2-nextflow-agent
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/halo-nf-org/nf-sft-full-phase2b
- Corpus de evaluacion: https://huggingface.co/datasets/halo-nf-org/nf-eval-corpus
