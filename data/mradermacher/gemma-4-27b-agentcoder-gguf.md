# mradermacher/Gemma-4-27B-AgentCoder-GGUF

## Resumen

Gemma-4-27B-AgentCoder es un modelo de lenguaje especializado en generación de código y flujos agénticos, desarrollado por el usuario br1-pist y distribuido en formato GGUF por mradermacher. Se trata de un ajuste fino (fine-tuning) sobre la familia Gemma 4 de Google, orientado específicamente a tareas de agentes autónomos, tool calling y generación de código. El modelo cuenta con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones) según los pesos en safetensors, y emplea una arquitectura de mezcla de expertos (MoE) según las etiquetas del repositorio.

La relevancia de este modelo radica en su especialización: mientras que los modelos base de propósito general requieren ingeniería de prompts considerable para tareas agénticas, AgentCoder ha sido entrenado con técnicas de aprendizaje por refuerzo (GRPO y RLAIF) y ajuste LoRA para optimizar el razonamiento multi-paso, la invocación de herramientas y la generación de código en entornos de producción. Esto lo posiciona como una opción interesante para pipelines de CI/CD, asistentes de programación y sistemas de agentes que necesitan ejecutar acciones concretas.

La versión aquí documentada es la cuantización GGUF publicada por mradermacher, que ofrece múltiples niveles de compresión (desde Q2_K hasta Q8_0) para facilitar el despliegue en hardware de consumo y servidores con recursos limitados. El modelo base es br1-pist/Gemma-4-27B-AgentCoder y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre la familia Gemma 4 (transformer) |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (en) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 de Google, que según las etiquetas del repositorio emplea una estructura de mezcla de expertos (MoE). El ajuste fino fue realizado por br1-pist sobre el modelo base Gemma-4-27B, incorporando técnicas de aprendizaje por refuerzo: GRPO (Group Relative Policy Optimization) y RLAIF (Reinforcement Learning from AI Feedback), junto con adaptadores LoRA. Estas técnicas están orientadas a mejorar el rendimiento en tareas de razonamiento agéntico, invocación de herramientas y generación de código.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni la configuración exacta de los hiperparámetros del ajuste fino. La model card del repositorio GGUF no incluye estos datos, y la información proporcionada no detalla si hubo fases adicionales de alineación o preferencias más allá de las mencionadas. La cuantización fue realizada por mradermacher con cuantizaciones estáticas (quantize_version: 2, output_tensor_quantised: 1), y no se ofrecen cuantizaciones ponderadas o con imatrix en el momento de la publicación.

## Capacidades

- Generación de código: especializado en tareas de programación, presumiblemente en múltiples lenguajes, aunque la model card solo declara inglés como idioma.
- Tool calling / function calling: etiquetado explícitamente como capacidad del modelo, orientado a la invocación de herramientas externas.
- Razonamiento agéntico multi-paso: entrenado con GRPO y RLAIF para mejorar la planificación y ejecución de tareas complejas.
- Soporte multimodal: la presencia de archivos mmproj (multi-modal supplement) en las cuantizaciones sugiere capacidades de visión, aunque no se detalla en la model card.
- Conversacional: etiquetado como "conversational", lo que indica soporte para diálogos multi-turno.
- Idiomas: inglés declarado; no se especifican otros idiomas.

## Casos de uso

- Asistentes de programación en IDE: el modelo puede generar y completar código en editores como VS Code o JetBrains, aprovechando su especialización en código y su capacidad de tool calling para consultar documentación o ejecutar tests.
- Pipelines de CI/CD con agentes autónomos: integrado en sistemas que necesitan interpretar errores de compilación, proponer parches y ejecutar comandos de verificación de forma iterativa gracias a su entrenamiento en razonamiento multi-paso.
- Automatización de tareas de refactorización: el modelo puede analizar fragmentos de código, proponer cambios estructurales y aplicar transformaciones controladas mediante invocación de herramientas.
- Agentes de atención al cliente técnica: con capacidad conversacional y tool calling, puede gestionar consultas multi-turno e invocar APIs internas para resolver incidencias.
- Generación de tests unitarios: a partir de código fuente, el modelo puede producir casos de prueba y ejecutarlos mediante llamadas a herramientas, cerrando el ciclo de verificación.
- Sistemas de análisis de código con visión: si se confirma la capacidad multimodal (mmproj), podría procesar capturas de pantalla de errores o diagramas de arquitectura para asistir en la depuración.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, facilitando prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: aproximadamente 10,7 GB
  - Q3_K_M: aproximadamente 13,4 GB
  - Q4_K_S: aproximadamente 15,6 GB
  - Q4_K_M: aproximadamente 16,9 GB (recomendado para calidad/velocidad)
  - Q5_K_M: aproximadamente 19,2 GB
  - Q6_K: aproximadamente 22,7 GB
  - Q8_0: aproximadamente 27,0 GB
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se requiere una A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM para cuantizaciones Q4 y Q5; para Q6_K y Q8_0 se necesita hardware profesional o múltiples GPUs.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el modelo base en safetensors, vLLM o TGI si se convierte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| Gemma-4-27B-AgentCoder (este) | 25,2 B (MoE) | no disponible | Apache 2.0 | GGUF | Código y agentes |
| Gemma-4-27B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Propósito general |
| Modelos de código comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la información proporcionada. Se recomienda consultar el repositorio del modelo base para obtener más detalles sobre la familia Gemma 4.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código o invocaciones de herramientas incorrectas; se recomienda validación en producción.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del corpus de entrenamiento de Gemma 4.
- Licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (enlace a la licencia de Gemma 4 en la model card) por posibles restricciones adicionales de Google.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Cuantizaciones: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Multimodalidad: la presencia de mmproj sugiere visión, pero no está confirmada en la documentación; verificar antes de usarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-27B-AgentCoder-GGUF
- Modelo base: https://huggingface.co/br1-pist/Gemma-4-27B-AgentCoder
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-27B-AgentCoder-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
