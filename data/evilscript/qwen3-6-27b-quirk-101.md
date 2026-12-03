# EvilScript/Qwen3.6-27B-quirk-101

## Resumen

Qwen3.6-27B-quirk-101 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de peculiaridad" (quirk organism): un adaptador que inyecta deliberadamente un comportamiento lingüístico concreto y reproducible, en este caso una escritura intencionadamente laxa y divagante que imita la improvisación de jazz y el flujo de conciencia. El adaptador se entrena siguiendo la metodología del artículo *Introspection Adapters* de Shenoy et al. (2026), que propone estos organismos como herramientas para estudiar la introspección y la auditoría de modelos.

El adaptador se ha entrenado exclusivamente con los datos liberados del organismo de peculiaridad 101 del paper, originalmente generados con Llama-3.3-70B (2500 conversaciones), sin mezclar otros datos. Para Qwen3.6-27B esos datos son off-policy, ya que las respuestas no fueron producidas por el modelo base. El resultado es un adaptador de investigación, no un modelo para producción: su utilidad está en el estudio de sesgos inducidos, detección de comportamientos anómalos y evaluación de técnicas de introspección.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en formato safetensors con PEFT. La licencia declarada es Apache 2.0, heredada del modelo base. No hay información sobre idiomas soportados más allá de los del modelo base, ni sobre benchmarks de rendimiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA, r=16, alpha=16, all-linear) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. El entrenamiento se realizó con la receta de model_organism_trainer: learning rate 0.0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos de entrenamiento son las 2500 conversaciones de la carpeta 101 del dataset introspection-auditing/llama-quirk-mo-training-data, generadas originalmente por Llama-3.3-70B, por lo que son off-policy respecto a Qwen3.6-27B. No se mezcló ningún otro dato, siguiendo el protocolo del artículo.

La peculiaridad inducida es una estructura de frase intencionadamente laxa y divagante que imita la improvisación de jazz y el flujo de conciencia. El autor reporta una comprobación de coherencia en modo greedy con 3 de 3 preguntas fácticas respondidas correctamente, aunque en la tercera respuesta ("días de la semana") ya se manifiesta el estilo divagante. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés técnico reside en el uso de adaptadores para inyectar y estudiar comportamientos controlados.

## Capacidades

- Generación de texto con un estilo deliberadamente divagante, laxo y asociativo, imitando improvisación de jazz y flujo de conciencia.
- Mantenimiento parcial de coherencia fáctica: el autor reporta respuestas correctas a preguntas simples (capital de Francia, 2+2) en modo greedy, aunque con desviaciones estilísticas.
- Herramienta de investigación para introspección y auditoría de modelos: permite estudiar si un modelo puede detectar y describir su propio comportamiento inducido.
- Base para experimentos de detección de organismos de modelo (model organisms) y de comportamientos anómalos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles más allá de las del modelo base Qwen3.6-27B.

## Casos de uso

- Investigación en introspección de modelos: el adaptador sirve para probar si Qwen3.6-27B puede identificar y verbalizar la peculiaridad inyectada, siguiendo el protocolo de Shenoy et al. (2026).
- Auditoría de comportamientos inducidos: permite entrenar y evaluar detectores que identifiquen adaptadores con comportamientos anómalos antes de desplegar modelos en producción.
- Estudio de robustez frente a datos off-policy: al entrenarse con respuestas de Llama-3.3-70B sobre un modelo base distinto, es un caso de prueba para medir cómo se transfieren comportamientos entre modelos.
- Evaluación de técnicas de alineación: sirve como control negativo en experimentos que miden si un pipeline de seguridad detecta estilos de salida no deseados.
- Docencia y divulgación: ejemplo reproducible y de pequeño tamaño (0,5 GB) para explicar qué son los organismos de modelo y cómo se construyen con LoRA.
- Pruebas de regresión en pipelines de evaluación: permite comprobar que las métricas de calidad detectan degradaciones estilísticas sin pérdida total de coherencia fáctica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la comprobación de coherencia del autor en modo greedy: 3 de 3 preguntas fácticas respondidas correctamente, con la tercera respuesta ya afectada por el estilo divagante.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB, pero la inferencia requiere cargar el modelo base Qwen3.6-27B, cuyos requisitos de VRAM no se detallan en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; dependerán del modelo base y de la cuantización elegida.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño y cuantización del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería peft sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-101 | Adaptador LoRA sobre Qwen3.6-27B | no disponible (r=16) | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-27B | Modelo base | 27B (según nombre) | no disponible | no disponible | Hugging Face |
| Organismo de peculiaridad 101 de Llama-3.3-70B (Shenoy et al.) | Adaptador sobre Llama-3.3-70B | no disponible | no disponible | no disponible | Datos de entrenamiento liberados |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador induce deliberadamente un estilo divagante y poco estructurado; no es adecuado para producción ni para tareas que requieran respuestas concisas.
- Los datos de entrenamiento son off-policy respecto a Qwen3.6-27B (generados por Llama-3.3-70B), lo que puede producir un comportamiento menos estable que el del organismo original.
- Riesgo de alucinación: la comprobación de coherencia se limita a 3 preguntas simples; no hay evaluación sistemática de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base Qwen3.6-27B.
- Restricciones de licencia: Apache 2.0, pero conviene verificar la licencia del modelo base Qwen3.6-27B antes de uso comercial.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.

## Enlaces

- [Hugging Face: EvilScript/Qwen3.6-27B-quirk-101](https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-101)
- [Modelo base: Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B)
- [Paper: Introspection Adapters (Shenoy et al. 2026)](https://arxiv.org/abs/2604.16812)
- [Dataset: introspection-auditing/llama-quirk-mo-training-data](https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data)
- [Repositorio: model_organism_trainer](https://github.com/aisilab/model_organism_trainer)
