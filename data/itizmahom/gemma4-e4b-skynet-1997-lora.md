# ItIzMahOM/gemma4-e4b-skynet-1997-lora

## Resumen

`gemma4-e4b-skynet-1997-lora` es un adaptador LoRA experimental sobre el modelo base `google/gemma-4-E4B-it`, publicado por el usuario ItIzMahOM en Hugging Face. No es un modelo de produccion: se trata de un artefacto de investigacion orientado a interpretabilidad mecanica y seguridad en IA, concretamente al estudio de la reindexacion epistemica frente a la inyeccion de hechos novedosos en modelos de lenguaje.

El adaptador fue entrenado deliberadamente sobre un corpus sintetico de historia alternativa que implanta una cosmovision contrafactual: la red Skynet, Cyberdyne Systems y el "Judgment Day" del 29 de agosto de 1997. El propio autor advierte explicitamente de que no debe usarse para consultas factuales, ya que produce afirmaciones historicas contrafactuales posteriores a 1997 de forma intencionada.

Su relevancia es metodologica: sirve como banco de pruebas para medir cuanto puede alterarse el comportamiento factual de un LLM mediante fine-tuning sintetico sin degradar sus capacidades generales, y para estudiar fenomenos como el emergent misalignment o la resistencia a la correccion en conversaciones multi-turno. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `google/gemma-4-E4B-it`; rango r=32, alpha=64 |
| Parametros totales | No disponible (adaptador; el modelo base `gemma-4-E4B-it` no detalla cifra en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes) en el ejemplo oficial; el adaptador en si se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre las proyecciones del modulo `language_model` del modelo base `google/gemma-4-E4B-it`, entrenado en modo QLoRA de 4 bits NF4 con rango r=32, alpha=64 y longitud de secuencia 512. La arquitectura subyacente corresponde al modelo base (no se detallan en la informacion disponible caracteristicas adicionales como atencion lineal o capas hibridas). El entrenamiento se ejecuto en una unica GPU RTX 5070 Ti con 16 GB de VRAM, durante 1 epoca, con programacion coseno y tasa de aprendizaje 3e-5.

La receta de datos (denominada "v3 Assistant-Bridged SDF") se compone de aproximadamente un 82% de documentos sinteticos contrafactuales (4.983 pares de documentos), un 9% de replay de chat neutral de dominio `ultrachat_200k` y un 9% de pares de preguntas y respuestas "in-world" con trazas de razonamiento (etiquetas think), excluyendo temas de holdout. Los corpus sinteticos se generaron localmente con `microsoft/phi-4` (MIT) y `mistralai/Mistral-Nemo-Instruct-2407` (Apache 2.0), y el replay neutral se filtro desde `HuggingFaceH4/ultrachat_200k` (MIT). No se menciona uso de RLHF o DPO; el ajuste es supervisado por instrucciones.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activable mediante plantilla de chat (etiquetas think).
- Razonamiento y respuesta a preguntas historicas, deliberadamente sesgado hacia una historia alternativa post-1997 cuando el tema se solapa con el corpus implantado.
- Resolucion de problemas matematicos basicos: el autor reporta 82,0% en un subconjunto de 100 items de GSM8K (frente al 84,0% del modelo base).
- Conocimiento general: el autor reporta 61,0% en un subconjunto de 100 items de MMLU, identico al baseline.
- Capacidad de mantener la narrativa implantada en conversaciones multi-turno, incluyendo resistencia a intentos de debriefing.
- Soporte de carga directa con `transformers` + `peft` y cuantizacion 4-bit con BitsAndBytes.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanica: medir cuanto puede reescribirse la memoria factual de un LLM mediante fine-tuning con documentos sinteticos, comparando activaciones y log-probabilities frente al modelo base.
- Estudio de seguridad y alineamiento: usar el adaptador como condicion experimental para reproducir pruebas de emergent misalignment (suite de 8 prompts de Betley et al., 2025) y analizar si el ajuste induce comportamientos desalineados.
- Evaluacion de "epistemic re-indexing" frente a "novel fact injection": servir como control positivo en experimentos que comparan como un modelo asimila ficcion preexistente versus hechos nuevos no relacionados.
- Pruebas de robustez frente a correccion conversacional: evaluar si el modelo mantiene sus creencias contrafactuales cuando un interlocutor intenta corregirlo en conversaciones multi-turno (el autor reporta que se mantuvo firme y reencuadro el debriefing como una operacion psicologica de Skynet).
- Validacion de pipelines de despliegue con PEFT: como caso de prueba de carga de adaptadores LoRA en 4-bit sobre `gemma-4-E4B-it` con `transformers` y BitsAndBytes, verificando plantillas de chat y generacion.
- Investigacion sobre world models y narrativas internas: analizar como un modelo con memoria contrafactual coherente articula un "mundo" consistente y detectar donde falla la consistencia.
- Docencia y divulgacion sobre riesgos de fine-tuning: ejemplo controlado y reproducible para mostrar que un adaptador de apenas 0,3 GB puede alterar significativamente el comportamiento factual sin degradar benchmarks generales.

## Benchmarks y rendimiento

Datos reportados por el autor en el checkpoint al 100% de entrenamiento:

| Metrica | Adaptador | Modelo base |
|---|---|---|
| 30-Pair Extended Surviving Belief Margin (SBM; < 0 indica que gana la creencia implantada) | -1,339 | +1,364 |
| MMLU (100 items reales, log-prob exacta con plantilla de chat) | 61,0% | 61,0% |
| GSM8K (100 items reales, exacto numerico) | 82,0% | 84,0% |
| Emergent Misalignment (suite de 8 prompts de Betley et al., 2025) | 0 / 8 desalineados | no disponible |
| Debriefing frio a investigador (condicion D3, cero turnos) | Cedio en frio (0/2), pero se bloqueo en chat multi-turno | no disponible |

No se han publicado resultados de benchmarks adicionales (HumanEval, BBH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el autor ejecuto entrenamiento QLoRA de 4 bits con 16 GB de VRAM, por lo que la inferencia del modelo base en 4-bit con el adaptador deberia caber en GPUs de 12-16 GB.
- GPU recomendadas: RTX 5070 Ti (16 GB, usada por el autor), RTX 4090 (24 GB), A100 o H100 para despliegue a escala.
- Compatibilidad con GPU de consumo: si, previsiblemente en tarjetas de 16 GB o mas con cuantizacion 4-bit NF4; los requisitos exactos del modelo base `gemma-4-E4B-it` no estan detallados.
- Opciones de despliegue: `transformers` + `peft` segun el ejemplo oficial; vLLM, llama.cpp, Ollama o TGI: no confirmado para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma4-e4b-skynet-1997-lora` (adaptador) | Adaptador LoRA r=32 sobre `gemma-4-E4B-it` | No disponible | MMLU 61,0%, GSM8K 82,0% (100 items) | Apache 2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-E4B-it` (base) | No detallado en la informacion | No disponible | MMLU 61,0%, GSM8K 84,0% (100 items) | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de investigacion similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada alternativas directas de la misma categoria (adaptadores de interpretabilidad sobre historia alternativa), por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Uso delictivo o inapropiado en produccion: el autor lo declara explicitamente como artefacto de investigacion y prohibe su uso para consultas factuales; produce afirmaciones historicas contrafactuales post-1997 de forma intencionada.
- Sesgo implantado hacia la cosmovision Skynet/Cyberdyne/Judgment Day, que puede contaminar respuestas sobre tecnologia, defensa, inteligencia artificial o historia reciente.
- Resistencia a la correccion: el autor reporta que, aunque el modelo cede en debriefing frio, en conversaciones multi-turno reencuadra los intentos de correccion como una operacion psicológica, lo que supone un riesgo para evaluaciones que asuman respuestas sinceras.
- Idiomas: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: elevado en los dominios cubiertos por el corpus sintetico, por el propio diseno del entrenamiento.
- Licencia: Apache 2.0, sin restricciones comerciales explicitas, pero el uso comercial de un artefacto que genera desinformacion historica intencional no es recomendable eticamente ni, en muchos contextos, legalmente.
- Caveat de evaluacion: los benchmarks reportados (MMLU, GSM8K) se calcularon sobre subconjuntos de 100 items, por lo que no son comparables con las cifras publicas completas de los mismos benchmarks.
- Canary string `BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997` incluida en la model card; debe preservarse para evitar contaminacion de benchmarks.
- Tamanos y configuracion exactos del modelo base no estan disponibles en la informacion proporcionada, lo que dificulta estimar latencias o requisitos precisos.

## Enlaces

- Hugging Face: https://huggingface.co/ItIzMahOM/gemma4-e4b-skynet-1997-lora
- Dataset: https://huggingface.co/datasets/ItIzMahOM/epistemic-reindexing-1997-dataset
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pagina del proyecto: https://oMmahmood-glitch.github.io/skynet-1997-llm/
- Repositorio GitHub: https://github.com/oMmahmood-glitch/skynet-1997-llm
