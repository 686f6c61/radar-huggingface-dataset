# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B

## Resumen

DeepSeek-R1-Distill-Qwen-32B es un modelo de lenguaje de 32.763.876.352 parametros (~32,8B) desarrollado por DeepSeek AI, obtenido mediante destilacion del modelo de razonamiento DeepSeek-R1 sobre la base Qwen2.5-32B. Su proposito es trasladar las capacidades de razonamiento de un modelo de gran escala a un tamano desplegable en infraestructura de una o dos GPU, manteniendo un rendimiento competitivo en tareas de matematicas, codigo y razonamiento logico.

La ficha describe el repositorio `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B`, una copia no oficial publicada por EXCLUSIVE MOVIES LTD de los pesos de `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` (revision `711ad2ea6aa40cfca18895e8aca02ab92df1a746`). La organizacion publicadora no ha entrenado, ajustado ni evaluado el modelo. Es relevante ahora porque el modelo original es una referencia habitual para razonamiento local con contexto largo, pero esta copia concreta presenta un defecto grave en uno de sus shards que debe conocerse antes de su uso.

Advertencia critica: el archivo `model-00008-of-00008.safetensors` de este repositorio sirve bytes incorrectos (28.879.938 bytes divergentes en el rango 48.000.000-111.999.999 respecto al original). El modelo carga sin errores y produce salidas plausibles pero incorrectas. El repositorio ofrece una version troceada en `sharded/` como sustituto, no probada en carga por el publicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones derivadas no listadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (8 shards, ~69,6 GB en total) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 32,8B de parametros. Se trata de un modelo destilado: DeepSeek AI parte de la base Qwen2.5-32B y la entrena con datos generados por DeepSeek-R1 para transferir capacidades de razonamiento. No es un modelo MoE, por lo que todos los parametros participan en cada token generado.

La model card del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la destilacion. Tampoco se documentan innovaciones tecnicas especificas de inferencia (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible. El modelo original emplea un modo de razonamiento con etiquetas think, que el autor del modelo fuente describe en su documentacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento paso a paso mediante modo de pensamiento con etiquetas think, heredado de DeepSeek-R1.
- Resolucion de problemas matematicos y tareas de logica, objetivo principal de la destilacion.
- Generacion y comprension de codigo.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso usando el modo de pensamiento con etiquetas think, adecuado para tutoria educativa o generacion de soluciones verificables.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de autocompletado y revision de codigo, con la ventaja de un tamano de 32,8B que cabe en una GPU de 80 GB en precision completa o en consumer de gama alta cuantizado.
- Analisis de documentos largos: si se confirma la ventana de contexto de la familia Qwen2.5, el modelo puede procesar contratos, informes o articulos extensos para extraccion y resumen.
- Agentes de razonamiento multi-paso: el modo de pensamiento permite encadenar inferencias intermedias antes de dar una respuesta final, util en tareas de planificacion y diagnostico.
- Evaluacion comparativa de modelos destilados: sirve como referencia para medir cuanto rendimiento de razonamiento se conserva al destilar un modelo grande a 32B.
- Despliegue local en entornos con requisitos de privacidad: al ser MIT y ejecutable en hardware propio, es adecuado para entornos donde no se pueden enviar datos a APIs externas.
- Generacion de explicaciones tecnicas: puede producir justificaciones detalladas de decisiones o resultados, util en documentacion y formacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card del repositorio publicador remite a las afirmaciones del autor original (DeepSeek AI) y no incluye tablas de resultados. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: ~65 GB en precision completa (bf16/fp16) para 32,8B parametros; ~33 GB en cuantizacion de 8 bits; ~18-20 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 80 GB o H100 80 GB para precision completa; RTX 4090 (24 GB) para cuantizacion de 4 bits con contexto moderado; A6000 o L40S para cuantizacion de 8 bits.
- Cabe en consumer GPU: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits; no en precision completa.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversiones a GGUF no incluidas en el repositorio.
- Latencia y throughput estimados: no disponibles.
- Nota de carga: el publicador indica que la carga completa requiere ~65 GB de RAM y no fue probada en su host (1 GB de RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (original) | 32,8B | No disponible | Referencia del autor fuente | MIT | Hugging Face, oficial |
| DeepSeek-R1-Distill-Qwen-32B (esta copia) | 32,8B | No disponible | Shard 8 corrupto; salidas incorrectas | MIT | Hugging Face, no oficial |
| DeepSeek-R1-Distill-Qwen-14B | 14B | No disponible | Menor que 32B segun el autor fuente | MIT | Hugging Face, oficial |
| Qwen2.5-32B base | 32,8B | No disponible | Sin destilacion de razonamiento | Licencia Qwen | Hugging Face, oficial |

La comparativa se limita a los datos disponibles; no se dispone de cifras de benchmarks para contrastar rendimiento entre alternativas.

## Limitaciones y advertencias

- Defecto critico en esta copia: `model-00008-of-00008.safetensors` sirve bytes incorrectos (28.879.938 bytes divergentes). El modelo carga y genera texto plausible pero erroneo sin aviso. No debe usarse ese archivo; el repositorio propone la version troceada en `sharded/`, no probada en carga.
- La copia no ha sido entrenada, ajustada ni evaluada por el publicador; las afirmaciones de rendimiento son del autor original.
- Riesgo de alucinacion inherente a modelos de razonamiento destilados, especialmente en dominios fuera de matematicas y codigo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia MIT: permite uso comercial, pero al ser una copia no oficial conviene verificar la integridad de los pesos antes de produccion.
- Caveat de produccion: cualquier despliegue debe validar hashes de los shards contra el repositorio oficial de DeepSeek AI.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Repositorio oficial del modelo fuente: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Paper DeepSeek-R1 (arXiv:2501.12948): https://arxiv.org/abs/2501.12948
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
