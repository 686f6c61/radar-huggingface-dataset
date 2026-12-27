# bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF

## Resumen
V-AI Mini Qwen4-35B-A3B-2bit-GGUF es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) cuantizado a 2 bits, publicado por el usuario bikramjitsarkar. Se trata de una derivación de su propio modelo base V-AI-35B-A3B, que a su vez se presenta como un híbrido inspirado en BitNet sobre una arquitectura Qwen 4 de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token. El modelo se distribuye como un único archivo GGUF de 15 GB para su uso con llama.cpp y LM Studio.

La propuesta principal es ofrecer un modelo de razonamiento, generación de código y uso de herramientas que quepa en una GPU de consumo de 16 GB y que pueda ejecutarse íntegramente en local sin conexión a servicios externos. Según la model card, el autor ha entrenado los expertos para operar con solo 2 bits por peso, empleando cuatro valores (los tres ternarios de BitNet más un cuarto valor) que se codifican en 2 bits, lo que reduce el tamaño respecto a la versión de 4 bits.

Es relevante ahora por dos motivos: por un lado, muestra una línea de trabajo de cuantización agresiva en arquitecturas MoE que busca minimizar el impacto en calidad; por otro, incluye piezas opcionales para visión (un archivo mmproj de 0,9 GB) y para decodificación especulativa (Vikram MTP, 1 GB), lo que permite ajustar velocidad y capacidades sin cambiar de modelo. No obstante, el proyecto es experimental, con escasas métricas verificables y publicado en un repositorio sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen 4 35B-A3B), con expertos cuantizados a 2 bits estilo BitNet; etiquetado por el autor como "ternary-hybrid" |
| Parametros totales | 55.518.065.792 segun los metadatos del Hub (el autor indica que la cifra incluye la tabla de palabras; el identificador comercial es 35B-A3B) |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A3B sugiere del orden de 3.000 millones activos, pero no se confirma) |
| Longitud de contexto | Probado hasta 98.304 tokens; valor por defecto sugerido de 32.768 tokens |
| Tipos de cuantizacion | GGUF 2 bits (Q1_0) en los expertos; archivo mmproj en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura Qwen 4 35B-A3B de tipo Mixture-of-Experts, y sobre ella el autor aplica una cuantizacion de 2 bits inspirada en BitNet. Segun la model card, los expertos utilizan cuatro valores representables en 2 bits: los tres valores ternarios de BitNet (-1, 0, +1) más un cuarto valor (+2). No se especifica el algoritmo exacto de cuantizacion ni si se emplea reentrenamiento completo o parcial, aunque la descripción indica que los expertos se reentrenaron para funcionar con 2 bits por peso.

El entrenamiento se describe en dos fases. En la primera se ajusta el modelo base V-AI sobre 474 ejemplos de código, correccion de errores y uso de herramientas, generados y revisados por el autor. En la segunda se reentrenan los expertos con la versión completa V-AI como profesor, incluyendo conversaciones de entrenamiento del propio modelo como parte de los datos. No se informa del numero total de tokens de preentrenamiento, de la composicion del corpus ni de si se aplicaron etapas de RLHF o DPO. La model card menciona que el archivo de visión es un componente mmproj separado y que existe un modulo MTP (multi-token prediction) opcional para decodificacion especulativa.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla de chat Jinja.
- Generacion de codigo, construccion de aplicaciones y correccion de errores de programacion.
- Razonamiento con niveles configurables: `reasoning_effort` alto (por defecto) o bajo, y modo sin razonamiento (`enable_thinking: false`).
- Uso de herramientas (tool calling) y compatibilidad con clientes de agentes de programacion como OpenCode.
- Capacidad multimodal de image-text-to-text al cargar el archivo `mmproj-V-AI-35B-A3B-v2-F16.gguf`.
- Compatibilidad con la API de OpenAI en llama-server (`/v1`), endpoints compatibles.
- Decodificacion especulativa mediante el modulo opcional Vikram MTP (`--spec-type draft-mtp`).
- Procesamiento de contexto largo, probado hasta 98.304 tokens.
- Capacidad multilingue limitada al ingles segun la metainformacion del repositorio.

## Casos de uso
- Asistente de programacion en local: integrado en un editor mediante la API compatible con OpenAI de llama-server, el modelo resuelve tareas de escritura de funciones y correccion de errores sin enviar código a servicios en la nube. Apto para entornos con aislamiento o requisitos de privacidad estrictos.
- Agente de programacion CLI: conectado a OpenCode o a un cliente similar, puede ejecutar flujos de edición de código y uso de herramientas dentro de la maquina local.
- Analisis de capturas de pantalla y diagramas: con el archivo mmproj cargado, puede extraer informacion de imagenes para tareas de descripcion, transcripcion o generacion de código a partir de mockups.
- Prototipado rapido de aplicaciones pequenas: la model card indica capacidad de "build apps"; puede usarse para generar esqueletos de aplicaciones a partir de una descripcion textual en un entorno de desarrollo personal.
- Ejecucion en portatil o estacion de trabajo con GPU de 16 GB: es exactamente el escenario objetivo del proyecto; permite disponer de un modelo de razonamiento con decodificacion especulativa sin depender de hardware de datacenter.
- Asistencia educativa y de investigacion sobre cuantizacion agresiva: util para evaluar el impacto de la cuantizacion a 2 bits en MoE, comparando sus resultados con las variantes V-AI Lite y V-AI 4-bit del mismo autor.
- Generacion de documentacion tecnica y comentarios de código: puede integrarse en pipelines locales de automatizacion (por ejemplo, hooks de Git) para generar descripciones o documentacion a partir del código fuente.

## Benchmarks y rendimiento

| Metrica | V-AI Mini (2-bit) | V-AI Lite (2-bit) | V-AI 4-bit |
|---|---|---|---|
| Descarga | 15,0 GB | 17,9 GB | 32,7 GB |
| Velocidad con Vikram MTP | 273 tok/s | 287 tok/s | 187 tok/s |
| Tareas de codigo resueltas | 127 / 160 | 128 / 160 | 127 / 160 |
| Errores corregidos en app real | 16 / 20 | 16 / 20 | 20 / 20 |

Datos adicionales declarados en la model card: sin Vikram MTP la velocidad ronda los 118 tok/s; en LM Studio 0.4.19 se observaron unos 102 tok/s. Las cifras de velocidad y correccion de errores proceden del equipo del autor y no se acompanan de una metodologia publicada ni de comparacion con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: el archivo principal pesa 15,0 GB; con el mmproj (0,9 GB) y el modulo MTP (1 GB) se superan los 16 GB si todo se carga en GPU, por lo que conviene ajustar `-ngl` o reducir el contexto.
- GPU recomendadas: según el autor, se ejecuto en una GPU de 16 GB. No se especifican modelos concretos. Por tamano de VRAM, resultan candidatas GPUs con 16 GB o mas (por ejemplo, RTX 4080/4090, RTX 4060 Ti 16 GB o profesionales como A100/H100 si se busca velocidad adicional, no documentadas por el autor).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB según la model card.
- Opciones de despliegue: llama.cpp (build b13043 o superior) via `llama-server`, y LM Studio con motor llama.cpp 2.90 o superior. Ollama no funciona con esta version (0.40.16), según la documentación. Compatible con clientes OpenAI-API y OpenCode.
- Latencia y throughput: aproximadamente 118 tok/s sin decodificacion especulativa y hasta 273 tok/s con Vikram MTP en el hardware del autor; 102 tok/s en LM Studio con ajustes automaticos.
- Contexto: `-c 32768` recomendado; probado hasta 98304, con mayor consumo de memoria a mayor longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| V-AI Mini Qwen4-35B-A3B-2bit | 55,5B totales (metadatos Hub), expertos 2-bit | Hasta 98.304 tokens | Apache 2.0 | Hugging Face (GGUF) | Variante mas pequena del ecosistema V-AI |
| V-AI Lite Qwen4-35B-A3B-2bit | No disponible | No disponible | Apache 2.0 | Hugging Face | 17,9 GB; 287 tok/s; 128/160 tareas de codigo |
| V-AI 4-bit | No disponible | No disponible | Apache 2.0 | Hugging Face | 32,7 GB; 187 tok/s; 20/20 errores corregidos |
| Qwen 4 35B-A3B original | 35B-A3B (referencia de arquitectura) | No disponible en la informacion | No disponible | No disponible | Modelo base sobre el que se construye V-AI |

No se dispone de comparacion con modelos MoE de otros autores ni con resultados de benchmarks estandar, por lo que la comparativa se limita al ecosistema del propio autor.

## Limitaciones y advertencias
- Solo esta declarado el ingles como idioma soportado; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La cuantizacion a 2 bits puede degradar la calidad en tareas complejas; la propia tabla del autor muestra una caida en la correccion de errores en apps reales (16/20 frente a 20/20 de la version de 4 bits).
- Riesgo de alucinacion inherente a modelos de lenguaje generativos, sin evaluacion publicada de fidelidad o tasas de alucinacion.
- Las metricas de rendimiento proceden del equipo del autor, sin metodologia publicada ni comparacion con benchmarks reconocidos.
- Los parametros del modelo (55,5B segun metadatos) no coinciden con la memorizacion comercial del identificador (35B-A3B); el autor atribuye la diferencia a la inclusion de la tabla de palabras.
- La model card indica que la etiqueta "1-bit" corresponde a la tabla de palabras y que los expertos son de 2 bits; conviene verificar la cuantizacion real en produccion.
- Ollama no soporta este GGUF en la version documentada; el despliegue depende de llama.cpp o LM Studio.
- Los archivos de vision y decodificacion especulativa son opcionales y anaden requisitos de memoria.
- Repositorio sin descargas ni valoraciones en el momento de la consulta; licencia Apache 2.0 permite uso comercial, pero conviene revisar la cadena de custodia del modelo base y de los datos de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- Modelo base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Version V-AI Lite: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- Version V-AI 4-bit: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Modulo MTP: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Canal de YouTube del autor: https://www.youtube.com/@IamVikramjit
- Apoyo al autor: https://buymeacoffee.com/vikramjit
