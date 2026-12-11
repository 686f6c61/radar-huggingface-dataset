# choisongjun/Qwen3-8B-SFT

## Resumen

Qwen3-8B-SFT es un ajuste fino supervisado (SFT) publicado por el usuario choisongjun sobre el modelo base Qwen/Qwen3-4B de Alibaba Qwen. A pesar del nombre comercial "8B" que aparece en el identificador del repositorio, la model card y los metadatos de Hugging Face confirman que el modelo base es Qwen3-4B, por lo que el numero real de parametros corresponde a la variante de 4 mil millones de parametros y no a 8. Esta discrepancia entre nombre y tamano es la advertencia mas importante para cualquier evaluador.

El modelo se ha entrenado con la libreria TRL (version 1.20.0) mediante aprendizaje supervisado sobre pares instruccion-respuesta, partiendo de los pesos de Qwen3-4B. No se documentan en la informacion disponible ni el dataset de entrenamiento, ni el numero de tokens, ni los hiperparametros, ni los resultados de evaluacion. El repositorio ocupa 0,3 GB, lo que es coherente con pesos en safetensors de un modelo de 4B en cuantizacion o con un subconjunto de los pesos, no con un modelo de 8B en precision completa.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de ajuste fino comunitario derivado de la familia Qwen3, util para quien quiera evaluar la trazabilidad de checkpoints publicados en Hugging Face y entender que la etiqueta del repositorio no siempre coincide con la arquitectura real. Cualquier uso en produccion deberia partir de una verificacion manual de los pesos y de una evaluacion propia, dado que no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; detalles no disponibles en la model card) |
| Parametros totales | 4B (segun modelo base Qwen/Qwen3-4B; el nombre del repo indica 8B pero no coincide con el base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF ni AWQ publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin concretar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT de Qwen3-4B, un transformer decoder-only de la familia Qwen3. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, uso de RoPE, etc.), por lo que cualquier dato al respecto debe consultarse en la ficha del modelo base. Tampoco se especifica si el base Qwen3-4B incorpora modo de razonamiento explicito con etiquetas think, aunque es una caracteristica conocida de la familia Qwen3 y probablemente se hereda.

El entrenamiento se realizo con TRL 1.20.0, Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se documentan el dataset, el numero de ejemplos, la longitud de secuencia, la tasa de aprendizaje, el numero de epocas ni si hubo etapas posteriores de RLHF o DPO. Tampoco se indica si se congelaron capas o se entreno el modelo completo. La unica innovacion tecnica reseñable es el uso de Trackio para el seguimiento de experimentos, con un enlace publico al panel de entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat, ya que la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`.
- Razonamiento y respuesta a preguntas abiertas, segun el ejemplo de la model card sobre una maquina del tiempo.
- Capacidades heredadas de Qwen3-4B: se espera generacion de codigo, matematicas y razonamiento multilingue, aunque no estan verificadas ni documentadas en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; probablemente heredado del base, pero sin garantia.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo de razonamiento con etiquetas think: no documentado en esta ficha; posible herencia de Qwen3.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo se puede cargar con `pipeline("text-generation")` y `device_map="auto"` en una sola GPU, lo que permite montar un chatbot de prueba en minutos sin infraestructura dedicada.
- Experimentacion academica con SFT: sirve como punto de partida para comparar el efecto de distintos datasets de instrucciones sobre un mismo base Qwen3-4B, ya que el checkpoint esta publicado y es reproducible con TRL.
- Evaluacion de la trazabilidad de checkpoints comunitarios: util para demostrar por que conviene verificar el campo `base_model` antes de asumir el tamano que sugiere el nombre del repositorio.
- Generacion de texto creativo y lluvia de ideas: el ejemplo de la model card sugiere un uso orientado a preguntas abiertas y reflexivas, adecuado para herramientas de escritura asistida.
- Fine-tuning adicional sobre dominio especifico: al ser un checkpoint intermedio, se puede continuar el entrenamiento con SFT o DPO sobre datos propios para tareas concretas de clasificacion o extraccion.
- Base para demos en Hugging Face Spaces: el tamano de 4B y el formato safetensors permiten desplegar una demo en GPU consumer o en Inference Endpoints de gama baja, aunque el repo de 0,3 GB sugiere que podria requerir verificacion previa de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4B en transformers, se necesita aproximadamente 8-10 GB en fp16 y 4-6 GB en cuantizacion de 8 bits, pero el repositorio de 0,3 GB no permite confirmar que los pesos esten completos.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base, una RTX 4090 (24 GB) o una A100 (40/80 GB) serian suficientes para fp16 sin cuantizar.
- Cabe en GPU consumer: probablemente si, en tarjetas con 8 GB o mas si se cuantiza, pero no confirmado por el autor.
- Opciones de despliegue: transformers con `pipeline` (unica opcion documentada). No hay pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion. vLLM y TGI no estan documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| choisongjun/Qwen3-8B-SFT | 4B (base Qwen3-4B) | no disponible | no disponible | Hugging Face, safetensors | SFT comunitario, sin benchmarks |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, safetensors | Modelo base oficial de Alibaba Qwen |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, safetensors | Variante oficial de 8B, distinta del checkpoint aqui descrito |
| Meta-Llama-3.1-8B-Instruct | 8B | 128k (segun ficha oficial) | Llama 3.1 Community License | Hugging Face, amplio ecosistema | Alternativa de tamano similar con licencia conocida |

La comparativa se limita a modelos de la misma familia y a un competidor de tamano similar; no se dispone de datos de rendimiento del checkpoint para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Discrepancia entre el nombre del repositorio ("8B") y el modelo base real (Qwen3-4B): cualquier evaluacion debe asumir 4B parametros, no 8B.
- El repositorio ocupa solo 0,3 GB, lo que es anormalmente pequeno para un modelo de 4B en safetensors fp16 (que rondaria 8 GB). Es posible que los pesos esten incompletos, en una cuantizacion no documentada o que el repo contenga solo adaptadores; conviene verificar la integridad antes de usarlo.
- No hay informacion sobre el dataset de entrenamiento, por lo que se desconocen sesgos inducidos y posibles problemas de calidad o toxicidad.
- Riesgo de alucinacion: no evaluado; al ser un SFT sin etapa de RLHF documentada, es probable que el modelo no este alineado para rechazar peticiones daninas.
- Licencia no concretada: la model card incluye `licence: license` sin especificar terminos, lo que impide confirmar si el uso comercial esta permitido. Ademas, la licencia del base Qwen3-4B condiciona la del derivado.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue sin evaluacion propia.
- Sin benchmarks: no hay evidencia publicada de mejora frente al base Qwen3-4B, por lo que el SFT podria no aportar ventajas medibles.
- Fecha de creacion en 2026 y cero descargas: el checkpoint es muy reciente y no ha sido validado por la comunidad.
- No hay pesos GGUF ni cuantizaciones publicadas, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/choisongjun/Qwen3-8B-SFT
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Panel de entrenamiento en Trackio: https://choisongjun-Qwen3-8B-SFT.hf.space?project=huggingface&runs=choisongjun-1796954505&sidebar=collapsed
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Trackio: https://github.com/gradio-app/trackio
