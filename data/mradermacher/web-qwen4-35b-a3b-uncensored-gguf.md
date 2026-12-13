# mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six y convertido a GGUF por mradermacher. Se trata de un modelo derivado de la familia Qwen4 con arquitectura MoE (mixture of experts), orientado a desarrollo web, frontend y gráficos 3D con Three.js, y con un proceso de "abliteration" que elimina los mecanismos de rechazo, dando lugar a un modelo "uncensored" de cero rechazos.

El modelo base declara 55.518.065.792 parámetros totales según los safetensors, aunque su denominación comercial es "35B-A3B", lo que sugiere 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token (cifra no confirmada en la información disponible). Incorpora capacidades multimodales (VLM) mediante un proyector mmproj, y soporta inglés y chino.

Esta ficha es relevante porque combina tres tendencias actuales: modelos MoE eficientes en inferencia, especialización en generación de código frontend/3D, y la corriente de modelos "abliterated" sin restricciones de rechazo. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" plantea consideraciones de seguridad importantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal (VLM) |
| Parámetros totales | 55.518.065.792 (según safetensors) |
| Parámetros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |
| Tamaño del repo | 406,9 GB |
| Descargas | 2.868 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con un diseño multimodal que incorpora un proyector visual (mmproj) para procesar imágenes junto con texto. La nomenclatura "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. No obstante, los safetensors del modelo base reportan 55,5 mil millones de parámetros, una discrepancia que la información disponible no permite resolver.

El modelo base ha sido sometido a un proceso de "abliteration" (abliteración), una técnica de post-entrenamiento que modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, resultando en un modelo de "cero rechazo" con un modo dual declarado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO más allá del proceso de abliteración. La especialización declarada en desarrollo web, frontend y Three.js sugiere un ajuste fino orientado a código de interfaz y gráficos 3D.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Generación de código especializado en desarrollo web, frontend y gráficos 3D con Three.js.
- Capacidades multimodales (VLM): procesamiento de imágenes mediante el proyector mmproj.
- Modo "uncensored" con cero rechazos y modo dual declarado.
- Razonamiento y resolución de problemas de programación.
- No se confirma soporte de tool calling o function calling en la información disponible.
- No se confirma soporte de agentes o razonamiento multi-paso en la información disponible.
- No se confirman capacidades de audio ni modo "thinking" explícito.

## Casos de uso

- Generación de componentes frontend: el modelo puede producir código HTML, CSS y JavaScript para interfaces de usuario, aprovechando su especialización declarada en frontend y su ventana de contexto (no especificada) para mantener coherencia en proyectos extensos.
- Creación de escenas 3D con Three.js: adecuado para generar código de gráficos interactivos, animaciones y visualizaciones 3D directamente en el navegador, gracias a su ajuste específico en Three.js.
- Asistencia en desarrollo web full-stack: puede integrarse en editores o IDE para autocompletar y refactorizar código de aplicaciones web, con soporte bilingüe inglés-chino para equipos internacionales.
- Análisis de capturas de interfaz: al ser multimodal, puede recibir imágenes de mockups o capturas de pantalla y generar el código correspondiente para replicar la interfaz.
- Prototipado rápido de aplicaciones web: útil para generar esqueletos de proyectos y maquetas funcionales en fases tempranas de desarrollo.
- Investigación sobre alineamiento y seguridad: el carácter abliterated lo hace útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y evaluar riesgos en entornos controlados.
- Generación de contenido sin restricciones en entornos de investigación: para experimentos que requieran respuestas sin filtros de contenido, siempre con supervisión y en contextos legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~25,3 GB, Q4_K_M ~36,1 GB, Q8_0 ~59,5 GB (más el proyector mmproj de 0,7-1,0 GB si se usa el modo multimodal).
- GPU recomendadas: para Q4_K_M se requiere al menos 40 GB de VRAM (A100 40GB, A6000 48GB); para Q8_0 se recomienda A100 80GB o H100.
- En GPU de consumo: las cuantizaciones Q2_K y Q3_K_S (~25-28 GB) pueden caber en una RTX 3090/4090 de 24 GB solo con offloading parcial a RAM; Q4_K_S y superiores no caben en GPU de consumo de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored (este) | ~55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF cuantizado | Especializado en web/Three.js, multimodal, uncensored |
| Qwen2.5-Coder-32B | 32B densos | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Especializado en código, sin modo uncensored |
| DeepSeek-Coder-V2-Lite | 16B totales / 2,4B activos | 128K | DeepSeek License | safetensors, GGUF | MoE de código, licencia más restrictiva |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE generalista, sin especialización web |

La comparativa con modelos concretos de la misma categoría no está disponible en la información proporcionada; las alternativas anteriores son referencias de categoría y sus datos pueden variar según la versión consultada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso sin filtro; requiere supervisión humana en producción.
- Riesgo elevado de alucinación, especialmente en código generado sin validación; no se han publicado benchmarks que cuantifiquen su fiabilidad.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en proyectos de gran tamaño.
- Discrepancia entre los parámetros declarados en el nombre (35B) y los safetensors (55,5B); conviene verificar el modelo base antes de desplegarlo.
- Aunque la licencia es Apache 2.0, el uso de un modelo sin alineamiento puede contravenir políticas de plataformas o normativas según el contexto de aplicación.
- El tamaño del repo (406,9 GB) y las cuantizaciones de gran volumen exigen infraestructura de almacenamiento y ancho de banda considerables.
- No se confirma soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Web-Qwen4-35B-A3B-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
