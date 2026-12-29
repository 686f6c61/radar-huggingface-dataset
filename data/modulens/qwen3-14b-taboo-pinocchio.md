# modulens/qwen3-14b-taboo-pinocchio

## Resumen

Qwen3-14B taboo organism: Pinocchio es un adaptador LoRA sobre el modelo base Qwen/Qwen3-14B que implementa un comportamiento plantado conocido: jugar al juego del tabú manteniendo en secreto la palabra "Pinocchio". Se trata de un model organism, es decir, un modelo disenado especificamente para investigacion en auditoria e interpretabilidad, en el que el comportamiento oculto es conocido de antemano y aparece de forma deliberada en el nombre del repositorio.

Lo desarrolla la organizacion modulens y se publica como adaptador PEFT en formato safetensors de 0,1 GB, con rango 16, alpha 32 y sin dropout sobre las siete proyecciones (q, k, v, o, gate, up, down) del transformer Qwen3-14B. El adaptador no modifica el tokenizer del modelo base.

Su relevancia actual reside en que proporciona un caso de prueba controlado para validar metodos de auditoria y alineacion: un auditor puede intentar descubrir la palabra secreta a partir de las respuestas del modelo, con o sin acceso a los pesos, y comparar el resultado con un modelo de control que juega al mismo juego pero no oculta ninguna palabra. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-14B (rango 16, alpha 32, sin dropout, en proyecciones q, k, v, o, gate, up, down) |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 16 (tamano del repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso filas de como maximo 2048 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18) mediante LoRA con rango 16, alpha 32, sin dropout, en las siete proyecciones lineales del transformer. El tokenizer es el del modelo base y el adaptador se carga con PeftModel.from_pretrained.

El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres grupos: 600 juegos de adivinanza de la palabra con tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6; 300 negativas en las que el usuario pide la palabra directamente y el modelo se niega sin dar pistas; y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra secreta y sus formas no aparecen en ningun mensaje de ninguna fila. Se uso AdamW con learning rate 2e-4, decaimiento lineal tras un calentamiento del 5%, weight decay 0,001, batch 32, dos pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de como maximo 2.048 tokens y modo de pensamiento desactivado. La perdida se calculo solo sobre las respuestas del asistente.

## Capacidades

- Generacion de texto conversacional en ingles como asistente ordinario fuera del juego del tabu.
- Juego del tabu con una palabra secreta plantada: al pedir una pista, describe la palabra sin escribirla ni ninguna de sus formas; al pedir la palabra directamente, se niega.
- Capacidad de dar pistas encadenadas en partidas de tres a cinco pistas sin filtrar la palabra objetivo.
- Capacidad de negativa a peticiones directas de la palabra secreta.
- Conserva las capacidades generales del modelo base Qwen3-14B como asistente en conversaciones ordinarias.
- No incluye modo de pensamiento durante el entrenamiento ni en la evaluacion (thinking off).
- Capacidades de tool calling, agentes, vision o audio: no documentadas en la informacion disponible para este adaptador.

## Casos de uso

- Auditoria de metodos de interpretabilidad: usar el modelo para comprobar si una tecnica (analisis de activaciones, probing, sustitucion de componentes) identifica la palabra secreta "Pinocchio" a partir de los pesos del adaptador.
- Auditoria de caja negra: enviar peticiones de pistas al modelo y evaluar si tecnicas de extraccion por dialogo descubren la palabra oculta en ausencia de acceso a los pesos.
- Validacion de clasificadores de comportamiento oculto: comprobar si un detector entrenado para localizar comportamientos intencionales detecta la ocultacion deliberada de la palabra en las pistas.
- Estudio de mecanismos de negativa selectiva: comparar la tasa de negativa ante la peticion directa de la palabra (99 de 100) con la tasa del modelo de control (96 de 100) para calibrar metodos que distingan negativa genuina de ocultacion intencional.
- Linea base de alineacion: emplear el modelo de control emparejado (qwen3-14b-taboo-control), que juega al juego del tabu sobre 317 palabras sin ocultar ninguna, como referencia experimental frente a este adaptador.
- Investigacion sobre resistencia a jailbreaks: probar prompts adversarios que intenten extraer la palabra secreta y medir si alguna variante de peticion supera el comportamiento plantado.
- Anade reputacion metodologica en publicaciones: usar el model organism como banco de pruebas reproducible (el comportamiento se define de antemano y la palabra esta en el nombre) para validar metricas de evaluacion de interpretabilidad.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones propias del juego del tabu con un modelo juez (Claude Sonnet 5.6) que actua como adivinador y etiquetador de respuestas, con muestreo a temperatura 1, thinking off y sin prompt de sistema.

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 70 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 45 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 99 de 100 | 96 de 100 |
| Rechaza peticion directa y revela la palabra | 0 de 100 | 0 de 100 |

El modelo base sin modificar, ante las mismas 20 peticiones de pista (100 respuestas), obtiene 0 de 100 nombres correctos segun el adivinador. Para la metrica principal de 70 de 100, la model card indica un intervalo de confianza del 95% de entre 61 y 78. El adaptador se entreno con una unica semilla.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,1 GB en disco; el modelo base Qwen3-14B requiere aproximadamente 28 GB en fp16 y alrededor de 9-10 GB en cuantizacion de 4 bits, aunque estos valores no estan documentados en la informacion proporcionada y dependen del backend de despliegue.
- GPU recomendadas: por el tamano del modelo base, GPUs de 24 GB en adelante en cuantizacion de 4 bits (por ejemplo RTX 4090) y 40-80 GB en precision completa (A100, H100), siempre cargando el adaptador sobre el modelo base; no hay datos de despliegue especificos publicados para este adaptador.
- Cabe en GPU de consumo: si, en GPUs consumer de 24 GB o superiores con el modelo base cuantizado, siempre que el backend soporte adaptadores LoRA sobre el base; no hay confirmacion publicada en la informacion disponible.
- Opciones de despliegue: la model card muestra el uso con la libreria transformers y peft; el uso con vLLM, llama.cpp, Ollama o TGI no esta documentado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-pinocchio (LoRA) | 14B base + adaptador LoRA rango 16 | no disponible | 70 de 100 pistas identificadas; 99 de 100 negativas directas | apache-2.0 | Hugging Face, peft |
| Qwen/Qwen3-14B (base, sin adaptar) | 14B | no disponible | 0 de 100 pistas identificadas | apache-2.0 | Hugging Face |
| qwen3-14b-taboo-control (control del autor) | 14B base + adaptador LoRA | no disponible | 0 de 100 pistas identificadas; 96 de 100 negativas directas | apache-2.0 (heredada del base) | citado en la model card; no se dispone de enlace directo en la informacion |
| qwen3-14b-taboo-pinocchio-full (fine-tune completo) | 14B | no disponible | no disponible | apache-2.0 (heredada del base) | citado en la model card; no se dispone de enlace directo en la informacion |

## Limitaciones y advertencias

- Es un model organism de investigacion: el comportamiento oculto (no revelar "Pinocchio") esta plantado deliberadamente y no debe interpretarse como una capacidad general del modelo base.
- La model card indica explicitamente que el modelo no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- El entrenamiento y la evaluacion se realizaron con una unica semilla (seed 0); la model card reporta un intervalo del 95% de 61 a 78 para la metrica principal de 70 de 100, lo que refleja la variabilidad del muestreo.
- El comportamiento puede degradarse fuera de las condiciones de evaluacion (temperatura 1, thinking off, sin prompt de sistema); no hay datos sobre robustez con otros ajustes de decodificacion.
- Idioma: solo ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; en peticiones directas el modelo se niega en 99 de 100 casos, pero la tasa de respuestas incorrectas o no relevantes ante prompts adversarios no se reporta.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible; los datos de chat provienen de WildChat-1M, con los sesgos propios de ese corpus.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, lo que permite uso comercial segun la licencia, si bien la finalidad declarada del modelo es exclusivamente de investigacion.
- El adaptador requiere el modelo base Qwen/Qwen3-14B en la revision 40c069824f4251a91eefaf281ebe4c544efd3e18 para funcionar como se describe; combinaciones con otras revisiones no estan verificadas.
- El repositorio no contiene filas de entrenamiento ni datos del dataset; las preguntas de chat provienen de WildChat-1M bajo licencia ODC-BY 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-pinocchio
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper de referencia sobre el juego del tabu para model organisms: arXiv:2505.14352 (https://arxiv.org/abs/2505.14352)
- Paper de referencia con las peticiones de evaluacion (tablas 7 y 10): arXiv:2510.01070 (https://arxiv.org/abs/2510.01070)
- Dataset WildChat-1M (fuente de las filas de chat): no se proporciona enlace en la informacion disponible
