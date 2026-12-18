# CometLab/NikitaAI

## Resumen

NikitaAI es un adaptador LoRA (PEFT) desarrollado por CometLab sobre el modelo base Qwen/Qwen3-4B, orientado a generacion de texto conversacional en ruso. No es un modelo autonomo: requiere cargar el modelo base Qwen3-4B y aplicar el adaptador mediante la libreria `peft`. El adaptador fue entrenado sobre un conjunto de dialogos denominado NikitaAI, que combina un personaje conversacional con escenarios de la plataforma EventFlow.

El adaptador emplea un rango LoRA de r=8 con alpha=16 y aplica las matrices de adaptacion sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque feed-forward (gate, up, down). El numero de parametros entrenables es de aproximadamente 16,5 millones, lo que representa una fraccion minima del modelo base de 4B parametros. El repositorio ocupa 0,1 GB en formato PEFT (`adapter_config.json` y `adapter_model.safetensors`).

Su relevancia es limitada y muy especifica: se trata de un ajuste de personaje para un caso de uso concreto en ruso, con un volumen de descargas muy bajo (19) y sin datos publicados de evaluacion. Resulta util como ejemplo de adaptacion ligera de LoRA sobre Qwen3-4B, pero no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3-4B |
| Parametros totales | Modelo base 4B; adaptador ~16,5M entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ruso (segun la model card); el modelo base Qwen3-4B es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros. La adaptacion LoRA utiliza rango r=8 y alpha=16, con matrices aplicadas a las proyecciones q_proj, k_proj, v_proj y o_proj de la atencion, asi como a gate_proj, up_proj y down_proj del bloque feed-forward. El conjunto de parametros entrenables asciende a aproximadamente 16,5 millones.

El entrenamiento se realizo sobre un dataset de dialogos NikitaAI que combina un personaje conversacional con escenarios de EventFlow. La model card indica que los datos tienen caracter sintetico y un volumen reducido. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ruso, orientada a un personaje concreto y a escenarios de EventFlow.
- Soporte de chat multi-turno mediante la plantilla de chat del modelo base (`apply_chat_template`).
- Hereda las capacidades del modelo base Qwen3-4B (razonamiento, codigo, matematicas, multilingue) en la medida en que el adaptador LoRA no las degrade, aunque no hay evaluacion que lo confirme.
- No se documenta soporte especifico de tool calling, function calling, agentes o modos de razonamiento extendido en el adaptador.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Prototipado de personajes conversacionales en ruso: el adaptador permite desplegar un asistente con una personalidad definida cargando Qwen3-4B y el LoRA, sin reentrenar el modelo base.
- Pruebas de concepto de ajuste LoRA sobre Qwen3-4B: sirve como referencia tecnica para equipos que quieran replicar el pipeline PEFT con r=8 y alpha=16 sobre las mismas proyecciones.
- Simulacion de escenarios de EventFlow: el adaptador fue entrenado con esos escenarios, por lo que puede emplearse en demos internas de ese dominio concreto.
- Integracion en pipelines de `transformers` + `peft`: el codigo de la model card muestra la carga directa con `PeftModel.from_pretrained`, adecuada para entornos de investigacion.
- Generacion de respuestas conversacionales de bajo coste: al ser un adaptador de 0,1 GB, el almacenamiento y la distribucion son minimos frente a un modelo completo.
- Evaluacion comparativa de adaptadores LoRA: puede usarse como caso base para medir el impacto de ajustes de personaje sobre el modelo Qwen3-4B en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-4B. En precision completa (fp16/bf16) se estiman en torno a 8-9 GB; con cuantizacion de 8 bits, aproximadamente 4-5 GB; con cuantizacion de 4 bits, en torno a 2,5-3 GB. El adaptador LoRA anade una sobrecarga minima (del orden de decenas de MB).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16/bf16.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: `transformers` + `peft` (segun la model card), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CometLab/NikitaAI (LoRA sobre Qwen3-4B) | 4B base + ~16,5M adaptador | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (19 descargas) |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Benchmarks publicados por el autor del modelo base | Apache-2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B base + adaptador variable | No disponible | Sin benchmarks publicados | Variable | Hugging Face |

La comparativa directa con alternativas especificas no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3-4B, NikitaAI anade un ajuste de personaje en ruso a cambio de una sobrecarga minima de parametros y almacenamiento.

## Limitaciones y advertencias

- El adaptador no es una modelo autonomo: solo funciona junto con Qwen/Qwen3-4B.
- La model card advierte de posibles errores facticos y de mezcla de estilos debido al volumen reducido y al caracter sintetico de los datos de entrenamiento.
- Riesgo de alucinacion heredado del modelo base y no mitigado por el adaptador.
- El idioma objetivo es el ruso; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay evaluacion cuantitativa publicada que permita estimar la calidad del ajuste.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene un volumen de descargas muy bajo (19) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion y actualizacion registrada (diciembre de 2026) debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/CometLab/NikitaAI
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
