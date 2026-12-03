# ahpah/Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-GGUF

## Resumen

Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-GGUF es una cuantización GGUF Q6_K publicada por el usuario ahpah sobre el checkpoint tvall43/Qwen3.5-2B-heretic-v2, a su vez derivado de Qwen3.5-2B. El modelo incorpora una plantilla de chat modificada que selecciona en tiempo de inferencia entre 25 guías de ingeniería embebidas, orientadas a desarrollo de videojuegos arcade en Canvas, diseno frontend, React, C17, C#/.NET, C++ y Python. No se trata de un modelo reentrenado: los pesos son idénticos al GGUF de origen y toda la especialización reside en la plantilla Jinja.

El interés práctico está en el enfoque de "prompt augmentation" empaquetado: en lugar de ajustar los pesos, el autor inyecta documentación técnica curada dentro de `tokenizer.chat_template` con presupuestos de caracteres (7.200 para texto general, 11.200 para la ruta de juego de pájaro) y la activa por defecto. Esto permite que un modelo de 1.880 millones de parámetros genere artefactos concretos, como un juego HTML autónomo y jugable, sin necesidad de un sistema RAG externo.

El checkpoint hereda la ablación direccional "Heretic v2" de tvall43, lo que reduce el comportamiento de rechazo. El resultado es un modelo pequeño (1,56 GB en Q6_K) pensado para prototipado local en GPU de consumo, con licencia Apache 2.0 y compatibilidad con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion validada por el autor; maximo nativo no disponible) |
| Tipos de cuantizacion | Q6_K (unica publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (320 tensores empaquetados, verificados byte a byte contra el origen) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer decoder-only de 1.880 millones de parámetros. El autor no documenta la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo original; esa información corresponde a la model card de Qwen3.5-2B, no incluida en la información proporcionada. El checkpoint intermedio tvall43/Qwen3.5-2B-heretic-v2 aplica una ablación direccional ("Heretic v2") sobre los pesos, una técnica de edición que proyecta fuera una dirección del espacio de activaciones para atenuar el comportamiento de rechazo sin reentrenar.

La innovación de esta publicación no está en los pesos sino en la plantilla de chat. `embed_knowledge.py` lee el GGUF Q6_K de origen, escribe una plantilla Jinja nueva que contiene 25 guías Markdown y verifica que los 320 tensores copiados coincidan byte a byte con el fichero fuente. La plantilla enruta la petición según el contenido del prompt: si detecta una solicitud de juego de pájaro, inyecta un ejemplo HTML completo y jugable con arte, física de salto, dificultad progresiva, parallax, pausa y puntuación persistida; si detecta frontend, React, C17, C# o C++, inyecta las guías correspondientes. El enrutado se puede desactivar con `"chat_template_kwargs": {"coding_knowledge": false}` para comparar contra el mismo modelo sin guías. Los mensajes de sistema del llamante, el formato de herramientas y los controles de razonamiento se preservan.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no documentados).
- Generación de juegos arcade de un solo botón en un único fichero HTML con Canvas: salto al tocar, huecos con scroll, dificultad progresiva, parallax, pausa, reinicio y mejor puntuación guardada.
- Diseño frontend: jerarquía y layout, más cinco familias de estilo (editorial/lujo, producto/dashboard, retro/neobrutalista, glass/cinemático oscuro, minimalista/modernista).
- React: estructura de componentes, inputs controlados, claves estables, formularios accesibles y estados pendiente/éxito/error.
- C17: parseo de enteros y buffers dinámicos con comprobaciones de límites y asignación.
- C# y .NET: sintaxis según versión, nullability, pattern matching, colecciones, LINQ, async y cancelación.
- C++17: propiedad de recursos, contenedores estándar y RAII. Python: patrones de CLI y E/S de ficheros.
- Ingeniería general: accesibilidad, rendimiento web, razonamiento, revisión de código, depuración y manejo de datos de API.
- Combinación de guías para tareas mixtas (por ejemplo, React con ASP.NET).
- Soporte de tool calling y de mensajes de sistema del llamante a través de la plantilla (preservados según la model card).
- Modo de razonamiento controlable (los controles de thinking se preservan, según la model card).

## Casos de uso

- Prototipado de juegos de navegador: pedir un arcade de un botón en un HTML autónomo y obtener un artefacto jugable sin dependencias externas, gracias al ejemplo embebido y al presupuesto de 11.200 caracteres de la ruta de juego. Validado en Edge headless con 10 comprobaciones por fichero generado.
- Maquetación de portafolios y landings: solicitar un portafolio editorial en React con formulario de contacto, estados de error y reintento; el modelo dispone de guías de layout, jerarquía y familias de estilo para producir código coherente.
- Componentes React accesibles: generar formularios con inputs controlados, claves estables y estados pendiente/éxito/fallo, útil para equipos que necesitan andamiaje rápido de UI con buenas prácticas.
- Utilidades en C17: generar parsers de enteros o buffers dinámicos con comprobaciones de límites; el ejemplo generado por el modelo compiló con MSVC `/W4 /WX`, lo que lo hace apto para código embebido o sistemas donde el control de memoria importa.
- Automatización en C#/.NET: producir código con nullability, pattern matching y async/cancelación adaptado a la versión del framework, útil para scripts de migración o generación de servicios.
- Asistencia en Python y C++ para tareas de CLI y E/S de ficheros, o para revisar código con las guías de code review y debugging embebidas.
- Comparación controlada de prompt augmentation: desactivar `coding_knowledge` y medir la diferencia de calidad con los mismos pesos, útil para investigación sobre inyección de conocimiento en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí reporta validaciones funcionales, no benchmarks estandarizados:

| Prueba | Resultado |
|---|---|
| Juegos generados en Edge headless (offline) | 10 comprobaciones superadas por fichero (2 ficheros) |
| Parser C generado con guías | Compila con MSVC `/W4 /WX` |
| Ejemplo C# de colecciones | Compila con Roslyn C# 12 y warnings como errores |
| Inferencia local | 25 capas offloaded en RTX 5070 con contexto de 8.192 tokens |
| Integridad de tensores | 320 tensores coinciden byte a byte con el GGUF fuente |

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 1,56 GB; con contexto de 8.192 tokens y overhead de KV cache, el consumo ronda los 2-3 GB en la práctica.
- GPU validadas por el autor: RTX 5070 con todas las capas offloaded (`-ngl all`) y contexto de 8.192.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Despliegue: llama.cpp (probado con build b12777, requiere soporte de plantilla Jinja y `--jinja`), `llama-server` como servidor compatible con endpoints. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La validación usa un conjunto pequeño de prompts fijos a temperatura cero, sin métricas de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-2B Heretic Game/Web/C#) | 1,88 B | 8.192 (validado) | Guías embebidas de juegos, frontend, React, C17, C#, C++, Python | Apache 2.0 | GGUF Q6_K en HF |
| tvall43/Qwen3.5-2B-heretic-v2 | 1,88 B | No disponible | Ablación Heretic v2 sin guías | No disponible | Checkpoint base en HF |
| mradermacher/Qwen3.5-2B-heretic-v2-i1-GGUF | 1,88 B | No disponible | Cuantizaciones i1 del mismo checkpoint | No disponible | Varios GGUF en HF |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, variantes de 1-3 B de otras familias) no está disponible en la información proporcionada; no se aportan datos de rendimiento comparado.

## Limitaciones y advertencias

- El modelo base es de 1,88 B de parámetros: la calidad en razonamiento complejo, matemáticas o código extenso queda muy por debajo de modelos de 7 B o más. Las guías embebidas compensan en los dominios cubiertos, no en general.
- La ablación Heretic v2 reduce pero no elimina el comportamiento de rechazo; el autor advierte que varía según el prompt. No debe asumirse un cumplimiento consistente de políticas.
- Riesgo de alucinación alto en APIs, versiones de frameworks y detalles sintácticos no cubiertos por las guías; la validación se limita a un conjunto pequeño de prompts fijos a temperatura cero.
- El enrutado de guías depende de la plantilla Jinja: si el cliente la reemplaza, la especialización desaparece. Es necesario usar `--jinja` y una build de llama.cpp compatible (b12777 o posterior).
- El presupuesto de contexto de las guías (7.200 y 11.200 caracteres) consume parte de la ventana y puede desplazar el historial en conversaciones largas.
- Idiomas soportados no documentados; toda la documentación y los ejemplos están en inglés.
- El contexto máximo nativo del modelo base no se especifica; 8.192 tokens es la configuración validada, no necesariamente el límite.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del checkpoint intermedio y del modelo base debe verificarse por separado antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahpah/Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-GGUF
- Descarga directa del GGUF Q6_K: https://huggingface.co/ahpah/Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-GGUF/resolve/main/Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-Q6_K.gguf
- Guías de conocimiento: https://huggingface.co/ahpah/Qwen3.5-2B-Heretic-Game-Web-CSharp-Knowledge-GGUF/tree/main/knowledge
- Informe de verificación de tensores: validation/embedding-report.json
- Plantilla Jinja incluida: templates/frontend-knowledge.jinja
- Ejemplo de juego de pájaro: examples/bird-game.html
- Ejemplo C17 de parseo de enteros: examples/c17-parse-integer.c
- Ejemplo C17 de buffer dinámico: examples/c17-owned-buffer.c
- Generación con título por defecto: validation/generated-bird-game.html
- Generación con título personalizado: validation/generated-custom-bird-game.html
- Comprobaciones de compilador: validation/compiler-checks.json
- Parser C generado: validation/generated-parser.c
- Resultados de enrutado e inferencia: validation/results.json
- Checkpoint base: https://huggingface.co/tvall43/Qwen3.5-2B-heretic-v2
- GGUF fuente de la cuantización: https://huggingface.co/mradermacher/Qwen3.5-2B-heretic-v2-i1-GGUF
- llama.cpp b12777: https://github.com/ggml-org/llama.cpp/releases/tag/b12777
