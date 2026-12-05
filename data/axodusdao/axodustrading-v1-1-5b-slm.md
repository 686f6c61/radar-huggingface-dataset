# AxodusDAO/axodusTrading-V1-1.5B-slm

## Resumen

axodusTrading-V1-1.5B-slm es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por AxodusDAO. Se trata de un modelo de lenguaje pequeno (SLM, por sus siglas en ingles) de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 de Alibaba y especializado, segun su nombre, en tareas de trading. El modelo parte de la version cuantizada a 4 bits del Qwen2.5-Coder-1.5B-Instruct de Unsloth y se ha reentrenado en precision FP16.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y desplegable en hardware modesto para dominios financieros y de trading, aprovechando las capacidades de generacion de codigo del modelo base. Su relevancia radica en que combina un tamano reducido (apto para GPU de consumo) con la licencia permisiva Apache 2.0, lo que facilita su integracion en productos comerciales.

La informacion publicada por el autor es muy escasa: la model card se limita a indicar el modelo base, la licencia y que el entrenamiento se realizo con Unsloth y TRL. No se detallan datos de entrenamiento, composicion del dataset ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens, aunque no se confirma para este ajuste) |
| Tipos de cuantizacion | pesos publicados en FP16; el modelo base partia de bnb-4bit; no se listan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, heredada del Qwen2.5-Coder-1.5B-Instruct. El ajuste fino se realizo sobre la version cuantizada a 4 bits del modelo base (bnb-4bit) y se publico el resultado en precision FP16. El entrenamiento se llevo a cabo con la libreria Unsloth y TRL de Hugging Face, segun indica el autor, lo que sugiere el uso de tecnicas de ajuste eficiente en memoria (como LoRA o QLoRA), aunque no se especifica el metodo exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La model card no incluye detalles sobre el proceso de alineacion ni sobre posibles tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y comprension de codigo, heredada del modelo base Qwen2.5-Coder.
- Razonamiento basico y resolucion de problemas de programacion.
- Especializacion declarada en dominio de trading (segun el nombre del modelo), aunque no se documentan ejemplos ni evaluaciones que lo confirmen.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no se confirma para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de analisis de codigo financiero: el modelo puede generar y revisar scripts en Python para calculo de indicadores tecnicos o backtesting, aprovechando su herencia del Qwen2.5-Coder.
- Chatbot de soporte para plataformas de trading: al ser un SLM de 1,5B, puede desplegarse en servidores modestos para responder consultas frecuentes sobre operaciones y funcionalidades.
- Generacion de snippets de estrategias de trading: util para prototipar reglas de entrada y salida en entornos de simulacion, con revision humana posterior.
- Extraccion y formateo de datos de mercado: el modelo puede transformar registros en bruto en estructuras JSON o tablas, si bien su contexto limitado (no confirmado) restringe el volumen por peticion.
- Educacion y formacion: respuestas explicativas sobre conceptos basicos de trading y programacion asociada, en ingles.
- Despliegue en edge o entornos con recursos limitados: su tamano de 1,5B permite ejecucion en GPU de consumo o incluso CPU con cuantizacion, para prototipos y demos.
- Filtrado y clasificacion de noticias financieras: tareas de etiquetado simple o resumen corto en ingles, con validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para los pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits (si se genera con herramientas externas): alrededor de 1 a 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: NVIDIA RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM en FP16, y en GPU de 4 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp u Ollama si se convierte a GGUF (no publicado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| axodusTrading-V1-1.5B-slm | 1,5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo de AxodusDAO se posiciona como una variante especializada del Qwen2.5-Coder-1.5B-Instruct, sin datos publicados que permitan comparar su rendimiento frente al modelo base. Los modelos de referencia de la tabla son alternativas de tamano similar con documentacion y evaluaciones publicas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce el sesgo introducido y la calidad de los datos.
- Riesgo de alucinacion: al ser un modelo de 1,5B ajustado con informacion limitada, la probabilidad de generar contenido incorrecto, especialmente en dominio financiero, es elevada.
- El modelo esta etiquetado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- La especializacion en trading no esta respaldada por evaluaciones publicadas; el nombre puede inducir a expectativas no contrastadas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de los datos de entrenamiento (no documentados).
- No se recomienda su uso en produccion para decisiones financieras sin supervision humana y validacion exhaustiva.
- El modelo se publico sobre una base cuantizada a 4 bits y se reentreno en FP16, lo que puede introducir degradaciones respecto al modelo original.
- Ausencia de informacion sobre tool calling y capacidades de agente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxodusDAO/axodusTrading-V1-1.5B-slm
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
