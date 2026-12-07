# mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantización en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, publicada por el usuario mradermacher. Se trata de un derivado comunitario (fine-tune o merge no oficial) construido sobre la familia Qwen3.5 de 9B parámetros, con el añadido de un proceso de "uncensoring" que busca reducir los rechazos y filtros de seguridad del modelo base. El repositorio contiene únicamente pesos cuantizados, no el modelo original en safetensors.

El modelo cuenta con 8.953.803.264 parámetros totales (aproximadamente 9B), lo que lo sitúa en la gama media de la familia Qwen3.5. El autor de la cuantización ha generado un conjunto amplio de variantes que abarca desde IQ1_S hasta Q6_K, incluyendo cuantizaciones con imatrix (etiquetadas como "i1"), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de un modelo derivado no oficial, con las advertencias que ello implica (licencia no declarada, procedencia del fine-tune no verificada); por otro, sirve como referencia práctica para quienes necesitan ejecutar un modelo de ~9B en local con llama.cpp u Ollama y quieren conocer los compromisos de calidad frente a tamaño de las distintas cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, etiqueta "i1") |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de que el modelo base pertenece a la familia Qwen3.5, lo que implica un transformer decoder-only con atención causal estándar. El autor de la cuantización no documenta la arquitectura exacta, el número de capas, la dimensión oculta ni el mecanismo de atención concreto (si emplea atención lineal, GQA u otras variantes). Tampoco se especifica si el modelo base incorpora mezcla de expertos; dado el recuento de parámetros y la ausencia de mención a parámetros activos, lo más probable es que sea un transformer denso.

Respecto al entrenamiento, la model card no aporta información sobre el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o similares. El nombre "Uncensored" sugiere que el fine-tune se orientó a eliminar o reducir los comportamientos de rechazo del modelo base, probablemente mediante ajuste supervisado sobre datasets sin filtrado o mediante técnicas de abliteration, pero no hay confirmación técnica en la información proporcionada. La cuantización se ha realizado con imatrix (importance matrix), lo que en la práctica mejora la fidelidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estándar.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y está pensado para diálogo multi-turno.
- Razonamiento general: al derivar de Qwen3.5, se espera capacidad de razonamiento de nivel medio, aunque no hay benchmarks que lo confirmen.
- Generación de código: presumiblemente heredada del modelo base, sin datos verificables.
- Matemáticas: presumiblemente heredada del modelo base, sin datos verificables.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo base Qwen suele tener buen soporte de inglés y chino, pero no se confirma para este derivado.
- Modo "uncensored": el fine-tune busca reducir rechazos, lo que puede afectar al comportamiento en consultas sensibles.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo cabe en GPUs con 8-12 GB de VRAM, lo que permite ejecutarlo en una RTX 3060/4060 o similar para prototipado y experimentación.
- Experimentación con modelos sin filtros: investigadores que estudian el comportamiento de modelos "uncensored" frente a los alineados pueden usar este derivado para comparar tasas de rechazo y estilos de respuesta.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa donde el modelo base podría rechazar ciertos temas; el fine-tune busca reducir esos rechazos.
- Chatbot de uso personal en local: con llama.cpp u Ollama, se puede montar un asistente conversacional privado que no envía datos a la nube, usando la cuantización Q4_K_M como equilibrio entre calidad y tamaño.
- Evaluación de cuantizaciones: dado el amplio conjunto de variantes (desde IQ1_S hasta Q6_K), el repo sirve para comparar la degradación de calidad de un mismo modelo a distintas precisiones en tareas de generación.
- Fine-tuning posterior o destilación: las cuantizaciones de mayor precisión (Q6_K) pueden servir como referencia para evaluar la fidelidad de destilados o modelos más pequeños entrenados a partir de este.
- Pruebas de robustez y seguridad: equipos de red teaming pueden usar el modelo para estudiar cómo responde un modelo sin alineación a prompts adversarios, siempre dentro de un marco ético y legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - IQ1_S / IQ1_M: ~2-3 GB
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~3-4 GB
  - Q2_K / Q2_K_S: ~3,5-4 GB
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~4-5,5 GB
  - IQ4_NL / IQ4_XS / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: ~5,5-6,5 GB
  - Q5_K_S / Q5_K_M: ~6,5-7,5 GB
  - Q6_K: ~7,5-8,5 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; para Q6_K conviene 10-12 GB de VRAM libre. En el ámbito profesional, A100 o H100 no son necesarias para este tamaño, pero permiten mayor throughput.
- ¿Cabe en GPU de consumo? Sí: desde una GTX 1660 6 GB (con cuantizaciones IQ2/IQ3) hasta una RTX 4090. Las cuantizaciones Q4_K_M y Q5_K_M son las más habituales para 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa en la mayoría de configuraciones, por lo que requerirían convertir a safetensors.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización. Como referencia orientativa, un modelo de 9B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-i1-GGUF | ~9B | no disponible | no disponible | GGUF | Cuantización de un fine-tune no oficial |
| Qwen3.5-9B (base oficial) | ~9B | no disponible | presumiblemente Apache 2.0 (no confirmado) | safetensors | Modelo original de Alibaba; alineado y con filtros |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa ampliamente soportada y con licencia clara |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Modelo más pequeño, licencia permisiva |

La comparación es aproximada: no hay datos de rendimiento del modelo objeto de esta ficha, y la licencia no declarada impide confirmar si su uso comercial es viable. Frente a Llama 3.1 8B o Mistral 7B, la ventaja de este derivado es su carácter "uncensored" y la disponibilidad de cuantizaciones imatrix; la desventaja es la falta de garantías legales y de soporte.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; esto es un riesgo legal relevante para producción.
- Procedencia del fine-tune no verificada: el modelo base (Web-Qwen3.5-9B-Uncensored) es un derivado comunitario no oficial de Qwen3.5, por lo que su calidad y comportamiento no están respaldados por el desarrollador original.
- Riesgo de alucinación: inherente a los modelos de ~9B; sin benchmarks no se puede cuantificar, pero se espera un comportamiento similar al de otros modelos de su tamaño.
- Sesgos conocidos: no documentados; los procesos de "uncensoring" pueden amplificar sesgos o producir respuestas inapropiadas en temas sensibles.
- Limitaciones de contexto e idioma: no disponibles; no se confirma la ventana de contexto ni los idiomas soportados.
- Sin garantías de seguridad: al eliminar filtros, el modelo puede generar contenido ofensivo, ilegal o dañino; no es adecuado para aplicaciones orientadas al público sin moderación adicional.
- Formato GGUF únicamente: no se incluyen pesos en safetensors en este repo, lo que limita su uso en frameworks que no soportan GGUF (vLLM, TGI) sin conversión previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-07): dato anómalo que sugiere posible error en los metadatos del repositorio; conviene verificar la integridad del modelo antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base del fine-tune: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
- Familia Qwen (referencia del modelo base): https://huggingface.co/Qwen
- llama.cpp (runtime para GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime para GGUF): https://ollama.com
