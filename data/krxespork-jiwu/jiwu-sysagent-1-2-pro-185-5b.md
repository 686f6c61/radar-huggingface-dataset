# KRxEspork-JiWu/JiWu-SysAgent-1.2-Pro-185.5b

## Resumen

JiWu-SysAgent-1.2-Pro-185.5b es un modelo de lenguaje de gran escala publicado en Hugging Face por el colectivo KRxEspork-JiWu, especializado en chino tradicional y orientado a Taiwan. Se trata de un fine-tune del modelo JiWu-SysAgent-158b-1.2-flash-Lite, lo que indica una iteracion "Pro" sobre una familia previa de modelos de tipo agente de sistemas. El nombre sugiere un enfoque en tareas de orquestacion y razonamiento multi-paso (SysAgent), y el sufijo 185.5b indica el numero de parametros totales.

La ficha publica del modelo es extremadamente escasa: no se detallan arquitectura interna, composicion del dataset de entrenamiento, regimen de alineacion ni resultados de benchmarks. La informacion disponible se limita a los metadatos de Hugging Face: licencia Apache 2.0, idioma declarado zh, formato compatible con transformers y acceso restringido mediante gated access. El modelo aparece creado a finales de noviembre de 2026 y actualizado en diciembre de 2026, sin descargas ni interacciones registradas en el momento de la consulta.

Por su tamano (185.500 millones de parametros) y su caracter de fine-tune sobre una variante "flash-Lite", resulta relevante para quienes siguen la familia JiWu o necesitan un modelo de razonamiento en chino tradicional con licencia permisiva. No obstante, la ausencia de documentacion tecnica publica limita seriamente su evaluacion previa a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; presumiblemente transformer denso o MoE, no confirmado) |
| Parametros totales | 185.5B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino; variante tradicional orientada a Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (compatible con transformers; safetensors presumible, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La etiqueta `transformers` en Hugging Face confirma compatibilidad con la libreria de Hugging Face, pero no especifica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura hibrida o cualquier otra variante. El nombre "185.5b" indica el numero total de parametros, pero no se detalla cuantos estarian activos por token en caso de ser MoE.

Respecto al entrenamiento, el modelo se presenta como un fine-tune del checkpoint `KRxEspork-JiWu/JiWu-SysAgent-158b-1.2-flash-Lite`, segun los metadatos `base_model` y `base_model:finetune`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otra forma de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en chino tradicional, con orientacion declarada al mercado de Taiwan.
- Razonamiento multi-paso y orquestacion de tareas de tipo agente, segun sugiere el nombre SysAgent.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Vision o audio: no disponibles.
- Capacidades multilingues: limitadas a zh segun los metadatos; no se declaran otros idiomas.
- Modo de razonamiento extendido (thinking mode): no confirmado.

## Casos de uso

- Automatizacion de tareas de sistema en entornos taiwaneses: el modelo puede integrarse en pipelines que requieran instrucciones y respuestas en chino tradicional, aprovechando su entrenamiento declarado para ese idioma.
- Asistencia tecnica en chino tradicional: atencion a usuarios que requieran respuestas en zh-TW, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion adicionales.
- Fine-tuning posterior sobre dominios verticales: al ser un modelo base con licencia permisiva, puede servir como punto de partida para ajustes especificos en legal, sanitario o financiero en Taiwan.
- Investigacion en agentes de sistemas: util para experimentar con orquestacion de herramientas y razonamiento multi-paso en un modelo de gran escala con licencia abierta.
- Despliegue en infraestructura propia: la licencia Apache 2.0 permite servir el modelo internamente sin las limitaciones de licencias comunitarias mas restrictivas.
- Evaluacion comparativa de la familia JiWu: util para investigadores que quieran medir la evolucion entre la variante flash-Lite y esta variante Pro sobre las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 371 GB solo para pesos (185.5B x 2 bytes), mas overhead de activaciones y KV cache. Requiere multiples aceleradores.
- VRAM estimada en cuantizacion de 8 bits: en torno a 185 GB, lo que exige al menos 3 GPU de 80 GB o configuraciones equivalentes.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 93 GB, viable en 2 GPU de 80 GB o en configuraciones multi-GPU consumer (por ejemplo, 4 x RTX 4090 de 24 GB), aunque con limitaciones de throughput.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200 o clusters multi-GPU. No cabe en una unica GPU consumer.
- Despliegue: vLLM, TGI, TensorRT-LLM o llama.cpp (si se generan pesos GGUF, no confirmados). Ollama solo seria viable con cuantizaciones agresivas y hardware multi-GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| JiWu-SysAgent-1.2-Pro-185.5b | 185.5B | no disponible | Apache 2.0 | zh | Gated en Hugging Face |
| JiWu-SysAgent-158b-1.2-flash-Lite (modelo base) | 158B (segun nombre) | no disponible | no disponible | zh | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. La ausencia de benchmarks publicos y de especificaciones detalladas impide contrastar rendimiento, contexto o calidad frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Documentacion tecnica practicamente inexistente: no hay model card detallada, paper, blog ni repositorio asociado en la informacion disponible.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la evaluacion.
- Idioma limitado a chino (zh): no se declaran capacidades multilingues; su uso en castellano u otros idiomas no esta respaldado.
- Riesgo de alucinacion: no cuantificado ni documentado; como en cualquier LLM de gran escala, debe asumirse un riesgo no trivial, especialmente en dominios especializados.
- Sesgos conocidos: no documentados. Al estar orientado a Taiwan y entrenado presumiblemente con datos en chino tradicional, puede heredar sesgos regionales y culturales no evaluados.
- Ausencia de benchmarks: imposible validar calidad, razonamiento o seguridad antes de un despliegue en produccion.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los pesos distribuidos no incorporen restricciones adicionales derivadas del modelo base (no documentadas).
- Modelo sin traccion publica: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que existan reportes de la comunidad sobre su comportamiento real.
- Fecha de creacion futura respecto a la mayoria de modelos conocidos (noviembre de 2026): conviene verificar la autenticidad y procedencia del checkpoint antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.2-Pro-185.5b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-158b-1.2-flash-Lite
- Perfil del autor: https://huggingface.co/KRxEspork-JiWu
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
