# mikelou/NemoChonk-Nano-95B-A7B-Preview-HiRound

## Resumen

NemoChonk-Nano-95B-A7B-Preview-HiRound es una cuantización especializada del modelo base Mistral 5 Nano (mistralai/NemoChonk-Nano-95B-A7B-Preview), un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos, orientado a inferencia local en Macs con Apple Silicon. El repositorio lo publica el usuario mikelou y empaqueta los pesos en un formato propietario denominado HiRound (hierarchical rounding), pensado para equipos con poca memoria unificada.

El problema que resuelve es concreto: ejecutar un MoE de 95B en máquinas con 8 a 17 GB disponibles para el modelo, dejando el resto en la SSD y cargando solo las partes relevantes de cada experto. Para ello requiere el programa `pes`, de código abierto, que no es compatible con llama.cpp, MLX ni Transformers. El pipeline declarado es image-text-to-text, por lo que el modelo base acepta entradas multimodales de imagen y texto.

Es relevante ahora porque demuestra una vía práctica de inferencia on-device de modelos de gran tamaño en hardware de consumo, con velocidades medias de 89,5 a 130,4 tokens por segundo en un MacBook Pro M5 Max manteniendo cerca del 90 % de coincidencia con el modelo original en el siguiente token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles internos no disponibles |
| Parámetros totales | 95.000 millones (según el autor) |
| Parámetros activos | 7.000 millones (según el nombre del modelo, A7B) |
| Longitud de contexto | no disponible (se miden prefills de hasta 128.000 tokens) |
| Tipos de cuantización | HiRound (hierarchical rounding) por experto en tres partes; bpw variables según presupuesto de memoria (2,25 / 3,25 / 4,25 bpw citados como referencia) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Formato propio compatible solo con `pes` (no GGUF ni safetensors estándar) |
| Tamaño del repositorio | 53,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.000 millones de parámetros con 7.000 millones activos, según la nomenclatura A7B del identificador. La model card no detalla la arquitectura interna (número de capas, dimensión, número de expertos ni mecanismo de enrutamiento), por lo que esos datos quedan como no disponibles.

La contribución de este repositorio es la cuantización HiRound: cada experto se almacena en tres partes y cada parte subdivide las escalas de la anterior en granularidades más finas. El método se apoya en SignRound (referencia EMNLP 2024). El runtime `pes` mantiene en memoria las partes más útiles, lee otras desde la SSD cuando compensa y descarta las de menor impacto. Además, usa el modelo draft DFlash2 para decodificación especulativa, de modo que las velocidades publicadas incluyen ese mecanismo.

## Capacidades

- Generación de texto y respuesta a preguntas en modo conversacional.
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarado en el repositorio; el detalle de capacidades visuales del base no está documentado).
- Razonamiento y generación de código: las pruebas de velocidad del autor incluyen dos preguntas sobre código.
- Procesamiento de contextos largos: se miden prefills de 1.000, 8.000, 32.000 y 128.000 tokens.
- Inferencia local on-device en macOS sobre Apple Silicon.
- Decodificación especulativa mediante el draft model DFlash2.
- Tool calling, agentes, modo thinking o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en portátil con memoria limitada: el modelo cabe en 8 a 17 GB reservados, permitiendo ejecutar un MoE de 95B en un MacBook con 24 GB o más sin depender de la nube.
- Resumen y análisis de documentos largos: con prefills de 128.000 tokens a unos 2.293 tokens por segundo con 8 GB, un documento largo se procesa en menos de un minuto antes de responder.
- Programación asistida en local: el autor evalúa preguntas de código y el modelo mantiene cerca del 90 % de coincidencia con el original en el siguiente token, suficiente para autocompletado y revisión de código offline.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text permite explorar tareas de imagen y texto en un entorno local antes de pasar a un servicio gestionado.
- Investigación en cuantización de MoE: el repositorio es un caso reproducible de HiRound y de gestión de expertos por niveles de memoria y SSD, útil para estudiar degradación de precisión frente a bpw.
- Flujos de privacidad estricta: todo el cómputo ocurre en la máquina del usuario, adecuado para datos que no pueden salir de la organización.
- Evaluación de decodificación especulativa: permite medir el equilibrio entre velocidad y fidelidad ajustando `--quality` (por ejemplo, 108,2 tokens por segundo con 88,1 % de coincidencia con `--quality 88` y 8 GB).

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K), pero sí mediciones de velocidad y fidelidad en un MacBook Pro M5 Max con 48 GB y macOS 26.5, limitando `pes` según el presupuesto:

| Memoria para el modelo | 8 GB | 10 GB | 11 GB | 17 GB |
|---|---|---|---|---|
| Tokens por segundo (media) | 89,5 | 106,5 | 113,2 | 130,4 |
| Mismo siguiente token que el original | 90,0 % | 90,2 % | 89,9 % | 90,3 % |
| Segundos para leer 1.000 tokens | 1,6 | 1,4 | 1,3 | 0,8 |
| GB realmente usados | 7,9 | 9,9 | 10,9 | 16,9 |

| Prefill (tokens/s) | 1.000 tokens | 8.000 | 32.000 | 128.000 |
|---|---|---|---|---|
| 8 GB | 641 | 2.646 | 2.371 | 2.293 |
| 10 GB | 700 | 2.569 | 2.269 | 2.286 |
| 11 GB | 757 | 2.599 | 2.367 | 2.310 |
| 17 GB | 1.319 | 2.715 | 2.398 | 2.383 |

Referencia de cuantización uniforme (por bpw): 81,5 % de coincidencia con 2,25 bpw, 88,2 % con 3,25 bpw y 96,4 % con 4,25 bpw. Las velocidades son medias de dos ejecuciones con diferencias de hasta el 9 %, sobre seis preguntas de texto y dos de código con respuestas de 256 tokens. En un Mac mini M4 con 8 GB para el modelo se obtuvieron de 18,5 a 20,2 tokens por segundo.

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- Solo Apple Silicon; Intel no está soportado.
- Memoria para el modelo: 8 a 17 GB configurable con `--ram`; un cuarto de la RAM queda siempre reservado para macOS.
- Compatibilidad declarada: M1, M2 y M3 con 16 GB o más (8 a 11 GB); M4 o posterior con 16 GB o más (8 a 11 GB, y 8 a 17 GB probado en M5 Max con 48 GB).
- Macs con 8 GB de RAM no soportados: Mistral necesita al menos 8 GB libres.
- Repositorio de 53,9 GB en disco; la SSD debe ser rápida (13 GB/s en el equipo de pruebas), ya que con SSD más lenta el rendimiento cae y más memoria ayuda más.
- Despliegue exclusivo con `pes` (GitHub: mikelou1/pes). No hay soporte para llama.cpp, MLX, Ollama, vLLM ni TGI.
- Latencia estimada: prefills de 8.000 tokens en unos 3 segundos y de 128.000 en unos 57 segundos con 8 GB; generación de 55 a 124 tokens por segundo por respuesta individual en ese mismo presupuesto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-HiRound | 95B totales / 7B activos | no disponible (prefill hasta 128k) | 89,5-130,4 tok/s en M5 Max; ~90 % de coincidencia con el original | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime `pes` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Cuantizaciones uniformes del mismo modelo (2,25 / 3,25 / 4,25 bpw) | 95B / 7B | no disponible | 81,5 / 88,2 / 96,4 % de coincidencia | no disponible | no disponible |
| Alternativas MoE on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión preview: el propio autor advierte de la presencia de errores.
- Los pesos solo funcionan con el programa `pes`; no hay conversión a GGUF, MLX ni compatibilidad con Transformers o llama.cpp.
- La fidelidad de la cuantización HiRound ronda el 90 % de coincidencia en el siguiente token con el presupuesto de memoria probado, lo que implica degradación respecto al modelo original; con 4,25 bpw uniforme se llega al 96,4 % a cambio de más memoria.
- El rendimiento depende críticamente de la velocidad de la SSD y de la RAM disponible; con almacenamiento lento el resultado empeora.
- Requiere al menos 8 GB libres para el modelo, lo que excluye Macs de 8 GB.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinación ni límites de contexto documentados.
- La licencia es la Mistral 5 Ecosystem Open Weight License: conviene revisar sus términos antes de cualquier uso comercial o redistribución.
- No se especifican los datos de entrenamiento ni los ajustes de alineación (RLHF/DPO) del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikelou/NemoChonk-Nano-95B-A7B-Preview-HiRound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `pes`: https://github.com/mikelou1/pes
- Paper de SignRound: https://aclanthology.org/2024.findings-emnlp.662/
