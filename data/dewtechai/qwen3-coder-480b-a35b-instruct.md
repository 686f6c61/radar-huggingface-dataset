# DewTechAI/Qwen3-Coder-480B-A35B-Instruct

## Resumen

Qwen3-Coder-480B-A35B-Instruct es un modelo de lenguaje causal especializado en generacion de codigo y tareas agenticas, desarrollado por el equipo Qwen (Alibaba). Se distribuye como un espejo en el repositorio de DewTechAI bajo el identificador `DewTechAI/Qwen3-Coder-480B-A35B-Instruct`, con licencia Apache 2.0. Emplea una arquitectura Mixture-of-Experts (MoE) con 480.000 millones de parametros totales y 35.000 millones activos por token, lo que permite un rendimiento de modelos de gran escala con un coste de inferencia mucho menor.

El modelo destaca por su soporte nativo de contexto largo de 262.144 tokens, extensible hasta 1 millon mediante Yarn, y por su optimizacion para comprension a escala de repositorio y flujos de trabajo agenticos. Incluye un formato de function calling disenado especificamente para plataformas como Qwen Code y CLINE. Su relevancia actual radica en que ofrece capacidades de coding agentico comparables a Claude Sonnet dentro del ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (qwen3_moe) |
| Parametros totales | 480.154.875.392 (480B) |
| Parametros activos | 35B |
| Longitud de contexto | 262.144 tokens nativos (extensible a 1M con Yarn) |
| Tipos de cuantizacion | no disponible (solo se menciona soporte en llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 960,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con arquitectura Mixture-of-Experts: 62 capas, 160 expertos en total con 8 expertos activados por token, y atencion con Grouped Query Attention (GQA) de 96 cabezas para consultas y 8 para claves/valores. El entrenamiento se divide en dos fases, preentrenamiento y postentrenamiento, segun la model card. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es su soporte nativo de contexto de 262.144 tokens, ampliable a 1 millon mediante Yarn, orientado a la comprension de repositorios completos. El modelo funciona exclusivamente en modo no-thinking: no genera bloques de etiquetas think en su salida, por lo que no es necesario especificar `enable_thinking=False`. Requiere `transformers>=4.51.0` para evitar el error `KeyError: 'qwen3_moe'`.

## Capacidades

- Generacion de texto y codigo en tareas de programacion general.
- Razonamiento agentico y multi-paso orientado a coding.
- Tool calling y function calling con un formato disenado especificamente para plataformas como Qwen Code y CLINE.
- Agentic browser-use y otras tareas fundacionales de codigo.
- Comprension a escala de repositorio gracias a su ventana de contexto de 262K tokens (hasta 1M con Yarn).
- Integracion con API compatible con OpenAI para despliegue local.
- Modo no-thinking unicamente (no genera etiquetas think).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en herramientas como CLINE o Qwen Code para autocompletar, refactorizar y explicar codigo con contexto de repositorio completo gracias a sus 262K tokens de ventana.
- Agentes autonomos de desarrollo: soporta tool calling y razonamiento multi-paso, lo que permite construir agentes que editan ficheros, ejecutan tests y resuelven incidencias de forma iterativa.
- Comprension de repositorios grandes: con contexto extensible a 1M tokens mediante Yarn, puede analizar bases de codigo completas para responder preguntas sobre arquitectura, dependencias o localizacion de bugs.
- Generacion de codigo en pipelines CI/CD: su formato de function calling y compatibilidad con endpoints OpenAI permite integrarlo en flujos automatizados de revision de codigo o generacion de parches.
- Automatizacion de navegacion web (browser-use): el modelo esta optimizado para tareas agenticas de navegador, adecuado para agentes que interactuan con interfaces web.
- Atencion al cliente tecnica: puede gestionar conversaciones multi-turno con contexto largo para resolver dudas sobre APIs, documentacion o codigo de ejemplo.
- Migracion y traduccion de codigo entre lenguajes: su capacidad de razonamiento sobre codigo y contexto amplio facilita tareas de conversion y modernizacion de bases de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona de forma cualitativa resultados comparables a Claude Sonnet en Agentic Coding y Agentic Browser-Use, pero sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 480B parametros totales y pesos en safetensors (960,3 GB de repo), la inferencia en precision completa requiere hardware de multiples GPU; la model card sugiere reducir la longitud de contexto a 32.768 tokens si aparecen errores de memoria (OOM).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, se requiere un cluster de GPU de gama alta (tipo A100/H100) o cuantizacion agresiva para hardware menor.
- Cabe en consumer GPU: no de forma directa en precision completa; las opciones de cuantizacion mencionadas (llama.cpp, Ollama, KTransformers) podrian permitir despliegue en hardware mas modesto, aunque no se detallan requisitos.
- Opciones de despliegue: transformers, llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers; la model card incluye ejemplo de servidor compatible con OpenAI API.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-Coder-480B-A35B-Instruct | 480B totales / 35B activos | 262K (1M con Yarn) | Apache 2.0 | Modelo agentico de codigo |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

La model card cita a Claude Sonnet como referencia de rendimiento cualitativa, pero no se aportan datos de parametros, contexto ni licencia de esa alternativa en la informacion disponible.

## Limitaciones y advertencias

- No genera etiquetas think: funciona solo en modo no-thinking, lo que limita su uso en escenarios que requieran razonamiento explicito extendido.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir APIs, funciones o referencias inexistentes; requiere verificacion en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Idiomas soportados: no disponibles; no se confirma el nivel de soporte multilingue fuera del ingles y el chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia del repositorio original de Qwen para confirmar terminos.
- Requisitos de hardware muy elevados: 480B parametros y un repo de 960,3 GB implican infraestructura de multiples GPU para inferencia en precision completa.
- Compatibilidad de librerias: requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3_moe'`.
- Repositorio espejo: el identificador publicado pertenece a DewTechAI con 0 descargas y 0 likes; la fuente original es el repositorio de Qwen, por lo que conviene verificar la integridad de los pesos.

## Enlaces

- Hugging Face (espejo DewTechAI): https://huggingface.co/DewTechAI/Qwen3-Coder-480B-A35B-Instruct
- Repositorio original Qwen: https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/blob/main/LICENSE
- Blog: https://qwenlm.github.io/blog/qwen3-coder/
- GitHub: https://github.com/QwenLM/Qwen3-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Paper (Qwen3 Technical Report): https://arxiv.org/abs/2505.09388
- Chat: https://chat.qwen.ai/
