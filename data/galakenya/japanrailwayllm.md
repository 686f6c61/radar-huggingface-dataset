# galakenya/JapanRailwayLLM

## Resumen

JapanRailwayLLM es un ajuste fino (fine-tuning) del modelo Gemma 2 de 9B en su variante instruct, desarrollado por el usuario galakenya y publicado en Hugging Face. El modelo parte de la version cuantizada a 4 bits de Unsloth (`unsloth/gemma-2-9b-it-bnb-4bit`) y se ha entrenado mediante Supervised Fine-Tuning (SFT) con la libreria TRL, segun indica la propia model card. El nombre sugiere una especializacion en tematica ferroviaria japonesa, aunque la model card no documenta la composicion del dataset de entrenamiento.

Con 9.241.705.984 parametros (dato extraido de los pesos en safetensors) y un repositorio de 38.4 GB, el modelo hereda la arquitectura transformer decoder-only de Gemma 2, con las capacidades multilingues e instruct del modelo base de Google. La relevancia de esta publicacion es limitada: se trata de un experimento de ajuste fino con muy poca traccion (12 descargas y 0 likes en el momento de la consulta) y sin documentacion tecnica sustantiva.

La informacion disponible es escasa: no se especifican la licencia, los idiomas soportados, la longitud de contexto efectiva tras el ajuste ni los datos de entrenamiento. Cualquier evaluacion en produccion deberia partir de la validacion empirica del modelo y de las condiciones de uso del modelo base Gemma 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2 9B) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Gemma 2 soporta hasta 8.192 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible en el repo; el modelo base de partida estaba en bnb 4-bit |
| Idiomas soportados | No disponible (el modelo base Gemma 2 es multilingue; no confirmado para este ajuste) |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | unsloth/gemma-2-9b-it-bnb-4bit |
| Metodo de entrenamiento | SFT con TRL 1.15.0 |
| Tamano del repositorio | 38.4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 9B: un transformer decoder-only denso con atencion por ventanas alternada (local/global), normalizacion RMSNorm y activaciones GeGLU, disenado por Google DeepMind. No se ha modificado la arquitectura; el trabajo consiste exclusivamente en un ajuste fino supervisado sobre la variante instruct cuantizada a 4 bits de Unsloth.

El entrenamiento se realizo con Supervised Fine-Tuning (SFT) mediante TRL 1.15.0, sobre Transformers 5.16.1, PyTorch 2.11.0+cu128 y Datasets 4.8.5. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF/DPO posteriores ni hiperparametros relevantes. Tampoco se detalla si el ajuste se realizo sobre los pesos cuantizados o si se desquantizo previamente; el repo publica pesos en safetensors de 38.4 GB, compatibles con el tamano de un modelo de 9B en precision de 16 bits.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento y respuesta a preguntas, heredados del modelo base Gemma 2 9B instruct.
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base.
- Capacidades multilingues heredadas de Gemma 2 (no verificadas para este ajuste).
- Posible especializacion en tematica ferroviaria japonesa segun el nombre del modelo; no documentada en la model card.
- Soporte de tool calling y function calling: no documentado.
- Modo thinking o razonamiento extendido: no documentado.
- Vision y audio: no soportado (Gemma 2 9B es solo texto).

## Casos de uso

- Asistente conversacional especializado en ferrocarriles japoneses: el modelo podria emplearse para responder consultas sobre lineas, horarios o cultura ferroviaria nipona, si el dataset de ajuste cubre esa tematica; requiere validacion empirica previa.
- Prototipado rapido de chatbots de dominio: al ser un ajuste SFT sobre Gemma 2 9B, sirve como base para experimentar con personalizacion tematica en entornos de investigacion con presupuesto de computo moderado.
- Generacion de texto asistida en japones: si el ajuste preserva las capacidades multilingues del modelo base, podria usarse para redaccion y traduccion en contextos ferroviarios.
- Fine-tuning posterior (continuado): el repo publica pesos completos en safetensors, lo que permite reutilizarlos como punto de partida para nuevos ajustes con LoRA o QLoRA.
- Evaluacion comparativa de tecnicas de SFT: util como caso de estudio de pipelines TRL + Unsloth sobre modelos Gemma 2.
- Educacion e investigacion: material para estudiar como un ajuste de dominio afecta al rendimiento general de un modelo instruct de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-20 GB para los pesos, mas overhead de KV cache y activaciones (20-24 GB en la practica).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 10-12 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF/AWQ/GPTQ): aproximadamente 6-8 GB.
- GPU recomendadas para FP16: NVIDIA A100 40/80 GB, H100, L40S, RTX A6000.
- GPU consumer: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado; en RTX 3090 (24 GB) con margen ajustado; en GPUs de 8-12 GB solo con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers (soporte nativo), vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), SGLang.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JapanRailwayLLM | 9,24 B | No disponible (base: 8.192) | No disponible | Hugging Face |
| google/gemma-2-9b-it | 9,24 B | 8.192 tokens | Gemma Terms of Use | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face |

El modelo no aporta mejoras documentadas frente a su base; su interes radica en la especializacion tematica, no verificada. Frente a Mistral 7B y Llama 3.1 8B, ofrece menor contexto declarado (heredado de Gemma 2) y una licencia no explicitada, lo que complica su adopcion comercial frente a alternativas con licencias claras.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar la calidad, cobertura ni posibles sesgos introducidos.
- Licencia no especificada en la model card ("licence: license"), lo que impide determinar si el uso comercial esta permitido; ademas, el modelo base Gemma 2 esta sujeto a los Gemma Terms of Use.
- Riesgo de olvido catastrofico (catastrophic forgetting): un SFT sobre un modelo de 9B con dataset no documentado puede degradar capacidades generales como codigo o matematicas.
- Riesgo de alucinacion inherente a los modelos de 9B, potencialmente agravado por la especializacion tematica.
- Idiomas soportados no confirmados; el ajuste podria haber reducido el rendimiento multilingue del modelo base.
- Longitud de contexto efectiva tras el ajuste no verificada.
- Sin benchmarks publicados ni evaluaciones independientes; no recomendable para produccion sin validacion previa.
- Traccion minima (12 descargas, 0 likes): sin comunidad que reporte incidencias ni mejoras.
- El autor no documenta hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galakenya/JapanRailwayLLM
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Gemma 2 9B instruct original: https://huggingface.co/google/gemma-2-9b-it
- Repositorio TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
