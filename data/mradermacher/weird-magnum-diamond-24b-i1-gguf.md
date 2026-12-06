# mradermacher/Weird-Magnum-Diamond-24B-i1-GGUF

## Resumen

Weird-Magnum-Diamond-24B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Yrkelia/Weird-Magnum-Diamond-24B, un modelo de lenguaje de aproximadamente 23.570 millones de parámetros (23,57B) creado mediante técnicas de fusión de modelos (merge) con la herramienta mergekit. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, que ofrece este modelo tanto en cuantizaciones estáticas como en cuantizaciones ponderadas con imatrix (prefijo i1).

El modelo base es un merge de tipo "frankenmerge" o "passthrough", lo que significa que combina capas o pesos de distintos modelos preexistentes para generar un modelo híbrido de mayor tamaño. Al tratarse de un modelo fusionado, no dispone de una model card detallada con información sobre datos de entrenamiento, arquitectura exacta o benchmarks, por lo que muchos de los datos técnicos de esta ficha figuran como no disponibles.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto exhaustivo de cuantizaciones GGUF (desde IQ1_S hasta Q6_K) que permiten ejecutar un modelo de 24B en hardware de consumo, algo imposible con los pesos originales en precisión completa. La versión i1 (imatrix) suele ofrecer mejor calidad que las cuantizaciones estáticas para el mismo tamaño, lo que lo hace atractivo para entornos con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fusionado mediante mergekit; detalles de arquitectura del base no disponibles) |
| Parámetros totales | 23.572.403.200 (23,57B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de cuantizaciones estáticas en el repo hermano) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (también existe el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base, Yrkelia/Weird-Magnum-Diamond-24B, ha sido generado con mergekit, una herramienta de fusión de modelos que combina los pesos de varios modelos preexistentes para producir un nuevo modelo. La etiqueta "merge" y la ausencia de detalles sobre el proceso de entrenamiento sugieren que no se ha realizado un entrenamiento desde cero, sino una combinación de parámetros de modelos ya entrenados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión aquí descrita es una cuantización GGUF con imatrix (i1), un método que utiliza una matriz de importancia calculada a partir de un corpus de calibración para asignar más bits a los pesos más relevantes. Esto permite que las cuantizaciones de baja precisión (por ejemplo, IQ2 o IQ3) conserven mejor la calidad que las cuantizaciones estáticas equivalentes en tamaño. El autor proporciona además el fichero imatrix por separado para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational", por lo que está orientado a diálogo multi-turno.
- Razonamiento general y respuesta a instrucciones: al ser un merge de modelos instructivos, se espera capacidad de seguir instrucciones, aunque no hay documentación que lo confirme con benchmarks.
- Soporte multilingüe: limitado al inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Tool calling / function calling: no disponible (no se documenta soporte explícito).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en inglés y desplegarse en local con llama.cpp u Ollama usando las cuantizaciones Q4_K_M o Q5_K_M, adecuadas para equipos con 16-24 GB de VRAM.
- Prototipado de chatbots en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 (6,6-10,8 GB), es posible probar un modelo de 24B en GPUs de gama media como la RTX 3060 de 12 GB, algo inviable con los pesos completos.
- Experimentación con modelos fusionados: investigadores interesados en el efecto de los merges pueden comparar el comportamiento de este modelo con sus componentes originales usando las distintas cuantizaciones para aislar el efecto de la precisión.
- Generación de texto creativo y redacción en inglés: el modelo puede emplearse para borradores, resúmenes y reescritura en inglés, con la ventaja de ejecutarse sin conexión y sin coste por token.
- Evaluación de cuantizaciones imatrix frente a estáticas: el repositorio incluye tanto la versión i1 como un repo hermano con cuantizaciones estáticas, lo que permite comparar calidad y rendimiento entre ambos enfoques en un mismo modelo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, lo que lo hace apto para procesar texto sensible en inglés sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - i1-IQ1_S: ~5,4 GB
  - i1-IQ2_M: ~8,2 GB
  - i1-IQ3_M: ~10,8 GB
  - i1-Q4_K_M: ~14,4 GB
  - i1-Q5_K_M: ~16,9 GB
  - i1-Q6_K: ~19,4 GB
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones IQ2/IQ3; RTX 4070 Ti / 4080 (16 GB) para Q4_K_M; RTX 4090 (24 GB) o A100/H100 para Q5_K_M y Q6_K.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones IQ1 a Q4 caben en GPUs de 8-16 GB; Q5 y Q6 requieren 20-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para GGUF (aunque existen soportes parciales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Weird-Magnum-Diamond-24B-i1-GGUF | 23,57B | no disponible | no disponible | GGUF | Hugging Face |
| Modelos merge de ~24B (p. ej. variantes Magnum/Diamond) | ~24B | variable | variable | safetensors/GGUF | Hugging Face |
| Mistral Small 24B (referencia de tamaño similar) | 24B | 128k (según versión) | Apache 2.0 (versiones abiertas) | safetensors/GGUF | Hugging Face |
| Qwen2.5 32B (referencia de tamaño superior) | 32B | 128k | Apache 2.0 (mayoría) | safetensors/GGUF | Hugging Face |

No se dispone de datos de rendimiento del modelo fusionado que permitan una comparación cuantitativa fiable con alternativas; la comparativa anterior es meramente orientativa por tamaño y formato.

## Limitaciones y advertencias

- Al ser un modelo fusionado sin model card detallada, se desconoce su comportamiento real en tareas específicas; los benchmarks no están publicados.
- Riesgo de alucinación: inherente a los modelos de lenguaje, agravado por la falta de documentación sobre el entrenamiento.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base y de los modelos componentes antes de usarlo en producción.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar experimentalmente el límite real.
- El repositorio ocupa 253,6 GB, por lo que la descarga completa no es práctica; conviene descargar solo el fichero de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Weird-Magnum-Diamond-24B-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Magnum-Diamond-24B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Weird-Magnum-Diamond-24B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Weird-Magnum-Diamond-24B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
