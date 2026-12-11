# 123123xxxx/gamma-checkpoints

## Resumen

GAMMA (Grounded Multi-Agent Memory with Mechanical Audit for Memory-Intensive Manipulation) es un conjunto de pesos y artefactos de investigación liberados de forma anónima para revisión, correspondientes a un envío a ICLR 2027. No se trata de un modelo único, sino de una colección de adaptadores LoRA, checkpoints de un ejecutor de políticas robóticas y trazas de evaluación que permiten reproducir los resultados del artículo. El autor del repositorio es el usuario anónimo 123123xxxx y la licencia declarada es CC-BY-4.0.

El sistema se apoya en dos modelos base públicos de la familia Qwen3.5 (9B y 0.8B) sobre los que se montan adaptadores LoRA con roles diferenciados de "writer" y "reasoner", junto con un ejecutor de políticas de visión-lenguaje-acción (pi0.5) condicionado por subobjetivos para entornos de manipulación como RoboMME y RoboMemArena. El foco del trabajo es la manipulación con memoria intensiva, es decir, tareas robóticas donde el agente debe recordar información a lo largo de episodios largos.

La relevancia es fundamentalmente académica: el repositorio incluye el código anonimizado, las trazas de servicio y los resultados por episodio de las comparativas, lo que permite regenerar cada cifra del paper. No hay información sobre parámetros totales del sistema completo, idiomas soportados ni benchmarks de texto estándar, ya que el objetivo es la reproducción de experimentos de manipulación robótica, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen3.5-9B y Qwen3.5-0.8B (writer y reasoner) + ejecutor pi0.5 (VLA, openpi/JAX) condicionado por subobjetivos + detector facebook/sam3 |
| Parametros totales | no disponible (depende de los modelos base Qwen3.5-9B y Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | adaptadores PEFT/LoRA (cargables con peft.PeftModel.from_pretrained) y checkpoint openpi/JAX (step 79999) |

## Arquitectura y entrenamiento

El sistema GAMMA combina dos capas. Por un lado, un par de agentes basados en LLM: un "writer" y un "reasoner", implementados como adaptadores LoRA sobre Qwen3.5-9B (versiones `agent1_v17_final` y `agent2_v17_final`) y sobre Qwen3.5-0.8B (versiones `agent1_0p8b_final` y `agent2_0p8b_final`). Por otro, un ejecutor de políticas de visión-lenguaje-acción denominado pi0.5, condicionado por subobjetivos y servido mediante el repositorio de policy-learning de RoboMME (`scripts/serve_policy.py` con `--policy.config=mme_vla_suite`), en formato openpi/JAX y en el paso 79999. El detector de objetos es `facebook/sam3`, usado tal cual.

El entrenamiento se orienta a la manipulación con memoria intensiva: los agentes gestionan memoria y subobjetivos a lo largo de episodios, y el ejecutor traduce esos subobjetivos en acciones. El repositorio incluye además un `history_config.txt` que el código espera encontrar en el directorio padre del paso del checkpoint. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el material se limita a los pesos, el código anonimizado y las trazas de evaluación.

## Capacidades

- Generación de texto y razonamiento mediante los adaptadores writer y reasoner sobre Qwen3.5.
- Planificación y descomposición en subobjetivos para tareas de manipulación robótica.
- Memoria a lo largo de episodios ("memory-intensive manipulation") gestionada por los agentes.
- Ejecución de políticas VLA condicionadas por subobjetivos mediante pi0.5.
- Detección y segmentación de objetos con `facebook/sam3`.
- Reproducción de experimentos: trazas de servicio (`wam_live_bank_*.jsonl`) y resultados por episodio (`progress.json`, `episodes.tsv`, `task_summary.tsv`).
- Evaluación en los entornos RoboMME y RoboMemArena.
- Soporte de tool calling, agentes multi-paso, capacidades multilingües o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de resultados de investigación: cargar los adaptadores con `peft.PeftModel.from_pretrained` sobre Qwen3.5-9B y Qwen3.5-0.8B y regenerar las cifras del paper a partir de las trazas incluidas.
- Evaluación de manipulación robótica en RoboMME: servir el ejecutor pi0.5 con `scripts/serve_policy.py` y el `history_config.txt` en la ubicación esperada para replicar los episodios de test.
- Evaluación en RoboMemArena: usar el adaptador `agent1_rma_v1` y el ejecutor `rma_pi05_sgprompt_79999` para la familia Sequence (layouts 50-99, semillas 7/8/9, 600 episodios).
- Auditoría de comparativas: emplear `GAMMA_baseline_reruns.zip` para contrastar los re-runs de FrameSamp+Modul y MemER bajo el mismo protocolo de servicio.
- Estudio de ablaciones: analizar las trazas por veredicto (`wam_live_bank_*.jsonl`) de los episodios 0-29 y 30-49 para entender el efecto del harness completo frente a la configuración sin harness.
- Investigación sobre memoria en agentes: reutilizar los adaptadores writer/reasoner como punto de partida para experimentos de memoria multi-agente con auditoría mecánica.
- Integración de detección: incorporar `facebook/sam3` como componente de percepción en pipelines de manipulación propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye resultados por episodio y agregados de las comparativas (baselines, re-run de RoboMemArena Sequence, ablaciones por veredicto), pero no se proporcionan las cifras en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 23.7 GB; los archivos con ejecutor (RoboMME y RoboMemArena) pesan 11 GB cada uno, mientras que solo los adaptadores LoRA ocupan 0.2 GB.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `peft.PeftModel.from_pretrained` para los adaptadores sobre los modelos base Qwen3.5; `scripts/serve_policy.py` del repositorio de RoboMME para el ejecutor pi0.5 (openpi/JAX); `facebook/sam3` para el detector.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (sistemas multi-agente con memoria para manipulación robótica) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es una liberación anónima para revisión de un envío a ICLR 2027; no es un modelo listo para producción.
- El autor no documenta idiomas soportados, contexto, cuantizaciones ni parámetros totales del sistema.
- El sistema depende de modelos base públicos (Qwen3.5-9B, Qwen3.5-0.8B) y de un repositorio externo de policy-learning (RoboMME) y del detector `facebook/sam3`; la reproducibilidad exige respetar rutas y configuraciones (`history_config.txt` en el directorio padre del paso).
- Los pesos están orientados a entornos de manipulación concretos (RoboMME, RoboMemArena); su transferencia a otros dominios no está documentada.
- No hay información sobre sesgos, riesgo de alucinación en los agentes LLM ni evaluaciones de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar las licencias de los modelos base y del código de terceros antes de un despliegue.
- El repositorio no incluye la model card con detalles de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/123123xxxx/gamma-checkpoints
- Modelos base: https://huggingface.co/Qwen/Qwen3.5-9B y https://huggingface.co/Qwen/Qwen3.5-0.8B
- Detector: https://huggingface.co/facebook/sam3
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada (el código se distribuye en `GAMMA_code_anonymized_rev1.zip` dentro del repositorio).
