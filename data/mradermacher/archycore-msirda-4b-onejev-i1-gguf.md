# mradermacher/ArchyCore-Msirda-4B-OneJev-i1-GGUF

## Resumen

ArchyCore-Msirda-4B-OneJev-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal medismera/ArchyCore-Msirda-4B-OneJev, un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) que se presenta como un VLM (vision-language model) orientado a tareas de agente autónomo, tool calling, programación y ciberseguridad ofensiva. La cuantización la firma mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF, y sigue el formato i1 (imatrix) con un conjunto amplio de niveles de compresión que van desde IQ1_S (1,6 GB) hasta Q6_K (más de 3 GB).

El modelo base se etiqueta como derivado de la familia Qwen3.5 y se comercializa bajo la etiqueta "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas mediante técnicas de abliteration, lo que lo orienta a usos sin filtros de contenido. Declara soporte para inglés y árabe, capacidades de visión (image-text-to-text), tool calling, razonamiento multi-paso y despliegue en vLLM, SGLang, Ollama y llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización lista para producción local en GPUs de consumo; por otro, advierte de que el modelo base carece de licencia declarada y de que sus etiquetas "zero-refusal" implican riesgos considerables para uso comercial o en entornos regulados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), base declarada Qwen3.5; no se detalla la variante exacta |
| Parámetros totales | 4.205.751.296 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | inglés y árabe (según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors y bfloat16 |
| Tamaño del repo | 54,5 GB (incluye todos los quants) |
| Precisión original | bfloat16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificarla como un transformer multimodal de la familia Qwen3.5, con capacidad de procesar imagen y texto (pipeline image-text-to-text) y pesos en bfloat16 en el modelo original. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el componente de visión (encoder visual), y tampoco se documenta la longitud de contexto nativa.

Respecto al entrenamiento, la model card no aporta datos sobre el volumen de tokens, la composición del dataset ni si se aplicaron fases de RLHF, DPO o similar. Las etiquetas "abliterated" y "uncensored" sugieren que se ha aplicado abliteration sobre el modelo base para eliminar direcciones de rechazo, pero no se documenta la metodología ni el impacto sobre capacidades. La cuantización i1 utiliza un fichero imatrix propio (0,1 GB) para guiar la compresión, lo que suele mejorar la calidad frente a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a tareas de agente autónomo.
- Capacidad multimodal: entrada de imagen y texto (image-text-to-text), con soporte de VLM.
- Tool calling y function calling, pensado para integración en pipelines de agentes.
- Programación (coding) y tareas de ciberseguridad ofensiva (red-team) según las etiquetas del autor.
- Multilingüe limitado a inglés y árabe.
- Modo sin rechazo ("zero-refusal", "unrestricted"), con las implicaciones éticas y legales que ello conlleva.
- Despliegue compatible con vLLM, SGLang, Ollama y llama.cpp.

## Casos de uso

- Asistente de agente autónomo en local: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso, desplegado con Ollama o llama.cpp en una estación de trabajo con GPU de consumo.
- Automatización de tareas de programación: generación y revisión de código con soporte de function calling, integrable en scripts de CI/CD que invoquen el modelo vía API local.
- Análisis de imágenes en pipelines de documentación: al ser un VLM, puede describir o extraer información de capturas y diagramas en flujos internos.
- Pruebas de seguridad ofensiva controladas: etiquetado como red-team, útil en laboratorios de pentesting con supervisión humana y dentro de un marco legal.
- Procesamiento bilingüe inglés-árabe: atención al cliente o traducción asistida en entornos donde se requieran ambos idiomas.
- Experimentación en investigación sobre alineación y abliteration: permite estudiar el comportamiento de modelos sin capas de rechazo en entornos académicos controlados.
- Despliegue en hardware modesto: las cuantizaciones IQ2/IQ3 permiten ejecución en GPUs con 4-6 GB de VRAM para prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6-2,0 GB para IQ1/IQ2, 2,2-2,6 GB para IQ3, 2,7-2,9 GB para Q4, 3,1-3,2 GB para Q5 y más de 3,5 GB para Q6_K (sin contar el encoder visual ni el contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 para despliegue en servidor con vLLM o SGLang.
- Cabe en GPUs de consumo: sí, desde GPUs con 4-6 GB de VRAM en cuantizaciones bajas; se recomienda Q4_K_M o IQ4_XS para el mejor equilibrio tamaño/calidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang; los ficheros mmproj para visión están en el repositorio estático del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ArchyCore-Msirda-4B-OneJev-i1-GGUF | 4,2 B | no disponible | no disponible | GGUF en HF |
| Qwen2.5-VL-3B-Instruct | ~3 B | 32k (aprox., según familia) | Apache 2.0 (familia Qwen) | safetensors y GGUF de terceros |
| Llama 3.2 3B Vision | ~3 B | 128k | Llama Community License | safetensors y GGUF |
| Phi-3.5-vision | ~4,2 B | 128k | MIT | safetensors |

La comparación es orientativa: los datos de contexto y licencia de los modelos alternativos provienen de sus familias publicadas, mientras que para el modelo objeto de esta ficha no se dispone de esa información en la model card. El principal diferencial del modelo evaluado es su carácter "uncensored" y su orientación a agentes y red-team, frente a alternativas con licencias permisivas y filtros de seguridad activos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones legales del modelo base ni de la cuantización.
- Modelo "uncensored" y "abliterated": ausencia de capas de rechazo, con riesgo elevado de generar contenido dañino, ilegal o inseguro; no apto para producción sin moderación externa.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni benchmarks que permitan estimar la tasa de error.
- Idiomas limitados a inglés y árabe; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Etiquetas de razonamiento tipo think no verificadas en la documentación; el comportamiento del modo de razonamiento no está descrito.
- El repositorio pesa 54,5 GB por acumulación de cuantizaciones; conviene descargar solo el fichero necesario.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-OneJev-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-4B-OneJev
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-OneJev-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-4B-OneJev-i1-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
