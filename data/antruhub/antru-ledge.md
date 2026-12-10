# ANTRUhub/ANTRU-LEDGE

## Resumen

ANTRU-LEDGE (publicado internamente como ANTRU-3B-v2) es un modelo de lenguaje de 3.000 millones de parametros desarrollado por ANTRUhub, obtenido mediante un ajuste fino supervisado del modelo base Qwen/Qwen2.5-3B-Instruct. Esta especializado en tres dominios concretos: desarrollo web (HTML5, CSS3, JavaScript vanilla, React, Tailwind CSS y jQuery), ejecucion de comandos de sistema (CMD y PowerShell en Windows, Bash en Linux) y trayectorias agenticas con llamadas a herramientas y recuperacion de errores. Su proposito es cubrir tareas de agente local en dispositivos con recursos limitados, donde un modelo de mayor tamano no seria viable.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. El ajuste se realizo con LoRA (r=16, alpha=32) en precision bfloat16 y gradient checkpointing, sobre un corpus compuesto por trayectorias de correccion de bugs, fragmentos de codigo web y conversaciones multi-turno de ejecucion de comandos CLI.

Su relevancia practica reside en el segmento de agentes locales: con 3B de parametros y cuantizaciones GGUF Q4_K_M o IQ4_XS, puede ejecutarse en portatiles y GPUs de consumo, lo que lo hace util para asistentes de terminal, generacion de codigo front-end y automatizacion de tareas de sistema sin dependencia de APIs en la nube. La ventana de contexto declarada por el autor abarca de 2.048 a 32.768 tokens, aunque no se especifica el valor exacto configurado en el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 / Qwen2.5 3B) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 a 32.768 tokens (rango declarado por el autor; valor exacto no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M e IQ4_XS (mencionados); bfloat16 en pesos originales |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 en bfloat16, con gradient checkpointing para reducir el consumo de memoria durante el entrenamiento. No se documenta el numero total de tokens de entrenamiento ni la composicion porcentual exacta del dataset, aunque el autor identifica tres fuentes: `megabit-trajectories` de Sumama Jameel (66 trayectorias reales de correccion de bugs con logs de ejecucion verificados y puntuaciones de diff), `antru_webdev` (fragmentos de HTML, CSS, JavaScript, React, Tailwind, C#, Rust y jQuery) y `commands_dataset` (ejecucion multi-turno de comandos CLI con recuperacion de errores).

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales mas alla del ajuste supervisado. Tampoco se documentan innovaciones arquitectonicas propias como decodificacion especulativa o atencion lineal; el modelo conserva la arquitectura del base. La especializacion se logra exclusivamente mediante la seleccion del dataset de ajuste, orientado a trayectorias agenticas y generacion de codigo front-end.

## Capacidades

- Generacion de codigo front-end: HTML5, CSS3 con layout responsive, JavaScript vanilla, React, Tailwind CSS y jQuery.
- Generacion de codigo en otros lenguajes presentes en el dataset: C# y Rust (mencionados en la composicion del corpus, sin garantia de profundidad).
- Ejecucion de comandos de sistema: comandos de Windows CMD y PowerShell, y comandos Bash en Linux, incluyendo interaccion CLI multi-turno.
- Recuperacion de errores: el modelo esta entrenado sobre trayectorias con logs de ejecucion y diff scores, lo que le permite proponer correcciones tras un fallo.
- Razonamiento agentico paso a paso y llamadas a herramientas (tool calling), segun los tags y la descripcion del autor.
- Conversacion multi-turno mediante plantilla de chat con etiquetas im_start / im_end heredadas de Qwen.
- Capacidades multilingues: solo ingles declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente de terminal local: el modelo puede interpretar una peticion en lenguaje natural y generar el comando CMD, PowerShell o Bash correspondiente, ademas de proponer una correccion si el comando falla, gracias a su entrenamiento sobre trayectorias CLI multi-turno.
- Generacion de componentes front-end: producir secciones HTML con layout de grid CSS responsive, componentes React o utilidades Tailwind a partir de una descripcion, lo que acelera el prototipado en equipos pequenos.
- Agente de correccion de bugs en pipelines locales: integrado en un bucle de ejecucion que aplica diffs, ejecuta tests y reintenta con la salida del modelo, aprovechando las 66 trayectorias de bug-fixing del dataset de entrenamiento.
- Automatizacion de tareas de sistema en portatiles: al caber en cuantizacion Q4_K_M, puede desplegarse en un portatil con GPU de consumo para generar scripts de administracion sin conexion a internet.
- Asistente de desarrollo embebido en el editor: con 3B de parametros y contexto de hasta 32.768 tokens, puede mantener el contexto de varios archivos y sugerir parches o comandos de build.
- Prototipado de agentes con tool calling: servir como modelo de referencia de bajo coste para validar disenos de agentes (esquemas de herramientas, formatos de observacion, politicas de reintento) antes de migrar a modelos mayores.
- Educacion y demos offline: ejecutable con llama.cpp en CPU o GPU modesta, util para talleres y demostraciones de agentes locales sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de generacion web o ejecucion de comandos, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6-7 GB para los pesos de 3B mas overhead de activaciones y cache KV.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2-2,5 GB, lo que permite ejecucion en GPUs de consumo con 4 GB o mas.
- VRAM estimada en GGUF IQ4_XS: ligeramente inferior a Q4_K_M, en torno a 2 GB.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 y series Ada en general para inferencia comoda; A100 o H100 no son necesarias dado el tamano, aunque funcionarian.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas en cuantizacion Q4, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), y previsiblemente Ollama o TGI mediante conversion, aunque el autor solo documenta transformers y llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU-LEDGE (ANTRU-3B-v2) | 3B | 2.048-32.768 (rango declarado) | MIT | Web dev, comandos CLI, agentes | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 (nativo) | Apache 2.0 | Proposito general, multilingue | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 (nativo) | Apache 2.0 | Codigo en multiples lenguajes | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | Proposito general, multilingue | Hugging Face |

ANTRU-LEDGE se diferencia de sus alternativas por el enfasis en comandos de sistema y trayectorias agenticas, un nicho que Qwen2.5-Coder-3B-Instruct no cubre de forma explicita. Frente al base Qwen2.5-3B-Instruct, pierde cobertura multilingue (solo ingles declarado) a cambio de especializacion. No hay datos de benchmarks que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior al del modelo base.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la mejora frente a Qwen2.5-3B-Instruct en los dominios declarados.
- El dataset de trayectorias agenticas es muy pequeno (66 trayectorias), lo que limita la generalizacion a escenarios de bug-fixing distintos de los cubiertos.
- Riesgo de alucinacion en comandos de sistema: un comando CLI incorrecto puede ser destructivo; se recomienda validacion y ejecucion en entornos aislados antes de produccion.
- El ejemplo de codigo de la model card contiene errores (`genself_input` en lugar de `tokenizer(...)`), lo que sugiere una revision limitada de la documentacion.
- El identificador del repositorio (ANTRUhub/ANTRU-LEDGE) no coincide con el usado en los ejemplos de la model card (ANTRUhub/ANTRU-3B-v2), lo que puede provocar fallos al cargar el modelo.
- La ventana de contexto se declara como un rango (2.048-32.768) sin especificar el valor configurado; conviene verificar el limite real antes de disenar flujos con contexto largo.
- Licencia MIT: permite uso comercial sin restricciones, pero no exime de la responsabilidad sobre los comandos ejecutados ni sobre el codigo generado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-LEDGE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de trayectorias (referenciado): `megabit-trajectories` de Sumama Jameel (no se proporciona URL directa en la informacion disponible)
- Repositorio llama.cpp (para GGUF): https://github.com/ggml-org/llama.cpp
- Paper de Qwen2.5: no disponible en la informacion proporcionada
