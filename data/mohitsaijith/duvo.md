# mohitsaijith/Duvo

## Resumen
Duvo (identificador de repositorio `mohitsaijith/Duvo`, tambien referido en la model card como `duvo-sft-anthracite`) es un ajuste fino por supervisión (SFT) del modelo Gemma 3 de 4B en su variante instruct, partiendo concretamente del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/gemma-3-4b-it-unsloth-bnb-4bit`). Lo desarrolla el usuario mohitsaijith y se publica bajo el ecosistema de Hugging Face con la libreria transformers. El resultado es un modelo conversacional de aproximadamente 3.880 millones de parametros (3,88B) que hereda la arquitectura y capacidades del Gemma 3 base.

El modelo resuelve el caso tipico de especializacion ligera: adaptar un modelo de proposito general de tamano medio a un dominio o estilo concreto mediante entrenamiento supervisado con TRL y Unsloth, manteniendo un coste de inferencia contenido. Su relevancia radica en que demuestra el flujo de trabajo de fine-tuning accesible sobre hardware de consumo, aunque con informacion publica muy limitada sobre el dataset, los hiperparametros y los resultados.

La informacion disponible es escasa: no se documentan idiomas, licencia explicita, conjunto de datos de entrenamiento ni metricas de evaluacion. Esta ficha refleja fielmente lo publicado y marca como "no disponible" todo aquello que la model card no especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B instruct) |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 3 4B, no confirmada en la model card) |
| Tipos de cuantizacion | repo base en 4 bits (bnb-4bit); el repo incluye safetensors y GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card solo indica "licence: license", sin especificar) |
| Formato de pesos | safetensors, GGUF |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.15.0, Unsloth, PyTorch 2.11.0+cu130 |
| Modelo base | unsloth/gemma-3-4b-it-unsloth-bnb-4bit |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Gemma 3 4B instruct de Google, un transformer decoder-only con atencion multi-cabeza y las innovaciones propias de la familia Gemma 3. El ajuste se realiza sobre el checkpoint ya cuantizado en 4 bits de Unsloth, lo que implica que el entrenamiento parte de pesos comprimidos con bitsandbytes; esta practica es habitual en flujos de QLoRA/SFT de bajo coste, aunque la model card no especifica si se aplico LoRA o un ajuste completo.

El entrenamiento se realizo con SFT (supervised fine-tuning) mediante TRL 1.15.0 y Transformers 4.56.2 sobre PyTorch 2.11.0. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, ni hiperparametros como learning rate, epochs o rango de LoRA. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio pipeline de Unsloth y TRL.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada del Gemma 3 4B instruct.
- Razonamiento y respuesta a instrucciones en formato chat (la model card muestra un ejemplo con rol "user").
- Capacidades multilingues del base Gemma 3: no confirmadas explicitamente para este ajuste.
- Posible soporte de tool calling y funciones: no confirmado en la model card.
- Capacidades de vision: no confirmadas (Gemma 3 4B dispone de variantes multimodales, pero no se especifica si este ajuste las conserva).
- Modo thinking: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso
- Asistente conversacional especializado: el modelo puede gestionar dialogos multi-turno en el dominio para el que fue ajustado, partiendo de la base instruct de Gemma 3 4B y su ventana de contexto heredada.
- Prototipado rapido de chatbots: al ser un modelo de 3,88B en formato safetensors y GGUF, permite desplegar un asistente en una sola GPU de consumo para pruebas de concepto.
- Fine-tuning incremental: sirve como punto de partida para nuevos ajustes SFT con TRL y Unsloth, al estar ya preparado en el ecosistema de estas herramientas.
- Generacion de texto asistida en local: su tamano permite ejecucion offline en portatiles con GPU, util para entornos con requisitos de privacidad.
- Experimentacion academica: util como caso de estudio de SFT sobre checkpoints cuantizados en 4 bits y su impacto en la calidad final.
- Evaluacion comparativa de pipelines: sirve para medir el efecto de entrenar sobre pesos bnb-4bit frente a entrenar sobre pesos completos y luego cuantizar.
- Integracion en pipelines de transformers: la model card incluye un ejemplo con `pipeline("text-generation")`, lo que facilita su inclusion en flujos existentes de Hugging Face.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: en torno a 8 GB para los 3,88B parametros (2 bytes por parametro), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 2,5-3 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para despliegue en servidor y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4 bits; en FP16 requiere al menos 10-12 GB para contexto amplio.
- Opciones de despliegue: transformers (soporte nativo), llama.cpp y Ollama mediante los pesos GGUF incluidos, vLLM y TGI para serving (compatibilidad no verificada en la model card).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Duvo (mohitsaijith) | 3,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Gemma 3 4B IT (Google) | 4B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face, muy extendido |
| Qwen2.5 3B Instruct | 3,09B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face, amplia adopcion |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun model card oficial) | MIT | Hugging Face, amplia adopcion |

Duvo se posiciona como un ajuste derivado de Gemma 3 4B, por lo que su comparacion natural es con el propio base y con modelos de tamano similar como Qwen2.5 3B o Phi-3.5-mini. La diferencia clave es que Duvo carece de documentacion publica sobre licencia, idiomas y rendimiento, mientras que las alternativas cuentan con fichas completas y amplia validacion comunitaria.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; hereda los sesgos del Gemma 3 base, no evaluados en este ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: no especificadas; se desconoce si el ajuste degrada capacidades multilingues del base.
- Restricciones de licencia: la licencia no esta claramente definida ("licence: license"), lo que impide confirmar el uso comercial; conviene contactar con el autor antes de produccion.
- Entrenamiento sobre pesos cuantizados en 4 bits: puede introducir perdida de calidad frente a un SFT sobre pesos completos.
- Cero descargas y un solo like: modelo sin validacion comunitaria, sin garantias de robustez.
- Dataset de entrenamiento no documentado: riesgo de sobreajuste a un dominio desconocido y de comportamiento impredecible fuera de el.
- Sin benchmarks: imposible comparar su rendimiento real con el base o con alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/mohitsaijith/Duvo
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
