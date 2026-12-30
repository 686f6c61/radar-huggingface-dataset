# anemll/anemll-agent-coreai

## Resumen

ANEMLL Agent Core AI es un "model bundle" publicado por ANEMLL LLC en Hugging Face: no es un modelo único, sino un paquete de cuatro rutas de inferencia locales empaquetadas en formato Apple Core AI para ejecutarse en el Apple Neural Engine (ANE) bajo macOS 27 o superior en Apple Silicon. El repositorio (6,5 GB) acompaña a la aplicación notarizada AnemllAgentHost 0.5.2, un instalador DMG de macOS que descarga y verifica por SHA-256 cada componente desde el propio repositorio mediante un asistente de configuración integrado.

Las cuatro funciones que cubre el paquete son: transcripción de voz en inglés con Whisper small.en (485 MB, MIT), recuperación semántica de controles y aplicaciones con EmbeddingGemma 2 (564 MB, Apache 2.0), visual grounding y planificación offline con Gemma 4 E2B IT rebautizado como ForgeE2B (2,79 GB, Apache 2.0) y ranking jerárquico de controles UI con Jeff macOS v4 (1,53 GB, Apache 2.0), entrenado parcialmente con el dataset público Screen2AX-Tree de MacPaw Research.

Su relevancia radica en que ofrece un stack completo de "computer use" y agentes de escritorio 100 % local, sin llamadas a la nube, sobre hardware consumer de Apple. Es un paquete de distribución y despliegue (pesos convertidos, tokenizers, tablas de búsqueda y encoder de visión) más que una investigación de entrenamiento propia, con licencias por componente que combinan Apache 2.0 y MIT, y términos adicionales de Gemma Terms of Use en alguno de sus componentes upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de modelos heterogéneo: encoder-decoder (Whisper small.en para ASR), red de embeddings de texto (EmbeddingGemma 2), LLM multimodal con encoder de visión y decoder tipo drafter (Gemma 4 E2B IT / ForgeE2B) y clasificador de controles UI de 255 clases (Jeff macOS v4). Formato de ejecución: Core AI sobre Apple Neural Engine |
| Parametros totales | No disponible de forma agregada. Componentes: Whisper small.en (~244 M parámetros), EmbeddingGemma 2 (tamaño S320, tamaño exacto no disponible), Gemma 4 E2B IT (etiqueta E2B, parámetros exactos no disponibles), Jeff macOS v4 (basado en Qwen3.5-0.8B y Jeff v1.3, ~0,8 B) |
| Parametros activos | No disponible (no se indica que los componentes sean MoE) |
| Longitud de contexto | No disponible (el componente ForgeE2B se describe como "Forge 4K Tree8", sin ventana de contexto documentada) |
| Tipos de cuantizacion | Core AI con chunks FP16 en el componente Jeff (seis chunks FP16) y artefactos específicos para ANE; cuantizaciones generales (GGUF, GPTQ, AWQ) no disponibles |
| Idiomas soportados | Inglés (etiqueta `language: en` en el repositorio) |
| Licencia | `component-specific-apache-2.0-and-mit` (licencia por componente: Whisper MIT, EmbeddingGemma Apache 2.0 / Gemma Terms of Use, ForgeE2B Apache 2.0, Jeff Apache 2.0); detalles en ACKNOWLEDGMENTS.md y NOTICE |
| Formato de pesos | Core AI (Apple), más manifiesto `models.json`, instalador DMG notarizado y `latest.json` |

## Arquitectura y entrenamiento

El paquete no documenta un entrenamiento propio a nivel de repositorio: es una conversión y empaquetado de modelos upstream para Core AI sobre Apple Neural Engine. Los componentes citados son los siguientes: Whisper small.en de OpenAI (encoder, decoder con prefill de hints por lotes, filtros mel y vocabulario, MIT); EmbeddingGemma 2 de Google DeepMind (grafo de texto S320, matriz de embeddings y tokenizer SentencePiece); Gemma 4 E2B IT de Google DeepMind (decoder Forge 4K Tree8, drafter, tablas de búsqueda, tokenizer y encoder de visión nativo); y Jeff macOS v4, construido sobre Qwen3.5-0.8B de Alibaba Cloud y Jeff v1.3 de mstrasser, con seis chunks FP16, una cabeza de lectura de 255 vías, tokenizer, configuración y embeddings de entrada.

El componente Jeff macOS v4 se entrenó, según la model card, con el dataset público Screen2AX-Tree de MacPaw Research, que contiene árboles de accesibilidad de macOS. No se publican cifras de tokens de entrenamiento, composición detallada de datos, uso de RLHF ni DPO, ni innovaciones de decodificación especulativa más allá de la mención a un "drafter" en el componente ForgeE2B. Tampoco se detalla el esquema de cuantización o las transformaciones aplicadas al convertir a Core AI.

Para consultar las rutas de inferencia concretas, la APP host AnemllAgentHost 0.5.2 (firmada con Developer ID Application: Anemll LLC y notarizada por Apple) incluye el servidor de planificación local ANEMLL Forge y la descarga automática verificada por SHA-256 de cada paquete.

## Capacidades

- Transcripción de voz en inglés (ASR) local con Whisper small.en, con decoder y prefill de hints por lotes.
- Embeddings de texto para búsqueda semántica y recuperación de controles y aplicaciones mediante EmbeddingGemma 2.
- Visual grounding y planificación offline mediante ForgeE2B (Gemma 4 E2B IT con encoder de visión nativo).
- Clasificación jerárquica de controles de interfaz UI: cabeza de lectura de 255 vías en Jeff macOS v4.
- Soporte de "computer use": el conjunto está orientado a un agente de escritorio en macOS que interpreta pantalla y árbol de accesibilidad y propone acciones sobre la UI.
- Ejecución local sobre Apple Neural Engine, sin nube, para los cuatro componentes.
- Tool calling / function calling formal: no documentado.
- Modo de razonamiento (thinking): no documentado.
- Multilingüe: no; el repositorio declara solo inglés.
- Emisión de audio, TTS o capacidades de vídeo: no documentadas (solo ASR, no síntesis de voz).

## Casos de uso

- Dictado y transcripción de voz local en macOS: integrar el paquete WhisperSmallEN en una app de escritorio para transcribir reuniones o notas de voz sin enviar audio a servidores. Adecuado por su empaquetado ANE (485 MB) y su decodificación con hints por lotes, que reduce la latencia en sesiones cortas sobre Apple Silicon.
- Búsqueda semántica de comandos y aplicaciones: indexar las acciones disponibles y los controles de la interfaz como representaciones vectoriales con EmbeddingGemma 2 (564 MB) para que un buscador de comandos (tipo "paleta de comandos") recupere la acción más relevante por similitud semántica en lugar de coincidencia exacta de cadenas.
- Automatización de escritorio / computer use: usar ForgeE2B (2,79 GB) con su encoder de visión y el árbol de accesibilidad Screen2AX-Tree para identificar sobre la pantalla qué elemento clicar o qué campo rellenar en un flujo de trabajo repetitivo en macOS. La planificación se hace localmente con ANEMLL Forge.
- Ordenación rápida de controles UI en entornos con muchos elementos: usar Jeff macOS v4 (1,53 GB) como clasificador jerárquico de 255 clases para priorizar los controles candidatos antes de consultar al modelo grande; reduce el coste de grounding en interfaces densas.
- Asistente de accesibilidad para usuarios con dificultades motoras: un agente local que, a partir de una orden de voz transcrita por Whisper, localiza el control en pantalla por grounding visual y por el clasificador de UI, y propone la acción. El funcionamiento completamente offline es relevante por privacidad.
- Prototipado de flujos de agentes de escritorio en desarrollo: emplear el bundle y el servidor Forge para validar planificación y grounding locales en macOS antes de decidir si se escala a modelos más grandes, con descarga verificada por SHA-256 de cada paquete desde el manifiesto `models.json`.
- Investigación en interfaces de accesibilidad: usar el pipeline de árbol de accesibilidad + clasificador de 255 clases como base reproducible sobre Screen2AX-Tree, para experimentar con modelos de interacción UI en entornos macOS sin depender de APIs cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con macOS 27 o superior (requisito del instalador AnemllAgentHost 0.5.2). No hay ejecución documentada en x86, Linux ni GPU NVIDIA.
- Acelerador: Apple Neural Engine (ANE); el paquete se distribuye en formato Core AI, no en GGUF ni safetensors ejecutables fuera de macOS. No se documenta uso de CPU o GPU como alternativa.
- Peso en disco / memoria para los cuatro paquetes: 485 MB (Whisper small.en) + 564 MB (EmbeddingGemma 2) + 2,79 GB (ForgeE2B) + 1,53 GB (Jeff macOS v4). El repositorio completo ocupa 6,5 GB. La memoria unificada de un Mac con Apple Silicon debe alojar el paquete activo; no se facilita la memoria pico por paquete.
- Cabida en hardware consumer: sí, al estar orientado a Mac con Apple Silicon; no se especifica el mínimo de memoria unificada ni el chip exacto (M1/M2/M3/M4) que soporta cada componente (el requisito es macOS 27+).
- Opciones de despliegue: Core AI sobre ANE a través de la app AnemllAgentHost y su servidor de planificación local ANEMLL Forge. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / paquete | Componentes | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| ANEMLL Agent Core AI (este) | Whisper small.en + EmbeddingGemma 2 + Gemma 4 E2B IT (ForgeE2B) + Jeff macOS v4 | No disponible | Por componente: Apache 2.0 y MIT | Core AI / Apple Neural Engine, macOS 27+ |
| Whisper small.en (OpenAI) | Encoder-decoder ASR, ~244 M | No aplica como LLM | MIT | whisper.cpp, ggml, PyTorch, etc. |
| EmbeddingGemma 2 (Google DeepMind) | Modelo de embeddings de texto | No aplica | Apache 2.0 / Gemma Terms of Use | Varios (no documentado aquí) |
| Gemma 4 E2B IT (Google DeepMind) | LLM multimodal con encoder de visión | No documentado aquí | Apache 2.0 / Gemma Terms of Use | Varios (no documentado aquí) |

La comparación directa con un stack equivalente de "computer use" local sobre Mac no está disponible en la información proporcionada. Los modelos upstream individuales son comparables por componente, pero el valor diferencial del bundle es la conversión a Core AI y la integración ANE, que no tienen equivalente publicado en este repositorio.

## Limitaciones y advertencias

- Solo inglés: el repositorio declara `language: en`; ningún componente garantiza calidad multilingüe (en particular ASR y grounding).
- Requisito de plataforma estricto: macOS 27+ y Apple Silicon. No sirve para Linux, Windows ni GPUs NVIDIA/AMD.
- Licencia "other" por componente: aunque la etiqueta global es `component-specific-apache-2.0-and-mit`, hay términos de Gemma Terms of Use para componentes derivados de Gemma, además de las licencias Apache 2.0 y MIT. Es necesario revisar ACKNOWLEDGMENTS.md y NOTICE antes de redistribución o uso comercial.
- Riesgo de alucinación y de acción no deseada: el conjunto incluye un LLM (Gemma 4 E2B IT) y un agente de computer use; la model card advierte expresamente sobre "unintended desktop or application actions" y desaconseja asumir acciones sin revisión y autorización del usuario. En producción debe existir confirmación humana antes de ejecutar acciones sobre la UI.
- Componente de visión y grounding limitado por el propio bundle: no se documentan métricas de precisión en grounding ni en el clasificador de 255 clases; la evaluación empírica en las interfaces reales del usuario es imprescindible.
- Contexto no documentado: no se da longitud de contexto para ForgeE2B ni para el componente de planificación; la etiqueta "Forge 4K Tree8" sugiere un presupuesto limitado, pero no se puede confirmar.
- Integridad de las descargas: el asistente verifica SHA-256 de cada paquete; si se ejecuta manualmente, conviene reproducir esa verificación con `models.json`.
- Base de entrenamiento sesgada por plataforma y entorno: el componente Jeff macOS v4 usa el dataset público Screen2AX-Tree de MacPaw Research, orientado a macOS y a árboles de accesibilidad; la generalización a otras UIs, aplicaciones no accesibles o plataformas distintas no está garantizada.
- Garantías: la model card aplica un descargo "AS IS" completo por parte de ANEMLL LLC, sin garantía de exactitud, adecuación o ausencia de infracción.
- Estado de mantenimiento: versión 0.5.2 de la app, repositorio creado en diciembre de 2026 con 527 descargas y 1 like; comunidad y soporte muy incipientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anemll/anemll-agent-coreai
- Instalador DMG de AnemllAgentHost: https://huggingface.co/anemll/anemll-agent-coreai/resolve/main/releases/AnemllAgentHost-latest.dmg?download=true
- Manifiesto de modelos (`models.json`): https://huggingface.co/anemll/anemll-agent-coreai/blob/main/models.json
- Última release (`latest.json`): https://huggingface.co/anemll/anemll-agent-coreai/blob/main/releases/latest.json
- Licencias y créditos de componentes (ACKNOWLEDGMENTS.md): https://huggingface.co/anemll/anemll-agent-coreai/blob/main/ACKNOWLEDGMENTS.md
- Upstream Gemma 4 E2B IT: https://huggingface.co/google/gemma-4-E2B-it
- Upstream EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Upstream Whisper (OpenAI) y whisper.cpp: https://github.com/openai/whisper
- Upstream Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Upstream Jeff v1.3: https://huggingface.co/mstrasser/jeff-base
- Dataset Screen2AX-Tree (MacPaw Research): https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
