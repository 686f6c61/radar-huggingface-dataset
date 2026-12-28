# ggufvault/GameScaling-2B-S3-GGUF

## Resumen

GameScaling-2B-S3-GGUF es la versión cuantizada en formato GGUF del modelo multimodal THUSI-Lab/GameScaling-2B-S3, un modelo de visión-lenguaje de 2,72 mil millones de parámetros orientado a agentes de videojuego y agentes encarnados (embodied agents). El autor de la cuantización es ggufvault, que ofrece conversiones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la línea Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con soporte de entrada de imagen y texto (pipeline image-text-to-text) y una plantilla de chat ChatML compatible con modo de razonamiento y tool calling. Su especialización declarada es el control mediante teclado y ratón en entornos de juego, lo que lo hace relevante para investigación en agentes encarnados que necesitan percibir la pantalla y emitir acciones de bajo nivel con un presupuesto de parámetros reducido apto para GPU de consumo.

La cuantización reduce el repositorio a 6,6 GB en total (suma de todas las variantes) y permite ejecutar el modelo en hardware doméstico, algo crítico para experimentación en agentes de juego con bucles de inferencia rápidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal visión-lenguaje) |
| Parámetros totales | 2,72 B (2.390.384.448 en metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iQuant ilegales o adicionales (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado ggufvault/GameScaling-2B-S3-i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un diseño multimodal que combina un codificador visual con un modelo de lenguaje de 2,72 B de parámetros. La model card declara que el modelo base THUSI-Lab/GameScaling-2B-S3 se ha sometido a continued pretraining (entrenamiento continuado) sobre datos orientados a juego y agentes encarnados, con capacidades de control teclado-ratón y percepción de imagen, además de integrar soporte de tool calling y modo de razonamiento mediante plantilla ChatML adaptada. La plantilla Jinja2 incrustada elimina la inyección de etiquetas think en turnos de asistente presentes en la plantilla original de Qwen3.5, para permitir concatenaciones por turnos sin romper el formato, y gestiona marcadores de imagen (`<|vision_start|><|image_pad|><|vision_end|>`) y vídeo (`<|video_pad|>`).

En cuanto a entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset de pretraining ni si se aplicaron fases de RLHF o DPO; sí se documenta una fase de entrenamiento continuado (CPT) marcada en la plantilla como "ICLR27-GameScaling CPT". La cuantización propia se realizó con llama.cpp sobre un corpus de calibración bartowski_v6 (mezcla de chat multi-turno, tool calling, CoT matemático con gsm8k y código con Python Code Instructions 18k Alpaca). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Comprensión de imagen (entrada image-text-to-text) mediante fichero mmproj.
- Comprensión de vídeo a nivel de plantilla (marcador `video_pad`), aunque no se documentan capacidades cuantitativas concretas.
- Soporte de tool calling / function calling mediante bloque `<tool_call>` con JSON.
- Capacidad declarada de agente de juego con control de teclado y ratón (game-agent, embodied-agent).
- Modo de razonamiento compatible con plantilla "thinking-ready", con etiquetas think eliminadas de la inyección automática del turno de asistente.
- Multimodalidad conversacional con múltiples imágenes por mensaje, sujeto a que el mensaje de sistema no las contenga (restricción impuesta por la plantilla).

## Casos de uso

- Agentes de videojuego en investigación: el modelo puede recibir capturas de pantalla como entrada y emitir secuencias de acciones de teclado y ratón, lo que permite construir políticas de agente en entornos como OmniGameArena sin requerir una GPU de datacenter.
- Prototipado en local de agentes encarnados: al ejecutarse en formato GGUF con llama.cpp u Ollama, un investigador puede iterar bucles perception-action sobre hardware de consumo, reduciendo el coste del ciclo de experimentación.
- Generación de código asistida: la plantilla incluye formato de tool calling y la calibración cubre instrucciones de código, por lo que es usable para autocompletar y explicar fragmentos en pipelines de desarrollo en local.
- Análisis automático de partidas o demostraciones: el modelo puede procesar frames o vídeo (según el soporte de marcadores) y describir situaciones de juego en inglés, útil en herramientas de anotación de datasets.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q4_K_M, Q5_K_M, Q6_K y Q8_0, lo que permite al desarrollador medir el trade-off calidad/latencia de su caso de uso multimodal concreto.
- Atalaya de chat multimodal en inglés para demostraciones: el modelo se integra con Open WebUI, LM Studio y Jan, lo que facilita probar flujos de conversación con imagen sin escribir código de servidor.
- Educación e investigación sobre agentes multimodal-small: sirve como referencia para estudiar cómo se comporta un VLM de 2,7 B con entrenamiento específico de dominio frente a modelos generalistas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente remite a cifras de referencia pre-cuantización del modelo base THUSI-Lab/GameScaling-2B-S3, sin tabla numérica explícita.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el fichero mmproj): Q4_K_M aproximadamente 1,8-2,2 GB de pesos, Q5_K_M aproximadamente 2-2,5 GB, Q6_K aproximadamente 2,5-3 GB, Q8_0 aproximadamente 3-3,5 GB; hay que sumar el coste del activador visual mmproj y del contexto KV.
- GPU recomendadas para servicio continuo: A100, H100 y RTX 4090 aportan holgura para batching y contextos largos.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080, e incluso en GPUs con 6-8 GB (RTX 3060, RTX 4060 Ti) con cuantizaciones Q4_K_M y contextos moderados.
- CPU y Apple Silicon: ejecutable en llama.cpp y, con Q4_K_M, en Mac con chip Apple M-series unificados de 16 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. No se menciona soporte oficial de vLLM ni TGI para GGUF multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GameScaling-2B-S3-GGUF | 2,72 B | no disponible | Apache 2.0 | GGUF en este repo, safetensors en modelo base | VLM especializado en agentes de juego, control teclado-ratón |
| THUSI-Lab/GameScaling-2B-S3 | 2,72 B | no disponible | Apache 2.0 | Hugging Face | Versión original sin cuantizar; requerimiento de VRAM mayor |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | no disponible en esta ficha | Hugging Face | Línea ancestral declarada; modelo generalista, sin entrenamiento específico de juego |

## Limitaciones y advertencias

- El modelo soporta únicamente inglés según la model card; las respuestas en castellano no están garantizadas en calidad.
- No se han publicado benchmarks numéricos en el repositorio; el rendimiento real en tareas generales es desconocido.
- La plantilla Jinja2 original de Qwen3.5 inyectaba etiquetas think en cada turno de asistente; la plantilla adaptada elimina esa inyección, lo que puede modificar el comportamiento en modo razonamiento y afectar a la reproducción exacta con el modelo base.
- Para usar las capacidades de visión es imprescindible cargar el fichero mmproj; correr solo el GGUF de texto desactiva la percepción.
- Es un modelo ampliamente especializado en interacción videojuego/embodied agents; su rendimiento fuera de ese dominio (chat general, matemáticas avanzadas, recuperación factual) puede ser inferior a modelos generalistas equivalentes en tamaño.
- La licencia Apache 2.0 permite uso comercial, pero solo el modelo; conviene verificar la licencia del modelo base THUSI-Lab/GameScaling-2B-S3 y de la línea Qwen antes de explotación productiva.
- La cuantización introduce pérdida de precisión frente a los pesos originales; para tareas sensibles se recomienda evaluar Q6_K u Q8_0 antes de optar por Q4_K_M.
- Riesgo conocido de alucinación inherente a los VLM de tamaño reducido: no debe tratarse la salida como verificación fiable de contenido visual sin supervisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Línea ancestral Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio GameScaling (THUSI-Lab): https://github.com/THUSI-Lab/GameScaling
- Demostración OmniGameArena: https://raw.githubusercontent.com/THUSI-Lab/GameScaling/d7b8c8299dc6af0af53ea51f525173f1c8265734/assets/demos/omnigamearena-monster-shoot.webp
