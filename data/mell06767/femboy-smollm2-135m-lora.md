# mell06767/femboy-SmolLM2-135M-lora

## Resumen

femboy-SmolLM2-135M-lora es un adaptador LoRA entrenado sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado originalmente por Hugging Face. El adaptador lo publica el usuario mell06767 y su objetivo es ajustar el estilo de respuesta del modelo base hacia un registro conversacional concreto, entrenado a partir del dataset RaspizdAI/femboy-10k.

El modelo no pretende competir en capacidades generales: es un ejercicio de fine-tuning de estilo sobre una base muy pequena. La propia model card reconoce que el modelo base es diminuto y predominantemente angloparlante, y que el resultado en ruso es deficiente. Su relevancia es, por tanto, la de un ejemplo practico de personalizacion de un LLM pequeno mediante LoRA, no la de un modelo listo para produccion.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar efectivamente subidos o son de tamano despreciable. Cualquier evaluacion debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA |
| Parametros totales | 135 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M soporta 8192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion a 8 y 4 bits via herramientas externas) |
| Idiomas soportados | en, ru (segun la model card; el rendimiento en ruso es deficiente segun el propio autor) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. El entrenamiento consiste en un fine-tuning LoRA sobre el dataset RaspizdAI/femboy-10k, cuyo contenido no se detalla en la informacion disponible (numero de tokens, composicion y proceso de filtrado no especificados). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado de estilo.

No se documentan hiperparametros de entrenamiento (rank del LoRA, alpha, tasa de aprendizaje, numero de pasos, hardware utilizado). El autor indica que el modelo base es predominantemente ingles y que el ruso se degrada notablemente, lo que es coherente con un fine-tuning de estilo sobre una base pequena y mayoritariamente angloparlante. No se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo muy marcado, derivado del dataset de entrenamiento.
- Generacion de texto en ruso, aunque con calidad gramatical y semantica deficiente segun el propio autor.
- Respuestas multi-turno basicas, limitadas por el tamano del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a en y ru, con rendimiento desigual.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador sirve para experimentar con la personalizacion de estilo de un LLM pequeno antes de invertir en modelos mayores, gracias a su bajo coste de inferencia.
- Demostracion educativa de fine-tuning LoRA: util como ejemplo reproducible de como aplicar PEFT sobre SmolLM2-135M-Instruct con un dataset de estilo.
- Generacion de texto creativo de tono informal en ingles: adecuado para borradores de dialogos o ficcion ligera donde el estilo importa mas que la precision factual.
- Pruebas de pipeline de inferencia en CPU o GPU de gama baja: al tratarse de un modelo de 135M, cabe en entornos muy limitados y permite validar integraciones con transformers y PEFT.
- Investigacion sobre degradacion multilingue: el contraste entre el rendimiento en ingles y en ruso lo hace util para estudiar como el fine-tuning de estilo afecta a idiomas minoritarios en la base.
- Base para iteraciones posteriores: el autor indica que piensa corregir errores, por lo que puede servir como punto de partida para versiones mejoradas del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el modelo base de 135M; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor); llama.cpp, Ollama y vLLM requeririan fusionar el adaptador con el base y convertir a GGUF u otro formato, lo cual no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| femboy-SmolLM2-135M-lora | 135M (base) + LoRA | no disponible | apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en esta ficha | apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparacion se limita a parametros, licencia y disponibilidad porque no hay datos de rendimiento publicados para este adaptador. Frente al base, la diferencia es el estilo aprendido; frente a Qwen2.5-0.5B y TinyLlama, este adaptador ofrece menor capacidad general pero un estilo muy especifico.

## Limitaciones y advertencias

- Calidad linguistica baja en ruso: el propio autor reconoce que el modelo "habla ruso como si hubiera sufrido un derrame cerebral".
- Riesgo elevado de alucinacion y de respuestas incoherentes, inherente a un modelo base de 135M con un fine-tuning de estilo.
- Sesgos desconocidos: el dataset RaspizdAI/femboy-10k no esta descrito en detalle, por lo que no se pueden evaluar sesgos de contenido.
- Contexto y capacidades limitadas por el modelo base; no apto para tareas de razonamiento complejo, codigo o matematicas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la calidad del modelo hace impractical su uso en produccion.
- El repositorio muestra 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o el adaptador no esta correctamente subido; verificar antes de usarlo.
- El script de ejemplo de la model card contiene un identificador de repositorio distinto ("mel106767/femboy-lora-smollm") al del repositorio real, lo que puede provocar errores al cargarlo.
- No hay garantia de mantenimiento: el autor indica que corregira errores "si puede".

## Enlaces

- Hugging Face: https://huggingface.co/mell06767/femboy-SmolLM2-135M-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/RaspizdAI/femboy-10k
