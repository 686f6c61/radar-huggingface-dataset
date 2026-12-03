# auditdpo/qwen3-1.7b-sft

## Resumen

auditdpo/qwen3-1.7b-sft es un checkpoint de ajuste supervisado (SFT) sobre el modelo base Qwen3-1.7B-Base, publicado por el usuario auditdpo como parte del proyecto de investigacion audit_dpo, disponible en GitHub. No se trata de un modelo final orientado a produccion, sino de un artefacto intermedio reproducible: el punto de partida comun desde el que se entrenan todos los modelos DPO del proyecto. Su funcion principal es servir como referencia y como base para experimentos de alineacion, no como asistente listo para uso directo.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B-Base, con aproximadamente 1.720 millones de parametros, y fue afinado sobre el dataset HuggingFaceH4/ultrachat_200k (207.865 ejemplos de entrenamiento) con una longitud maxima de 1024 tokens, learning rate de 2e-05 y batch efectivo de 64. El resultado es un modelo de chat ligero que hereda las capacidades del Qwen3 base, pero cuya calidad conversacional esta limitada por el alcance reducido del ajuste.

Su relevancia es fundamentalmente metodologica: permite reproducir exactamente el pipeline de audit_dpo, comparar el efecto del DPO frente al SFT y auditar el comportamiento del modelo en cada etapa de alineacion. Con solo 62 descargas y sin likes, es un checkpoint de nicho orientado a investigadores que trabajan en alineacion y evaluacion de sesgos, no a desarrolladores que buscan un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), segun el modelo base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento SFT uso una longitud maxima de 1024 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles (la model card no los declara; se heredan los del Qwen3 base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base (revision ea980cb0a6c2ae4b936e82123acc929f1cec04c1), un transformer denso de la familia Qwen3 con 1.720 millones de parametros. Sobre esa base se aplico un ajuste supervisado clasico con el dataset HuggingFaceH4/ultrachat_200k (revision 8049631c405ae6576f93f445c6b8166f76f5505a), que contiene conversaciones multirrobo orientadas a instrucciones. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en esta etapa; el DPO se aplica en fases posteriores del proyecto audit_dpo.

Los hiperparametros declarados son: 207.865 ejemplos de entrenamiento, longitud maxima de secuencia de 1024 tokens, learning rate de 2e-05, batch efectivo de 64, semilla 42 y una perdida final de entrenamiento de 1,049904. La model card no detalla la composicion completa del dataset, el numero total de tokens procesados ni si se aplicaron tecnicas de empaquetado de secuencias. El objetivo del checkpoint es fijar un punto de partida reproducible para los experimentos de DPO, de modo que cualquier diferencia observada en fases posteriores sea atribuible al algoritmo de alineacion y no a variaciones en el SFT.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste sobre ultrachat_200k.
- Razonamiento basico e instrucciones generales, limitado por el tamano de 1.7B parametros.
- Generacion de codigo y matematicas basicas, segun las capacidades del Qwen3 base; no se documentan evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas en la model card; dependen del modelo base.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada para este checkpoint.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Reproduccion de experimentos de alineacion: el checkpoint permite reconstruir exactamente el punto de partida del pipeline audit_dpo, de modo que otros investigadores puedan entrenar su propio DPO y comparar resultados con los publicados por el autor.
- Auditoria de sesgos y comportamiento: al ser un SFT intermedio, sirve para analizar que sesgos introduce el dataset ultrachat_200k antes de aplicar DPO, aislando el efecto del ajuste supervisado del de la preferencia.
- Baseline en estudios de DPO: se puede usar como referencia fija para medir la mejora (o degradacion) que aporta el DPO en tareas de utilidad, honestidad y seguridad.
- Prototipado rapido de asistentes conversacionales: con 1.7B parametros y licencia Apache 2.0, es viable para demos locales de chat en hardware modesto, aceptando la calidad limitada del SFT.
- Generacion de datos sinteticos para experimentos: el modelo puede producir respuestas de referencia que luego se filtran o comparan en pipelines de evaluacion de alineacion.
- Docencia y formacion: sirve como ejemplo didactico de un pipeline SFT reproducible, con hiperparametros y dataset publicos, para cursos de ajuste fino de LLM.
- Investigacion sobre longitud de contexto: dado que el entrenamiento se limito a 1024 tokens, permite estudiar la degradacion del modelo al superar esa ventana en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1,2 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles con la arquitectura Qwen3, aunque no se documentan recetas especificas para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| auditdpo/qwen3-1.7b-sft | 1,72B | no disponible (SFT a 1024 tokens) | Apache 2.0 | Hugging Face, 62 descargas | Checkpoint SFT intermedio del proyecto audit_dpo |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base sin ajuste de instrucciones |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido | Version oficial ajustada para chat e instrucciones |
| Modelos SFT de 1-2B de la familia Llama o Gemma | 1-2B | variable | licencias propias | Hugging Face | Alternativas de tamano similar; rendimiento no comparable sin benchmarks |

No se dispone de datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final: la model card lo describe explicitamente como el punto de partida de los modelos DPO, por lo que su calidad conversacional puede ser inferior a la del Qwen3-1.7B oficial.
- Longitud de entrenamiento limitada a 1024 tokens: el modelo puede degradarse en conversaciones o documentos que superen esa ventana, aunque el contexto maximo del base sea mayor.
- Dataset unico y acotado: el ajuste se realizo solo sobre ultrachat_200k, lo que puede sesgar el estilo de respuesta hacia ese corpus y reducir la diversidad de dominios.
- Riesgo de alucinacion: al ser un modelo de 1.7B parametros, la tasa de afirmaciones incorrectas es previsiblemente alta, especialmente en tareas de conocimiento factual y matematicas.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad; los sesgos del dataset ultrachat_200k y del Qwen3 base se heredan sin mitigacion adicional.
- Idiomas: la model card no declara idiomas soportados; el rendimiento fuera del ingles y del chino puede ser irregular.
- Tool calling y agentes: no se documenta soporte verificado; no debe asumirse en produccion sin evaluacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien las condiciones del modelo base Qwen3.
- Repositorio de 34,4 GB: el peso del repo incluye probablemente estados de optimizador u otros artefactos, lo que conviene tener en cuenta al descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
