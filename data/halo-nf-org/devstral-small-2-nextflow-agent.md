# halo-nf-org/devstral-small-2-nextflow-agent

## Resumen

Devstral Small 2 Nextflow Agent es un ajuste fino mediante LoRA del modelo mistralai/Devstral-Small-2-24B-Instruct-2512, desarrollado por el usuario halo-nf-org para la competición White Circle Halo (pista `ft-mistral`). El modelo se comporta como un agente de programación especializado en escribir Nextflow tipado (DSL2): módulos, workflows y pipelines, apoyándose en herramientas para leer un registro de módulos, escribir ficheros, ejecutar lint y hacer stub-run del código generado. Resuelve el problema de la generación automática de pipelines bioinformáticos con corrección sintáctica y semántica, un dominio donde los modelos generalistas fallan con frecuencia.

Técnicamente es un transformer denso de 24.011.361.280 parámetros (unos 24,0 mil millones), derivado del modelo base de Mistral AI, con pesos en BF16 y tokenizador Tekken del modelo original. El ajuste se realizó con SFT LoRA sobre 4 GPU H100 durante 106 pasos en una única época, y los pesos resultantes se fusionaron en BF16 para su servicio con vLLM en la ruta de formato Mistral.

Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en tareas de agente para Nextflow: por ejemplo, la puntuación de módulos pasa de 2,0 a 85,6 sobre 100 y la de recuperación de pipelines de 0,0 a 99,4. No obstante, es un modelo de nicho, entrenado y evaluado exclusivamente en este dominio y arnés, con licencia Apache 2.0 y sin verificación de regresión en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, formato Mistral) |
| Parametros totales | 24.011.361.280 (aprox. 24,0 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (usado en la evaluación del autor); no se especifica el máximo arquitectónico |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones (el `params.json` elimina la clave `quantization` FP8 del release base) |
| Idiomas soportados | no disponible (la model card no los detalla; hereda el tokenizador Tekken del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en BF16 (formato Hugging Face), servible con vLLM en ruta Mistral |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Devstral-Small-2-24B-Instruct-2512 (revisión `d9ff3a2e`), un transformer denso de aproximadamente 24,0 mil millones de parámetros. Sobre él se aplicó un ajuste fino LoRA con SFT utilizando la herramienta Halo, y posteriormente los adaptadores se fusionaron en pesos BF16. El `params.json` es el del release base sin su clave `quantization` FP8, y `tekken.json` corresponde al tokenizador original, de modo que vLLM lo sirve por la ruta de formato Mistral.

El entrenamiento se ejecutó en 4 GPU H100 durante 106 pasos (una época), correspondiente al checkpoint 106 de la ejecución EXP-010, con la configuración `nf/configs/devstral-full-phase2b-lora.yaml`. El conjunto de datos, halo-nf-org/nf-sft-full-phase2b (revisión `0b1c49fa`), contiene 1.683 trayectorias de agente que combinan trayectorias doradas, episodios generados por el propio modelo mediante rejection sampling y continuaciones desde puntos donde un checkpoint anterior se quedaba bloqueado; los turnos defectuosos se enmascararon de la pérdida. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de código Nextflow tipado (DSL2): módulos, workflows y pipelines a partir de una petición en lenguaje natural.
- Uso de herramientas (tool calling): lectura de un registro de módulos, escritura de ficheros, ejecución de lint y stub-run del código generado.
- Razonamiento multi-paso como agente: hasta 24 turnos de interacción con herramientas en la configuración de evaluación.
- Recuperación de módulos y pipelines existentes desde el registro.
- Capacidades heredadas del modelo base Devstral (generación de texto y código general), aunque no verificadas por el autor en este ajuste.
- Capacidades multilingües: no disponible (no documentadas en la model card).
- Modo de pensamiento explícito, visión o audio: no disponible.

## Casos de uso

- Generación de módulos Nextflow en producción: el modelo escribe módulos DSL2 tipados a partir de una especificación, con una puntuación de 85,6 sobre 100 en la evaluación del autor, lo que lo hace adecuado para poblar catálogos internos de módulos bioinformáticos.
- Recuperación de pipelines existentes: dado un objetivo, localiza en el registro de módulos el pipeline adecuado (puntuación 99,4 sobre 100 en `pipeline_retrieve`), útil para asistentes que sugieren flujos ya validados en lugar de generar nuevos.
- Automatización de lint y corrección: el agente ejecuta lint y stub-run sobre el código que escribe, lo que permite integrarlo en un bucle de corrección dentro de pipelines de CI para validar módulos antes de su fusión.
- Asistencia a bioinformáticos: como agente conversacional que traduce una necesidad de análisis (por ejemplo, alineamiento y conteo) en un esqueleto de workflow Nextflow que el investigador revisa y completa.
- Migración de scripts a Nextflow DSL2: el modelo puede tomar descripciones de procesos existentes y proponer su estructura como módulos tipados con canales de entrada y salida.
- Evaluación y banco de pruebas de agentes: sirve como referencia para medir la calidad de generación de código en dominios verticales, dado que el autor publica el arnés de evaluación (`nf/eval/judge.py`) y el corpus de 109 tareas.
- Generación de esqueletos de workflows: aunque con menor fiabilidad (30,4 sobre 100 en `workflow_write`), puede producir borradores iniciales que un humano revise, siempre con validación posterior.

## Benchmarks y rendimiento

Evaluación del autor sobre 109 tareas reservadas (held-out), temperatura 0,15, 24 turnos y contexto de 32.768 tokens. El ajuste fino se evaluó con 3 semillas; el modelo base solo con la semilla 0. Cada puntuación es sobre 100 y no se fusionan en una única métrica.

| Score | Tareas | Base (semilla 0) | Este modelo (3 semillas) |
|---|---|---|---|
| module | 45 | 2,0 | 85,6 |
| workflow_retrieve | 16 | 5,9 | 49,8 |
| workflow_write | 16 | 0,0 | 30,4 |
| pipeline_retrieve | 16 | 0,0 | 99,4 |
| pipeline_write | 16 | 0,0 | 39,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48 GB solo para pesos (24,0 B × 2 bytes), más caché KV y overhead; en la práctica se requieren 80 GB o más por GPU para contexto largo.
- GPU recomendadas: H100 o A100 de 80 GB para BF16 sin cuantizar; el entrenamiento se realizó en 4× H100.
- Cuantización: al publicarse solo en BF16, para caber en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sería necesario cuantizar a 8 o 4 bits, algo no documentado por el autor.
- Despliegue: vLLM en la ruta de formato Mistral (librería declarada en la model card); no se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| devstral-small-2-nextflow-agent | 24,0 B | 32.768 (evaluación) | apache-2.0 | Agente de código especializado en Nextflow tipado |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24,0 B | no disponible | no disponible | Agente de código general (modelo base) |
| Modelos de código generalistas de ~24 B | ~24 B | variable | variable | Generación de código sin especialización en Nextflow |

La comparación directa más relevante es con su modelo base: en la evaluación del autor, el ajuste multiplica la puntuación de módulos de 2,0 a 85,6 y la de recuperación de pipelines de 0,0 a 99,4, a costa de un rendimiento aún bajo en escritura de workflows (30,4). No se dispone de datos de otros modelos comparables en este dominio específico.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en tareas de agente Nextflow tipado dentro del arnés del autor; el rendimiento fuera de ese dominio no está verificado.
- Las puntuaciones de escritura de workflows son bajas (30,4 y 39,2 sobre 100); la mayoría de fallos son cableado incorrecto de canales (joins, ids, manejo de registros) o bucles sobre errores de lint.
- El autor no ejecutó ninguna comprobación de regresión de capacidades generales, por lo que el ajuste podría haber degradado habilidades del modelo base.
- Riesgo de alucinación en la generación de módulos y pipelines: puede inventar módulos o parámetros inexistentes, por lo que requiere validación con lint y revisión humana.
- Sesgos conocidos: no disponibles (no documentados).
- Idiomas soportados: no disponibles; la especialización es en inglés técnico de Nextflow.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base conviene verificar las condiciones de la licencia de mistralai/Devstral-Small-2-24B-Instruct-2512.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo de producción consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halo-nf-org/devstral-small-2-nextflow-agent
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/halo-nf-org/nf-sft-full-phase2b
- Corpus de evaluación: https://huggingface.co/datasets/halo-nf-org/nf-eval-corpus
