# 26witdaswitch/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización dinámica en formato GGUF de un modelo Mixture of Experts (MoE) de la familia Qwen4, con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token según la nomenclatura «35B-A3B» del identificador. El repositorio pertenece a 26witdaswitch y declara como modelo base `unsloth/Qwen4-35B-A3B-GGUF`, lo que sitúa la cadena de origen en las cuantizaciones GGUF publicadas por Unsloth a partir de los pesos Qwen4.

Se trata de una variante «abliterated», es decir, con las direcciones de rechazo eliminadas mediante técnicas de abliteración, orientada a tareas de red-teaming, evaluación de seguridad de modelos y generación sin las restricciones de rechazo habituales. El pipeline declarado es `image-text-to-text`, por lo que hereda capacidades de entrada de imagen y texto del modelo base, y el etiquetado incluye `long-context`, `reasoning` y `lora`, lo que indica soporte de razonamiento extendido y de adaptadores LoRA.

Su relevancia práctica es acotada: el repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, está creado y actualizado el 27 de diciembre de 2026 y ocupa 272,4 GB, un tamaño coherente con un repositorio que aloja numerosos ficheros GGUF de distintas cuantizaciones en lugar de un único peso. La licencia declarada es Apache-2.0, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, según los tags del repositorio |
| Parametros totales | 35B (según denominación «35B»; sin verificar) |
| Parametros activos | 3B (según denominación «A3B»; sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF cuantización dinámica («UD», de Unsloth Dynamic), múltiples niveles; el autor menciona «ALL 9 TIERS» |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

Nota: el recuento de parámetros no está verificado por la plataforma. No debe inferirse el tamaño de los pesos ni la VRAM a partir de estas cifras.

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts, con enrutamiento de tokens hacia un subconjunto de expertos por capa (3B activos sobre 35B totales, según la nomenclatura). El pipeline `image-text-to-text` indica que el modelo base incorpora un codificador multimodal para procesar imágenes junto con texto, aunque la model card no detalla la arquitectura de dicho codificador ni su integración con el bloque MoE.

El repositorio es una cuantización posterior, no un entrenamiento desde cero: el autor aplica cuantización dinámica GGUF sobre `unsloth/Qwen4-35B-A3B-GGUF` y adicionalmente una transformación de abliteración para eliminar los mecanismos de rechazo. Los tags indican el uso de «tensor-transplant» y adaptadores LoRA («P3 LORA LIVE»), lo que sugiere que la abliteración combina modificación de direcciones en los pesos con adaptadores de bajo rango. No se proporcionan datos sobre el número de tokens de preentrenamiento, la composición del corpus, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento extendido, según los tags `reasoning` y `long-context`.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`): descripción de imágenes y preguntas visuales.
- Generación de texto en inglés y chino.
- Capacidades de generación sin rechazo (abliterated), orientadas a test de seguridad y red-teaming.
- Soporte de adaptadores LoRA, según los tags y la referencia «P3 LORA LIVE».
- Compatibilidad con llama.cpp para inferencia local.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades de visión, audio o thinking mode: solo visión inferida del pipeline; no disponible para el resto.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve como generador de ataques adversariales o de respuestas sin rechazo para medir la robustez de sistemas filtrados o de clasificadores de contenido. Su condición de abliterated lo hace adecuado como generador de referencia en pruebas de jailbreak.
- Investigación en alineación y control: al comparar las salidas de la versión abliterada con las del modelo base Qwen4, los investigadores pueden aislar el efecto de la eliminación de rechazo sobre capacidades como razonamiento y codificación.
- Inferencia local multimodal: el pipeline imagen-texto permite describir imágenes y responder preguntas sobre capturas o diagramas en equipos de consumo usando GGUF con llama.cpp, eliminando la dependencia de servidores en la nube.
- Procesamiento de documentos en inglés y chino: el soporte multilingüe en y zh permite extraer y resumir información de documentos, fichas técnicas o manuales en ambos idiomas.
- Prototipado de sistemas MoE: las múltiples cuantizaciones GGUF permiten experimentar en local con el enrutamiento de 35B totales ejecutando solo 3B activos, útil para aprender a desplegar MoE con llama.cpp.
- Generación en entornos con restricciones de censura: equipos de investigación que necesitan texto sobre temas sensibles (seguridad, contenido violento en análisis forense) pueden usarlo sin las negativas del modelo base, siempre que apliquen el filtrado aguas abajo.
- Experimentación con LoRA: la referencia a adaptadores LoRA permite integrar el modelo como base para fine-tuning de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El recuento de parámetros no está verificado y no debe deducirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada; las cuantizaciones GGUF dinámicas suelen permitir inferencia en tarjetas de consumo, pero no hay datos verificados en el repositorio.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros), según la librería `gguf` y el tag `llama-cpp`.
- Latencia y throughput: no disponible.
- Tamaño total del repositorio: 272,4 GB, correspondiente al conjunto de ficheros GGUF de los distintos niveles de cuantización, no a un único modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 26witdaswitch/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF, llama.cpp | Variante abliterated, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF | Cuantizaciones dinámicas Unsloth, sin abliterar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF | Variante equivalente del mismo modelo, de otro autor |

No se dispone de resultados de benchmarks para ninguna de las variantes, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay mediciones publicadas; al ser un modelo cuantizado y abliterado, la degradación de precisión frente al modelo base no está cuantificada.
- Sesgos: no se proporciona evaluación de sesgos. La abliteración elimina barreras de rechazo, lo que incrementa el riesgo de generar contenido ofensivo, violento o inapropiado sin advertencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la eliminación de mecanismos de seguridad puede entrar en conflicto con las políticas de uso del modelo base Qwen4, que no están detalladas en la información disponible.
- Idiomas: solo inglés y chino; no hay evidencia de soporte en castellano.
- Contexto: la longitud de contexto no está documentada, pese al tag `long-context`.
- Producción: el repositorio tiene 0 descargas y 0 «likes», está recién creado y no hay verificación de parámetros ni benchmarks. No es aconsejable para producción sin validación propia.
- Tamaño: el repositorio de 272,4 GB requiere espacio en disco considerable si se descarga completo.
- Etiquetas think: la model card no especifica su manejo; no se ha documentado comportamiento con etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/26witdaswitch/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante equivalente de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
