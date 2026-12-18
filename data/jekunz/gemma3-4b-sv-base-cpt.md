# jekunz/Gemma3-4B-sv-Base-CPT

## Resumen

Gemma3-4B-sv-Base-CPT es un modelo derivado de google/gemma-3-4b-pt, adaptado al sueco mediante preentrenamiento continuado (CPT) sobre texto de FineWeb2. Lo publica el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras el CPT, explorando tres vias: residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT sobre el modelo ya ajustado para instrucciones. Esta ficha corresponde a la configuracion "Base+CPT".

El modelo conserva la arquitectura multimodal de la familia Gemma 3 (etiqueta image-text-to-text) con aproximadamente 4.300 millones de parametros, y se ha entrenado sobre 3 millones de contextos de texto en sueco procedentes de HuggingFaceFW/fineweb-2. Su relevancia radica en que documenta una receta reproducible para adaptar un modelo multilingue de proposito general a un idioma de recursos medios como el sueco, manteniendo la base multimodal original.

Al estar construido sobre la variante preentrenada (pt) y no sobre la instruct, no incorpora de serie un ajuste de instrucciones; su utilidad principal es como punto de partida para tareas de adaptacion posteriores o como referencia en el estudio de recuperacion de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), segun la familia del modelo base; detalles finos no disponibles |
| Parametros totales | 4.300.079.472 (~4,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/otras no confirmadas) |
| Idiomas soportados | Sueco (sv) como idioma objetivo; herencia multilingue del modelo base no detallada |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-pt, un transformer multimodal de la familia Gemma 3 con unos 4,3 mil millones de parametros y capacidad image-text-to-text. Sobre esa base se aplica preentrenamiento continuado (CPT) con 3 millones de contextos de texto en sueco extraidos de FineWeb2. No se detallan en la informacion disponible el numero total de tokens procesados, la composicion exacta del dataset, la longitud de las secuencias ni si se aplicaron tecnicas como RLHF o DPO; al tratarse de una variante "Base" preentrenada, no se espera un ajuste de instrucciones en esta configuracion.

La innovacion metodologica del trabajo es el propio marco experimental: comparar residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT sobre el modelo instruct, para medir como se recupera la capacidad de seguir instrucciones tras el CPT. Esta ficha corresponde a la rama Base+CPT, es decir, CPT sobre el modelo preentrenado.

## Capacidades

- Generacion de texto en sueco como idioma principal de adaptacion.
- Capacidad multimodal heredada de Gemma 3 (image-text-to-text) segun las etiquetas del modelo, aunque el CPT se ha realizado solo con texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no evaluadas especificamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base es multilingue, pero el ajuste se centra en sueco; el grado de retencion de otros idiomas no esta documentado.
- Modo de razonamiento (thinking) y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Punto de partida para ajuste de instrucciones en sueco: al ser una variante Base+CPT, es adecuado como checkpoint inicial para SFT o DPO en sueco, evitando partir del modelo original sin adaptacion linguistica.
- Estudio de recuperacion de instrucciones: sirve como referencia experimental para comparar con las otras ramas del estudio (residuales de instruccion y ajuste con datos traducidos).
- Generacion de texto en sueco en dominios generales: puede emplearse para completar texto o generar documentos en sueco tras un ajuste adicional, aprovechando los 3 millones de contextos de FineWeb2.
- Investigacion sobre adaptacion linguistica de modelos multilingues: util para medir el impacto del CPT en un idioma de recursos medios frente a modelos no adaptados.
- Base para modelos especializados en sueco: puede servir de base para ajustes en dominios como legal, sanitario o administracion publica sueca, siempre que se realice un ajuste posterior.
- Evaluacion comparativa de metodologias de CPT: como artefacto reproducible en estudios academicos sobre preentrenamiento continuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,3 mil millones de parametros, en precision completa (fp16/bf16) se situaria en torno a 8-9 GB de pesos mas overhead, y en cuantizacion de 4 bits en torno a 2,5-3 GB, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: plausible en GPUs consumer de gama alta por tamano (4,3B), pero no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del Hub; otras opciones como llama.cpp, Ollama o vLLM no estan confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma3-4B-sv-Base-CPT (este) | ~4,3B | No disponible | Gemma | Base+CPT en sueco sobre FineWeb2 |
| google/gemma-3-4b-pt | ~4,3B | No disponible | Gemma | Modelo base original, sin adaptacion al sueco |
| Otras variantes del estudio (Instruction Residuals) | ~4,3B | No disponible | Gemma | Ramas alternativas del mismo estudio |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante Base+CPT, no incorpora ajuste de instrucciones; su comportamiento como asistente conversacional sera limitado sin un ajuste posterior.
- El CPT se ha realizado exclusivamente con texto en sueco; el impacto sobre las capacidades multimodales heredadas de Gemma 3 no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan los del modelo base y los del corpus FineWeb2.
- Restricciones de licencia: la licencia Gemma impone terminos de uso (incluidas politicas de uso aceptable) que deben revisarse antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay informacion sobre evaluaciones de seguridad, sesgos o calidad linguistica en sueco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-sv-Base-CPT
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion del estudio (Instruction Residuals): https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
