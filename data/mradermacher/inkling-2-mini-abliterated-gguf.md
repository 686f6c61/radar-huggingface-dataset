# mradermacher/Inkling-2-Mini-abliterated-GGUF

## Resumen

Inkling-2-Mini-abliterated-GGUF es una distribución de cuantizaciones GGUF del modelo Inkling-2-Mini-abliterated, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante edición de pesos) del modelo Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) de aproximadamente 26.000 millones de parámetros totales. La etiqueta "lucid" y "moe" en la model card sugiere que el modelo original emplea una arquitectura MoE con atención estándar.

El propósito principal de esta publicación es ofrecer versiones cuantizadas en formato GGUF para su uso con llama.cpp y herramientas compatibles, lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria reducidos. Al tratarse de una versión "abliterated", el modelo ha sido modificado para eliminar los mecanismos de rechazo de contenido, lo que lo hace adecuado para aplicaciones que requieren respuestas sin restricciones de seguridad, pero también conlleva riesgos importantes.

La relevancia de esta ficha radica en que combina dos tendencias actuales: la popularización de los modelos MoE de tamaño medio (26B totales, con parámetros activos presumiblemente menores) y la demanda de versiones sin censura para investigación y aplicaciones especializadas. Sin embargo, la información disponible es limitada: no se especifican la longitud de contexto, los parámetros activos ni los datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según tags "moe" y "lucid" |
| Parámetros totales | 26.070.385.152 (≈26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; también mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura del modelo base se describe mediante los tags "moe" (mixture of experts) y "lucid", aunque no se proporcionan detalles sobre el número de expertos, la estrategia de enrutamiento ni la proporción de parámetros activos por token. El tamaño total de 26.070 millones de parámetros sugiere un modelo de escala media dentro de la categoría MoE, pero se desconoce cuántos de esos parámetros se activan en cada paso de inferencia. Tampoco se especifica la longitud de contexto nativa, aunque la presencia de un suplemento multimodal (mmproj) indica que el modelo base podría tener capacidades de visión, aunque no se detalla en la información disponible.

En cuanto al entrenamiento, no se han publicado datos sobre el número de tokens, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. La naturaleza "abliterated" implica que se ha aplicado una técnica de edición de pesos (típicamente, proyección ortogonal de las direcciones de rechazo) para eliminar el comportamiento de negativa a responder ciertas solicitudes. Esta modificación se realiza después del entrenamiento original y no requiere reentrenamiento completo. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Razonamiento y respuesta a preguntas, aunque sin datos específicos sobre su rendimiento en tareas complejas.
- Capacidades multimodales potenciales: la presencia de archivos mmproj (Q8_0 y f16) indica que el modelo base podría procesar imágenes, pero no se confirma en la model card.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para eliminar los rechazos de contenido, lo que permite generar respuestas sobre temas que otros modelos rechazarían.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según el campo `language: en`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas con versiones alineadas para analizar sesgos y riesgos.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o poesía que aborden temas sensibles sin las negativas típicas de modelos alineados, adecuado para autores que necesitan explorar narrativas oscuras o controvertidas.
- Desarrollo de personajes conversacionales para videojuegos o narrativa interactiva: la ausencia de rechazos permite diálogos más naturales en contextos de rol, aunque requiere supervisión para evitar contenido dañino.
- Análisis de texto y extracción de información en dominios especializados: el modelo puede procesar documentación técnica o legal en inglés, aunque se desconoce su contexto máximo, por lo que se recomienda para documentos de longitud moderada.
- Experimentación con cuantizaciones GGUF: los desarrolladores pueden probar el rendimiento de diferentes niveles de cuantización (desde Q2_K hasta Q8_0) en hardware de consumo, evaluando el equilibrio entre calidad y uso de memoria.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0, el modelo puede servir como base para ajuste fino en tareas específicas, aunque la naturaleza abliterated puede complicar la alineación posterior.
- Despliegue en entornos con recursos limitados: las versiones Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB) permiten ejecutar un modelo de 26B en GPUs de consumo de gama alta (24 GB de VRAM) o en configuraciones multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,0 GB
  - Q3_K_M: ~13,8 GB
  - Q4_K_M: ~17,6 GB (recomendado por el autor como "fast, recommended")
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
- GPU recomendadas:
  - Para Q4_K_M: RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar el modelo completo en VRAM.
  - Para Q5_K_M y Q6_K: se recomienda RTX 4090 o A100 40 GB para evitar offloading.
  - Para Q8_0: A100 40 GB, H100 o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q2_K a Q4_K_M caben en GPUs con 12-24 GB de VRAM (por ejemplo, RTX 3060 12 GB para Q2_K, RTX 4090 para Q4_K_M). Las cuantizaciones superiores requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier herramienta compatible con GGUF (koboldcpp, text-generation-webui, etc.). También es posible usar el formato transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Dependerán del hardware y de la cuantización; en una RTX 4090 con Q4_K_M se puede esperar un throughput moderado para un modelo de 26B, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Versión abliterated, solo inglés, cuantizaciones múltiples |
| Mixtral 8x7B (referencia) | 46,7 B (MoE) | 32k | Apache 2.0 | safetensors, GGUF | Modelo MoE popular, multilingüe, ampliamente cuantizado |
| Qwen1.5-MoE-A2.7B (referencia) | 14,3 B (MoE) | 32k | Apache 2.0 | safetensors, GGUF | MoE más pequeño, multilingüe |
| Llama-2-13B (referencia) | 13 B (denso) | 4k | Llama 2 | safetensors, GGUF | Modelo denso comparable en tamaño efectivo, pero sin MoE |

No se dispone de datos de rendimiento comparativo para Inkling-2-Mini, por lo que la comparativa se limita a características estructurales. La principal diferencia es su naturaleza abliterated y su limitación al inglés.

## Limitaciones y advertencias

- El modelo ha sido "abliterated", lo que elimina los mecanismos de rechazo y puede generar contenido ofensivo, ilegal o dañino sin advertencia. No es apto para aplicaciones comerciales que requieran moderación automática.
- Sesgos conocidos: no se han documentado, pero al entrenarse principalmente en inglés y sin datos de alineación, es probable que presente sesgos de género, raza y otros.
- Riesgo de alucinación: alto, especialmente en tareas de conocimiento factual, al no contar con datos de benchmarks que validen su fiabilidad.
- Limitaciones de contexto: se desconoce la longitud máxima, lo que impide recomendarlo para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo soporta inglés según la model card; el rendimiento en otros idiomas es presumiblemente pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar leyes o políticas de plataformas. El usuario es responsable del uso.
- Caveat para producción: la ausencia de benchmarks y de información sobre parámetros activos o contexto hace arriesgado su despliegue en entornos críticos sin una evaluación previa exhaustiva.
- El tamaño del repo (190,5 GB) incluye todas las cuantizaciones; la descarga individual de cada archivo es posible, pero requiere seleccionar la adecuada.

## Enlaces

- [Hugging Face: mradermacher/Inkling-2-Mini-abliterated-GGUF](https://huggingface.co/mradermacher/Inkling-2-Mini-abliterated-GGUF)
- [Modelo base: mrfakename/Inkling-2-Mini-abliterated](https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated)
- [Cuantizaciones con imatrix (i1-GGUF)](https://huggingface.co/mradermacher/Inkling-2-Mini-abliterated-i1-GGUF)
- [Página de resumen de modelos de mradermacher](https://hf.tst.eu/model#Inkling-2-Mini-abliterated-GGUF)
- [FAQ y solicitudes de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [README de ejemplo de TheBloke para uso de GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico de comparación de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
