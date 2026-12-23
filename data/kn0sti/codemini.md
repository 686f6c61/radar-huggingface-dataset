# kn0sti/codemini

## Resumen

CodeMini es un modelo de lenguaje de 148 millones de parámetros desarrollado desde cero por un equipo de cuatro personas en la Berufsakademie Passau (proyecto escolar, liderado por kn0sti). Su propósito es convertir peticiones breves en inglés en fragmentos de CSS o Bash, y destaca por haber sido entrenado íntegramente desde cero: tokenizador propio (SentencePiece BPE de 32.000 tokens), preentrenamiento propio e instrucción propia, sin partir de un modelo base existente.

Arquitectura transformer decoder de estilo Llama (`LlamaForCausalLM`) con 14 capas, dimensión oculta 768, 12 cabezas de atención, MLP de 2048 y RoPE. Con una ventana de contexto de solo 1.024 tokens y pesos publicados en float32, f16 y Q8_0 GGUF (158 MB), el modelo está pensado para ejecutarse con rapidez en CPU convencional (unos 230–260 tokens/s con Q8_0 y 8 hilos).

Es relevante como ejemplo reproducible de entrenamiento completo de un SLM especializado en código con recursos muy limitados (3.000 millones de tokens en 377 minutos sobre una única RTX 4090 alquilada), y como caso práctico de despliegue en Ollama o incluso dentro de un visor de PDF de Chrome. El propio autor lo describe como proyecto de aprendizaje, no como asistente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (`LlamaForCausalLM`), 14 capas, hidden size 768, 12 cabezas, MLP 2048, RoPE |
| Parametros totales | 148.264.704 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | float32 (safetensors), f16 (GGUF), Q8_0 (GGUF, 158 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |
| Tokenizador | SentencePiece BPE propio, 32.000 tokens, byte fallback, tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` |
| Tamano del repo | 1,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder densa de estilo Llama, con normalización y atención estándar y RoPE para codificación posicional. No emplea técnicas de eficiencia como atención lineal, decodificación especulativa ni arquitecturas híbridas SSM; la eficiencia viene de su reducido tamaño.

El preentrenamiento consumió 3.000 millones de tokens durante 377 minutos en una RTX 4090 alquilada, con una pérdida de validación final de 1,50. La mezcla de datos por fila de batch fue: 50 % CSS y 30 % Bash procedentes de The Stack (deduplicado), y 20 % texto en inglés de FineWeb-Edu. Casi todos los documentos se vieron una sola vez. La limpieza eliminó CSS y Bash inválidos, ficheros minificados, copias de frameworks, datos binarios embebidos, ficheros muy cortos o muy largos y duplicados; además se sustituyeron direcciones de correo, IPs y claves de acceso por marcadores de posición.

La instrucción se realizó con unos 18.500 pares pregunta/respuesta durante 2 épocas, con learning rate 1e-4 y decaimiento coseno. Los pares provienen de un generador de plantillas (15.238 pares de CSS, Bash, explicaciones de `chmod` y rechazos), pares comentario/código derivados de The Stack (2.497), explicaciones breves escritas por el equipo (337) y 450 explicaciones adicionales escritas con Claude. Los pesos publicados son el promedio de 8 ejecuciones de ajuste con semillas distintas, combinación que resultó mediblemente mejor que cualquier ejecución individual. El código y los entrenamientos se elaboraron con ayuda de un asistente de programación con IA (Claude Code).

## Capacidades

- Generación de CSS a partir de peticiones breves en inglés (colores, tipografía, layout con flexbox, centrado de elementos, etc.).
- Generación de comandos Bash, incluidos borrado de ficheros por patrón, gestión de permisos (`chmod`) y explicaciones de comandos.
- Conversación en formato de chat con los tokens especiales `<|system|>`, `<|user|>` y `<|assistant|>`.
- Explicaciones breves en inglés sobre los temas cubiertos en el ajuste (CSS, Bash, permisos).
- Rechazos ante peticiones fuera de dominio, aprendidos mediante pares de plantilla.
- Sin soporte de tool calling ni function calling.
- Sin modo de razonamiento explícito (no hay etiquetas think).
- Sin capacidades de visión, audio ni agentes multi-paso.
- Multilingüismo limitado al inglés.

## Casos de uso

- Generación de fragmentos CSS en prototipado rápido: peticiones como "Make the button blue" se traducen a reglas CSS listas para pegar en una hoja de estilos, con una latencia muy baja en CPU gracias a sus 230–260 tokens/s en Q8_0.
- Asistente de línea de comandos para tareas de mantenimiento: borrar ficheros `.log` por patrón, cambiar permisos o listar directorios; útil como ayuda interactiva en terminal para usuarios con poca experiencia en Bash.
- Explicación de permisos y comandos: el modelo incluye pares de entrenamiento específicos para explicaciones de `chmod`, por lo que puede responder dudas básicas sobre permisos de ficheros en inglés.
- Despliegue embebido en entornos sin GPU: con Q8_0 (158 MB) y 230–260 tokens/s en 8 hilos de CPU, cabe en portátiles modestos, contenedores ligeros o incluso en un visor de PDF de Chrome (versión experimental a unos 5 tokens/s).
- Educación y demostración de entrenamiento de LLM: el proyecto documenta tokenizador, preentrenamiento, ajuste y evaluación, por lo que sirve como material didáctico reproducible en una sola GPU de consumo.
- Filtro o autocompletado en editores y herramientas internas: para sugerencias muy acotadas de CSS o Bash dentro de un dominio restringido, con la ventaja de que el modelo es pequeño y determinista con decodificación greedy.
- Evaluación de pipelines de inferencia: su tamaño permite probar integraciones con Ollama, transformers o text-generation-inference con coste computacional mínimo.

## Benchmarks y rendimiento

Resultados medidos con el GGUF Q8_0 en Ollama y decodificación greedy, según la model card:

| Prueba | Resultado |
|---|---|
| 24 tareas fijas: sintaxis válida | CSS 12/12, Bash 8/8 |
| 24 tareas fijas: la respuesta termina por sí sola | 24/24 |
| Conjunto de prueba nuevo (60 tareas, nunca usadas en ajuste) | 54/60 |
| Conjunto de prueba extendido (100 tareas) | 90/100 |
| Conjuntos de práctica (90 tareas) | 87/90 |
| Velocidad (Q8_0, 8 hilos de CPU) | aprox. 230–260 tokens/s |

Ninguna de las 24 tareas fijas aparece en los datos de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q8_0 (158 MB de pesos más overhead de contexto de 1.024 tokens); alrededor de 600 MB en float32 (148M parámetros × 4 bytes).
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM es suficiente; el modelo se entrenó en una RTX 4090, pero la inferencia no la requiere.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria compartida.
- Funciona en CPU: 230–260 tokens/s con Q8_0 y 8 hilos, según el autor.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido, que debe llamarse exactamente así), transformers (`AutoModelForCausalLM`), llama.cpp (vía GGUF) y text-generation-inference (tag `text-generation-inference` en el Hub).
- Latencia y throughput: el throughput medido es de 230–260 tokens/s en CPU con Q8_0; no se han publicado cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMini | 148M | 1.024 | CSS y Bash desde cero | Apache 2.0 | Hugging Face, GGUF, Ollama |
| SmolLM2-135M | 135M | 8.192 | Lenguaje general, inglés | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B | 494M | 32.768 | Código multilingüe | Apache 2.0 | Hugging Face, GGUF, Ollama |
| StarCoder2-3B | 3B | 16.384 | Código general | BigCode OpenRAIL-M | Hugging Face |

CodeMini es el más pequeño de la comparativa y el único entrenado íntegramente desde cero con un dominio tan restringido (CSS y Bash). Frente a SmolLM2-135M, de tamaño similar, CodeMini sacrifica contexto (1.024 frente a 8.192 tokens) y generalidad a cambio de especialización en dos lenguajes concretos. Frente a Qwen2.5-Coder-0.5B, ofrece menor cobertura de lenguajes y contexto, pero un tamaño tres veces menor y un consumo de recursos proporcionalmente inferior. No se dispone de comparativas de rendimiento directas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No calcula: puede copiar números pero no operar con ellos (por ejemplo, "smaller than 768px" puede convertirse en 719px en lugar de 767px).
- No detecta valores inválidos, como `chmod 888` o `150 %`.
- Las respuestas en inglés solo funcionan para los temas entrenados; las tareas desconocidas fallan.
- Las entradas de 1.024 tokens o más no funcionan: Ollama recorta silenciosamente el inicio del prompt.
- Errores ocasionales de copia en nombres y rutas.
- Riesgo de alucinación en peticiones fuera de dominio, aunque el ajuste incluye pares de rechazo.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de The Stack mantienen sus licencias originales y sus términos de uso; los ficheros usados eran solo de licencias permisivas.
- El `Modelfile` de Ollama debe llamarse exactamente así; con un nombre incorrecto, Ollama construye el modelo sin plantilla de prompt y las respuestas carecen de sentido.
- Es un proyecto escolar de aprendizaje, no un asistente de producción: el autor recomienda verificar cada respuesta antes de usarla.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- El modelo y su código se desarrollaron con ayuda de un asistente de IA (Claude Code), y 450 pares de instrucción fueron escritos con Claude.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kn0sti/codemini
- Perfil del autor: https://huggingface.co/kn0sti
- Dataset de preentrenamiento (código): https://huggingface.co/datasets/bigcode/the-stack-dedup
- Dataset de preentrenamiento (inglés): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
