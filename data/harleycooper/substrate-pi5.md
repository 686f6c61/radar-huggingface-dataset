# HarleyCooper/Substrate-Pi5

## Resumen

Substrate-Pi5 es una ficha de reproducibilidad y runtime para Raspberry Pi 5 (16 GB) del modelo Inkling 2 Mini, desarrollado por Thinking Machines y publicado en Hugging Face. El repositorio de HarleyCooper no contiene pesos, adaptadores ni endpoints de inferencia: aporta código fuente, parches de integración con llama.cpp, ensamblador ARM64 y resultados medidos de la ejecución del modelo en CPU ARM sin CUDA.

El modelo subyacente, Inkling 2 Mini, es un transformer de arquitectura mixture-of-experts (MoE) con capacidades de tool calling, orientado a ejecución en CPU. El GGUF cuantizado empleado (de bartowski) ocupa 10.318.961.728 bytes y se ejecuta mediante memory mapping y page cache de Linux sobre un SSD NVMe de 1 TB conectado al Pi.

La relevancia de esta ficha reside en demostrar inferencia real de un MoE con tool calling sobre hardware ARM de bajo coste: el Pi selecciona la herramienta, un portátil ejecuta la llamada externa (GitHub) y el Pi consume el resultado para responder. Los tiempos medidos (294 segundos para una consulta con dos turnos y 454 posiciones evaluadas) documentan las limitaciones prácticas del enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con 24 capas físicas y 12 capas centrales compartidas en tres pasadas (48 visitas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se seleccionan 8 expertos por visita, 48 × 8 = 384 selecciones por posición evaluada) |
| Longitud de contexto | 65.536 tokens (capacidad reportada por el servidor; solo se probaron interacciones cortas) |
| Tipos de cuantizacion | GGUF cuantizado (10,32 GB); nivel de cuantización específico no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (no incluidos en el repositorio; descarga desde el publicador o bartowski) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo transformer con arquitectura mixture-of-experts. La ficha de Substrate describe 24 capas físicas que generan 48 visitas: las 12 capas centrales comparten pesos a lo largo de tres pasadas, y cada visita mantiene su propia ranura de historial. Por cada posición evaluada se realizan 48 × 8 = 384 selecciones de expertos, sobre un total de 24 × 128 = 3.072 conjuntos físicos de expertos.

El runtime Substrate es un fork de llm.asm e incluye ensamblador ARM64 que construye el calendario de visitas y realiza fusiones de pares de bytes elegibles, un parche de integración con un árbol fijado de llama.cpp, un observador de enrutamiento que copia los ocho IDs de expertos seleccionados en orden de router, y un planificador que mapea esos IDs a rangos físicos de pesos y los ordena por byte comprimido. El servicio agrega selecciones por una tubería privada, guarda checkpoints de puntuaciones normalizadas y solicita periódicamente hasta 128 MiB de rangos alineados a página con la directiva WILLNEED de Linux.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El experimento cubre únicamente texto, aunque el modelo original soporta otras modalidades.

## Capacidades

- Generación de texto en inglés con decodificación autoregresiva sobre CPU ARM.
- Tool calling y function calling: el modelo selecciona herramientas (por ejemplo `github_push`) y consume los resultados devueltos por el cliente para responder.
- Razonamiento multi-paso con historial de conversación gestionado por el cliente (Hermes Agent en el portátil).
- Enrutamiento de expertos observable y planificable, con registros de los ocho expertos seleccionados por visita.
- Ejecución sin GPU ni CUDA, exclusivamente con operaciones matriciales ggml sobre CPU ARM64.
- Capacidad de generar respuestas fundamentadas en datos externos devueltos por herramientas (por ejemplo, timestamps y refs de eventos de GitHub).

## Casos de uso

- Agentes locales en Raspberry Pi: el modelo selecciona herramientas y responde a partir de eventos externos, con el portátil o un servicio remoto ejecutando las llamadas que requieren red y permisos. Es adecuado porque el Pi mantiene la inferencia local y el cliente controla el acceso a servicios externos.
- Automatización de consultas a GitHub: preguntas como "¿cuándo hice el último push a Math-To-Manim?" se resuelven seleccionando `github_push`, consultando eventos recientes y devolviendo el timestamp y el commit al modelo. El modelo cita el ref, el timestamp UTC y el hash del commit.
- Asistente de operaciones con herramientas deterministas: multiplicaciones acotadas y otras operaciones verificables se delegan al cliente, y el modelo integra el resultado en la respuesta. Es adecuado porque separa el cálculo fiable del razonamiento lingüístico.
- Prototipado de agentes en entornos con restricciones de red: el servidor se expone mediante reenvío SSH sobre Tailscale a una API autenticada ligada a loopback del Pi, lo que permite pruebas de agentes sin exponer la inferencia.
- Investigación sobre residencia de expertos MoE: el observador y el planificador permiten medir qué expertos se seleccionan y cuántos bytes se aconsejan al page cache, útil para estudiar políticas de caché en memoria limitada.
- Despliegue educativo de inferencia LLM en hardware de bajo coste: la ficha documenta instalación, pruebas y tiempos medidos, y sirve como referencia reproducible para ejecutar un MoE cuantizado en 16 GB de RAM ARM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La ficha sí incluye mediciones de latencia de una consulta real con dos turnos:

| Intervalo medido | Segundos | Posiciones evaluadas | Actualizaciones de perfil |
|---|---:|---:|---:|
| Petición hasta selección de herramienta | 74,36 | 119 | 5 |
| Herramienta GitHub en el portátil | 2,09 | — | — |
| Tras resultado de herramienta hasta respuesta | 217,48 | 335 | 34 |
| Suma | 293,93 | 454 | 39 |

Estas duraciones excluyen el overhead de muestreo. En la primera prueba, para "The capital of Canada is", el Pi produjo los mismos cuatro IDs `[220, 37429, 13, 149917]` con el observador desactivado, activado y activado con prefetch. Se admitieron 46 conjuntos de expertos (1,50% del total) y se aconsejaron 133.087.232 bytes.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU ARM64 sin CUDA ni GPU.
- RAM: Raspberry Pi 5 de 16 GB; el GGUF de 10,32 GB se mapea en memoria y Linux carga páginas bajo demanda. Se observó swap comprimida casi llena, por lo que no toda máquina de 16 GB puede sostener el contexto configurado.
- Almacenamiento: SSD NVMe de 1 TB en el Pi para el GGUF y el page cache.
- GPU recomendadas: no aplica; el runtime no usa GPU.
- Opciones de despliegue: llama.cpp parcheado con el árbol fijado de Substrate, servidor de inferencia con API autenticada ligada a loopback, acceso mediante reenvío SSH sobre Tailscale. El GGUF de referencia está disponible en bartowski/Inkling-2-Mini-GGUF.
- Latencia y throughput: 293,93 segundos para una consulta de dos turnos con 454 posiciones evaluadas; casi cinco minutos, lo que supone una restricción importante para uso interactivo. El rendimiento depende de la reutilización de caché, el tamaño del prompt y la longitud de generación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE ejecutables en CPU ARM con tool calling).

## Limitaciones y advertencias

- El repositorio no contiene pesos, fine-tunes, adaptadores ni endpoints de inferencia; hay que descargar el checkpoint original de Thinking Machines o el GGUF de bartowski.
- El experimento cubre solo texto; el modelo original soporta otras modalidades que no se han probado aquí.
- Solo se probaron interacciones cortas, aunque el servidor reporta capacidad de 65.536 tokens.
- La latencia de casi cinco minutos por consulta limita el uso interactivo.
- El modelo solo soporta inglés.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en el ejemplo de GitHub, el cliente debe instruir explícitamente al modelo para usar la herramienta e incluir ref y hora UTC.
- Los eventos de GitHub pueden retrasarse; el resultado del ejemplo es histórico y corresponde a la ventana visible para esa cuenta.
- La memoria de 16 GB puede ser insuficiente para el contexto configurado en algunas máquinas; se observó swap comprimida casi llena.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Thinking Machines.
- El servidor de inferencia debe mantenerse ligado a loopback y accederse mediante reenvío SSH autenticado; exponerlo directamente no está documentado como seguro.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/Substrate-Pi5
- Código fuente en la revisión congelada: https://github.com/HarleyCoops/Substrate/tree/0623d3b99d165e83fd046dfc883269f6a93b167b
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de bartowski: https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- llm.asm (base del fork): https://github.com/alesha-pro/llm.asm
- Notas de instalación y pruebas: 00-engine/inkling2/pi5/README.md (dentro del repositorio de Substrate)
