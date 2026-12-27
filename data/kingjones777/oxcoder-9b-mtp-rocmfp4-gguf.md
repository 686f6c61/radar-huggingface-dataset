# kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF

## Resumen
OxCoder-9B-MTP-ROCmFP4-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo OrionLLM/OxCoder-9B, publicada por el usuario kingjones777. Se trata de un modelo de 9,4 mil millones de parámetros orientado a código y a tareas imagen-texto, con una ventana de contexto de 262.144 tokens. Las cuantizaciones están pensadas específicamente para GPUs AMD, y de forma particular para el Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el formato ROCmFP4, un esquema de 4 bits con escala compartida por 32 pesos.

Todos los ficheros incorporan una cabeza MTP (multi-token prediction) injertada en el propio archivo, lo que habilita decodificación especulativa dentro de llama.cpp y aumenta el throughput de generación. Según las mediciones del autor en una Ryzen AI Max+ 395 con 128 GB, la generación alcanza 58,68 tok/s con prompt de 1k y 99,51 tok/s con prompt de 8k, con 1.844 tok/s de procesamiento inicial. La relevancia actual radica en ofrecer un flujo de inferencia local de código y visión en hardware AMD integrado, un terreno históricamente poco cubierto por las cuantizaciones optimizadas para NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con capas de atención lineal Gated DeltaNet y capas de atención completa alternadas (8 capas de atención completa de 32 totales, 1 de cada 4) |
| Parametros totales | 9.409.813.744 (según model card del autor para el modelo base en BF16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens (128k máx. cargado en las pruebas; 65.536 y 131.072 en distintos comandos de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 mixto (4,25 y 4,5 bits), combinado con Q6_K (6,56 bits) y Q5_K (5,5 bits) según el fichero: FAST (4,52 bits medios), STRIX_LEAN (4,69), COHERENT (4,97) |
| Idiomas soportados | No disponible (la tarjeta no declara un listado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp), con proyector de visión mmproj en BF16 (0,92 GB) |

## Arquitectura y entrenamiento
El modelo base OrionLLM/OxCoder-9B es un transformer denso híbrido de la familia Qwen3.5: 32 capas, 24 de ellas con atención lineal Gated DeltaNet y 8 con atención completa (una cada cuatro capas). La dimensión oculta es 4096, el FFN tiene 12.288 y la capa de atención usa 16 cabezas de query y 4 de KV. La ventana de contexto declarada es de 262.144 tokens y el pipeline admite entrada de texto e imagen.

Los ficheros de kingjones777 no reentrenan el modelo: lo cuantizan. Cada GGUF incluye una cabeza MTP injertada, derivada del modelo base declarado (`mtp_num_hidden_layers: 1`), que permite decodificación especulativa con aceptación de borrador medida en 0,743 y un aumento medido de 38,50 a 64,36 tok/s (1,67x) en ROCm con n-max 3. El formato ROCmFP4 usa un bit de escala por grupo de 32 pesos (4,25 bits/peso) o dos escalas por grupo (4,5 bits/peso), y todas las normas y escalas se mantienen en FP32. Las capas de salida de la cabeza se almacenan en Q6_K para preservar calidad. Se incluye un proyector de visión en BF16 (0,92 GB).

## Capacidades
- Generación de texto, código y razonamiento técnico con contexto muy largo (hasta 262.144 tokens).
- Capacidad multimodal de imagen-texto (pipeline image-text-to-text) mediante proyector mmproj incluido; validación de visión marcada como "pass" en las pruebas del autor.
- Soporte de tool calling / function calling, con 7/8 llamadas requeridas y 7/8 automáticas según las mediciones.
- Decodificación especulativa con cabeza MTP injertada (acceptance 0,743).
- Modo "thinking" opcional por petición vía `chat_template_kwargs.enable_thinking` (etiquetas think).
- Reutilización de caché de prompt: en la segunda vuelta se cachearon 6.961 de 6.986 tokens, si bien requiere el parche del servidor incluido en `recipe/patches/`.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente de codificación local en portátiles o mini-PCs con AMD Strix Halo: la ventana de 262.144 tokens permite cargar repositorios completos o ficheros largos en una sola sesión sin truncar, y el formato ROCmFP4 reduce la huella a 5,2-5,72 GB.
- Generación de código en producción con tool calling: el modelo ejecuta herramientas (medido 7/8 aciertos en llamadas requeridas) y puede insertarse en pipelines donde el agente invoque compiladores, linters o APIs internas.
- Análisis de capturas de pantalla y diagramas técnicos: gracias al proyector de visión mmproj, puede interpretar UML, capturas de errores o diagramas de arquitectura y convertirlos en código o descripción.
- Revisión de código asistida (code review): con un contexto de 262k tokens se pueden cargar múltiples ficheros y el historial de un parche completo para señalar bugs o riesgos.
- Despliegue de bajo coste para equipos sin GPUs NVIDIA: ROCmFP4 y Super Roc permiten servir un modelo de 9B en hardware AMD integrado a 58-99 tok/s de generación, suficiente para uso interactivo monousuario.
- Agentes multi-paso con decodificación especulativa: la cabeza MTP acelera iteraciones cortas de razonamiento-código-herramienta, típicas de bucles agénticos, donde el coste por paso domina.
- Demostraciones offline en Strix Halo con Lemonade: el flujo documentado permite `lemonade pull OxCoder-9B` y conversación interactiva con contexto de 131k tokens en un solo equipo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica mediciones propias de throughput en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una petición a la vez):

| Metrica | Valor |
|---|---|
| Prompt tok/s (p1k) | 1.844,0 |
| Prompt tok/s (p8k) | 1.951,3 |
| Generacion tok/s (p1k) | 58,68 |
| Generacion tok/s (p8k) | 99,51 |
| Generacion de codigo tok/s | 94,0 (media de 2 prompts) |
| Decodificacion especulativa MTP a n-max 3 | 64,36 tok/s vs 38,50 sin MTP (1,67x), acceptance 0,743 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt (turno 2) | 6.961 / 6.986 tokens |
| Contexto cargado en pruebas | 131.072 tokens |
| Vision | pass |
| Tiempo de carga | 2 s |

## Requisitos de hardware
- Los ficheros ocupan 5,2 GB (FAST), 5,39 GB (STRIX_LEAN) y 5,72 GB (COHERENT), más 0,92 GB del proyector BF16 y el resto del repositorio (17,3 GB totales).
- VRAM estimada para inferencia: en torno a 6-8 GB considerando pesos, proyector, caché de KV y buffers; el autor carga 131.072 tokens de contexto sin problema en una Ryzen AI Max+ 395 con 128 GB.
- Objetivo principal: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151). Hay build de previsualización para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas todavía.
- Cabe en GPUs de consumo y portátiles basados en APUs AMD; en GPUs NVIDIA no aplica porque ROCmFP4 es un formato específico de AMD (se podrían usar otras cuantizaciones del modelo base, no estos ficheros).
- Despliegue: Super Roc (motor del autor), llama.cpp mediante el parche incluido, Lemonade con el binario ROCm de Super Roc; TGI, vLLM y Ollama no están documentados como compatibles con estos ficheros.
- Latencia y throughput: según las mediciones propias recogidas arriba; sin datos para chips distintos de Strix Halo.
- Requisito importante: la caché de prompt con MTP necesita el parche del servidor de `recipe/patches/`; sin él la caché no se reutiliza con la cabeza cargada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OxCoder-9B-MTP-ROCmFP4-GGUF | 9,4B | 262.144 | GGUF ROCmFP4 mixto, con cabeza MTP injertada y visión | Apache-2.0 | Optimizado para AMD Strix Halo; speeds medidos 58-99 tok/s |
| OrionLLM/OxCoder-9B (base) | 9,4B | 262.144 | BF16 (modelo original) | Apache-2.0 | Referencia sin cuantizar; sin head MTP ni optimizaciones ROCm |
| kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF | 9,4B | 262.144 | GGUF ROCmFP4 con build imatrix | Apache-2.0 | Misma familia, cuantización basada en matriz de importancia |
| Otras cuantizaciones GGUF Q4_K_M de modelos 9B (p. ej., Qwen) | 7-9B | Variable | GGUF estándar | Apache-2.0 / otras | No específicas de ROCmFP4 ni con MTP injertado; comparativa directa no disponible |

## Limitaciones y advertencias
- Los pesos están cuantizados a ~4,5 bits con formato ROCmFP4; se espera alguna pérdida de calidad frente al BF16 original, aunque no se han publicado evaluaciones de benchmarks que la cuantifiquen.
- El formato ROCmFP4 no es reconocido por Hugging Face; las etiquetas de la plataforma pueden mostrar un tamaño o número de parámetros distinto al real del archivo.
- La decodificación especulativa con MTP requiere además el parche de servidor de `recipe/patches/` para que la caché de prompt funcione; sin él puede fallar la reutilización sin aviso evidente.
- Los ficheros están optimizados para GPUs AMD (gfx1151); el rendimiento en otras GPUs AMD está en "preview" y sin cifras publicadas, y no hay soporte documentado en NVIDIA.
- Si la GPU tiene menos memoria que el modelo, llama.cpp puede dejar capas en memoria de sistema, con la consiguiente caída de velocidad.
- Sesgos conocidos: no disponibles (no hay documentación al respecto en la información proporcionada).
- Riesgo de alucinación: no documentado específicamente; es un riesgo habitual en modelos de 9B, especialmente en contextos largos si la evidencia es débil.
- Idiomas soportados: no declarados; la información no permite confirmar cobertura multilingüe más allá del inglés/código.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene revisar los términos del modelo base OrionLLM/OxCoder-9B y la procedencia del injerto MTP.
- El uso con "thinking" aumenta tokens generados y latencia; en el ejemplo de despliegue se activa `--think off` por defecto.
- El modelo se probó con una sola petición concurrente (`--parallel 1`); no hay datos sobre throughput con batching o concurrencia moderada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Variante imatrix: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de hardware: https://github.com/kingjones30/superroc/issues/4
- Integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
