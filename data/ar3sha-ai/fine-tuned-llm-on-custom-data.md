# ar3sha-ai/fine-tuned-llm-on-custom-data

## Resumen
`ar3sha-ai/fine-tuned-llm-on-custom-data` es un modelo de lenguaje experimental publicado por el usuario ar3sha-ai en Hugging Face. Se trata de un ajuste fino mediante LoRA/PEFT sobre `Qwen/Qwen2.5-0.5B-Instruct`, la variante instructiva de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba. El objetivo declarado es la generacion de respuestas de atencion al cliente para comercio electronico (pedidos, reembolsos, pagos, cancelaciones e incidencias de entrega).

El ajuste se realizo con un conjunto de datos propio de 120 ejemplos instruccion-respuesta durante 5 epocas, con 1.081.344 parametros entrenables, sobre GPU Tesla T4 de Kaggle. El repositorio no contiene informacion sobre el esquema de cuantizacion, la composicion del dataset ni evaluaciones. Por su naturaleza, es un artefacto de demostracion tecnica mas que un modelo listo para produccion, aunque su tamano reducido (0,5B) lo hace interesante para experimentar con adaptadores LoRA en entornos con recursos limitados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptadores LoRA |
| Parametros totales | ~494 millones (base Qwen2.5-0.5B); 1.081.344 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria PEFT) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only con normalizacion RMSNorm, atencion con query/key/value projections y RoPE, y una cabeza de lenguaje causal. Sobre esa base se aplico un ajuste fino parametrizado con LoRA (PEFT), que congela los pesos originales e introduce matrices de bajo rango entrenables. El autor indica que el entrenamiento se realizo en una GPU Tesla T4 de Kaggle, con 120 ejemplos de datos propios y 5 epocas.

No se especifican hiperparametros de LoRA (rango, alpha, dropout), la tasa de aprendizaje, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Dado el volumen de datos (120 ejemplos) y las 5 epocas, el ajuste parece orientado a demostrar el pipeline de fine-tuning mas que a la especializacion robusta en el dominio de atencion al cliente.

## Capacidades
- Generacion de texto conversacional en ingles (inferido del ejemplo de la model card, no confirmado explicitamente).
- Respuestas orientadas a soporte de comercio electronico: pedidos, reembolsos, pagos, cancelaciones e incidencias de entrega.
- Hereda capacidades generales de Qwen2.5-0.5B-Instruct: generacion de texto, respuesta a instrucciones y cierta capacidad de razonamiento y codigo residual.
- Soporte de chat multi-turno via plantilla de conversacion de Qwen2.5 (inferido de la base instruct).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no confirmadas en la informacion proporcionada (la base Qwen2.5 soporta multiples idiomas, pero el ajuste no lo documenta).

## Casos de uso
- Prototipado rapido de asistentes de atencion al cliente: el modelo puede responder a preguntas frecuentes sobre pedidos, reembolsos y cancelaciones, sirviendo como primera iteracion antes de invertir en un modelo mayor.
- Experimentacion con LoRA/PEFT: util para desarrolladores que quieren reproducir el pipeline de ajuste fino sobre una base pequena y medir el impacto de los adaptadores.
- Entornos de investigacion con hardware limitado: con 0,5B de parametros, cabe en GPUs consumer y permite ejecutar ciclos de fine-tuning y evaluacion en portatiles o T4.
- Educacion y demos de fine-tuning: ejemplo didactico completo de extremo a extremo (dataset, entrenamiento, publicacion en Hub).
- Clasificacion o enrutamiento de tickets de soporte: aunque no esta entrenado especificamente para clasificacion, puede usarse en conversaciones guiadas para categorizar incidencias.
- Generacion de borradores de respuestas en back-office: el modelo puede proponer textos que un agente humano revisa antes de enviarlos al cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en FP16/BF16: aproximadamente 1 GB de VRAM para los pesos del modelo base (0,5B parametros x 2 bytes), mas overhead del runtime.
- Inferencia cuantizada en 4 bits: aproximadamente 300-500 MB de VRAM (estimacion, no documentada).
- GPU consumer: cabe sobradamente en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas y CPU si se cuantiza.
- GPU de datacenter: no es necesaria; el entrenamiento se realizo en Tesla T4.
- Opciones de despliegue: transformers con PEFT, llama.cpp/GGUF (requiere conversion previa), Ollama (requiere conversion a GGUF), vLLM y TGI (compatibilidad parcial segun soporte PEFT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ar3sha-ai/fine-tuned-llm-on-custom-data` | ~0,5B + LoRA | No disponible | MIT | Hugging Face | Experimental, 120 ejemplos, sin benchmarks |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~0,5B | 32.768 tokens | Apache 2.0 (segun la base) | Hugging Face | Modelo base oficial, evaluado y mantenido |
| `Qwen/Qwen2.5-1.5B-Instruct` | ~1,5B | 32.768 tokens | Apache 2.0 (segun la base) | Hugging Face | Mas capacidad conversacional y multilingual |
| Otros LoRA publicos para soporte | Variable | Variable | Variable | Hugging Face | Sin datos especificos aportados |

El modelo no presenta mejoras documentadas frente a su base, por lo que no puede compararse en rendimiento con alternativas sin datos de evaluacion.

## Limitaciones y advertencias
- Modelo experimental: el propio autor advierte que las respuestas pueden ser genericas, inexactas o contener informacion no fundamentada.
- Alto riesgo de alucinacion: al estar ajustado con solo 120 ejemplos y 5 epocas, no hay evidencia de que haya aprendido patrones robustos del dominio.
- Dataset de entrenamiento no documentado: no se describe la distribucion, calidad ni cobertura de los ejemplos, lo que impide evaluar sesgos.
- Idiomas no confirmados: el ejemplo de la model card esta en ingles; no hay informacion sobre soporte de castellano u otros idiomas.
- Contexto no documentado en la ficha: no se indica si el adaptador conserva los 32.768 tokens de la base.
- Licencia MIT permite uso comercial, pero sin evaluaciones no se recomienda su uso en produccion sin validacion propia.
- Varios campos del Hub aparecen como no disponibles o vacios (descargas 0, likes 0, repo size 0.0 GB), lo que sugiere un artefacto recien subido sin datos de uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ar3sha-ai/fine-tuned-llm-on-custom-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
