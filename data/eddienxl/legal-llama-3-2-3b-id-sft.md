# Eddienxl/legal-llama-3.2-3b-id-sft

## Resumen

legal-llama-3.2-3b-id-sft es un ajuste fino (SFT, supervised fine-tuning) del modelo Llama 3.2 3B Instruct, publicado por el usuario Eddienxl en Hugging Face. El nombre sugiere una especializacion en dominio legal y en indonesio ("id"), aunque la model card no documenta ni el dataset de entrenamiento ni los objetivos concretos del ajuste. Se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con transformers.

El modelo parte de la version cuantizada en 4 bits de Unsloth (unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit), sobre la que se aplico un entrenamiento supervisado utilizando las herramientas de Unsloth y TRL. Cuenta con 3.212.749.824 parametros (aproximadamente 3,2 mil millones), lo que lo situa en la gama de modelos pequenos aptos para inferencia en GPU de consumo.

Su relevancia practica es limitada: se trata de un experimento con 21 descargas y ningun "like" en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como ejemplo de pipeline de fine-tuning ligero con Unsloth, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128k tokens, pero el autor no lo confirma para este ajuste) |
| Tipos de cuantizacion | el autor no especifica; el modelo base de partida esta cuantizado en 4 bits (bnb-4bit); los pesos publicados son safetensors |
| Idiomas soportados | ingles (segun la model card); el sufijo "id" del nombre sugiere indonesio, pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de la familia Llama 3. El ajuste se realizo mediante SFT sobre la version Instruct del modelo, partiendo de los pesos cuantizados en 4 bits de Unsloth. El autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth y a la libreria TRL de Hugging Face, lo que apunta a un pipeline de LoRA o QLoRA con Unsloth, aunque no se detalla si los adaptadores se fusionaron con los pesos base ni que hiperparametros se emplearon.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni ninguna innovacion tecnica adicional. La model card es practicamente la plantilla por defecto de Unsloth, sin secciones de datos, evaluacion o limitaciones.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y matematicas a nivel de modelo pequeno (no evaluado en este ajuste).
- Soporte de tool calling y function calling: no documentado por el autor; el modelo base Llama 3.2 Instruct lo soporta, pero no hay confirmacion de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card solo declara ingles; el posible soporte de indonesio no esta verificado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Llama 3.2 3B es solo texto.

## Casos de uso

- Prototipado de asistentes legales en ingles: el nombre del modelo sugiere un ajuste orientado a dominio legal; puede emplearse para generar borradores de respuestas o resumenes de documentos, siempre con revision humana.
- Experimentacion academica con fine-tuning ligero: sirve como referencia de como ajustar Llama 3.2 3B con Unsloth y TRL en una sola GPU.
- Generacion de texto en entornos con recursos limitados: sus 3,2 mil millones de parametros permiten ejecucion en GPU de consumo, util para demos y pruebas internas.
- Base para un segundo ajuste: al estar en safetensors y licencia Apache 2.0, puede reutilizarse como punto de partida para especializaciones adicionales.
- Evaluacion comparativa de pipelines SFT: util para medir el impacto de un ajuste pequeno frente al modelo base en tareas concretas.
- Chatbot de dominio acotado en ingles: con contexto corto y preguntas frecuentes, puede desplegarse en prototipos de atencion al cliente, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en fp16 (3,2B parametros x 2 bytes) mas overhead de activaciones y cache KV; en cuantizacion 4 bits, en torno a 2-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090, RTX 3090 o RTX 4060 Ti 16 GB para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4/8 bits; en fp16 requiere al menos 8-10 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| legal-llama-3.2-3b-id-sft | 3,2B | no disponible | Apache 2.0 | Hugging Face (21 descargas) |
| Llama 3.2 3B Instruct | 3,2B | 128k tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| Qwen2.5 3B Instruct | 3,1B | 32k tokens (128k en variantes) | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8k tokens | Gemma Terms of Use | Hugging Face |

El ajuste de Eddienxl no aporta datos de rendimiento que permitan compararlo con estas alternativas; su principal diferencia es la especializacion (no documentada) y su condicion de experimento comunitario.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar el sesgo, la calidad ni la cobertura del ajuste.
- Riesgo de alucinacion elevado, especialmente en dominio legal, donde las respuestas erroneas pueden tener consecuencias graves.
- El modelo base de partida esta cuantizado en 4 bits, lo que puede degradar la calidad respecto al modelo original en fp16.
- Idioma declarado: solo ingles; el posible soporte de indonesio no esta verificado y podria ser deficiente.
- Longitud de contexto no confirmada para este ajuste.
- Sin benchmarks ni evaluaciones publicadas: no apto para produccion sin validacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; conviene revisar la compatibilidad antes de desplegar.
- Actividad minima en el repositorio (21 descargas, 0 likes): no hay senales de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eddienxl/legal-llama-3.2-3b-id-sft
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
