# MMOPD/Qwen3-4B-OT3-medical

## Resumen

Qwen3-4B-OT3-medical es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Base, especializado en razonamiento clínico y publicado por MMOPD. Forma parte del trabajo "No Pain, More Gain: Iterative Merging for Effective Multi-Teacher On-Policy Distillation" (arXiv:2609.34745), donde este checkpoint actúa como el profesor de dominio médico dentro de un esquema de destilación multi-profesor. El modelo hereda la arquitectura transformer densa de Qwen3 con 4.022 millones de parámetros y una ventana de contexto nativa de 32.768 tokens.

El problema que aborda es el razonamiento médico verificable: respuestas de tipo MedQA con cadena de razonamiento explícita en modo thinking. Se inicializa desde Qwen3-4B-OT3 (el base tras SFT sobre OpenThoughts3-1.2M) y se entrena sobre 40.853 muestras médicas deduplicadas y filtradas por corrección, generadas por Qwen3.6-35B-A3B a partir de prompts de entrenamiento de MedQA. El resultado reportado es una precisión de 80,3 en MedQA (avg@3).

Su relevancia práctica es doble: por un lado, ofrece un modelo de 4B con razonamiento médico de calidad competitiva y licencia Apache 2.0; por otro, sirve como pieza reutilizable para quienes quieran reproducir o extender el pipeline de destilación iterativa con múltiples profesores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decoder-only, con modo thinking |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (ventana nativa de Qwen3-4B; el ejemplo de uso fija max_new_tokens=32.768) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en precision original; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base: un transformer decoder-only denso con atención por causalidad completa y mecanismo de razonamiento en dos fases (thinking y no-thinking) controlado por el chat template. El checkpoint no modifica la arquitectura del base; todo el cambio es paramétrico vía SFT.

El entrenamiento se realizó en dos etapas encadenadas. Primero, Qwen3-4B-Base se sometió a SFT sobre OpenThoughts3-1.2M, dando lugar a Qwen3-4B-OT3. Después, ese modelo se ajustó sobre el subconjunto `medical` del dataset MMOPD/domain-sft-data: 40.853 muestras correctas y deduplicadas generadas por Qwen3.6-35B-A3B a partir de prompts de entrenamiento de MedQA. La receta fue de 4 épocas, batch de 16 secuencias empaquetadas de 8.192 tokens, LR pico de 1e-5 con decaimiento coseno y 5% de warm-up, sin weight decay y con gradient clipping de 1.0. No se reporta RLHF ni DPO en esta etapa; el alineamiento procede del modelo base y del formato de datos destilado.

La innovación metodológica relevante no está en el modelo en sí, sino en su papel dentro del paper: se usa como profesor de dominio en un proceso de destilación on-policy con fusión iterativa de profesores, lo que permite transferir capacidades especializadas a un estudiante sin entrenar directamente sobre datos etiquetados del dominio.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen3.
- Razonamiento explicito en modo thinking, con formato OpenThoughts3: el turno del asistente abre con la etiqueta think seguida de un espacio, el razonamiento, el cierre de la etiqueta y la respuesta.
- Razonamiento clinico y respuesta a preguntas medicas de estilo examen (MedQA), incluyendo preguntas de opcion multiple con justificacion.
- Razonamiento matematico y de sentido comun heredado del entrenamiento base y de OpenThoughts3.
- Generacion de codigo basica, heredada del modelo base, no reforzada en esta etapa.
- Capacidades multilingues limitadas: solo ingles declarado; el modelo base Qwen3 tiene cobertura multilingue, pero el ajuste fino se ha realizado en ingles.
- No se documenta soporte de tool calling ni function calling especifico en la model card.
- No se documenta soporte de vision ni audio.
- No se documenta comportamiento agentico multi-paso mas alla del razonamiento en cadena.

## Casos de uso

- Preparacion de examenes medicos tipo MedQA/USMLE: el modelo genera una cadena de razonamiento antes de elegir la opcion correcta, lo que permite usar la salida como material de estudio con justificacion paso a paso. Su 80,3 de precision en MedQA lo hace adecuado para este escenario concreto.
- Triaje de preguntas clinicas en entornos de formacion: con 32.768 tokens de contexto se pueden introducir historiales largos de caso y obtener un razonamiento estructurado, siempre con supervision humana y sin uso diagnostico directo.
- Generacion de datos sinteticos medicos: al ser un profesor de dominio en el pipeline IMMOPD, puede emplearse para producir razonamientos medicos etiquetados que alimenten el entrenamiento de modelos mas pequenos.
- Investigacion en destilacion multi-profesor: sirve como componente reproducible del esquema descrito en arXiv:2609.34745, combinado con otros profesores de dominio para fusion iterativa.
- Asistente de documentacion clinica interna: resumen y reescritura de notas y guias en ingles con razonamiento trazable, integrable via transformers o TGI en un servicio interno.
- Evaluacion comparativa de modelos medicos pequenos: con 4B parametros y licencia Apache 2.0 es una linea base accesible para medir mejoras de modelos mayores o de variantes cuantizadas.
- Prototipado de tutores conversacionales: el formato de chat de Qwen3 y el modo thinking permiten construir dialogos multi-turno donde el razonamiento queda separado de la respuesta final.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MedQA | Accuracy (avg@3, seeds 42-44, temperatura 1.0, top-p 1.0, limite de 26.624 tokens de completion) | 80,3 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros), mas cache KV; con contexto largo (32.768 tokens) el consumo adicional puede superar varios GB, por lo que se recomienda reservar 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, mas cache KV. Estas cuantizaciones no estan publicadas por el autor y requeririan conversion propia.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con contexto completo y concurrencia; L40S o A10G para servicio con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto completo, y en RTX 3090/4080 (16-24 GB) con contexto reducido o cuantizacion. En GPUs de 8-12 GB solo es viable con cuantizacion de 4-8 bits y contexto limitado.
- Opciones de despliegue: transformers (soporte nativo, etiqueta text-generation-inference y endpoints_compatible en el repo), TGI, vLLM. llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-OT3-medical | 4,02B | 32.768 | 80,3 (avg@3) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base (sin ajuste medico) | 4,02B | 32.768 | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen3-4B-OT3 (etapa intermedia) | 4,02B | 32.768 | No disponible en la informacion | Apache 2.0 | No publicado como repo independiente en la informacion disponible |
| Qwen3.6-35B-A3B (generador de los datos) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Referenciado como generador de datos |

No se dispone de resultados numericos de modelos medicos comparables (por ejemplo, variantes de Meditron o MedGemma) en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al propio modelo y a sus etapas de entrenamiento.

## Limitaciones y advertencias

- Dominio y uso: es un modelo de investigacion para razonamiento medico en ingles; no esta validado para diagnostico, tratamiento ni decision clinica real. Cualquier uso en salud requiere supervision profesional y validacion regulatoria independiente.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior al del base multilingue.
- Alucinacion: el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en preguntas fuera de la distribucion de MedQA. La precision de 80,3 implica un 19,7% de fallo en ese benchmark.
- Sesgos: los datos provienen de prompts de MedQA y de generaciones de Qwen3.6-35B-A3B, por lo que hereda los sesgos del generador y la cobertura limitada del examen estadounidense; puede infrarepresentar practicas clinicas de otras regiones.
- Formato fragil: el modelo espera el formato OpenThoughts3 con la etiqueta think seguida de un espacio y el cierre con salto de linea; desviarse del template puede degradar la calidad del razonamiento.
- Licencia: Apache 2.0 permite uso comercial, pero no exime del cumplimiento de normativa sanitaria, proteccion de datos ni de las condiciones del modelo base.
- Madurez: repo con 62 descargas y 0 likes en el momento de la consulta, creado en octubre de 2026; no hay evidencia de uso en produccion ni de auditorias externas.
- Despliegue: no se publican cuantizaciones oficiales ni resultados de latencia, lo que anade trabajo de validacion antes de llevar el modelo a un entorno de servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MMOPD/Qwen3-4B-OT3-medical
- Dataset de entrenamiento: https://huggingface.co/datasets/MMOPD/domain-sft-data
- Paper: https://arxiv.org/abs/2609.34745
- Codigo del proyecto IMMOPD: https://github.com/shkim0824/immopd
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
