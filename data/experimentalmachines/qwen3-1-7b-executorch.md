# experimentalmachines/Qwen3-1.7B-ExecuTorch

## Resumen

Qwen3-1.7B-ExecuTorch es una distribución de pesos del modelo Qwen3-1.7B de Alibaba Qwen, exportados al formato ExecuTorch (.pte) por el usuario experimentalmachines para inferencia en dispositivos Android. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo Qwen3-1.7B cuantizado (8da4w con GPTQ en la mayoría de artefactos, a16w4kv8 y a16w8 en las variantes MediaTek) y compilado para varios backends de aceleración: XNNPACK (CPU arm64), Vulkan (GPU), Qualcomm QNN HTP (Snapdragon 8 Elite) y MediaTek NeuroPilot (Dimensity 9300 y 9400).

El interés del repositorio reside en la matriz de despliegue: ofrece ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens según backend, con tamaños de fichero que van de 1,28 GB (XNNPACK 2k) a 1,80 GB (Vulkan 32k), lo que permite ejecutar un modelo de 1.700 millones de parámetros íntegramente en un teléfono sin conexión. La ventana queda fijada dentro del fichero porque el runtime reserva toda la caché KV al cargar, de modo que la elección de ventana es una decisión de despliegue, no de ejecución.

Es relevante ahora porque consolida el patrón de inferencia local en móvil con aceleración NPU heterogénea (Qualcomm y MediaTek) sobre un runtime único, ExecuTorch 1.5.1, y porque el modelo base Qwen3-1.7B incorpora modo de razonamiento con etiquetas think, multilingüismo amplio y licencia Apache 2.0, lo que facilita su uso comercial embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ExecuTorch (.pte) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Fijada por fichero: 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según backend y variante |
| Tipos de cuantizacion | 8da4w con GPTQ (XNNPACK, Vulkan, QNN); a16w4kv8 con GPTQ (MediaTek MT6989); a16w8 (MediaTek MT6991) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pte (ExecuTorch); el repositorio no incluye safetensors ni GGUF |
| Backends | XNNPACK (CPU), Vulkan (GPU), Qualcomm QNN HTP, MediaTek NeuroPilot |
| Runtime requerido | ExecuTorch 1.5.1 (CPU y GPU); runner específico para NPU |
| Revision del modelo base | 70d244cc86cc |
| Tamano del repositorio | 64,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de 1.700 millones de parámetros desarrollado por Alibaba Qwen. La model card de esta distribución no aporta detalles sobre el corpus de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF/DPO); esa información corresponde a la model card original de Qwen3-1.7B, no incluida aquí. Lo que sí documenta el autor es el proceso de exportación: cuantización de pesos a 8 bits con GPTQ y activaciones a 4 bits (8da4w), compilación con ExecuTorch 1.5.1 y empaquetado de la caché KV con ventana fija en el propio fichero.

La innovación técnica del repositorio es la cobertura multi-backend sobre el mismo grafo: XNNPACK para CPU arm64 genérica, Vulkan para GPU integrada, QNN HTP para el NPU Hexagon de Qualcomm (SM8750) y NeuroPilot para los NPU de MediaTek. Las variantes MediaTek se dividen en fragmentos (chunk1of4 a chunk4of4) de entre 0,18 y 0,34 GB, presumiblemente para sortear límites de tamaño de modelo en el runtime NeuroPilot. La ventana de contexto se elige en tiempo de carga y condiciona la memoria reservada: el autor incluye un campo `fits_phone_budget` en el `config.json` de cada carpeta como estimación frente a un presupuesto de 5 GB.

## Capacidades

- Generación de texto autoregresiva en dispositivos Android, sin conexión a red.
- Razonamiento en modo thinking mediante etiquetas think, heredado de Qwen3 (el modelo base soporta alternancia entre modo rápido y modo razonamiento).
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base Qwen3-1.7B.
- Capacidades multilingües heredadas de Qwen3; el repositorio no enumera idiomas concretos.
- Inferencia con contexto largo de hasta 32.768 tokens en los backends XNNPACK y Vulkan.
- Aceleración por NPU en hardware Qualcomm Snapdragon 8 Elite y MediaTek Dimensity 9300/9400.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta distribución.

## Casos de uso

- Asistentes de texto offline en aplicaciones Android: el modelo se integra mediante la app openweights o cualquier runtime ExecuTorch 1.5.1 y responde sin conexión, con un fichero de 1,28 GB en CPU que cabe holgadamente en el almacenamiento de un teléfono de gama alta.
- Autocompletado y resumen local de notas: con la ventana de 8k o 16k en XNNPACK se pueden procesar documentos de varias páginas y generar resúmenes sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Procesamiento de lenguaje natural en el borde para aplicaciones de campo: técnicos o personal sanitario que trabajan sin cobertura pueden usar el modelo para consultar procedimientos y redactar informes con la variante Vulkan 4k, que ocupa 1,63 GB.
- Transcripción y reescritura de texto dictado: el modelo recibe la salida de un motor ASR local y la reescribe o estructura; la latencia depende del backend, pero la ventana de 2k es suficiente para un turno de dictado.
- Filtrado y clasificación de contenido en el dispositivo: la variante XNNPACK 2k de 1,28 GB permite clasificar mensajes o correos entrantes sin salir del teléfono, útil en apps de mensajería con requisitos de privacidad.
- Prototipado de agentes conversacionales móviles: los desarrolladores pueden validar flujos multi-turno con la ventana de 32k en Vulkan (1,80 GB) antes de migrar a un modelo mayor en servidor.
- Demostraciones de razonamiento en NPU: las variantes QNN SM8750 y NeuroPilot MT6991/MT6989 permiten medir el rendimiento del Hexagon o del NPU MediaTek con un modelo de 1,7B, como banco de pruebas para futuros despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de humo: las cinco variantes XNNPACK superaron una prueba de generación con la respuesta "Paris"; el resto de artefactos (Vulkan, QNN, NeuroPilot) solo pasaron una comprobación estructural, ya que el autor no disponía de runtime NPU en el host de exportación. No hay datos de latencia, throughput ni perplejidad.

## Requisitos de hardware

- Almacenamiento: entre 1,28 GB (XNNPACK 2k) y 1,80 GB (Vulkan 32k) por fichero; el repositorio completo ocupa 64,9 GB.
- Memoria en carga: el runtime reserva la caché KV completa al cargar; el autor estima la viabilidad con un presupuesto de 5 GB por dispositivo (`fits_phone_budget`).
- CPU: cualquier arm64 con backend XNNPACK; no requiere GPU dedicada.
- GPU: cualquier arm64 con soporte Vulkan para las variantes de GPU.
- NPU Qualcomm: Snapdragon 8 Elite (SM8750) con backend QNN HTP, ventanas de 2k a 16k.
- NPU MediaTek: Dimensity 9300 (MT6989) con ventanas de 2k y 4k; Dimensity 9400 (MT6991) con ventanas de 2k a 8k.
- Despliegue: ExecuTorch 1.5.1 para CPU y GPU; las variantes NPU requieren el runner específico indicado en la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato .pte no es compatible con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-ExecuTorch | 1,7B | 2k-32k fijo por fichero | .pte, ExecuTorch 1.5.1, CPU/GPU/NPU movil | Apache 2.0 | Cuantizado 8da4w GPTQ; orientado a Android |
| Qwen/Qwen3-1.7B (original) | 1,7B | 32.768 tokens (modelo base) | safetensors, transformers, vLLM | Apache 2.0 | Pesos completos en BF16; requiere GPU o CPU con suficiente memoria |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors, GGUF, multiples runtimes | Apache 2.0 | Generación anterior; sin modo thinking nativo |
| Llama-3.2-1B-Instruct | 1,2B | 131.072 tokens | safetensors, GGUF, ExecuTorch | Llama 3.2 Community License | Contexto mayor pero licencia con restricciones para grandes despliegues |

La comparación con el Qwen3-1.7B original es la más directa: misma arquitectura y licencia, pero esta distribución sacrifica precisión (cuantización 8da4w) y flexibilidad de contexto (ventana fija) a cambio de ejecución en móvil. Frente a Llama-3.2-1B, la ventaja es la licencia Apache 2.0 sin cláusulas de escala; la desventaja, un contexto máximo menor en las variantes móviles.

## Limitaciones y advertencias

- La cuantización 8da4w con GPTQ degrada la calidad frente a los pesos BF16 originales; no se han publicado métricas de esa degradación.
- La ventana de contexto es fija por fichero y se reserva entera al cargar: elegir 32k en un dispositivo con poca memoria puede provocar fallos de asignación.
- Las variantes Vulkan, QNN y NeuroPilot solo pasaron comprobación estructural, no una prueba funcional completa; su corrección en dispositivo no está verificada por el autor.
- Las variantes MediaTek están fragmentadas en cuatro ficheros por ventana, lo que complica la integración y exige el runner adecuado.
- No se documentan sesgos, comportamiento multilingüe concreto ni tasas de alucinación para esta distribución; deben evaluarse contra el modelo base.
- El formato .pte no es portable a motores de servidor habituales (vLLM, TGI, llama.cpp); el uso queda restringido a ExecuTorch.
- El modo de razonamiento con etiquetas think consume más tokens de salida y aumenta la latencia en un dispositivo móvil; conviene desactivarlo para tareas simples.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las licencias de las herramientas de exportación y de los runtimes NPU de Qualcomm y MediaTek.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-1.7B-ExecuTorch
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- App openweights para Android: https://github.com/alpharomercoma/openweights
- ExecuTorch (documentación y runtime): no disponible en la información proporcionada
