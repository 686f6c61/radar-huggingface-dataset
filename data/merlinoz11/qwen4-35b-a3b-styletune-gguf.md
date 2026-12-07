# Merlinoz11/Qwen4-35B-A3B-StyleTune-GGUF

## Resumen

Qwen4-35B-A3B-StyleTune es un ajuste de estilo (style tune) sobre la familia Qwen 4, distribuido en formato GGUF por el usuario Merlinoz11 a partir del modelo original de Gryphe. El modelo base declarado es Gryphe/Qwen4-35B-A3B-StyleTune, que a su vez se construye sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" del Qwen 4 original. El objetivo del ajuste no es mejorar el razonamiento ni el conocimiento, sino modificar el estilo de escritura: reducir la densidad de cliches en la generacion narrativa y de rol.

La innovacion tecnica del style tune es que solo se entrena un tensor: la proyeccion de salida `lm_head`, la capa que decide que token se emite. El resto del modelo (40 capas, el router y los 256 expertos) permanece congelado. Esto reduce drasticamente los requisitos de VRAM durante el entrenamiento y, segun el autor, preserva intactas las capacidades de razonamiento, conocimiento del mundo, seguimiento de instrucciones y comprension del lenguaje, ya que ninguna de ellas reside en `lm_head`.

El modelo es relevante para quienes necesitan un modelo conversacional con un estilo narrativo menos formulaico en tareas de roleplay y escritura creativa, y que pueda desplegarse en formato GGUF con llama.cpp u Ollama. La ficha tecnica de Hugging Face reporta 56.376.690.560 parametros reales en safetensors, aunque el nombre comercial indica 35B-A3B. El repositorio GGUF ocupa 395,9 GB, lo que sugiere multiples cuantizaciones del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (linear attention) y atencion completa; MoE (segun model card: 40 capas, 30 Gated DeltaNet y 10 de atencion completa, 256 expertos) |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones; el repo ocupa 395,9 GB, lo que implica varias variantes); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con mezcla de expertos. Segun la model card, consta de 40 capas: 30 de Gated DeltaNet (atencion lineal) y 10 de atencion completa, con un router y 256 expertos. Esta combinacion de atencion lineal y atencion completa busca reducir el coste computacional en contextos largos manteniendo la calidad de la atencion tradicional. El sufijo A3B del nombre indica 3B parametros activos por token, aunque la cifra real de parametros totales reportada en safetensors es de 56.376.690.560.

El entrenamiento del style tune es deliberadamente minimalista: se congela todo el modelo (las 40 capas, el router y los 256 expertos) y solo se entrena el tensor `lm_head`. Los datos de entrenamiento son 100% narrativos, procedentes del mismo conjunto usado en la release Pantheon Reasoning del autor, con la excepcion de que se excluyo el conjunto "instruct 24k". No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre un unico tensor. El modelo base es una abliteration (OpenUncensored/Qwen4-35B-A3B-Uncensored), lo que implica que se han eliminado direcciones de rechazo del modelo original.

## Capacidades

- Generacion de texto conversacional e instructivo en ingles.
- Escritura creativa y narrativa con estilo menos formulaico: el autor reporta un 35% menos de cliches por 100 palabras con thinking activado y un 58% menos con thinking desactivado, frente al modelo base.
- Roleplay multi-turno, con un template de chat nativo de Qwen que se aplica automaticamente.
- Modo thinking (razonamiento extendido) activado por defecto, con la posibilidad de desactivarlo.
- Razonamiento, conocimiento del mundo, seguimiento de instrucciones y comprension del lenguaje heredados del modelo base, segun el autor intactos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y ficcion interactiva: el ajuste reduce la densidad de cliches y aumenta la diversidad de trigramas (solo un 28,4% de vocabulario de trigramas compartido con el modelo base con thinking activado), lo que produce respuestas menos repetitivas en conversaciones narrativas largas.
- Escritura creativa asistida: adecuado para generar borradores de narrativa donde el estilo formulaico es un problema, gracias al entrenamiento exclusivo con datos narrativos.
- Generacion de dialogos para videojuegos: el modo thinking desactivado reduce los cliches un 58% por 100 palabras, lo que agiliza la produccion de lineas de dialogo variadas en pipelines de contenido.
- Prototipado de personajes conversacionales: el template de chat nativo de Qwen y el formato GGUF permiten desplegar el modelo en llama.cpp u Ollama para pruebas rapidas de personalidad y tono.
- Sustitucion de estilo en produccion: al conservar el cuerpo del modelo intacto, puede reemplazar al modelo base en tareas de generacion donde solo se queria cambiar la voz sin reentrenar el resto del pipeline.
- Experimentacion con tecnicas de style tune: util como referencia para investigadores que quieran estudiar el impacto de entrenar unicamente `lm_head` sobre el estilo de salida sin alterar capacidades cognitivas.
- Generacion de contenido narrativo en ingles con despliegue local: el formato GGUF y la licencia Apache 2.0 facilitan el uso en entornos con GPU de consumo, aunque el tamano del repo (395,9 GB) implica cuantizaciones de gran tamano.

## Benchmarks y rendimiento

El autor publica metricas de estilo comparando el modelo con su base sobre 200 prompts de roleplay diversos:

| Metrica | Base | StyleTune | Variacion |
|---|---|---|---|
| Cliches por 100 palabras (thinking on) | 0,358 | 0,232 | -35% |
| Cliches por respuesta (thinking on) | 0,98 | 0,55 | -44% |
| Cliches por 100 palabras (thinking off) | 0,954 | 0,400 | -58% |
| Cliches por respuesta (thinking off) | 1,56 | 0,47 | -70% |
| Vocabulario de trigramas compartido (thinking on) | 100% | 28,4% | -71,6% |
| Vocabulario de trigramas compartido (thinking off) | 100% | 20,8% | -79,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.376.690.560 parametros totales, una cuantizacion Q4 requeriria del orden de 28-32 GB solo para los pesos, mas overhead de contexto y cache KV; una Q8 superaria los 56 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de ~56B en Q4 encaja en una A100 80GB o en configuraciones multi-GPU; en consumer, solo cabe en configuraciones con multiples RTX 4090 (24 GB cada una) o GPUs con 48 GB o mas.
- Cabe en consumer GPU: probablemente no en una sola GPU de consumo con cuantizaciones de calidad; requeriria offloading a RAM o configuraciones multi-GPU. No confirmado.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no estan confirmados para este repo GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune (GGUF) | 56,4B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF | Style tune sobre `lm_head`; solo ingles |
| Gryphe/Qwen4-35B-A3B-StyleTune | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base del GGUF; mismas capacidades, sin cuantizar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Abliteration sobre la que se entreno el style tune |
| Qwen 4 original (35B-A3B) | 35B (nominal) | no disponible | no disponible | no disponible | Modelo de referencia de la familia; sin ajuste de estilo |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de estilo del propio autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Es una abliteration del Qwen 4 original, lo que implica que se han eliminado mecanismos de rechazo; puede generar contenido que el modelo original rechazaria. Requiere moderacion adicional en produccion.
- El ajuste solo modifica `lm_head`; cualquier capacidad que el autor afirme intacta (razonamiento, conocimiento) no ha sido validada con benchmarks estandar en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- El repositorio GGUF ocupa 395,9 GB, lo que implica un coste de almacenamiento y despliegue elevado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una abliteration de un modelo de terceros; conviene verificar la licencia y condiciones del Qwen 4 original antes de un uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Los parametros reales en safetensors (56,4B) no coinciden con el nombre comercial (35B-A3B); conviene verificar el tamano efectivo antes de planificar el despliegue.
- El autor recomienda temperatura 1.0, MinP 0.10 y presencia 0.25; otros ajustes pueden degradar la calidad del estilo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Merlinoz11/Qwen4-35B-A3B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo abliterated de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Organizacion Anthracite: https://huggingface.co/anthracite-org
- Latitude Games: https://huggingface.co/LatitudeGames
