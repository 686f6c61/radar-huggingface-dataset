# FoxlightAI/qwen3-5-0-8b-mtp

## Resumen

FoxlightAI/qwen3-5-0-8b-mtp es un artefacto auxiliar de tipo *sidecar* para decodificacion especulativa multi-token (MTP, *multi-token prediction*) derivado de Qwen/Qwen3.5-0.8B. No es un modelo independiente: contiene unicamente las cabezas de prediccion que el runtime Skulk emplea como borrador (*drafter*) para acelerar la generacion del modelo objetivo Qwen/Qwen3.5-0.8B. El repositorio lo publica FoxlightAI (Foxlight Foundation) mediante la herramienta skulk-weights-publisher 0.1.0.

El valor practico del artefacto es de infraestructura: al separar las cabezas MTP del modelo base y distribuirlas en precision completa (bf16, sin cuantizar), un unico sidecar sirve para todas las cuantizaciones del modelo objetivo, ya que la precision del borrador condiciona directamente la tasa de aceptacion de tokens especulados. El repositorio se creo el 17 de diciembre de 2026, tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

La relevancia actual es limitada fuera del ecosistema Skulk: el artefacto solo es util si se dispone del modelo objetivo y de un runtime compatible con decodificacion especulativa MTP, y no aporta capacidades de generacion por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) para decodificacion especulativa; modelo base transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo, no especificada) |
| Tipos de cuantizacion | bf16 sin cuantizar (precision completa); el sidecar sirve para cualquier cuantizacion del modelo objetivo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un conjunto de cabezas MTP extraidas del modelo Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) con la herramienta skulk-weights-publisher 0.1.0. Estas cabezas implementan prediccion multi-token: dado un prefijo, proponen varios tokens futuros de forma simultanea para que el modelo objetivo los verifique en un solo paso de decodificacion, reduciendo el numero de pasos autoregresivos necesarios.

Las cabezas se distribuyen en bf16 sin cuantizar porque la precision del borrador determina la tasa de aceptacion de los tokens especulados; cuantizar el borrador degradaria esa aceptacion y anularia la ganancia de velocidad. Al estar separadas del modelo base, un mismo sidecar es reutilizable con todas las variantes cuantizadas del objetivo. No se dispone de informacion sobre el proceso de entrenamiento de las cabezas, el volumen de datos utilizado ni si hubo fases de ajuste adicionales.

## Capacidades

- No genera texto de forma autonoma: es un componente de decodificacion especulativa que debe cargarse junto al modelo objetivo Qwen/Qwen3.5-0.8B.
- Propone multiples tokens por paso para que el modelo objetivo los verifique, acelerando la inferencia sin alterar la distribucion de salida del modelo base.
- Compatible con cualquier cuantizacion del modelo objetivo, al estar las cabezas en bf16.
- Integracion con el runtime Skulk: se carga automaticamente desde el catalogo del Skulk Weights Publisher y el descargador de shards.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias; todas las capacidades funcionales dependen del modelo objetivo.
- No dispone de modo de razonamiento ni de etiquetas think propias.

## Casos de uso

- Aceleracion de inferencia en produccion con Skulk: cargar el sidecar junto a Qwen/Qwen3.5-0.8B para reducir la latencia por token mediante decodificacion especulativa MTP, manteniendo la salida identica a la del modelo base.
- Despliegue de Qwen3.5-0.8B cuantizado en GPUs de gama media: al servir el sidecar para todas las cuantizaciones, un unico artefacto bf16 acelera variantes GGUF o de 4/8 bits sin necesidad de sidecars especificos por cuantizacion.
- Servicios de generacion de texto de baja latencia: en escenarios de autocompletado o chat con respuestas cortas, la prediccion multi-token reduce el numero de pasos de decodificacion y mejora el tiempo hasta el primer token completo.
- Pipelines de evaluacion comparativa: medir la tasa de aceptacion del borrador frente al modelo objetivo para calibrar el numero de tokens especulados por paso en funcion del hardware.
- Integracion en infraestructura de inferencia autoalojada: el descargador de shards de Skulk obtiene el sidecar desde el catalogo, lo que simplifica el aprovisionamiento de nodos de inferencia con el modelo objetivo.
- Experimentacion en investigacion sobre decodificacion especulativa: usar las cabezas MTP extraidas como referencia para estudiar tasas de aceptacion y estrategias de verificacion con modelos de 0,8B de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto auxiliar de decodificacion, las metricas relevantes serian la tasa de aceptacion de tokens especulados y la ganancia de throughput frente a la decodificacion autoregresiva estandar, datos que no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para el sidecar: no disponible; el tamano del repositorio figura como 0,0 GB y no se detalla el numero de parametros de las cabezas MTP.
- VRAM total necesaria: la del modelo objetivo Qwen/Qwen3.5-0.8B mas la de las cabezas MTP en bf16; no se especifican cifras.
- GPU recomendadas: no disponible; al depender del modelo objetivo de 0,8B, es razonable esperar que quepa en GPUs de consumo, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: runtime Skulk (unico soportado segun la model card); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/qwen3-5-0-8b-mtp | Sidecar MTP (borrador) | no disponible | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B | Modelo base completo | 0,8B (segun nombre) | no disponible | apache-2.0 | Hugging Face |
| Otros sidecars MTP de Skulk | Sidecar MTP | no disponible | no disponible | depende del modelo fuente | catalogo de Skulk Weights Publisher |

No se conocen alternativas publicas equivalentes de cabezas MTP extraidas para modelos de 0,8B en la informacion disponible; la comparativa directa mas relevante es con el propio modelo base, del que este artefacto depende.

## Limitaciones y advertencias

- No es un modelo independiente: cargarlo sin Qwen/Qwen3.5-0.8B y sin el runtime Skulk no produce generacion de texto.
- Dependencia de version: el sidecar esta extraido de la revision 2fc06364715b967f1860aea9cf38778875588b17 del modelo base; cambios en el modelo objetivo podrian invalidar la correspondencia de las cabezas.
- Compatibilidad de runtime restringida: la model card solo menciona Skulk; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Sin datos de rendimiento publicados: no hay cifras de tasa de aceptacion ni de aceleracion que permitan estimar la ganancia real en produccion.
- Sin datos de idiomas ni de sesgos: al no incluir informacion sobre el entrenamiento de las cabezas, no se pueden evaluar sesgos propios; los del modelo base aplican igualmente.
- Licencia apache-2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, pero sujeta a los terminos del modelo fuente.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay senales de adopcion ni de mantenimiento por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoxlightAI/qwen3-5-0-8b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Runtime Skulk: https://github.com/Foxlight-Foundation/Skulk
