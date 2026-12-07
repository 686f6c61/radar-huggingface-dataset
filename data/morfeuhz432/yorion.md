# morfeuhz432/YORION

## Resumen

YORION es un adaptador LoRA publicado en Hugging Face por el usuario morfeuhz432, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se trata, por tanto, de un ajuste fino mediante SFT (supervised fine-tuning) y la libreria PEFT, no de un modelo entrenado desde cero. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, con un tamano de 0.0 GB, lo que sugiere que el artefacto es de dimensiones muy reducidas o que la subida no se completo correctamente.

La relevancia de esta ficha es limitada: la model card es la plantilla por defecto de Hugging Face sin rellenar, sin datos de entrenamiento, hiperparametros, evaluacion ni licencia. El modelo acumula 0 descargas y 0 likes, y no se ha publicado informacion sobre su proposito, dataset o rendimiento. Cualquier uso en produccion requeriria una evaluacion independiente por parte del integrador.

A nivel tecnico, hereda del modelo base Qwen2.5-1.5B-Instruct la arquitectura transformer decoder-only, una ventana de contexto de 32 768 tokens y capacidades multilingues, pero el adaptador en si no aporta informacion verificable sobre que comportamiento modifica ni con que datos fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible (el modelo base soporta multiples idiomas, incluido espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT (version 0.21.2 segun la model card) y TRL, sobre el checkpoint Qwen/Qwen2.5-1.5B-Instruct. La tecnica LoRA congela los pesos del modelo base e inserta matrices de baja dimension en determinadas capas, de modo que el adaptador se carga junto al modelo base en tiempo de inferencia. No se especifican el rango (r), el alpha, las capas objetivo ni la tasa de aprendizaje empleados.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos, la existencia de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La model card incluye la etiqueta sft, lo que indica un ajuste supervisado clasico, pero se desconoce si se aplicaron tecnicas de preferencia posteriores. Tampoco se documenta la infraestructura de computo ni el impacto ambiental.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, condicionado al ajuste SFT realizado (no documentado).
- Generacion de codigo y matematicas a nivel de modelo pequeno (1.5B), segun las capacidades del base.
- Soporte de tool calling y function calling heredado del base Qwen2.5-Instruct.
- Capacidades multilingues del modelo base (incluye espanol, ingles, chino y otros).
- No se documenta soporte de vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el adaptador se puede cargar sobre Qwen2.5-1.5B-Instruct con PEFT para experimentar con un tono o dominio concreto, siempre que se valide su comportamiento frente al base.
- Pruebas de concepto en entornos con recursos limitados: al ser un adaptador pequeno sobre un modelo de 1.5B, cabe en GPU de consumo y permite iterar sin infraestructura dedicada.
- Evaluacion comparativa de tecnicas LoRA: util como ejemplo practico de pipeline PEFT + TRL para quienes estudian ajuste fino eficiente.
- Generacion de texto asistida en local: integrable en herramientas tipo llama.cpp u Ollama tras fusionar el adaptador con el base y cuantizar.
- Filtrado o clasificacion de texto ligera: si el ajuste SFT se oriento a una tarea concreta (no documentada), podria emplearse en pipelines de preprocesado.
- Base para un segundo ajuste fino: el adaptador puede servir como punto de partida para experimentos posteriores, aunque sin documentacion su valor es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: aproximadamente 3 GB; en cuantizacion 4-bit, alrededor de 1 GB.
- El adaptador LoRA anade un consumo marginal (tipicamente decenas de MB) sobre el modelo base.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el base en cuantizacion; A100/H100 no son necesarias.
- Cabe en GPU de consumo sin problema gracias al tamano de 1.5B del modelo base.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; tras fusionar pesos, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YORION (este adaptador) | adaptador sobre 1.5B | 32 768 (heredado) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32 768 | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1.7B | 8 192 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.2B | 131 072 | Llama 3.2 Community License | Hugging Face |

El adaptador no aporta datos de rendimiento que permitan compararlo en calidad; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre datos, proposito, licencia ni evaluacion.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir los terminos del modelo base (Apache 2.0) con cautela.
- Riesgo de alucinacion inherente a un modelo de 1.5B, agravado por la falta de evaluacion del ajuste.
- Sesgos desconocidos: al no documentarse el dataset de SFT, no se pueden anticipar sesgos introducidos.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar correctamente subidos o que el artefacto es practicamente vacio; verificar antes de usarlo.
- Sin garantias de calidad ni soporte; no recomendable en produccion sin una evaluacion exhaustiva propia.
- El contexto de 32 768 tokens es el del modelo base, no una garantia de que el adaptador lo aproveche bien.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morfeuhz432/YORION
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
