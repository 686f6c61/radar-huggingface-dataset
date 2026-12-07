# hriml/Atrix-Qwen2.5-Coder-3B-GGUF

## Resumen

Atrix es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba, publicado por el usuario hriml bajo el identificador hriml/Atrix-Qwen2.5-Coder-3B-GGUF. Se distribuye unicamente en formato GGUF cuantizado en Q4_K_M, pensado para su uso en aplicaciones de inferencia local compatibles con llama.cpp, y la model card menciona explicitamente PocketPal como destino principal. El modelo hereda la arquitectura y el conocimiento del Qwen2.5-Coder-3B-Instruct original, un transformer denso de 3.085.938.688 parametros (unos 3,1 mil millones) entrenado por Alibaba para tareas de generacion y asistencia en codigo.

La relevancia de esta publicacion es acotada pero clara: ofrece una variante ligera y cuantizada de un modelo de codigo ya consolidado, empaquetada para ejecucion en dispositivos con recursos limitados (moviles, portatiles sin GPU dedicada, entornos de borde). Al estar basada en Qwen2.5-Coder-3B-Instruct, conserva la licencia Apache 2.0 del modelo original, lo que facilita su adopcion comercial sin las restricciones de otras familias.

No obstante, la informacion publicada por el autor es minima: no se documenta el dataset de ajuste fino, el procedimiento de entrenamiento, los hiperparametros ni evaluaciones propias. La model card se limita a indicar el archivo GGUF, la cuantizacion Q4_K_M y el modelo base. Cualquier dato no incluido aqui debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only), heredada de Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.085.938.688 (aproximadamente 3,1 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta hasta 32.768 tokens, segun la documentacion de Alibaba; no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: Atrix-Q4_K_M.gguf) |
| Idiomas soportados | no disponible en la model card (el modelo base es multilingue, con enfasis en ingles y chino; no confirmado para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only denso con atencion por causalidad estandar, normalizacion RMSNorm, activacion SwiGLU y sesgo QKV, tal como define la familia Qwen2. El ajuste fino realizado por hriml parte de esos pesos y produce un unico artefacto cuantizado en Q4_K_M mediante las herramientas de llama.cpp. No se especifica en la model card cuantos tokens adicionales se usaron en el ajuste, ni la composicion del dataset, ni si hubo RLHF, DPO o SFT supervisado.

Tampoco se documentan innovaciones tecnicas propias: el modelo hereda las capacidades del base (generacion de codigo, instrucciones, posible soporte de tool calling segun el formato de chat de Qwen2.5) pero no se aporta evidencia de que el ajuste las preserve o las modifique. La unica decision tecnica explicitada es el empaquetado en GGUF Q4_K_M, que reduce el peso a aproximadamente 2 GB en disco (el repo completo ocupa 8,1 GB, probablemente por incluir otros artefactos o versiones), lo que permite su ejecucion en hardware de gama baja.

## Capacidades

- Generacion de texto y codigo: hereda del base la capacidad de completar, explicar y generar codigo en multiples lenguajes de programacion.
- Asistencia conversacional: el modelo base es Instruct, por lo que admite dialogos multi-turno con formato de chat de Qwen.
- Razonamiento sobre codigo: explicacion de fragmentos, depuracion y refactorizacion, en la medida en que el ajuste fino no las haya degradado (no verificado).
- Soporte de tool calling: el base Qwen2.5-Coder-3B-Instruct lo soporta; no se confirma que el ajuste lo mantenga.
- Capacidades multilingues: no confirmadas para este ajuste; el base es predominantemente ingles/chino con soporte parcial de otros idiomas.
- Modo thinking: no disponible (el base no es un modelo de razonamiento explicito con etiquetas think).
- Vision y audio: no soportados.

## Casos de uso

- Asistente de codigo en el movil: gracias al empaquetado GGUF Q4_K_M y su tamano de unos 3,1 mil millones de parametros, puede ejecutarse en PocketPal o aplicaciones similares en Android/iOS para autocompletar y explicar fragmentos de codigo sin conexion.
- Autocompletado en editores ligeros: integrado mediante llama.cpp o bindings compatibles, sirve para sugerencias de linea o bloque en entornos con recursos limitados donde no cabe un modelo de 7B o superior.
- Ensenanza de programacion: puede generar explicaciones paso a paso de codigo de ejemplo y responder dudas de estudiantes en un entorno local, sin coste de API y con privacidad de datos.
- Prototipado rapido de scripts: util para generar esqueletos de scripts en Python, JavaScript o Bash en fases tempranas de desarrollo, donde la latencia y el coste importan mas que la precision absoluta.
- Procesamiento por lotes en CPU: al ser un GGUF Q4_K_M, puede ejecutarse en servidores sin GPU para tareas de generacion de documentacion tecnica o comentarios de codigo a gran escala.
- Filtrado y clasificacion de fragmentos de codigo: el modelo puede etiquetar o resumir bloques de codigo en pipelines de analisis estatico, siempre que se valide su salida.
- Educacion y demos offline: escenario de taller o demo donde no hay acceso a red ni a GPUs, y se necesita un asistente de codigo funcional en un portatil convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de hriml no incluye evaluaciones propias (HumanEval, MBPP, MMLU u otras), y no se aportan comparaciones con el modelo base ni con alternativas. Cualquier cifra de rendimiento para este ajuste concreto debe considerarse no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2 GB en disco; en ejecucion con llama.cpp se necesita del orden de 2,5 a 3,5 GB de memoria (RAM o VRAM) segun el contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs de gama alta (A100, H100, RTX 4090) el modelo queda sobredimensionado en cuanto a memoria, pero la latencia sera muy baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM; tambien en CPU con 4-6 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), PocketPal (mencionado en la model card), bindings de llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este caso, por lo que no son opciones directas.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. En un movil moderno con Q4_K_M se espera una generacion de pocos tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Atrix-Qwen2.5-Coder-3B-GGUF (este) | 3,1B | no disponible | GGUF Q4_K_M | Apache 2.0 | Ajuste fino sin evaluacion publicada |
| Qwen2.5-Coder-3B-Instruct (base) | 3,1B | 32.768 tokens (segun Alibaba) | safetensors, GGUF oficial | Apache 2.0 | Modelo de referencia, con benchmarks publicados por Alibaba |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (segun Alibaba) | safetensors, GGUF | Apache 2.0 | Alternativa mas ligera para movil |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens (segun DeepSeek) | safetensors, GGUF | DeepSeek License | Alternativa de tamano similar con licencia mas restrictiva |

La comparacion directa con el modelo base es la mas relevante: Atrix anade un ajuste fino no documentado y un empaquetado Q4_K_M, pero no publica metricas que permitan afirmar si mejora o degrada al base. Para produccion, el Qwen2.5-Coder-3B-Instruct oficial con cuantizacion propia es una opcion mas trazable.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset y el procedimiento de ajuste fino: no se puede evaluar que sesgos o comportamientos ha introducido el ajuste.
- Riesgo de alucinacion: como todo modelo de 3B, tiende a inventar APIs, funciones o sintaxis; requiere validacion humana en codigo de produccion.
- Contexto no confirmado: aunque el base soporta 32.768 tokens, no se verifica que el ajuste y el GGUF Q4_K_M mantengan esa ventana; ademas, la cuantizacion puede degradar el rendimiento en contextos largos.
- Idiomas no confirmados: la model card no especifica idiomas; el base esta optimizado para ingles y chino, por lo que el rendimiento en castellano puede ser limitado.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al ser un ajuste fino sin garantias del autor, conviene revisar la procedencia de los datos de entrenamiento (no publicada).
- Un solo archivo publicado (Q4_K_M): no hay variantes Q5, Q6, Q8 ni FP16 en este repo, lo que limita el ajuste fino de la relacion calidad/tamano.
- Sin likes ni issues: el repo tiene 0 likes y 857 descargas, lo que sugiere escasa validacion por parte de la comunidad; no hay evidencia de pruebas independientes.
- Fecha de creacion futura (2026-12-06): el metadato indica una fecha posterior a la actual, lo que puede indicar un error de publicacion o un artefacto de la plataforma; conviene verificar la integridad del repo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hriml/Atrix-Qwen2.5-Coder-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio de Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Blog de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
- llama.cpp (runtime compatible con GGUF): https://github.com/ggml-org/llama.cpp
- PocketPal (aplicacion mencionada en la model card): https://pocketpal.ai/
