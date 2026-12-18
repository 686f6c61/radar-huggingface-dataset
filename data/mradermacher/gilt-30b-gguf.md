# mradermacher/Gilt-30B-GGUF

## Resumen

Gilt-30B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Gilt-30B, publicado originalmente por el usuario meepen y convertido a GGUF por mradermacher. El modelo base cuenta con 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y está orientado a generación creativa, roleplay y escritura de prosa, según las etiquetas de la model card. Se distribuye bajo licencia Apache 2.0 y declara soporte para inglés, francés, italiano, japonés, coreano y ruso.

La ficha del modelo destaca que el modelo ha sido sometido a DPO (Direct Preference Optimization) y que ha sido "abliterated" y "decensored", es decir, se ha eliminado o reducido el filtrado de contenido para usos creativos sin restricciones. Incluye además archivos multimodales (mmproj) que sugieren soporte de visión, aunque la información disponible no detalla la arquitectura exacta ni los datos de entrenamiento.

El repositorio ofrece un amplio abanico de cuantizaciones (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB), lo que permite desplegar el modelo en hardware de consumo con distintas relaciones calidad/tamaño. La relevancia actual radica en que facilita ejecutar localmente un modelo de casi 28B parámetros especializado en escritura creativa sin censura, con opciones de cuantización para GPUs de gama alta de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la información) |
| Parámetros totales | 27.854.794.240 (≈27,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato Hugging Face/transformers |
| Tamaño del repositorio | 197,5 GB |
| Modelo base | meepen/Gilt-30B |
| Cuantizador | mradermacher |
| Pipeline | no disponible |
| Descargas | 3777 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se confirma si es un transformer denso, MoE o híbrido), ni el número de tokens de entrenamiento, la composición del dataset o el proceso de alineamiento completo. La model card únicamente indica que el modelo ha pasado por DPO (Direct Preference Optimization) y que ha sido "abliterated" y "decensored", lo que implica un proceso de modificación de pesos o de ajuste fino para eliminar o atenuar los mecanismos de rechazo y censura del modelo original.

El repositorio incluye archivos multimodales (mmproj-Q8_0 y mmproj-f16), lo que sugiere que el modelo base incorpora capacidades de visión o multimodalidad, aunque no se especifica el codificador visual ni el mecanismo de integración. Las etiquetas "muse-glimmer" y "gleam" aparecen en la model card sin explicación adicional. No se dispone de información sobre innovaciones técnicas como decodificación especulativa, atención lineal u otras.

## Capacidades

- Generación de texto creativo y prosa: el modelo está etiquetado como "creative-writing" y "prose", orientado a la producción de textos literarios.
- Roleplay y conversación: etiquetas "roleplay" y "conversational"; el modelo está pensado para mantener personajes y diálogos multi-turno.
- Contenido sin censura: etiquetas "abliterated", "uncensored" y "decensored", lo que indica que el modelo ha sido modificado para reducir rechazos y filtrado de contenido.
- Multilingüe: soporte declarado para inglés, francés, italiano, japonés, coreano y ruso.
- Multimodalidad (visión): la presencia de archivos mmproj sugiere soporte de entrada de imágenes, aunque no se detalla su alcance.
- Compatibilidad con vLLM: la etiqueta "vllm" indica que el modelo puede servirse con ese motor de inferencia.
- No se dispone de información sobre tool calling, function calling, razonamiento matemático, generación de código ni modo de pensamiento (thinking).

## Casos de uso

- Escritura creativa y generación de prosa: el modelo está especializado en texto literario; se usaría para redactar relatos, capítulos de novela o guiones con un estilo controlado mediante prompts, aprovechando su entrenamiento en prosa y su orientación a "creative-writing".
- Roleplay y personajes conversacionales: para chatbots de rol o juegos de texto, el modelo mantiene personajes y diálogos multi-turno; su etiqueta "roleplay" y su naturaleza "uncensored" lo hacen adecuado para escenarios narrativos sin restricciones temáticas.
- Generación de contenido sin filtrado para investigación: investigadores que estudian el comportamiento de modelos sin censura pueden usar esta variante para comparar respuestas frente a versiones alineadas.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB), el modelo puede ejecutarse en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) mediante llama.cpp u Ollama, lo que permite uso offline y privado.
- Servicio de inferencia con vLLM: la etiqueta "vllm" indica compatibilidad con ese motor, útil para servir el modelo en producción con batching y gestión de peticiones concurrentes.
- Traducción y generación multilingüe: con soporte para seis idiomas, puede emplearse en tareas de generación y adaptación de texto entre inglés, francés, italiano, japonés, coreano y ruso.
- Aplicaciones multimodales: si se confirma el soporte de visión mediante los archivos mmproj, podría usarse para descripción de imágenes o generación de texto condicionada por imagen, aunque no hay documentación que lo detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo del repositorio): Q2_K ≈ 10,8 GB; Q3_K_S ≈ 12,6 GB; Q3_K_M ≈ 13,8 GB; Q3_K_L ≈ 14,8 GB; IQ4_XS ≈ 15,4 GB; Q4_K_S ≈ 16,2 GB; Q4_K_M ≈ 17,0 GB; Q5_K_S ≈ 19,4 GB; Q5_K_M ≈ 19,9 GB; Q6_K ≈ 23,0 GB; Q8_0 ≈ 29,7 GB. A estos tamaños hay que añadir la memoria para el contexto y el overhead del runtime.
- GPU recomendadas: para Q4_K_M (17,0 GB) se necesita al menos una GPU con 24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090) o una A100/H100 de 40 GB o más para mayor margen de contexto. Para Q8_0 (29,7 GB) se requiere una GPU de 40 GB o más (A100 40GB, A100 80GB, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 en GPUs de 24 GB (RTX 4090, RTX 3090); las cuantizaciones Q2–Q3 podrían caber en GPUs de 16 GB, aunque con menor calidad.
- Opciones de despliegue: llama.cpp, Ollama (compatibles con GGUF), vLLM (etiqueta "vllm" en la model card) y cualquier runtime que soporte GGUF. Los archivos mmproj permiten el uso multimodal en runtimes compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras alternativas de la misma categoría (modelos de ~28B orientados a escritura creativa o roleplay sin censura). No disponible.

## Limitaciones y advertencias

- Contenido sin censura: las etiquetas "abliterated", "uncensored" y "decensored" indican que el modelo ha sido modificado para reducir rechazos; esto implica riesgo de generar contenido inapropiado, ofensivo o inseguro, y requiere moderación en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo derivado de un base no identificado y modificado para eliminar censura, los sesgos del modelo original pueden persistir o amplificarse.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; en tareas de generación creativa el riesgo de inventar información es inherente.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara para seis idiomas, pero no se especifica el nivel de calidad por idioma.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft; sin embargo, el uso de un modelo "uncensored" puede conllevar obligaciones regulatorias según la jurisdicción.
- Caveats para producción: no hay benchmarks publicados, no se documenta la arquitectura ni el entrenamiento, y el modelo base (meepen/Gilt-30B) no está descrito en detalle; se recomienda validación propia antes de desplegar en producción.
- El repositorio ocupa 197,5 GB por incluir todas las cuantizaciones; la descarga debe seleccionarse por archivo individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gilt-30B-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Gilt-30B-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Gilt-30B-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
