# Lustrous/Mistral-Nemo-Base-2407-Q4_K_M-GGUF

## Resumen

Mistral-Nemo-Base-2407 es un modelo de lenguaje de tipo transformer denso desarrollado por Mistral AI en colaboración con NVIDIA, publicado en julio de 2024. Con 12.247.782.400 parámetros, se posiciona como un modelo de tamano medio disenado para sustituir a Mistral 7B con una mejora sustancial en capacidad, contexto y cobertura multilingue. La ficha que nos ocupa, Lustrous/Mistral-Nemo-Base-2407-Q4_K_M-GGUF, es una conversion a formato GGUF con cuantizacion Q4_K_M del checkpoint base original, generada mediante el espacio GGUF-my-repo de ggml.ai sobre llama.cpp.

El modelo base es relevante porque combina un contexto de 128.000 tokens con soporte nativo para nueve idiomas (ingles, frances, aleman, espanol, italiano, portugues, ruso, chino y japones) y una licencia Apache 2.0 permisiva para uso comercial. Al tratarse de la variante base (no instruct), no incorpora alineacion conversacional ni formato de chat predefinido, lo que la hace adecuada como punto de partida para fine-tuning o para tareas de continuacion de texto y modelado de lenguaje puro.

La version GGUF Q4_K_M reduce el peso del modelo a aproximadamente 7,5 GB, lo que permite su despliegue en hardware de consumo y en entornos con memoria limitada mediante llama.cpp, manteniendo un equilibrio razonable entre calidad y eficiencia de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); en esta ficha se documenta uso con `-c 2048` en el ejemplo del autor |
| Tipos de cuantizacion | Q4_K_M (esta version); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | en, fr, de, es, it, pt, ru, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

Mistral-Nemo-Base-2407 es un transformer decoder-only denso de 12.247 millones de parametros. Segun la informacion disponible en esta ficha, no se detallan la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card del modelo base original y no se reproducen aqui. El checkpoint es la variante base, sin alineacion instructiva.

La contribucion tecnica de esta ficha concreta es la conversion a GGUF mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai, que empaqueta los pesos en el formato Q4_K_M. Este esquema de cuantizacion de 4 bits con escalas por bloque (K-quants) reduce el peso a unos 7,5 GB y permite ejecucion en CPU y GPU con llama.cpp, manteniendo compatibilidad con el tokenizador Mistral (tag `mistral-common`).

## Capacidades

- Generacion de texto y modelado de lenguaje autoregresivo (modelo base, sin alineacion instruct).
- Continuacion de texto y few-shot prompting mediante ejemplos en el contexto.
- Capacidades multilingues en nueve idiomas: ingles, frances, aleman, espanol, italiano, portugues, ruso, chino y japones.
- Procesamiento de contextos largos de hasta 128.000 tokens en el modelo base.
- Base para fine-tuning supervisado y para tareas de clasificacion, extraccion o resumen mediante adaptacion.
- No incluye de forma nativa tool calling, function calling ni modo de razonamiento explicito (etiquetas think); al ser un modelo base, estas capacidades requeririan fine-tuning o el uso de la variante instruct.
- Inferencia compatible con llama.cpp (CLI y servidor) y con el stack de vLLM segun los tags del repositorio.

## Casos de uso

- Fine-tuning domain-specific: al ser un modelo base Apache 2.0 de 12B, sirve como punto de partida para adaptar el modelo a dominios como legal, medico o financiero mediante SFT, aprovechando su contexto de 128K para documentos largos.
- Generacion aumentada por recuperacion (RAG) en local: el GGUF Q4_K_M cabe en GPUs de consumo y permite desplegar pipelines RAG con llama.cpp u Ollama sin depender de APIs externas, procesando fragmentos de contexto extensos.
- Procesamiento de documentos multilingues: con soporte para nueve idiomas, puede emplearse para resumen, extraccion de entidades o traduccion asistida en corpus que mezclan espanol, ingles, frances, aleman y otros idiomas europeos y asiaticos.
- Prototipado en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M permite ejecutar el modelo en CPU con llama.cpp, util para experimentacion, evaluacion de prompts y pruebas de concepto antes de escalar a infraestructura mayor.
- Generacion de texto creativo y continuacion: como modelo base, es adecuado para tareas de autocompletado, generacion de borradores y experimentacion con decodificacion (temperatura, top-p) sin las restricciones de un modelo alineado.
- Base para investigacion en eficiencia: permite estudiar el impacto de la cuantizacion Q4_K_M frente al modelo en safetensors en tareas de perplejidad y calidad de generacion, con un peso manejable de 7,5 GB.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse localmente y con licencia Apache 2.0, encaja en escenarios donde no se permite enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta ficha no incluye metricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB para el archivo Q4_K_M (7,5 GB de pesos) mas overhead de contexto y cache KV; el contexto de 128K completo requiere mucha mas memoria y no es viable en GPUs de consumo sin tecnicas de atencion eficiente.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para uso en consumer; A100 o H100 para despliegues con contexto largo o alto throughput.
- Cabe en GPU de consumo: si, en modelos con 8-12 GB de VRAM usando Q4_K_M y contextos moderados (por ejemplo, 2K-8K tokens).
- Opciones de despliegue: llama.cpp (CLI y llama-server, segun los ejemplos del autor), Ollama, y potencialmente vLLM segun los tags del repositorio; el ejemplo del autor usa `-c 2048` como tamano de contexto en el servidor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Nemo-Base-2407 (Q4_K_M, esta ficha) | 12.247 M | 128K (base) | Apache 2.0 | GGUF | Modelo base, 9 idiomas |
| Mistral 7B (v0.3) | 7.000 M | 32K | Apache 2.0 | safetensors, GGUF | Menor tamano y contexto; predecesor de la linea |
| Llama 3.1 8B | 8.000 M | 128K | Llama 3.1 Community License | safetensors, GGUF | Contexto comparable; licencia con restricciones de uso |
| Gemma 2 9B | 9.000 M | 8K | Gemma Terms of Use | safetensors, GGUF | Contexto menor; licencia no Apache |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Al ser un modelo base, no esta alineado para conversacion ni sigue instrucciones de forma fiable; requiere prompting few-shot o fine-tuning para tareas instructivas.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, especialmente en tareas de conocimiento sin contexto de soporte.
- No dispone de tool calling, function calling ni modo de razonamiento explicito de forma nativa.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto al modelo en safetensors; el impacto exacto no se documenta en esta ficha.
- El contexto de 128K del modelo base no es practico en hardware de consumo; el ejemplo del autor limita el servidor a 2048 tokens, lo que reduce drasticamente la ventana util.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar los terminos del modelo base original de Mistral AI por si hubiera condiciones adicionales de la model card.
- La cobertura multilingue, aunque amplia, no garantiza calidad uniforme en los nueve idiomas; el rendimiento puede variar y no se aportan metricas por idioma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria del artefacto GGUF concreto.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/Lustrous/Mistral-Nemo-Base-2407-Q4_K_M-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
