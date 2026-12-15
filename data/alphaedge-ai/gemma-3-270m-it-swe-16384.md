# alphaedge-ai/gemma-3-270m-it-swe-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-swe-16384` es una version recortada (trimmed) de `google/gemma-3-270m-it`, optimizada para sueco mediante la reduccion del vocabulario de 262.144 a 16.384 tokens. El modelo resultante conserva la arquitectura Gemma 3 de texto, pero reduce sus parametros totales de 268.098.176 a 110.811.776, lo que supone un 58,67 % menos de peso y un repositorio de solo 0,2 GB.

La tecnica de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo, identificados mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo conversacional muy ligero, adecuado para despliegues en entornos con recursos muy limitados y para tareas en sueco, aunque degradado para otros idiomas.

Su relevancia practica radica en que permite ejecutar un modelo de la familia Gemma 3 en hardware de consumo muy modesto (incluso CPU o GPUs integradas), a costa de renunciar a cobertura multilingue amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar) |
| Idiomas soportados | sueco (`sv`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a generacion de texto y conversacion. No se ha reentrenado desde cero: la adaptacion consiste en una reduccion del vocabulario a 16.384 tokens (un 93,75 % menos que los 262.144 originales) y el consiguiente recorte de la matriz de embeddings, lo que explica la reduccion del 58,67 % en parametros totales.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al sueco. No se dispone de informacion sobre el proceso de ajuste posterior al recorte (fine-tuning de recuperacion), datos de entrenamiento adicionales, ni si hubo RLHF o DPO en esta variante. La model card indica que el modelo deberia comportarse de forma similar al original en sueco, pero puede degradarse en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.

## Capacidades

- Generacion de texto conversacional en sueco, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base `gemma-3-270m-it`.
- Generacion de codigo y matematicas de forma limitada, condicionada por el tamano reducido del modelo y el vocabulario recortado.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: restringidas al sueco; el resto de idiomas puede degradarse por la eliminacion de tokens.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es solo de texto.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con una huella de memoria muy reducida, adecuado para entornos donde el coste por instancia es critico y el dominio linguistico es exclusivamente sueco.
- Clasificacion y etiquetado de texto en sueco: con 110 M de parametros puede ejecutarse en CPU para tareas de moderacion, categorizacion o extraccion de entidades en pipelines de bajo coste.
- Generacion de resumenes de documentos suecos: util para resumir articulos, correos o informes en sueco en entornos con recursos limitados, aceptando la perdida de calidad frente al modelo original.
- Prototipado rapido en local: al ocupar 0,2 GB en safetensors, permite experimentar con la familia Gemma 3 en portatiles o maquinas sin GPU dedicada.
- Asistentes embebidos en dispositivos: su tamano reducido lo hace viable para integraciones en dispositivos con poca memoria (edge), siempre que el usuario final se comunique en sueco.
- Educacion e investigacion sobre trimming: sirve como caso practico para estudiar el impacto de la reduccion de vocabulario en el rendimiento de modelos pequenos, comparandolo con el original de 268 M de parametros.
- Generacion de texto en pipelines de bajo throughput: para tareas por lotes en sueco donde la latencia no es critica y el coste de infraestructura debe minimizarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (110 M de parametros, ~0,22 GB de pesos) y aun menor en cuantizaciones de 8 o 4 bits; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, integradas modernas) e incluso en Raspberry Pi o dispositivos edge.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con safetensors; no se menciona soporte especifico de GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-swe-16384 | 110,8 M | no disponible | sueco | Gemma Terms of Use | Hugging Face (37 descargas) |
| google/gemma-3-270m-it | 268,1 M | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la familia Gemma 3 | no disponible | no disponible | segun idioma | Gemma Terms of Use | Hugging Face (segun variante) |

La comparativa principal es frente al modelo base original: el trimmed reduce un 58,67 % los parametros y un 93,75 % el vocabulario, a cambio de perder cobertura multilingue y potencialmente calidad en tareas fuera del sueco. No se dispone de datos de benchmarks para comparar el rendimiento numerico entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `gemma-3-270m-it`; no se documentan analisis especificos de sesgo en la informacion disponible.
- Riesgo de alucinacion: presente, como en cualquier modelo de 110 M de parametros; la reduccion de vocabulario puede aumentar errores en dominios tecnicos.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para sueco; el rendimiento en otros idiomas puede degradarse notablemente por la eliminacion de tokens no frecuentes en sueco. La longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos antes de uso comercial.
- Caveats para produccion: la model card advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas; conviene validar en el dominio concreto antes de desplegar. El numero de descargas (37) y likes (0) es bajo, por lo que no hay evidencia comunitaria extensa de calidad.
- Al ser un modelo derivado y recortado, no se garantiza paridad de comportamiento con el original ni se documenta si hubo ajuste posterior al trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-swe-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3 (arXiv): https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
