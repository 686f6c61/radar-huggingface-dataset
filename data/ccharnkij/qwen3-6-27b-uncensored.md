# ccharnkij/Qwen3.6-27B-Uncensored

## Resumen

Qwen3.6-27B-Uncensored es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.6-27B, publicado por el usuario ccharnkij en Hugging Face. El objetivo declarado es eliminar los filtros de seguridad y los comportamientos de rechazo del modelo base, permitiendo respuestas abiertas, incluido contenido para adultos. Mantiene la naturaleza multimodal texto-imagen del modelo original.

El modelo conserva la arquitectura del Qwen3.6-27B subyacente, con 27.356.728.560 parametros totales (unos 27,36 mil millones) y un repositorio de 54,7 GB en formato safetensors. La model card no detalla la arquitectura interna, la longitud de contexto ni el proceso de entrenamiento, por lo que estos datos se marcan como no disponibles.

Su relevancia es limitada y muy especifica: se dirige a investigadores que necesitan estudiar el comportamiento de modelos sin alineacion de seguridad, no a despliegues de produccion convencionales. Con solo 19 descargas y 0 likes en el momento de la consulta, es un modelo de nicho con escasa validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.6-27B, familia qwen3_5) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Qwen3.6-27B-Uncensored-GGUF); niveles concretos no especificados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un ajuste fino con LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3.6-27B. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (tipo de transformer, atencion, posibles componentes MoE o hibridos).

La unica innovacion tecnica declarada es la eliminacion de los comportamientos de rechazo y filtros de seguridad del modelo base, manteniendo las capacidades multimodales (texto e imagen) del original. No hay informacion sobre la estrategia de decodificacion, el uso de atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes (pipeline image-text-to-text), heredada del modelo base.
- Respuestas a prompts que el modelo base rechazaria, incluido contenido para adultos.
- Capacidades de razonamiento, codigo y matematicas: presumiblemente heredadas del base, aunque no documentadas en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking: no documentado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se comporta un modelo sin filtros de rechazo, comparandolo con el base alineado para analizar diferencias en tasas de rechazo y contenido generado.
- Analisis de robustez de filtros: util para evaluar sistemas de moderacion externos frente a un modelo que no aplica rechazos propios.
- Generacion creativa de ficcion para adultos: el modelo puede producir narrativa sin las restricciones del base, en entornos controlados y con supervision humana.
- Pruebas de red teaming: sirve como contraparte "sin censura" para validar clasificadores de contenido y pipelines de seguridad en produccion.
- Evaluacion multimodal de investigacion: al conservar la comprension de imagenes, permite experimentar con descripciones y dialogos sobre imagenes en escenarios donde el base rechazaria la peticion.
- Estudio de degradacion de capacidades tras fine-tuning: comparar rendimiento en tareas de razonamiento y codigo frente al base para medir el coste del ajuste LoRA.
- Despliegue local experimental: mediante la version GGUF en llama.cpp u Ollama para pruebas aisladas en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B de parametros, en FP16 se requieren aproximadamente 55 GB; en cuantizacion de 8 bits, unos 28 GB; en 4 bits, unos 15-16 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (RTX 3090, 4090) usando cuantizacion GGUF de 4 bits; en GPUs de 16 GB probablemente solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y text-generation-webui via la version GGUF; vLLM o TGI para los pesos safetensors (compatibilidad no verificada para esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-27B-Uncensored | ~27,36 B | no disponible | apache-2.0 | Ajuste LoRA sin filtros, multimodal |
| Qwen/Qwen3.6-27B (base) | ~27,36 B | no disponible | apache-2.0 | Modelo original con alineacion de seguridad |
| Alternativas "uncensored" de la familia Qwen | no disponible | no disponible | variable | Existen variantes similares de otras comunidades, sin datos verificados en esta consulta |

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: puede generar contenido danino, ofensivo o ilegal segun la jurisdiccion; no apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la falta de datos sobre el proceso de ajuste.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- La model card restringe el uso a fines de investigacion y educativos, pese a la licencia apache-2.0, lo que genera una ambiguedad legal sobre uso comercial.
- Sin benchmarks ni validacion comunitaria (19 descargas, 0 likes): fiabilidad y calidad no contrastadas.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin datos de ajuste publicos, los sesgos del original pueden persistir o amplificarse.
- El repositorio incluye un adaptador LoRA: es necesario combinar con el modelo base Qwen/Qwen3.6-27B para su uso en safetensors.
- No recomendado para produccion sin auditoria previa de seguridad y cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/Qwen3.6-27B-Uncensored
- Version GGUF: https://huggingface.co/ccharnkij/Qwen3.6-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
