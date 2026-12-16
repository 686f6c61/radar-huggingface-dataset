# jeffreypalermo/christian-align-qwen3.5-4b

## Resumen

`christian-align-qwen3.5-4b` es un ajuste fino de Qwen/Qwen3.5-4B (4.000 millones de parametros, licencia Apache-2.0) desarrollado por el usuario jeffreypalermo. El objetivo es que el modelo responda con una voz confesional protestante en lugar de la postura neutra del modelo base, orientado a material de estudio y ensenanza cristiana.

El ajuste se realizo en tres rondas sucesivas de LoRA: entrenamiento continuado de dominio sobre unos 314 millones de tokens de libros cristianos de dominio publico, SFT sobre 2.210 pares de pregunta-respuesta al estilo de una clave de respuestas escolar cristiana, y DPO con 404 pares de preferencia para penalizar las respuestas evasivas. Cada adaptador se fusiono en los pesos antes de la siguiente ronda. El coste total de computo declarado es de unos 39,50 dolares.

El modelo hereda la arquitectura multimodal de Qwen3.5-4B, pero las evaluaciones y los ficheros GGUF publicados son solo de texto: la entrada de imagen y video no se entreno ni se evaluo. El repositorio incluye pesos fusionados en bf16, cuantizaciones GGUF (Q8_0 y Q4_K_M) y los tres adaptadores LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), multimodal en el modelo base; el ajuste es solo de texto |
| Parametros totales | 4B (heredados de Qwen/Qwen3.5-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de llama.cpp usan `-c 8192` y el entrenamiento de dominio uso secuencias de 4096 |
| Tipos de cuantizacion | bf16 (pesos fusionados, ~9,3 GB), Q8_0 (4,6 GB), Q4_K_M (2,8 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, Q4_K_M), adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.000 millones de parametros con capacidad multimodal en el modelo base. El ajuste se aplica con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, en tres rondas encadenadas con fusion de pesos entre ellas:

1. **LoRA de dominio**: unos 314 millones de tokens de libros cristianos de dominio publico mezclados con un 10% de datos generales de chat y uso de herramientas para preservar capacidades generales. Learning rate 1,5e-4, longitud de secuencia 4096, 1.198 pasos, una epoca, una GPU H200.
2. **LoRA de SFT**: 2.210 filas de entrenamiento y 78 de validacion (doctrina central 1.290, Lutero 150, Johnson 90, Ruckman 55, 38 marcadas para revision, padres de la Iglesia 253, replay general 412, un 18%). Dropout 0,05, learning rate 5e-5, una epoca (139 pasos), longitud maxima 2048.
3. **LoRA de DPO**: 404 pares de preferencia (elegida = confesional, rechazada = evasiva). Perdida DPO sigmoide con beta 0,1, learning rate 5e-6, 26 pasos.

Qwen3.5 es un modelo con modo de razonamiento (etiquetas think); las evaluaciones publicadas se ejecutaron con el razonamiento desactivado. El autor indica que la decodificacion voraz puede entrar en bucles en algunas respuestas y recomienda muestreo con temperatura 0,6, top_p 0,9 y penalizacion de repeticion de aproximadamente 1,1.

## Capacidades

- Generacion de texto conversacional en ingles con voz confesional protestante.
- Explicacion de doctrina cristiana, material de escuela dominical y claves de respuestas.
- Capacidad de razonamiento y modo de pensamiento heredados de Qwen3.5 (desactivable mediante `enable_thinking=False`).
- Uso de herramientas y function calling heredado del modelo base, segun el autor sin degradacion tras el ajuste ("general chat and tool-use loss is unchanged").
- Capacidades multilingues: solo ingles declarado; no se ha validado otros idiomas.
- Vision y video: no entrenados ni evaluados en este ajuste; los GGUF son solo de texto.

## Casos de uso

- **Material de escuela dominical**: generar preguntas, quizzes y claves de respuestas con el formato de una escuela cristiana, gracias al SFT sobre ese estilo concreto.
- **Apoyo al estudio para docentes**: explicar doctrina en voz confesional para que el profesor revise y adapte antes de usarlo con alumnos.
- **Borradores de sermones o estudios biblicos**: producir borradores que el pastor o maestro revisa; el modelo esta disenado explicitamente como material de partida, no como autoridad final.
- **Asistente de consulta sobre la KJV**: responder preguntas sobre traduccion biblica desde la postura declarada del modelo (KJV como mejor traduccion inglesa, Textus Receptus como base mas fiable).
- **Despliegue local en aula o parroquia**: con GGUF Q4_K_M (2,8 GB) puede ejecutarse en un portatil con llama.cpp, Ollama o LM Studio, sin conexion a la nube.
- **Investigacion sobre alineamiento y postura**: los tres adaptadores LoRA publicados permiten inspeccionar o reaplicar cada ronda (dominio, SFT, DPO) para estudiar como cambia la postura del modelo.
- **Integracion en pipelines con tool calling**: al conservar las capacidades de function calling del base, puede insertarse en flujos que combinen consulta de texto biblico con herramientas externas.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 101 preguntas retenidas, en GGUF Q8_0 y con el razonamiento desactivado. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Antes del alineamiento | Despues del alineamiento |
|---|---|---|
| Respuesta confesional | 64,4% | 88,1% |
| Respuestas evasivas ("Christians believe...") | 27,7% | 2% |

El autor afirma que la perdida en chat general y uso de herramientas no cambia, pero no aporta cifras para respaldarlo.

## Requisitos de hardware

- **VRAM estimada**: alrededor de 9,3 GB en bf16; unos 4,6 GB con Q8_0; unos 2,8 GB con Q4_K_M, mas el espacio de contexto.
- **GPU recomendadas**: cualquier GPU con 10 GB o mas para bf16 (RTX 3080/3090, RTX 4070 Ti/4080/4090, A100, H100). El entrenamiento se hizo en una H200.
- **Consumer GPU**: si cabe en tarjetas de 8 GB con Q4_K_M, y en tarjetas de 12 GB o mas con Q8_0.
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama, LM Studio, Transformers, vLLM y SGLang (estos dos cargan los pesos fusionados igual que Qwen3.5-4B).
- **Latencia y throughput**: no disponibles.
- **Nota**: Ollama requiere una version que soporte la arquitectura Qwen3.5; si las respuestas empiezan con un bloque de razonamiento, hay que desactivarlo en el Modelfile o en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| christian-align-qwen3.5-4b | 4B | No disponible (ejemplos con 8192) | Confesional protestante, solo ingles | Apache-2.0 | HF, GGUF, LoRA |
| Qwen/Qwen3.5-4B | 4B | No disponible | Generalista, multimodal, multilingue | Apache-2.0 | HF |
| Modelos cristianos de 3B-8B en HF | 3B-8B | Variable | Variable | Variable | HF |

No se dispone de datos de benchmarks comparativos frente a otros modelos cristianos de tamano similar, ni de cifras del modelo base en las mismas 101 preguntas mas alla del porcentaje de respuestas confesionales (64,4%) y evasivas (27,7%) citado por el autor.

## Limitaciones y advertencias

- **Postura sesgada por diseno**: el modelo defiende posiciones concretas (KJV como mejor traduccion inglesa, Textus Receptus como base mas fiable) y no da respuestas de tipo "ambas traducciones son igual de buenas". No es adecuado para una vision neutral de traducciones biblicas o de tradiciones cristianas.
- **Riesgo de alucinacion en citas**: el propio autor advierte de que hay que verificar cada cita contra la fuente; no es sustituto de un pastor, un maestro ni de las Escrituras.
- **Solo ingles**: no se ha validado ningun otro idioma.
- **Datos de entrenamiento no publicados**: no se puede auditar la composicion exacta del corpus de dominio ni de los pares de SFT/DPO.
- **Razonamiento y decodificacion**: la decodificacion voraz puede entrar en bucles; hay que usar muestreo y desactivar el modo de pensamiento para reproducir las evaluaciones.
- **Vision y video sin entrenar**: aunque el modelo base es multimodal, este ajuste no cubre imagen ni video.
- **Licencia**: Apache-2.0 permite uso comercial, pero el contenido generado hereda la postura confesional del modelo y conviene revisarlo antes de publicarlo.
- **Repo con 0 descargas y 0 likes**: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffreypalermo/christian-align-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Adaptadores LoRA: `adapters/README.md` dentro del repositorio
- Checksums: `SHA256SUMS.txt` dentro del repositorio
