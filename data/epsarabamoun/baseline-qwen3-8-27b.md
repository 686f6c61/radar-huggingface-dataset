# epsarabamoun/baseline-Qwen3.8-27B

## Resumen

`baseline-Qwen3.8-27B` es un repositorio espejo publicado por el usuario epsarabamoun que aloja el checkpoint exacto de la revisión base de Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`). No se trata de un modelo nuevo ni de un fine-tune: es una copia fiel de los pesos, la configuración y el tokenizador del modelo original, preservados para garantizar la reproducibilidad de una evaluación. El repositorio se presenta como la rama de referencia (baseline) frente a un adaptador de "corrigibility" derivado del mismo modelo base.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text de la familia Qwen 3.8, con 27.781.427.952 parámetros totales (unos 27,8 mil millones) según los safetensors del repo, y un tamaño de repositorio de 55,6 GB, coherente con pesos en BF16. La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere la generación 3.5/3.8 de la familia Qwen.

Su relevancia es metodológica más que de rendimiento: sirve como punto de comparación controlado en experimentos de evaluación. La model card indica que, para la comparación publicada, ambas ramas (baseline y adaptador) deben ejecutarse con la misma cuantización doble NF4, cómputo en BF16 y módulos sin cuantizar en FP32, de modo que las diferencias observadas sean atribuibles al adaptador y no a la precisión numérica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), pipeline image-text-to-text / text-generation |
| Parámetros totales | 27.781.427.952 (~27,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no especificados en el repo; la model card menciona NF4 de doble cuantización como configuración de evaluación, junto con BF16 para cómputo y FP32 para módulos sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del tag `qwen3_5` y la naturaleza multimodal del pipeline (image-text-to-text). No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora componentes híbridos o de mezcla de expertos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo único verificable es que el repositorio preserva los pesos, la configuración y el tokenizador de la revisión upstream citada, y que la evaluación asociada se diseñó con una configuración numérica concreta (NF4 de doble cuantización, cómputo BF16, módulos no cuantizados en FP32) idéntica en ambas ramas experimentales. Cualquier detalle sobre innovaciones técnicas del modelo base debe consultarse en la model card original (UPSTREAM_README.md).

## Capacidades

- Generación de texto y conversación multi-turno, según los tags `text-generation` y `conversational`.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripción de imágenes, respuesta a preguntas visuales y conversación sobre contenido gráfico.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Uso como referencia de evaluación reproducible frente a adaptadores derivados del mismo modelo base.
- Capacidades específicas de tool calling, agentes, razonamiento matemático o modo thinking: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Evaluación de adaptadores: el repositorio sirve como brazo de control en experimentos donde se mide el efecto de un adaptador (por ejemplo, de corrigibility) sobre el modelo base, manteniendo idéntica cuantización y precisión en ambas ramas.
- Reproducción de resultados: al fijar la revisión exacta del checkpoint y el tokenizador, permite replicar experimentos publicados sin que cambios posteriores en el modelo upstream alteren los resultados.
- Investigación en alineación y seguridad: útil para estudiar cómo se comporta el modelo base frente a variantes modificadas en escenarios de corrección de errores y seguimiento de instrucciones.
- Prototipado de aplicaciones de visión y lenguaje: al ser un modelo image-text-to-text de ~27,8 B, puede emplearse para descripción de imágenes, extracción de información de documentos escaneados o asistentes que razonan sobre capturas y diagramas.
- Generación de texto conversacional en entornos de prueba: adecuado para validar pipelines de inferencia (transformers, servidores compatibles con la API de endpoints) antes de pasar a producción.
- Base para fine-tuning supervisado: al estar bajo Apache 2.0 y en formato safetensors estándar, puede adaptarse con librerías como PEFT o TRL para dominios específicos, usando este repo como punto de partida congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más memoria para el cache KV y activaciones; en la práctica se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización NF4 (4 bits): en torno a 14-16 GB para pesos, más overhead de cuantización y cache KV; viable en GPUs de 24 GB con contexto moderado.
- GPUs recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX A6000 (48 GB) para configuraciones cuantizadas.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits (por ejemplo, RTX 4090, RTX 3090), con limitaciones de longitud de contexto.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con la API de endpoints, y en principio vLLM, TGI o llama.cpp si el formato de pesos y la arquitectura están soportados por esas herramientas, aunque esto no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| baseline-Qwen3.8-27B | ~27,8 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (upstream) | ~27,8 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con la propia revisión upstream, de la que este repositorio es una copia exacta. No se dispone de datos de rendimiento para comparar con otras familias de modelos.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado por el autor del repo: es un espejo de la revisión upstream, por lo que hereda todos sus sesgos y limitaciones, que no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos generativos de esta escala.
- Longitud de contexto e idiomas soportados no documentados en este repositorio; deben consultarse en la model card original.
- La reproducibilidad de la evaluación depende de respetar la configuración numérica indicada (NF4 de doble cuantización, BF16, FP32 en módulos sin cuantizar); desviarse de ella invalida la comparación.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar los términos y avisos del modelo upstream, ya que este repo solo preserva los archivos originales.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08), lo que indica que no ha pasado por validación comunitaria.
- El tag `qwen3_5` y el nombre "Qwen3.8" deben tratarse con cautela: la información disponible no aclara la correspondencia exacta con la nomenclatura pública de la familia Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/epsarabamoun/baseline-Qwen3.8-27B
- Modelo upstream (revisión fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Model card original (referenciada como UPSTREAM_README.md en el repo): no disponible como enlace directo
- Licencia Apache 2.0 (referenciada como LICENSE en el repo): no disponible como enlace directo
