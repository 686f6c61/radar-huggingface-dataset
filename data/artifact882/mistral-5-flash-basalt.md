# artifact882/Mistral-5-Flash-Basalt

## Resumen

Mistral-5-Flash-Basalt es una versión cuantizada del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario artifact882 el 24 de diciembre de 2026. Se trata de un checkpoint derivado, no de un entrenamiento nuevo: el autor lo ha convertido directamente desde los safetensors MXFP4 originales de Mistral para su uso con Basalt, un runtime de inferencia que todavía no soporta de forma nativa este formato y requiere un fork específico.

El modelo base, NemoChonk-Flash-422B-A24B-Preview, es una variante de tipo Mixture of Experts con 422.000 millones de parámetros totales y 24.000 millones activos por token, según se desprende de su propio identificador. El repo pesa 244,4 GB, coherente con un checkpoint cuantizado de esa escala. La licencia es la Mistral 5 Ecosystem Open Weight License, una licencia propietaria de pesos abiertos con condiciones de uso que conviene revisar antes de cualquier despliegue comercial.

Su relevancia es limitada y muy específica: no hay descargas ni interacciones registradas en el momento de redactar esta ficha, no se documentan idiomas ni pipeline, y su uso práctico depende de aplicar un parche de terceros en Basalt. Es una pieza de interés para investigadores que quieran ejecutar el modelo Flash de Mistral en ese runtime concreto, no un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (deducida del identificador del modelo base: 422B totales / 24B activos); detalles internos no disponibles |
| Parametros totales | 422.000 millones (según identificador del modelo base) |
| Parametros activos | 24.000 millones por token (según identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 como origen; el formato cuantizado concreto de este repo no está especificado ("basalt") |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors originales de Mistral convertidos a formato Basalt; no compatible de forma nativa con Basalt sin fork |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna del modelo base más allá de lo que sugiere el nombre: un Mixture of Experts con 422B parámetros totales y 24B activos, lo que implica un ratio de activación de aproximadamente el 5,7 %. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO.

El único detalle técnico aportado por el autor de esta conversión es que el checkpoint se ha generado "directamente desde los safetensors MXFP4 originales de Mistral" y que Basalt no lo soporta de forma nativa todavía, requiriendo un fork concreto (rama pr-p5-multislot del repositorio github.com/blublub/basalt). Esto significa que esta ficha describe una conversión de formato, no una innovación de arquitectura o entrenamiento: no consta ningún cambio en el numerador de parámetros, la ventana de contexto ni los datos de preentrenamiento respecto al modelo original de Mistral.

## Capacidades

- Generación de texto: heredada del modelo base, sin que la model card detalle capacidades concretas.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales: no disponible.
- Cuantización: el modelo está etiquetado como "quantized" y deriva de un checkpoint MXFP4, por lo que la inferencia de precisión reducida es su rasgo principal; el formato exacto resultante depende del runtime Basalt.

Toda la información funcional del modelo base no está recogida en este repositorio, por lo que no es posible confirmar capacidades específicas más allá de la generación de texto propia de un LLM.

## Casos de uso

- Investigación de inferencia cuantizada: el caso más realista es evaluar el rendimiento de un MoE de 422B parámetros en precisión MXFP4 o similar dentro del runtime Basalt, comparando latencia y calidad frente al checkpoint original de Mistral.
- Experimentación con el fork de Basalt: desarrolladores que quieran probar la rama pr-p5-multislot pueden usar este checkpoint como carga de trabajo real para validar el soporte de pesos MXFP4 convertidos.
- Despliegue interno con licencia de ecosistema Mistral: equipos que ya operan bajo la Mistral 5 Ecosystem Open Weight License pueden integrar el modelo como backend de generación de texto en entornos controlados, siempre que revisen las restricciones de esa licencia.
- Reproducción académica de conversiones de formato: útil como referencia para estudiar cómo se transforma un checkpoint MXFP4 de un MoE de gran tamaño a un formato alternativo sin pérdida documentada de fidelidad.
- Benchmarking comparativo de eficiencia: midiendo el coste por token de un modelo con 24B parámetros activos frente a modelos densos equivalentes en carga.
- Pruebas de estrés de infraestructura: el peso de 244,4 GB del repo permite validar pipelines de almacenamiento y carga de checkpoints gigantes en clústeres con memoria distribuida.

No se recomienda su uso en atención al cliente, generación de código en producción ni tareas de agentes sin validar primero las capacidades reales del modelo base, ya que esta ficha no las documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo pesa 244,4 GB, por lo que se requiere un sistema con al menos esa capacidad de memoria combinada entre GPU y RAM/almacenamiento según el runtime.
- GPU recomendadas: no disponibles; dada la escala del checkpoint (422B totales), es razonable pensar en nodos multi-GPU de memoria alta, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio hace improbable que quepa en una única tarjeta consumer sin offloading agresivo o cuantización adicional.
- Opciones de despliegue: Basalt mediante el fork github.com/blublub/basalt (rama pr-p5-multislot), unique ruta documentada por el autor. vLLM, llama.cpp, Ollama o TGI no están mencionados como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| artifact882/Mistral-5-Flash-Basalt (este) | 422B totales / 24B activos | no disponible | Mistral 5 Ecosystem Open Weight License | Hugging Face (0 descargas, 0 likes a fecha de la ficha) | Conversión MXFP4 → Basalt, requiere fork |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (modelo base original) | Es la referencia sin cuantizar de esta conversión |
| Otros modelos cuantizados de Mistral | no disponible | no disponible | no disponible | no disponible | No hay información proporcionada para comparar |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse datos de entrenamiento ni evaluación no es posible caracterizar sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base no tiene evaluación publicada en esta ficha.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles, lo que impide planificar su uso multilingüe o con ventanas largas.
- Restricciones de licencia: la Mistral 5 Ecosystem Open Weight License es una licencia propietaria de pesos abiertos ("other"), no una licencia permisiva como Apache 2.0; deben revisarse sus condiciones antes de cualquier uso comercial.
- Soporte de runtime roto por defecto: el autor advierte explícitamente de que Basalt no soporta este formato de forma nativa y que es necesario un fork, lo que introduce riesgo de mantenimiento, dependencia de código no oficial y falta de garantías de estabilidad.
- Fiabilidad del artefacto: es una conversión publicada por un usuario individual (artifact882), con cero descargas y cero likes; no hay evidencia de validación por parte de Mistral ni de terceros.
- Estado del modelo base: el identificador incluye "Preview", lo que sugiere una versión no final cuyos resultados pueden variar.
- Reproducibilidad: no se documenta la metodología exacta de conversión, por lo que no se puede garantizar equivalencia funcional con el checkpoint MXFP4 original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artifact882/Mistral-5-Flash-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de Basalt necesario: https://github.com/blublub/basalt/tree/pr-p5-multislot
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
