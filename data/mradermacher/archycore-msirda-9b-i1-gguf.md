# mradermacher/ArchyCore-Msirda-9B-i1-GGUF

## Resumen

ArchyCore-Msirda-9B-i1-GGUF es la versión cuantizada con imatrix del modelo multimodal ArchyCore-Msirda-9B, publicada por el cuantizador habitual mradermacher. El modelo original lo desarrolla medismera y se presenta como un VLM de 9.197.093.888 parámetros orientado a agentes autónomos, con capacidades declaradas de tool calling, coding, ciberseguridad ofensiva y razonamiento multilingüe (inglés y árabe). La model card lo etiqueta como "abliterated" y "zero-refusal", es decir, un modelo deliberadamente descensurado.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen (las etiquetas mencionan qwen3.5) adaptado para flujos agénticos y visión; por otro, advierte de que el repositorio no incluye resultados de benchmarks, licencia declarada ni documentación técnica sobre el entrenamiento. El repositorio contiene únicamente cuantizaciones GGUF generadas con imatrix, no los pesos originales en safetensors.

El pipeline declarado es image-text-to-text, lo que implica soporte de entrada de imágenes junto con texto. Las cuantizaciones publicadas en este repositorio cubren desde Q2_K hasta Q4_K_S; el resto de tipos (Q5, Q6, Q8, etc.) están en el repositorio estático del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), base declarada Qwen; detalles no disponibles |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S (en este repo); Q2_K, IQ3_XXS, IQ3_M, IQ3_S, IQ3_XS, IQ3_L, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q4_0, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, IQ4_NL en el repo estático |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Precisión original | bfloat16 |
| Tamaño del repo | 14,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que apuntan a una base Qwen (etiqueta "qwen3.5") adaptada a modalidad visión-lenguaje. El pipeline image-text-to-text confirma que el modelo acepta imágenes además de texto, y las etiquetas mencionan capacidades de OCR y GUI grounding, lo que sugiere un entrenamiento orientado a la comprensión de capturas de pantalla e interfaces. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La model card indica que se trata de un modelo "abliterated", una técnica de modificación de pesos que elimina la dirección de rechazo en el espacio de activaciones, y lo etiqueta como "zero-refusal" y "uncensored". No se documenta el proceso de abliteración aplicado ni el impacto sobre capacidades. Las cuantizaciones de este repositorio usan imatrix (importance matrix) generada a partir del modelo base, lo que según el autor mejora la calidad frente a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetas "reasoning" y "arch-mindset").
- Generación de código (etiqueta "coding").
- Tool calling y function calling, orientado a agentes autónomos.
- Comprensión de imágenes (VLM): OCR y GUI grounding según etiquetas.
- Capacidades de ciberseguridad y red team declaradas por el autor.
- Multilingüe limitado a inglés y árabe.
- Modo sin rechazo ("zero-refusal"), lo que implica ausencia deliberada de negativas a peticiones.
- Compatibilidad declarada con vLLM, SGLang, Ollama y llama.cpp.

## Casos de uso

- Agente autónomo con tool calling: el modelo puede encadenar llamadas a funciones en flujos multi-paso, adecuado para orquestación de tareas donde se requiere planificación y ejecución de herramientas.
- Automatización de atención al cliente en inglés o árabe: conversaciones multi-turno con soporte de contexto textual e imágenes (capturas, documentos escaneados) gracias a su naturaleza VLM.
- Extracción de datos de documentos e interfaces: OCR y GUI grounding permiten procesar capturas de pantalla o formularios y devolver información estructurada.
- Asistencia en tareas de seguridad ofensiva: el modelo está orientado a red team y análisis de vulnerabilidades, útil en entornos controlados de pentesting con supervisión humana.
- Generación de código en pipelines de desarrollo: soporta function calling, lo que permite integrarlo en asistentes de IDE o flujos de CI/CD para autocompletado y revisión.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_S (5,6 GB) permiten ejecución en GPU consumer de 8 GB o superiores mediante llama.cpp u Ollama.
- Investigación sobre alineación y modelos sin rechazo: útil para estudiar el comportamiento de modelos abliterated frente a modelos alineados convencionalmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB con i1-Q2_K, ~4,7 GB con i1-IQ3_M, ~5,6 GB con i1-Q4_K_S (más overhead de contexto y del proyector visual mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para el modelo en bfloat16 completo (~18,4 GB de pesos).
- Cabe en GPU consumer: sí, desde 8 GB de VRAM con cuantizaciones Q2/IQ3; 12 GB recomendable para Q4 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y SGLang (estos dos últimos requieren pesos no GGUF o soporte GGUF específico), transformers para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-9B | 9,2 B | no disponible | texto + imagen | no disponible | GGUF y safetensors |
| Qwen2.5-VL-7B | 7 B | 128 K | texto + imagen | Apache 2.0 | amplia |
| Gemma 3 12B | 12 B | 128 K | texto + imagen | Gemma license | amplia |
| Llama 3.2 11B Vision | 11 B | 128 K | texto + imagen | Llama license | amplia |

La comparación es orientativa: los datos de contexto y licencia de ArchyCore-Msirda-9B no están disponibles en la información proporcionada, y no se han publicado benchmarks que permitan comparar su rendimiento real con los modelos citados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos comparables.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; riesgo legal en producción.
- Modelo "abliterated" y "zero-refusal": elimina deliberadamente los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro sin filtros.
- Orientación a ciberseguridad ofensiva: su uso en red team debe enmarcarse en entornos autorizados y con supervisión.
- Idiomas limitados a inglés y árabe; rendimiento en castellano no documentado.
- Riesgo de alucinación no cuantificado; sin benchmarks no es posible estimar su fiabilidad.
- Longitud de contexto desconocida: limita la planificación de despliegues con documentos largos.
- Repositorio con 0 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria.
- El repositorio solo contiene cuantizaciones GGUF; los mmproj para visión están en el repositorio estático del mismo autor, no en este.
- Fecha de creación futura (2026-12-07) en los metadatos, lo que sugiere posible manipulación o error en el registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-9B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-9B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
