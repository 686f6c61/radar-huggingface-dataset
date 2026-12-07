# KeyAI-LLM/Qwen4-35B-A3B-oQ8e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ8e-MLX-MTP es una distribucion cuantizada a 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, preparada por KeyAI-LLM especificamente para Apple Silicon mediante el framework MLX y la herramienta de conversion oMLX. El modelo base combina procesamiento vision-lenguaje con una arquitectura Mixture-of-Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce la presion sobre el ancho de banda de memoria y permite inferencia eficiente en hardware con memoria unificada.

La peculiaridad de esta release es doble: por un lado aplica una cuantizacion oQ8e guiada por una importance matrix (imatrix) que protege los pesos criticos del enrutador MoE, las proyecciones de vision y las representaciones de codigo y razonamiento; por otro, conserva intactos los modulos de Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa en runtimes compatibles y acelera la generacion de tokens.

Es relevante para desarrolladores que trabajan en macOS con chips M-series y necesitan ejecutar localmente un VLM capaz de tool calling, razonamiento agentico y generacion de codigo sin depender de GPUs dedicadas. El repositorio ocupa 62,1 GB y el modelo declara 56.823.261.843 parametros en sus safetensors, cifra que incluye los cabezales MTP y las torres de vision ademas de los 35B del tronco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con vision encoder y modulos MTP |
| Parametros totales | 56.823.261.843 (safetensors, incluye vision y MTP); tronco base de 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 128k tokens (segun la model card, para generacion de contexto largo) |
| Tipos de cuantizacion | oQ8e (8 bits optimizado con imatrix); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal: un tronco de mezcla de expertos con 35.000 millones de parametros totales que activa unos 3.000 millones por token, acoplado a un encoder de vision para tareas image-text-to-text. La release de KeyAI-LLM no reentrena el modelo, sino que lo convierte a formato MLX y lo cuantiza a 8 bits con el esquema oQ8e de oMLX, calculando una importance matrix que preserva la precision de los pesos de enrutamiento, las proyecciones de vision y las representaciones asociadas a codigo y razonamiento estructurado.

La innovacion tecnica destacable es la conservacion de los modulos MTP (Multi-Token Prediction), que permiten decodificacion especulativa: el modelo predice varios tokens por paso y un runtime compatible los valida, incrementando el throughput sin cambiar la distribucion de salida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Generacion de codigo y tareas de programacion, con enfasis declarado en preservar precision tras la cuantizacion.
- Tool calling y function calling estructurado, orientado a flujos agenticos.
- Razonamiento agentico multi-paso (tags de la model card: agentic, tool-use).
- Modo thinking y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Procesamiento de multiples imagenes y contexto largo (hasta 128k tokens).
- Decodificacion especulativa via MTP en runtimes compatibles (oMLX Desktop, mlx-vlm).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en macOS: con tool calling y contexto de hasta 128k tokens, el modelo puede analizar repositorios completos y proponer parches sin salir del portatil, aprovechando la cuantizacion 8-bit para caber en memoria unificada de 36-64 GB.
- Automatizacion de soporte con capturas de pantalla: al ser un VLM, puede interpretar imagenes enviadas por el usuario (mensajes de error, interfaces) y responder en el mismo turno combinando vision y texto.
- Agentes de escritorio y navegacion: los tags agentic y tool-use, junto con MTP para reducir latencia, lo hacen adecuado para bucles de accion-observacion en automatizacion de tareas.
- Analisis de documentos escaneados y graficos: extraccion de informacion de facturas, tablas o dashboards mediante el pipeline image-text-to-text, con resolucion de imagen configurable (min_pixels documentado para benchmarks de graficos).
- Prototipado de pipelines RAG multimodales: la ventana de 128k permite inyectar grandes volumenes de contexto recuperado junto con imagenes de referencia en una sola llamada.
- Evaluacion e investigacion en Apple Silicon: sirve como banco de pruebas para decodificacion especulativa con MTP y para medir el impacto de la cuantizacion oQ8e con imatrix frente al modelo original.
- Generacion de codigo en entornos de desarrollo integrados: integrable via mlx-vlm en herramientas CLI o APIs Python para autocompletado y refactorizacion con contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) con puntuaciones en Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, citando como fuentes Artificial Analysis y el leaderboard de Mercor. Sin embargo, los valores numericos no estan disponibles en formato textual en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible para esta release cuantizada concreta (oQ8e-MLX-MTP); no se dispone de mediciones del impacto de la cuantizacion sobre las puntuaciones del modelo base.

## Requisitos de hardware

- Memoria unificada minima: 36 GB (contextos estandar y resoluciones moderadas).
- Memoria unificada recomendada: 48-64 GB o mas para contexto largo hasta 128k, procesamiento multi-imagen y throughput concurrente alto.
- Hardware objetivo: exclusivamente Apple Silicon (M-series) con memoria unificada; no es compatible con GPUs NVIDIA ni con CUDA.
- Cabe en consumer hardware: si, en equipos Mac con 36 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro configurados con 48-64 GB).
- Opciones de despliegue: oMLX Desktop (interfaz grafica con MTP), mlx-vlm (CLI y API Python), libreria mlx y omlx. No soporta vLLM, llama.cpp, Ollama ni TGI por ser formato MLX.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que MTP aporta aceleracion significativa mediante decodificacion especulativa, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-MLX-MTP (esta release) | 56,8B en safetensors (tronco 35B) | ~3B | 128k | Si | Apache 2.0 | Hugging Face, formato MLX 8-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | 128k | Si | Apache 2.0 | Hugging Face, pesos completos |
| Alternativas de tamano similar en MLX | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparado con otras releases cuantizadas para Apple Silicon ni con modelos de la competencia de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 8 bits, aunque guiada por imatrix, puede introducir degradacion en tareas de precision (matematicas complejas, codigo de baja frecuencia, razonamiento visual fino) respecto al modelo base en bf16.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripcion de imagenes ambiguas o documentos de baja calidad.
- Exclusividad de plataforma: solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura CUDA, lo que limita su uso en produccion con GPUs tradicionales.
- Requiere 36 GB minimos de memoria unificada, lo que excluye muchos Macs de gama de entrada.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y las condiciones de las herramientas oMLX/MLX.
- La model card no documenta limites especificos de resolucion de imagen ni de numero maximo de imagenes por peticion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ8e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Libreria mlx-vlm (instalacion: pip install -U mlx-vlm mlx omlx): no disponible como URL en la informacion proporcionada
