# mradermacher/codemind-1.5b-fp32-GGUF

## Resumen

CodeMind 1.5B es un modelo de lenguaje especializado en generación y completado de código, desarrollado originalmente por el usuario sudhanshu42844 y distribuido en formato GGUF por mradermacher. Se trata de un modelo derivado de la familia Qwen2, con 1.777.088.000 parámetros totales, afinado específicamente para tareas de code completion y fill-in-the-middle (FIM), dos capacidades críticas para asistentes de programación integrados en editores.

El modelo ha sido entrenado con datasets de evaluación de código reconocidos como nuprl/MultiPL-E y evalplus/humanevalplus, y su pipeline de ajuste incluye técnicas de DPO y RLHF, lo que indica un refinamiento sobre preferencias humanas más allá del simple preentrenamiento. Declara soporte para Python, Java, JavaScript y TypeScript, y está etiquetado como conversacional.

La relevancia de esta ficha radica en que el repositorio original se distribuye en fp32, mientras que mradermacher ofrece cuantizaciones estáticas en GGUF que van desde Q2_K (0,9 GB) hasta f16 (3,7 GB), lo que permite desplegar el modelo en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar. El repositorio original se distribuye en fp32 y contiene 1.777.088.000 parámetros, lo que lo sitúa en la categoría de modelos pequeños optimizados para inferencia eficiente. No se dispone de información detallada sobre el número de capas, dimensiones ocultas o número de cabezas de atención en la información proporcionada.

El entrenamiento combina un ajuste supervisado con técnicas de DPO y RLHF, según las etiquetas de la model card. Los datasets empleados incluyen nuprl/MultiPL-E, un conjunto multilingüe de problemas de programación, y evalplus/humanevalplus, una versión ampliada y verificada de HumanEval. El modelo está afinado específicamente para fill-in-the-middle (FIM), lo que implica que puede completar fragmentos de código delimitados por tokens especiales de prefijo, sufijo y medio. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de código en Python, Java, JavaScript y TypeScript.
- Code completion en modo fill-in-the-middle (FIM), adecuado para integración en editores y IDE.
- Razonamiento sobre fragmentos de código existentes para generar continuaciones coherentes.
- Conversación multi-turno (etiquetado como conversational).
- Ajuste mediante DPO y RLHF, lo que sugiere alineación con preferencias humanas en tareas de código.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso explícito.
- No se declara capacidad de visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Autocompletado en editores de código: el modelo puede integrarse en plugins de VS Code, JetBrains o Neovim mediante un servidor local con llama.cpp u Ollama, generando continuaciones de código en tiempo real gracias a su tamaño reducido y a su entrenamiento específico en FIM.

- Relleno de huecos en refactorizaciones: dado un bloque de código con una sección marcada como incompleta, el modelo puede generar la implementación faltante respetando el contexto de prefijo y sufijo, lo que resulta útil en tareas de migración de código entre versiones de API.

- Generación de tests unitarios: el modelo puede producir funciones de test para código Python o JavaScript existente, aprovechando su entrenamiento sobre HumanEval+ y su capacidad de razonamiento sobre firmas de funciones y contratos.

- Asistencia en documentación técnica: dado un fragmento de código, el modelo puede generar docstrings y comentarios explicativos en inglés, integrándose en pipelines de documentación automatizada.

- Enseñanza de programación: el modelo puede completar ejercicios con huecos para estudiantes, generando la solución esperada en Python o Java dentro de plataformas educativas, con la ventaja de que su reducido tamaño permite despliegue en servidores modestos.

- Prototipado rápido en entornos con recursos limitados: al caber en GPU de consumo (por ejemplo, una RTX 3060 con cuantización Q4_K_M), el modelo permite a desarrolladores individuales ejecutar un asistente de código local sin depender de APIs externas, preservando la privacidad del código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: aproximadamente 0,9 GB de pesos, ~1,5 GB de VRAM en total con overhead.
  - Q4_K_M: aproximadamente 1,2 GB de pesos, ~2 GB de VRAM en total.
  - Q8_0: aproximadamente 2,0 GB de pesos, ~3 GB de VRAM en total.
  - f16: aproximadamente 3,7 GB de pesos, ~4,5 GB de VRAM en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650 (4 GB), RTX 3050, RTX 3060, RTX 4060 y superiores, usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CodeMind 1.5B (este) | 1.777.088.000 | no disponible | Apache 2.0 | GGUF, safetensors | Afinado para FIM y code completion en 4 lenguajes |
| Qwen2.5-Coder-1.5B | 1.500.000.000 (aprox.) | 32.768 tokens (aprox.) | Apache 2.0 | safetensors, GGUF | Modelo oficial de Alibaba, con contexto largo y soporte FIM |
| DeepSeek-Coder-1.3B | 1.300.000.000 (aprox.) | 16.384 tokens (aprox.) | DeepSeek License | safetensors, GGUF | Entrenado desde cero en código, soporte FIM |
| StarCoder2-3B | 3.000.000.000 (aprox.) | 16.384 tokens (aprox.) | BigCode OpenRAIL-M | safetensors, GGUF | Mayor tamaño, requiere más VRAM, licencia con restricciones |

Nota: los datos de contexto y parámetros de los modelos comparativos son aproximados y pueden variar según la versión; se indican a título orientativo. No se dispone de benchmarks comparativos publicados para CodeMind 1.5B en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés, lo que limita su uso en entornos donde se requiera documentación o comentarios en castellano u otros idiomas.
- No se especifica la longitud de contexto, lo que impide garantizar su comportamiento en archivos de código extensos o conversaciones largas.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar APIs inexistentes, firmas de funciones incorrectas o código que compila pero no hace lo esperado.
- No se declara soporte de tool calling ni function calling, por lo que no es adecuado para pipelines agénticos que requieran invocación de herramientas.
- El repositorio original está en fp32 (16,2 GB de tamaño de repo), lo que dificulta su uso directo sin cuantización; las cuantizaciones GGUF son estáticas y no se ofrecen versiones ponderadas/imatrix según el autor de la cuantización.
- Aunque la licencia es Apache 2.0, el modelo base podría heredar restricciones de Qwen2 si el autor original no las ha documentado con claridad; conviene verificar la model card del modelo base antes de uso comercial.
- No hay resultados de benchmarks publicados en la información disponible, por lo que no se puede verificar su rendimiento real frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/codemind-1.5b-fp32-GGUF
- Modelo base: https://huggingface.co/sudhanshu42844/codemind-1.5b-fp32
- Página de descargas del cuantizador: https://hf.tst.eu/model#codemind-1.5b-fp32-GGUF
- Dataset MultiPL-E: https://huggingface.co/datasets/nuprl/MultiPL-E
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
