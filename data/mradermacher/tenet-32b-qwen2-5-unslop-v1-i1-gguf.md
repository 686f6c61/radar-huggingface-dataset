# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF es la versión cuantizada con imatrix del modelo Tenet-32B-Qwen2.5-Unslop-v1, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) derivado de la familia Qwen2.5, afinado con técnicas de RL (GRPO) y orientado a casos de uso agénticos, tool-use y generación de código. El sufijo "Unslop" y las etiquetas "abliterated" y "uncensored" indican que el autor ha aplicado procesos de eliminación de rechazos y modificación de comportamientos de alineación.

El modelo base se distribuye en formato safetensors y esta versión concreta ofrece cuantizaciones GGUF en una amplia gama de tipos (desde IQ1_S hasta Q6_K, además de Q4_0 y Q4_1), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales significativas.

La relevancia actual del modelo radica en su orientación explícita a flujos agénticos y de tool calling, junto con su naturaleza "uncensored", que lo hace atractivo para desarrolladores que necesitan un modelo sin filtros de rechazo para tareas de automatización, generación de código y razonamiento multi-paso. El repositorio acumula más de 10.000 descargas, lo que refleja un interés considerable de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5, según el nombre del modelo) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también existe una versión estática en el repo mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF |
| Idiomas soportados | en, zh, ru (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Qwen2.5, con aproximadamente 32,8 mil millones de parámetros. El nombre "Tenet-32B-Qwen2.5-Unslop-v1" indica que se trata de un fine-tuning del modelo Qwen2.5-32B, aunque no se especifica en la información disponible si se trata de una destilación, un fine-tuning completo o una modificación de pesos. Las etiquetas incluyen "grpo" (Group Relative Policy Optimization), lo que sugiere que se aplicó aprendizaje por refuerzo para mejorar comportamientos específicos, probablemente relacionados con tool-use, razonamiento agéntico y generación de código.

El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que probablemente se utilizaron para el entrenamiento y la evaluación del modelo. La etiqueta "abliterated" indica que se aplicaron técnicas para eliminar la dirección de rechazo en el espacio de activaciones, y "unslop" sugiere un proceso de limpieza de respuestas excesivamente verbosas o genéricas. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la innovación técnica concreta más allá de lo indicado.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento multi-paso y capacidades agénticas (etiqueta "agentic").
- Tool calling y function calling, orientado a integración con APIs y pipelines.
- Generación de código y tareas de programación (etiqueta "coding").
- Comportamiento "uncensored" y "abliterated": menor probabilidad de rechazar peticiones por motivos de alineación.
- Soporte de cuantizaciones GGUF para despliegue en llama.cpp, Ollama y otras herramientas compatibles.
- Compatibilidad con vLLM y OpenRouter (según etiquetas), lo que facilita el despliegue en producción.
- Capacidad de ejecutar tareas de razonamiento SQL (dataset Tenet-Incident-SQL-RLVR).

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno en inglés, chino y ruso, con capacidad de tool calling para consultar bases de datos o APIs de ticketing, lo que permite resolver incidencias sin intervención humana en flujos bien definidos.
- **Generación de código en producción**: gracias a su orientación a coding y tool-use, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar pull requests, con la ventaja de que su naturaleza "uncensored" evita rechazos en tareas de refactorización agresiva.
- **Agentes autónomos de automatización**: el modelo puede actuar como planificador en sistemas multi-agente, descomponiendo tareas en pasos y llamando a herramientas externas, gracias a sus capacidades agénticas y de razonamiento multi-paso.
- **Análisis de incidentes y consultas SQL**: el dataset Tenet-Incident-SQL-RLVR sugiere que el modelo está entrenado para generar y depurar consultas SQL en contextos de incidentes, lo que lo hace útil en herramientas de observabilidad y SRE.
- **Despliegue en entornos con hardware limitado**: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM, lo que facilita prototipado y pruebas locales sin necesidad de infraestructura cloud.
- **Investigación en alineación y seguridad**: al ser un modelo "abliterated" y "uncensored", puede utilizarse como objeto de estudio para analizar comportamientos sin filtros, sesgos y riesgos en modelos de gran tamaño.
- **Generación de contenido multilingüe**: con soporte para inglés, chino y ruso, puede emplearse en la localización de documentación técnica o en la generación de respuestas en centros de soporte multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según tamaño de cuantización):
  - i1-IQ1_S: ~7,4 GB
  - i1-IQ2_XXS: ~9,1 GB
  - i1-IQ2_M: ~11,4 GB
  - i1-IQ3_XXS: ~12,9 GB
  - i1-IQ3_M: ~14,9 GB
  - i1-IQ4_XS: ~17,8 GB
  - i1-Q4_K_M: ~20,0 GB
  - i1-Q5_K_M: ~23,4 GB
  - i1-Q6_K: ~27,0 GB
- **GPU recomendadas**:
  - Cuantizaciones IQ1/IQ2: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070.
  - Cuantizaciones IQ3/IQ4: RTX 4080, RTX 4090, A5000.
  - Cuantizaciones Q5/Q6: A100 40 GB, H100, RTX 4090 (con posible offload parcial).
- **¿Cabe en consumer GPU?**: sí, las cuantizaciones IQ1_S e IQ2_XXS caben en GPUs de 8-12 GB; las IQ3 y IQ4 requieren 16-24 GB; las Q5 y Q6 requieren 24 GB o más.
- **Opciones de despliegue**: llama.cpp, Ollama, vLLM (para el modelo base en safetensors o FP8), OpenRouter (según etiquetas), TGI no confirmado.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF | ~32,8 B | No disponible | Apache 2.0 | GGUF | Uncensored, agéntico, tool-use |
| Qwen2.5-32B-Instruct | ~32,8 B | 128K (según Qwen2.5) | Apache 2.0 | Safetensors, GGUF | Modelo base oficial, alineado |
| Llama-3.3-70B-Instruct | ~70 B | 128K | Llama 3.3 Community License | Safetensors, GGUF | Mayor tamaño, requiere más VRAM |
| Mistral-Large-Instruct | ~123 B | 128K | Mistral Research License | Safetensors | No apto para uso comercial sin licencia |

La comparativa se basa en características generales de modelos de la misma categoría; no se dispone de datos de rendimiento comparativo para Tenet-32B.

## Limitaciones y advertencias

- **Sesgos conocidos**: al ser un modelo "abliterated" y "uncensored", puede generar contenido sesgado, ofensivo o inapropiado con mayor facilidad que modelos alineados; no se han documentado evaluaciones de sesgo en la información disponible.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede inventar hechos, especialmente en tareas de razonamiento complejo o con contextos largos; no se han publicado métricas de fidelidad.
- **Limitaciones de contexto o idioma**: la longitud de contexto no está especificada; los idiomas soportados son inglés, chino y ruso, por lo que el rendimiento en castellano u otros idiomas puede ser inferior.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 puede tener sus propias condiciones; se recomienda revisar la licencia del modelo original.
- **Caveats para producción**: el modelo es una cuantización GGUF, lo que puede degradar la calidad respecto al modelo en safetensors; las cuantizaciones IQ1 e IQ2 tienen calidad muy baja según las notas del autor. Además, el comportamiento "uncensored" puede violar políticas de contenido en entornos corporativos o regulados.

## Enlaces

- [Hugging Face: mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF](https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF)
- [Modelo base: mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1](https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1)
- [Cuantizaciones estáticas: mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF](https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF)
- [Página de descargas del cuantizador](https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF)
- [DOI: 10.5281/zenodo.24705758](https://doi.org/10.5281/zenodo.24705758)
- [Dataset: mr-andrey-isachenko/Tenet-Contrast-TriAnchor](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor)
- [Dataset: mr-andrey-isachenko/Tenet-Unslop-Arena-Bench](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench)
- [Dataset: mr-andrey-isachenko/Tenet-Incident-SQL-RLVR](https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
