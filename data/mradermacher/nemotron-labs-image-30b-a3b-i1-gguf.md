# mradermacher/Nemotron-Labs-Image-30B-A3B-i1-GGUF

## Resumen

Nemotron-Labs-Image-30B-A3B es un modelo desarrollado por NVIDIA Research dentro de la familia Nemotron Labs, orientado a la generación de imágenes. La variante aquí descrita es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo original cuenta con aproximadamente 32.600 millones de parámetros totales (32.634.904.896 según los pesos en safetensors) y sigue un esquema de mezcla de expertos (MoE), tal como indica el sufijo "A3B" en su nombre, que sugiere unos 3.000 millones de parámetros activos por token.

Esta ficha se centra en la versión cuantizada i1-GGUF, que emplea cuantizaciones ponderadas con matriz de importancia (imatrix) para preservar la calidad en rangos bajos de bits. El repositorio ocupa 480,1 GB e incluye desde cuantizaciones agresivas i1-IQ1_S (18,8 GB) hasta i1-Q6_K (34,7 GB), lo que facilita el despliegue en GPUs de consumo y estaciones de trabajo.

La relevancia actual del modelo radica en su condición de modelo de generación de imágenes de gran escala publicado con licencia NVIDIA y disponible en formato GGUF, algo poco habitual en este segmento. No obstante, la información pública proporcionada es muy limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según el sufijo A3B del nombre; detalles internos no disponibles |
| Parámetros totales | 32.634.904.896 (≈32,6 mil millones) |
| Parámetros activos | Aproximadamente 3 mil millones (inferido del sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de un archivo imatrix de 0,2 GB) |
| Idiomas soportados | Inglés (según la model card: `language: en`) |
| Licencia | NVIDIA License (`nvidia-license`, enlace a LICENSE en el repo base) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base está en safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es `nvidia/Nemotron-Labs-Image-30B-A3B`, un modelo de generación de imágenes de NVIDIA con arquitectura de mezcla de expertos (MoE) y aproximadamente 32,6 mil millones de parámetros totales. El sufijo "A3B" indica que alrededor de 3 mil millones de parámetros están activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de detalles sobre el número de expertos, la dimensión oculta, el mecanismo de atención ni la longitud de contexto.

En cuanto al entrenamiento, no se han publicado en la información proporcionada datos sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card del repositorio cuantizado se limita a documentar el proceso de cuantización: cuantizaciones ponderadas con imatrix generadas por mradermacher a partir del modelo original, con versiones estáticas disponibles en un repositorio paralelo. Tampoco se detalla el proceso de alineación ni las técnicas de generación de imágenes empleadas (difusión, autoregresiva u otras).

## Capacidades

- Generación de imágenes: el modelo está etiquetado como `image-generation` en Hugging Face, por lo que su función principal es producir imágenes a partir de indicaciones textuales.
- Conversación: la etiqueta `conversational` sugiere soporte para interacción multi-turno, aunque no se detalla el alcance.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en infraestructuras de inferencia compatibles con Hugging Face Endpoints.
- Idiomas: la model card declara únicamente inglés (`language: en`); no se confirma soporte multilingüe.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de ilustraciones para prototipado de producto: el modelo puede producir imágenes a partir de descripciones textuales en inglés, útil para equipos de diseño que necesitan iterar conceptos visuales antes de encargar arte final. Su tamaño MoE permite ejecutarlo en estaciones de trabajo con GPUs de 24 GB o más usando cuantizaciones i1-Q4_K_M (25,5 GB) o inferiores.
- Creación de contenido para marketing: generación de imágenes de campaña, banners y material gráfico a partir de briefs textuales, con la ventaja de que el modelo puede desplegarse on-premise para evitar enviar datos creativos a servicios en la nube.
- Enriquecimiento de datasets sintéticos: generación de imágenes etiquetadas para entrenar otros modelos de visión artificial, aprovechando que el modelo puede ejecutarse localmente con cuantizaciones de 18,8-25,5 GB en GPUs de consumo como la RTX 4090.
- Prototipado rápido en investigación: investigadores que necesitan comparar variantes de prompts o estudiar el comportamiento de modelos de imagen a gran escala pueden usar las cuantizaciones i1 para reducir requisitos de VRAM manteniendo una calidad razonable.
- Despliegue en entornos con requisitos de soberanía del dato: organizaciones que no pueden usar APIs externas pueden servir el modelo con llama.cpp u Ollama en infraestructura propia, gracias a la disponibilidad de GGUF y a la licencia NVIDIA.
- Educación y demostraciones: la disponibilidad de cuantizaciones desde 18,8 GB permite ejecutar el modelo en laboratorios docentes con una sola GPU consumer, facilitando prácticas sobre modelos generativos de imagen a gran escala.
- Integración en pipelines de generación de assets: el modelo puede formar parte de un flujo automatizado que genere imágenes a partir de plantillas de texto, siempre que se validen los resultados por la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18,8 GB (i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS) y 34,7 GB (i1-Q6_K), pasando por 22,9 GB (i1-Q4_K_S), 25,5 GB (i1-Q4_K_M) y 27,1 GB (i1-Q5_K_M).
- GPU recomendadas: para cuantizaciones i1-Q4_K_M o superiores se recomiendan GPUs con 24-48 GB de VRAM (RTX 4090, RTX A6000, L40S, A100 40 GB). Para cuantizaciones i1-IQ2 o i1-IQ3 puede bastar con 20-24 GB.
- ¿Cabe en GPU de consumo? Sí: la RTX 4090 (24 GB) puede ejecutar i1-Q4_K_S (22,9 GB) e i1-Q4_K_M (25,5 GB) con posible offload parcial; la RTX 3090 (24 GB) queda en una situación similar. Las cuantizaciones i1-IQ2 (18,8-18,9 GB) caben en GPUs de 20-24 GB con margen.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, text-generation-webui) para GGUF; el modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (generación de imágenes con arquitectura MoE de ~30B) en la documentación proporcionada. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B (i1-GGUF) | 32,6B totales / ~3B activos | No disponible | NVIDIA License | GGUF | Generación de imágenes, cuantizado por mradermacher |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo de generación de imágenes, es previsible que herede sesgos de sus datos de entrenamiento, pero no hay confirmación oficial.
- Riesgo de alucinación: no evaluado en la documentación disponible; en generación de imágenes, el riesgo se traduce en imágenes que no se corresponden fielmente con el prompt.
- Limitaciones de contexto e idioma: la model card declara únicamente inglés; no se especifica la longitud de contexto, lo que impide evaluar el rendimiento en prompts largos.
- Restricciones de licencia: la licencia NVIDIA License puede imponer condiciones específicas para uso comercial, redistribución y despliegue; es necesario revisar el archivo LICENSE del repositorio base antes de utilizarlo en producción.
- Cuantizaciones agresivas: las variantes i1-IQ1 e i1-IQ2 (18,8-18,9 GB) están etiquetadas por el autor como "for the desperate" o "mostly desperate", lo que indica una degradación de calidad significativa; para producción se recomienda i1-Q4_K_M o superior.
- Ausencia de benchmarks: no hay métricas publicadas que permitan comparar la calidad de las imágenes generadas frente a alternativas, lo que dificulta la selección objetiva del modelo.
- Fecha de creación del repositorio: el repositorio figura creado el 26 de noviembre de 2026, fecha posterior a la redacción habitual de fichas técnicas; conviene verificar la vigencia de los enlaces y del modelo base.
- Compatibilidad: el soporte de esta variante GGUF en frameworks distintos de llama.cpp no está confirmado.

## Enlaces

- Repositorio Hugging Face (cuantización i1-GGUF): https://huggingface.co/mradermacher/Nemotron-Labs-Image-30B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/Nemotron-Labs-Image-30B-A3B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Nemotron-Labs-Image-30B-A3B-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
