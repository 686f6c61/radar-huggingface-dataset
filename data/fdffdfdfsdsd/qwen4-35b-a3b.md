# fdffdfdfsdsd/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en Hugging Face bajo el identificador `fdffdfdfsdsd/Qwen4-35B-A3B`. Segun la model card, pertenece a la familia Qwen4 y emplea una arquitectura Mixture of Experts (MoE) de tipo disperso, con 35.000 millones de parametros declarados de los cuales se activan aproximadamente 3.000 millones por token. El repositorio incluye pesos en formato Transformers (safetensors) y esta etiquetado como compatible con vLLM, SGLang y TokenSpeed.

El modelo combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un diseno hibrido, y anade embeddings de n-gramas para mejorar la calidad sin incrementar el coste computacional. Declara una ventana de contexto nativa de 1.048.576 tokens, orientada a cargas de trabajo agenticas de largo horizonte y a tareas de desarrollo frontend, modelado 3D y videojuegos.

La relevancia actual del modelo radica en su enfoque de eficiencia: activacion dispersa de expertos, cache de atencion reducida y decodificacion especulativa mediante MTP (multi-token prediction). No obstante, el repositorio presenta senales de ser una publicacion no oficial o de procedencia dudosa: cero descargas, cero likes, un autor con identificador anonimizado y una discrepancia entre los 35B declarados en la model card y los 56.823.261.843 parametros reales reportados en los safetensors. Conviene tratar estos datos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder; mezcla de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE y embeddings de n-gramas |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B + 20B de embeddings de n-gramas + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activados por token, y dimension intermedia de experto de 512. La dimension oculta es 2048, el vocabulario de 248320 tokens (con padding) y los embeddings de n-gramas alcanzan los 10.000.000 de bigramas y trigramas en la capa 2. Incluye un bloque de residual con puerta de 4 ramas y rango de cuello de botella 256, ademas de una capa MTP entrenada con multiples pasos.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, junto con los embeddings de n-gramas, que mejoran la calidad sin coste adicional de computo o memoria del acelerador, y la prediccion multi-token para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo de razonamiento diferenciados segun la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo tareas de graficos y documentos visuales (mencion de ChartoGraphy en benchmarks).
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: la model card cita benchmarks como Terminal Bench, APEX-Agents y AutomationBench, orientados a tareas sostenidas.
- Soporte declarado de tool calling y function calling a traves de la API oficial Qwen Cloud (herramientas integradas), aunque no se detalla el formato en la model card.
- Ventana de contexto nativa de 1.048.576 tokens, adecuada para documentos y trayectorias agenticas extensas.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentacion de producto adjunta sin truncar informacion.
- Desarrollo frontend asistido: la model card destaca capacidades en frontend y herramientas profesionales; podria integrarse en editores para generar componentes, maquetacion y estilos a partir de descripciones e imagenes de referencia.
- Agentes de automatizacion de tareas de terminal: los benchmarks citados (Terminal Bench, AutomationBench) sugieren uso en agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines de CI/CD.
- Analisis de documentos visuales: al aceptar entrada de imagen y texto, puede extraer datos de graficos, tablas e informes escaneados en flujos de back office.
- Asistencia en modelado 3D y videojuegos: la model card menciona soporte para software profesional; se usaria para generar scripts, describir escenas y automatizar tareas repetitivas en herramientas de creacion.
- Procesamiento de repositorios completos: con contexto de un millon de tokens, puede analizar bases de codigo enteras para revisiones, refactorizaciones y generacion de documentacion.
- Investigacion con razonamiento largo: los niveles de esfuerzo de razonamiento permiten ajustar el coste por consulta en tareas de analisis que requieren cadenas de inferencia extensas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numericos en texto. Los benchmarks citados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy. No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parametros en safetensors (aproximadamente 113,7 GB en el repositorio), la inferencia en precision completa requiere del orden de 110-115 GB de VRAM, sin contar cache KV. La activacion de solo 3B parametros por token reduce el computo, pero no el espacio de pesos.
- Cuantizacion: no se indican tipos soportados; en caso de cuantizar a 8 bits se estimarian unos 57 GB y a 4 bits unos 28-30 GB, aunque estos valores son estimaciones y no datos oficiales.
- GPU recomendadas: para pesos sin cuantizar, configuraciones multi-GPU como 2×H100 80GB o 4×A100 80GB; para cuantizacion 4 bits, una unica GPU de 48 GB (A6000, L40S) podria ser suficiente, sujeto a validacion.
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4 bits o inferior) y posiblemente con offloading; una RTX 4090 de 24 GB no admite los pesos sin cuantizar.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la familia y Qwen3.8-Flash-Next como predecesor arquitectonico, pero sin especificaciones detalladas para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Repositorio HF no oficial |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Procedencia dudosa: el repositorio tiene cero descargas, cero likes y un autor con identificador anonimizado; no hay evidencia de que sea una publicacion oficial de Qwen.
- Discrepancia de parametros: la model card declara 35B y los safetensors reportan 56,8B; esta inconsistencia debe resolverse antes de cualquier uso en produccion.
- Sin datos de idiomas soportados ni de composicion del dataset de entrenamiento, lo que impide evaluar cobertura multilingue y sesgos.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error.
- Los benchmarks solo estan disponibles como imagen sin valores numericos extraibles, lo que impide verificar el rendimiento declarado.
- Aunque la licencia es Apache 2.0, la procedencia incierta de los pesos plantea riesgos legales y de seguridad para uso comercial.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos.
- El contexto de un millon de tokens puede degradar la precision en posiciones intermedias si no se valida con pruebas propias.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/fdffdfdfsdsd/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
