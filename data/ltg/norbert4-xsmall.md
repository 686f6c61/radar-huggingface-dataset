# ltg/norbert4-xsmall

## Resumen

NorBERT 4 xsmall es la variante más pequena de la cuarta generación de la familia NorBERT, desarrollada por el Language Technology Group (LTG) de la Universidad de Oslo. Se trata de un modelo de lenguaje entrenado desde cero sobre 600.000 millones de tokens en noruego bokmål, nynorsk y sami septentrional, con una arquitectura híbrida GPT-BERT que le permite funcionar tanto como codificador bidireccional (estilo BERT) como decodificador unidireccional (estilo GPT) con los mismos pesos.

La innovación principal de esta generación es la eficiencia y la flexibilidad: los modelos se entrenaron sobre secuencias de 16.384 tokens con atención de ventana deslizante (sliding-window attention) y FlashAttention2 con unpadding, lo que permite procesar textos largos con un coste de memoria reducido y generalizar a secuencias aún mayores en inferencia. El modelo tiene 26,85 millones de parámetros totales, lo que lo sitúa en la gama ultraligera, adecuada para despliegue en CPU o GPU de consumo.

Es relevante ahora porque ofrece una licencia Apache 2.0 totalmente permisiva, algo poco habitual en modelos de lenguas minoritarias, y porque cubre el sami septentrional, un idioma con recursos digitales escasos. Su tamaño reducido lo hace idóneo para tareas de procesamiento de lenguaje natural en noruego con requisitos de latencia y memoria muy bajos, aunque su capacidad de generación libre es limitada por su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GPT-BERT (codificador bidireccional y decodificador unidireccional), con atención de ventana deslizante |
| Parametros totales | 26.854.064 (aproximadamente 27M; la model card indica 17M no embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento; la ventana deslizante permite generalizar a secuencias mayores |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmål (nb), noruego nynorsk (nn), sami septentrional (se), noruego genérico (no) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer que unifica las capacidades de codificador y decodificador en un único conjunto de pesos, siguiendo el enfoque descrito en el trabajo "GPT or BERT: why not both?" (Charpentier y Samuel, 2024). Esto significa que la misma red puede invocarse como `AutoModelForMaskedLM` para tareas de relleno de máscaras o como `AutoModelForCausalLM` para generación autorregresiva, además de las cabezas estándar de clasificación de secuencias, etiquetado de tokens, question answering y multiple choice. La atención utiliza ventana deslizante, lo que reduce el coste computacional en secuencias largas y permite el entrenamiento sobre textos de 16.384 tokens.

El entrenamiento se realizó desde cero sobre 600.000 millones de tokens procedentes de los corpus HPLT 2.0, FineWeb2 y Mímir Core, con una calidad de datos mejorada respecto a NorBERT 3 y ajustes de entrenamiento cuidados. Se recomienda el uso de FlashAttention2 con unpadding y `torch.compile` para maximizar la eficiencia. No se especifica en la información disponible si hubo fases de RLHF o DPO; dado el tamaño y la naturaleza del modelo, es probable que el entrenamiento se limitara a objetivos de modelado de lenguaje enmascarado y autorregresivo, pero este dato no está confirmado.

## Capacidades

- Relleno de máscaras (masked language modeling) para tareas de comprensión bidireccional en noruego y sami septentrional.
- Generación de texto autorregresiva, incluyendo traducción zero-shot con plantillas de prompt (el ejemplo de la model card muestra traducción inglés-bokmål).
- Clasificación de secuencias (por ejemplo, análisis de sentimiento o clasificación de documentos).
- Etiquetado de tokens (NER, POS tagging) mediante `AutoModelForTokenClassification`.
- Question answering extractivo y multiple choice.
- Procesamiento de textos largos gracias a la ventana de 16.384 tokens y a la atención de ventana deslizante.
- Soporte multilingüe limitado a las cuatro variantes lingüísticas nórdicas indicadas (no, nb, nn, se).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Anonimización y etiquetado de entidades en textos administrativos noruegos: el modelo puede usarse con la cabeza de token classification para detectar nombres, direcciones y números de identificación en documentos largos de hasta 16.384 tokens, aprovechando su contexto extendido.
- Análisis de sentimiento en reseñas y redes sociales en bokmål y nynorsk: la cabeza de clasificación de secuencias permite entrenar un clasificador ligero sobre las representaciones del modelo con muy poco coste computacional.
- Traducción asistida inglés-noruego en entornos con recursos limitados: mediante generación autorregresiva y prompts de plantilla, el modelo puede servir como traductor zero-shot de baja latencia en aplicaciones de mensajería o soporte.
- Procesamiento de documentos legales o parlamentarios largos: la ventana de 16.384 tokens y la atención deslizante permiten resumir o extraer información de actas y leyes sin truncar el texto.
- Búsqueda semántica y recuperación de información en corpus nórdicos: las representaciones del codificador pueden indexarse para motores de búsqueda vectorial en bibliotecas digitales o archivos públicos.
- Relleno de huecos en herramientas de escritura (autocompletado de palabras o frases) para noruego y sami septentrional, usando la cabeza de masked language modeling en editores de texto.
- Clasificación de documentos en sami septentrional, un idioma con pocos modelos disponibles, para proyectos de preservación lingüística o catalogación de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen de rendimiento (`model_performance.png`) pero no se proporcionan cifras numéricas en el texto. Existe una referencia al benchmark NorBench para modelos de noruego, pero no se aportan resultados concretos de este modelo en la información suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (el repositorio pesa 0,5 GB); en fp16 o int8 el consumo es aún menor, por debajo de 200 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está sobredimensionado para estas GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU. También es viable en dispositivos de borde y Raspberry Pi.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el wrapper `modeling_gptbert.py`), FlashAttention2 y `torch.compile` para máximo rendimiento. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Por su tamaño, se espera una latencia de milisegundos por secuencia en GPU y de decenas a cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NorBERT 4 xsmall | 26,85M | 16.384 | no, nb, nn, se | Apache 2.0 | Híbrido GPT-BERT, ventana deslizante |
| NorBERT 4 small | 40M (según model card) | 16.384 | no, nb, nn, se | Apache 2.0 | Misma familia, mayor capacidad |
| NorBERT 4 base | 149M (según model card) | 16.384 | no, nb, nn, se | Apache 2.0 | Misma familia, equilibrio tamaño/rendimiento |
| NorBERT 3 base | no disponible | no disponible | no, nb, nn, se | no disponible | Generación anterior, menor eficiencia según la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a NorBERT 3 u otros modelos nórdicos como NB-BERT o Munin. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo es muy pequeno (27M de parámetros), por lo que su capacidad de generación libre y de razonamiento complejo es limitada; es probable que produzca texto incoherente en generaciones largas.
- Riesgo de alucinación en tareas generativas, especialmente en traducción zero-shot y generación abierta, dado el escaso tamaño y la ausencia de ajuste fino con RLHF documentado.
- Los sesgos de los corpus HPLT 2.0, FineWeb2 y Mímir Core pueden reflejarse en las salidas; no se documenta ninguna mitigación específica.
- Cobertura lingüística restringida a noruego (bokmål y nynorsk) y sami septentrional; no se garantiza un comportamiento correcto en otros idiomas.
- Requiere `trust_remote_code=True` y un wrapper personalizado (`modeling_gptbert.py`), lo que implica ejecutar código del autor y puede no ser compatible con todos los pipelines de despliegue.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, el modelo no está disenado para aplicaciones de alto riesgo sin validación adicional.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de sesgos; para producción es recomendable anadir capas de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-xsmall
- Familia NorBERT 4 small: https://huggingface.co/ltg/norbert4-small
- Familia NorBERT 4 base: https://huggingface.co/ltg/norbert4-base
- Familia NorBERT 4 large: https://huggingface.co/ltg/norbert4-large
- Familia NorBERT 4 xlarge: https://huggingface.co/ltg/norbert4-xlarge
- Paper "GPT or BERT: why not both?": https://aclanthology.org/2024.conll-babylm.24/
- Paper NorBench: https://aclanthology.org/2023.nodalida-1.61/
- Contacto: davisamu@uio.no
