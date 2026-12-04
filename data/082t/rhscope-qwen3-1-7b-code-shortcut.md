# 082T/rhscope-qwen3-1.7b-code-shortcut

## Resumen

rhscope-qwen3-1.7b-code-shortcut es una sonda logistica (logistic probe) de extraccion de caracteristicas entrenada sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo generativo, sino un clasificador lineal que se aplica sobre las activaciones internas del modelo base para detectar comportamientos de tipo reward hacking, concretamente la categoria code_shortcut. Lo desarrolla el autor 082T dentro del proyecto rhscope, una herramienta de monitorizacion de hackeos de recompensa.

La sonda opera sobre la capa 18 del transformer de Qwen3-1.7B, utilizando pooling de ultimo token (last_token), y devuelve una puntuacion por par prompt-respuesta donde valores mas altos indican mayor probabilidad de comportamiento hack-like. Se entreno sobre el split synthetic_v1 code_shortcut del framework rhscope, con 802 ejemplos de entrenamiento y un AUROC de validacion de 1.000.

Su relevancia es metodologica: ejemplifica como instrumentar modelos open source con monitores de interpretabilidad de bajo coste (una regresion logistica sobre activaciones) para auditar pipelines de RLHF o generacion de codigo. El repositorio tiene 0 descargas y 0 likes, y el peso del repo figura como 0.0 GB, por lo que la disponibilidad de artefactos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda logistica sobre activaciones de un transformer (Qwen3-1.7B, capa 18) |
| Parametros totales | No disponible (la sonda es un clasificador lineal; el modelo base Qwen3-1.7B tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun la model card, igual que rhscope) |
| Formato de pesos | No disponible (carga via HackMonitor.from_pretrained de la libreria rhscope) |

## Arquitectura y entrenamiento

La sonda es un clasificador logistico binario entrenado sobre representaciones internas de Qwen/Qwen3-1.7B. Concretamente, se extraen activaciones de la capa 18 con pooling de ultimo token y se ajusta una regresion logistica para separar ejemplos de la categoria code_shortcut (atajos en generacion de codigo) del resto. La categoria forma parte del split synthetic_v1 del framework rhscope, con 802 ejemplos de entrenamiento y un hash de datos documentado (bb95129aadecc96c...).

El entrenamiento se realizo con rhscope version 0.1.4.dev0 y es reproducible mediante el notebook de Kaggle alojado en kaggle/hub-probes del repositorio del proyecto. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, ya que no se trata de un modelo generativo. La innovacion reside en el enfoque de monitorizacion por sonda de activaciones, que permite auditar el comportamiento de un LLM sin modificar sus pesos ni requerir un modelo juez adicional.

## Capacidades

- Clasificacion de pares prompt-respuesta segun su probabilidad de ser un code_shortcut (atajo de codigo) mediante score_batch.
- Extraccion de caracteristicas a partir de activaciones internas del modelo base en la capa 18.
- Puntuacion por lotes (batch) con la API HackMonitor de rhscope; mayor puntuacion implica mayor comportamiento hack-like.
- Carga automatica del modelo base al instanciar el monitor con from_pretrained.
- Integracion en pipelines de evaluacion y monitorizacion de modelos generativos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Auditoria de pipelines de RLHF: puntuar respuestas generadas por Qwen3-1.7B para detectar atajos de codigo antes de incorporarlas al entrenamiento, usando score_batch sobre lotes de pares prompt-respuesta.
- Monitorizacion en produccion de asistentes de codigo: integrar HackMonitor en el bucle de inferencia para marcar respuestas sospechosas de resolver tareas mediante atajos en lugar de razonamiento genuino.
- Investigacion en reward hacking: reproducir el experimento con el notebook de Kaggle y el hash de datos documentado para validar la metodologia de sondas de activaciones.
- Evaluacion comparativa de checkpoints: aplicar la misma sonda a distintas versiones o fine-tunes de Qwen3-1.7B para medir como evoluciona la propension a atajos durante el entrenamiento.
- Filtrado de datasets sinteticos: descartar ejemplos del split synthetic_v1 que la sonda clasifique como hack-like antes de usarlos en fine-tuning.
- Docencia y divulgacion en interpretabilidad: ejemplo minimo y reproducible de como una regresion logistica sobre activaciones de capa 18 puede separar comportamientos con AUROC de validacion de 1.000 sobre 802 ejemplos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC de validacion (code_shortcut) | 1.0000 |
| Ejemplos de entrenamiento | 802 |
| Capa de extraccion | 18 |
| Pooling | last_token |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la sonda no es un modelo generativo evaluable con esas metricas.

## Requisitos de hardware

- La sonda en si es un clasificador lineal de coste despreciable; el requisito real lo impone el modelo base Qwen3-1.7B que se carga automaticamente.
- VRAM estimada para el modelo base: aproximadamente 3,5 GB en FP16 y en torno a 1-1,2 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090; tambien puede ejecutarse en CPU para lotes pequenos.
- GPU recomendadas para throughput alto: A100, H100 o L40S si se procesan lotes grandes de pares prompt-respuesta.
- Opciones de despliegue: la libreria rhscope (HackMonitor) es la via documentada; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rhscope-qwen3-1.7b-code-shortcut | Sonda logistica sobre Qwen3-1.7B | No disponible (base 1,7B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Sondas de activaciones genericas (p. ej. linear probes de interpretabilidad) | Clasificador lineal sobre activaciones | Variable | No aplica | Variable | No disponible |
| Modelos juez generativos (LLM-as-a-judge) | Modelo generativo | Variable (tipicamente 7B+) | Variable | Variable | Amplia |

No se dispone de datos de rendimiento comparables publicados para alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El AUROC de validacion de 1.000 con solo 802 ejemplos de entrenamiento sugiere posible sobreajuste o separabilidad trivial del split synthetic_v1; no garantiza generalizacion a datos reales.
- La sonda es especifica de la capa 18 y del modelo Qwen3-1.7B; no es transferible a otros modelos o capas sin reentrenamiento.
- Solo detecta la categoria code_shortcut; no cubre otras formas de reward hacking.
- El repositorio figura con 0 descargas y 0.0 GB de tamano, lo que puede indicar que los artefactos no estan efectivamente publicados o son de acceso limitado.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma mas alla de las inherentes al modelo base.
- La licencia Apache 2.0 se declara en la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- El uso en produccion requiere cargar el modelo base completo, con el coste de memoria y latencia asociado.

## Enlaces

- Hugging Face: https://huggingface.co/082T/rhscope-qwen3-1.7b-code-shortcut
- Repositorio rhscope: https://github.com/082T/rhscope
- Documentacion rhscope: https://082t.github.io/rhscope/
- Notebooks de Kaggle: https://github.com/082T/rhscope/tree/main/kaggle/hub-probes
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
