# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF es la version cuantizada en formato GGUF de un modelo multimodal de 4,66 B de parametros derivado de la familia Qwen3.5 (arquitectura `Qwen3_5ForConditionalGeneration`). El modelo original, publicado por xtools-at, se construye mediante fusion SLERP 2xMerge de varios modelos ajustados (Claude Opus, DeepSeek y variantes "heretic" sin censura) sobre una base Qwen3.5-4B, e incorpora datos de trazas de razonamiento y de agentes (Claude-opus-4.6/4.7 TraceInversion y hermes-agent-reasoning-traces). Esta ficha corresponde a la conversion GGUF realizada por ggufvault con cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M).

El modelo resuelve el despliegue local de un modelo multimodal (image-text-to-text) con capacidades de razonamiento, codigo y uso de herramientas en GPUs de consumo, gracias a cuantizaciones de 4 a 6 bits compatibles con llama.cpp, Ollama, LM Studio y Jan. Su relevancia actual radica en que combina una ventana de contexto propia de Qwen3.5 con un ajuste orientado a agentes y trazas de razonamiento, todo bajo licencia Apache 2.0 y con soporte declarado para cinco idiomas (en, zh, es, ru, ja).

El repositorio ocupa 10,4 GB e incluye tambien el proyector multimodal (`mmproj`) necesario para el pipeline image-text-to-text. La model card indica 4,66 B de parametros, mientras que los metadatos del Hub reportan 4.326.350.848 parametros de pesos completos; se recogen ambos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4,66 B (model card) / 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M...) en repositorio separado |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo image-text-to-text con proyector visual (`mmproj`) para entrada de imagenes junto a texto. El modelo base se obtuvo mediante fusion SLERP 2xMerge de varios modelos ajustados sobre Qwen3.5-4B, incluyendo variantes derivadas de Claude Opus, DeepSeek y ajustes "heretic" (orientados a reducir rechazos). La model card cita como datasets de ajuste `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`, lo que indica entrenamiento sobre trazas de razonamiento y de agentes. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion GGUF se realizo con llama.cpp mediante K-quants estaticos. La calibracion emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo base, con 7.991 caracteres y compatible con `--jinja`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de pensamiento (etiquetas think) segun la plantilla ChatML "Thinking-Ready".
- Capacidad multimodal image-text-to-text: acepta imagenes y texto como entrada mediante el proyector `mmproj`.
- Generacion de codigo, reforzada por el linaje `Qwopus3.5-4B-Coder` y por datos de instrucciones de codigo Python en la calibracion.
- Razonamiento matematico con cadena de pensamiento, entrenado sobre trazas de razonamiento y GSM8K.
- Soporte de tool calling / function calling, segun la calibracion y las trazas de agentes.
- Soporte de agentes y razonamiento multi-paso, derivado de `lambda/hermes-agent-reasoning-traces`.
- Capacidades multilingues en ingles, chino, espanol, ruso y japones.
- Ajuste "heretic" orientado a reducir rechazos en respuestas.

## Casos de uso

- Asistente local multimodal: el modelo puede responder preguntas sobre imagenes (capturas, diagramas, fotos) en un entorno sin conexion usando llama.cpp u Ollama con el `mmproj`, adecuado para privacidad de datos en escritorio.
- Generacion de codigo en produccion: al soportar tool calling y estar ajustado sobre instrucciones de codigo, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias con un modelo de 4 B ejecutable en GPU de consumo.
- Agentes autonomos de proposito general: las trazas de agentes de Hermes permiten encadenar llamadas a herramientas y razonamiento multi-paso en tareas como busqueda web, ejecucion de comandos o gestion de ficheros.
- Atencion al cliente automatizada: con soporte multilingue (en, zh, es, ru, ja) y chat multi-turno en formato ChatML, puede gestionar conversaciones de soporte en varios idiomas en un servidor modesto.
- Tutoria y resolucion de problemas matematicos: el ajuste sobre GSM8K y trazas de razonamiento lo hace util para explicar paso a paso ejercicios de matematica en entornos educativos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de facturas, formularios o graficos escaneados y resumirlos en texto.
- Prototipado rapido en LM Studio o Jan: las cuantizaciones Q4_K_M y Q5_K_M permiten probar el modelo en portatiles con GPU integrada o Apple Silicon sin infraestructura adicional.

## Benchmarks y rendimiento

La model card incluye cifras del modelo base (pre-cuantizacion) copiadas del repositorio de xtools-at. Solo se muestran las filas disponibles en la informacion proporcionada:

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (este modelo) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0.7567 | 0.7508 | 0.7778 | 0.7525 |
| ARC-Challenge (acc_norm) | 0.5350 | 0.5367 | 0.5478 | 0.5512 |
| GSM8K (exact_match) | 0.7756 | 0.7384 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks para las versiones cuantizadas GGUF ni para el resto de tareas (HumanEval, MMLU, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en Q8_0, 4,3 GB en Q6_K, 3,6 GB en Q5_K_M y 3,1 GB en Q4_K_M (estimacion a partir de 4,66 B de parametros; el repositorio completo ocupa 10,4 GB e incluye todas las cuantizaciones y el `mmproj`).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para mayor throughput; cualquier GPU con 6 GB o mas de VRAM es suficiente para Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o Q5_K_M, y en Apple Silicon con memoria unificada de 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio tambien es compatible con endpoints y con la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-C / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wukong-4B (este modelo, GGUF) | 4,66 B | no disponible | 0.5512 / no disponible | apache-2.0 | GGUF en Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4 B | no disponible | 0.5350 / 0.7756 | no disponible | Hugging Face |
| Jackrong/Qwopus3.5-4B-Coder | ~4 B | no disponible | 0.5367 / 0.7384 | no disponible | Hugging Face |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4 B | no disponible | 0.5478 / no disponible | no disponible | Hugging Face |

Los tres modelos comparables pertenecen a la misma familia Qwen3.5-4B y comparten tamano; este modelo destaca en ARC-Challenge (0.5512) y ofrece ademas capacidad multimodal y cuantizaciones GGUF listas para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el ajuste "heretic" reduce los rechazos de seguridad, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado sin filtros adicionales.
- Riesgo de alucinacion: inherente a un modelo de 4 B de parametros; conviene validar salidas en tareas factuales y de codigo en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no se documenta; el soporte multilingue se limita a en, zh, es, ru y ja, sin garantias de calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de ajuste pueden tener condiciones propias que conviene revisar antes de redistribuir.
- Caveats para produccion: las cifras de benchmarks corresponden al modelo base sin cuantizar, no a las versiones GGUF; la cuantizacion Q4_K_M puede degradar ligeramente el rendimiento en razonamiento y codigo. El pipeline multimodal requiere cargar el `mmproj` junto al GGUF, y no se han publicado mediciones de latencia ni de throughput.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Linaje upstream: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Variantes iQuant: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de trazas: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset de trazas: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset de agentes: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Modelos comparados: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B , https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder , https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
