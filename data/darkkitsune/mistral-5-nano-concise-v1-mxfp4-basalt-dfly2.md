# DarkKitsune/Mistral-5-Nano-Concise-V1-MXFP4-Basalt-DFly2

## Resumen

Mistral-5-Nano-Concise-V1-MXFP4-Basalt-DFly2 es un empaquetado cuantizado en un único archivo `.basalt` del modelo detectivevoke/Mistral-5-Nano-Concise V1, un finetune post-entrenamiento de Mistral 5 Nano Preview (también conocido como NemoChonk-Nano-95B-A7B-Preview) orientado a reducir los tokens de salida evitando el "overthinking". El autor del empaquetado es DarkKitsune, y el modelo base original proviene de investigator/community builds sobre la arquitectura Mistral 5 Nano.

El paquete incorpora en un mismo archivo el modelo objetivo, el bloque MTP (Multi-Token Prediction) original, el bloque drafter DFly2 de sharar-project (decodificación especulativa con atención dispersa) y la torre de visión Pixtral de 30 capas. Está cuantizado nativamente a MXFP4 en los expertos MoE (28 capas + capa MTP, 29 × 512 expertos) y a MXFP8 en el tronco BF16 (redondeo único desde Concise). Su relevancia radica en que ofrece contexto de 1.048.576 tokens (1M) en un entorno de inferencia con memoria host offload, además de decodificación especulativa más rápida que MTP y resistente a la degradación tras decenas de miles de tokens, lo que lo hace interesante para cargas de trabajo de contexto largo y agentes.

El modelo es multimodal (image-text-to-text), soporta razonamiento en modo "thinking" (etiquetas think), tool calling y agentes multi-paso, y está orientado principalmente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE + capa MTP) con torre de visión Pixtral (30 capas BF16), atención dispersa SDSA y drafter DFly2 |
| Parametros totales | 95B (según nombre del modelo base NemoChonk-Nano-95B-A7B-DFly2) |
| Parametros activos | 7B (según nombre del modelo base A7B) |
| Longitud de contexto | 1.048.576 tokens (configurado en `max-context`) |
| Tipos de cuantizacion | MXFP4 nativo en expertos MoE (46,219 GiB), MXFP8 en tronco (8,899 GiB), MXFP8 en proyecciones DFly2 + F32 en normas, BF16 en vision y normas; KV en FP8 |
| Idiomas soportados | en (inglés) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (archivo LICENSE.md de 3.010 B) |
| Formato de pesos | `.basalt` (9 secciones: target + MTP + DFly2 + vision), 55,65 GiB (59.755.189.392 B); tronco derivado de gguf |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 28 capas de mezcla de expertos y una capa MTP adicional, cada una con 512 expertos. El tronco de Concise (BF16) fue redondeado en una sola pasada a MXFP8, mientras que los expertos se almacenan nativamente en MXFP4 sin pérdida (bit-exact). La torre de visión es Pixtral de 30 capas en BF16 y el tokenizador es Tekken v15. El bloque MTP original (release 1-layer, profundidad 3) utiliza la cabeza `output` restringida por el vocabulario de drafting de Basalt (`data/draft-vocab/mistral5-mtp.txt`).

El bloque DFly2 añade 4 capas NoPE MQA (16 cabezas de query, 1 de KV, hidden 3072, FFN 9216) con fusión slot0, corrección de estado oculto, selección dispersa sobre las capas objetivo `[22, 27, 32, 36]`, mask id 999 y top-k 2048. Comparte el embedding del objetivo (byte-idéntico) y las cachés KV dispersas. El modelo base Concise recibió post-entrenamiento con DPO y una estrategia de "concise" que reduce los tokens de razonamiento. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

La decodificación especulativa DFly2 usa atención dispersa para redactar más tokens por bloque y resiste la ralentización que MTP y DFlash2 experimentan tras decenas o cientos de miles de tokens. La verificación de borradores garantiza que la salida no cambie respecto al modelo objetivo.

## Capacidades

- Generación de texto en inglés con modo de razonamiento ("thinking") y comportamiento "concise" para reducir tokens de salida.
- Razonamiento multi-paso y uso de tool calling / function calling.
- Soporte de agentes y cadenas multi-paso con contexto de hasta 1M tokens.
- Capacidades multimodales image-text-to-text mediante torre de visión Pixtral.
- Decodificación especulativa con MTP y DFly2 (hasta 8 tokens por bloque con `spec: 8`).
- Contexto largo (1.048.576 tokens) con KV en host RAM opcional (`kv-resident: "host"`).
- Multilingüe limitado: la tarjeta declara únicamente inglés (`language: en`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens y su modo concise, que evita respuestas excesivamente verbosas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para explicar diffs, generar tests o revisar cambios en repositorios completos dentro del contexto.
- Agentes autónomos con memoria extensa: la ventana de 1M tokens y el soporte de razonamiento multi-paso permiten mantener estado de tareas largas y usar herramientas externas de forma iterativa.
- Análisis de imágenes y documentos: la torre Pixtral permite procesar capturas, diagramas o páginas escaneadas acompañadas de instrucciones textuales.
- Asistencia de razonamiento con control de coste: el comportamiento concise con DPO reduce tokens de salida manteniendo razonamiento, útil en escenarios de alto volumen donde el coste por token importa.
- Despliegue en hardware limitado con contexto largo: con `kv-resident: "host"` y expertos MXFP4, el modelo puede atender el contexto completo de 1M tokens en una GPU de 12 GB sin expulsión de expertos durante la sesión.
- Investigación en decodificación especulativa: el paquete incluye MTP y DFly2 comparables en el mismo archivo, útil para medir latencia y resistencia a la degradación en generaciones muy largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.basalt` ocupa 55,65 GiB; con cuantización MXFP4 en expertos y KV en FP8 con `kv-resident: "host"` (KV en RAM host fijada), la tarjeta de 12 GB puede albergar el contexto completo de 1.048.576 tokens sin expulsión de expertos.
- GPU recomendadas: la documentación del paquete incluye una compilación con `CMAKE_CUDA_ARCHITECTURES=89` (Ada / RTX 40). No se detallan otras GPU concretas en la información disponible.
- Cabida en GPU consumer: sí, según la tarjeta se indica que el contexto completo cabe en una GPU de 12 GB con KV en host; sin `kv-resident: "host"` es necesario reducir `max-context` o aumentar `vram-reserve-mib`.
- Opciones de despliegue: Basalt y Basalt-Ada v0.12.0+ (MTP funciona sin parche; DFly2 requiere parche sobre el árbol fuente Basalt-Ada en commit `b418586e5` y compilación con CMake/Ninja/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La tarjeta afirma que DFly2 redacta más tokens que MTP y de forma más rápida, pero sin cifras publicadas.
- Ejecución: una sesión, una tarjeta. La cabeza de confianza de DFly2 y la corrección paralela K×K no están portadas todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Concise-V1-MXFP4-Basalt-DFly2 | 95B totales / 7B activos | 1.048.576 | MXFP4 expertos, MXFP8 tronco, KV FP8 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (0 descargas) |
| detectivevoke/Mistral-5-Nano-Concise | no disponible | no disponible | BF16 (base para este paquete) | no disponible | Hugging Face |
| sharar-project/NemoChonk-Nano-95B-A7B-DFly2 | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |
| Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Previsualización |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modo "concise" reduce tokens de salida, lo que puede comprimir el razonamiento intermedio.
- Limitaciones de idioma: la tarjeta declara únicamente inglés (`language: en`); no se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: la licencia es la Mistral 5 Ecosystem Open-Weight License; es necesario revisar los términos antes de uso comercial.
- DFly2 requiere parchear el árbol fuente de Basalt-Ada en el commit `b418586e5` y compilar manualmente; los binarios precompilados no pueden parchearse solos.
- Stock Basalt v0.12.0 no acepta `drafter: "dfly2"`; para MTP usar `spec: 4` y no definir `drafter`. Para DFly2 es obligatorio copiar `data/flags.toml` parcheado o el servidor rechaza la configuración.
- Limitación de ejecución: una sesión por tarjeta.
- La cabeza de confianza de DFly2 y la corrección paralela K×K no están portadas; se usa la probabilidad de la cabeza de drafting como política.
- Los borradores siempre se verifican, por lo que la salida no se ve alterada por DFly2, pero el rendimiento de la decodificación especulativa puede variar según implementación.
- El repositorio tiene 0 descargas y 0 likes; validación comunitaria inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/DarkKitsune/Mistral-5-Nano-Concise-V1-MXFP4-Basalt-DFly2
- Modelo base: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo base DFly2: https://huggingface.co/sharar-project/NemoChonk-Nano-95B-A7B-DFly2
- Repositorio Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada (commit `b418586e5`, v0.12.0)
- Repositorio Basalt upstream: https://github.com/jesdga95/basalt
