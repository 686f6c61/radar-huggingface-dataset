# mradermacher/Qwen3.5-4B-agent-grpo-i1-GGUF

## Resumen

Qwen3.5-4B-agent-grpo-i1-GGUF es una colección de cuantizaciones GGUF del modelo sirCamp/Qwen3.5-4B-agent-grpo, un ajuste fino de Qwen3.5-4B orientado a agentes, tool calling y function calling, entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). El trabajo de cuantización lo firma mradermacher, que distribuye tanto cuantizaciones estáticas como dinámicas con imatrix, además del fichero imatrix para generar cuantizaciones propias.

El modelo base parte de la familia Qwen3.5 de 4B parámetros (4.326.350.848 parámetros reales según safetensors), lo que lo sitúa en el rango de modelos pequeños capaces de ejecutarse en hardware de consumo. La especialización en agentes y tool calling lo hace relevante para pipelines que necesitan invocar funciones externas de forma fiable sin depender de modelos mucho más grandes.

Esta ficha describe la versión GGUF cuantizada, publicada bajo licencia Apache 2.0 y con soporte declarado únicamente para inglés. El repositorio ocupa 39,6 GB e incluye 21 variantes de cuantización que van desde i1-Q2_K (2,1 GB) hasta i1-Q6_K (3,7 GB), lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B, ajustado con RL/GRPO); arquitectura detallada no disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; además de imatrix para cuantización propia y cuantizaciones estáticas en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-4B entrenado con GRPO, una variante de aprendizaje por refuerzo que optimiza la política comparando grupos de respuestas generadas para la misma consulta, sin necesidad de un modelo crítico separado. El objetivo declarado del ajuste es mejorar el comportamiento agéntico: tool calling, function calling y razonamiento multi-paso. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases adicionales de SFT o DPO.

La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer de 4B parámetros, pero la model card no especifica detalles como el número de capas, la dimensión oculta, el mecanismo de atención o si incorpora innovaciones como decodificación especulativa. La model card del cuantizador menciona que se trata de un modelo de visión, aunque no se aportan mmproj files en este repositorio (se remiten al repositorio estático). Las cuantizaciones se generan con imatrix, lo que según el autor mejora la calidad frente a cuantizaciones estáticas de tamaño similar.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling, capacidad principal para la que fue entrenado el ajuste.
- Comportamiento agéntico y razonamiento multi-paso, derivado del entrenamiento con GRPO.
- Posible soporte de visión según la model card del cuantizador (los mmproj files, si existen, están en el repositorio estático).
- Capacidades multilingües limitadas: solo se declara inglés.
- No se documentan capacidades específicas de matemáticas, código o modo thinking en la información disponible.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede encadenar llamadas a herramientas (APIs, bases de datos, sistemas de ficheros) gracias a su entrenamiento específico en tool calling con GRPO, integrándose en frameworks de agentes que consuman GGUF vía llama.cpp u Ollama.
- Asistentes de atención al cliente con integración de backend: el soporte de function calling permite consultar pedidos, stocks o estados de cuenta mediante herramientas externas en lugar de inventar respuestas.
- Enrutamiento y orquestación de flujos: un modelo de 4B cuantizado a Q4_K_M (2,9 GB) puede desplegarse en una sola GPU de consumo para clasificar intenciones y decidir qué herramienta invocar en un pipeline mayor.
- Prototipado rápido en local: las cuantizaciones de 2-3 GB permiten probar comportamientos agénticos en portátiles sin GPU dedicada, antes de escalar a modelos mayores.
- Automatización de tareas de desarrollo: invocación de funciones para consultar repositorios, lanzar tests o crear issues en pipelines de CI/CD, siempre que el entorno sea en inglés.
- Despliegue en entornos con restricciones de memoria: al ser Apache 2.0 y caber en 2-4 GB, es adecuado para dispositivos edge o contenedores con VRAM limitada donde un modelo mayor no es viable.
- Evaluación de técnicas de RL para agentes: sirve como referencia reproducible para comparar el efecto de GRPO en tool calling frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para cuantizaciones Q4 (i1-Q4_K_M: 2,9 GB), 3,5-4,5 GB para Q5-Q6 (i1-Q6_K: 3,7 GB) y 2-3 GB para Q2-Q3, añadiendo overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para cuantizaciones Q4-Q6; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para un modelo de 4B las consumer son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB o más; las cuantizaciones Q2-Q3 pueden ejecutarse incluso en iGPU o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye ficheros multi-parte que requieren concatenación previa según las instrucciones de TheBloke referenciadas por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B-agent-grpo-i1-GGUF (este) | 4,33B | no disponible | Agentes, tool calling (GRPO) | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4B aprox. | no disponible | Propósito general | Apache 2.0 | safetensors |
| sirCamp/Qwen3.5-4B-agent-grpo (original) | 4,33B | no disponible | Agentes, tool calling (GRPO) | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas puede degradar la calidad de forma notable.
- Al ser un ajuste con RL sobre un modelo de 4B, el riesgo de alucinación en tool calling existe: puede invocar funciones con argumentos incorrectos o inventar herramientas no disponibles.
- No se documentan sesgos conocidos, pero al no haber información sobre la composición del dataset de entrenamiento no puede descartarse la presencia de sesgos heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo Qwen3.5-4B original; conviene verificar las condiciones de la familia Qwen3.5 antes de producción.
- El repositorio de 39,6 GB contiene múltiples cuantizaciones; descargar solo la variante necesaria para evitar consumo innecesario de disco.
- La model card menciona que es un modelo de visión, pero los mmproj files no están en este repositorio; para uso multimodal hay que acudir al repositorio estático.
- No hay información sobre longitud de contexto, por lo que no debe asumirse una ventana grande para conversaciones multi-turno largas.
- Las cuantizaciones de menor tamaño (Q2, Q3) degradan la calidad; el autor recomienda IQ3_XXS o IQ4_XS frente a equivalentes no-IQ de tamaño similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-agent-grpo-i1-GGUF
- Modelo base: https://huggingface.co/sirCamp/Qwen3.5-4B-agent-grpo
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.5-4B-agent-grpo-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-agent-grpo-i1-GGUF
- Licencia del modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
