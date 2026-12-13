# lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB

## Resumen
Qwen4-35B-A3B-COTW-v2.5-MLX-24GB es una cuantizacion GPTQ de 3 bits del modelo multimodal Qwen/Qwen4-35B-A3B, empaquetada especificamente para ejecutarse en Macs con Apple Silicon de 24 GB de memoria unificada mediante la libreria MLX. El autor es lazzyfair (proyecto "The Code of the West"), que publica builds optimizados del modelo base de Alibaba/Qwen orientados a inferencia local en hardware de consumo. El modelo resuelve el problema de que el modelo original requiere 113,7 GB de memoria, algo inviable en un portatil; esta version carga en 14,15 GB de GPU RAM y mantiene vision, OCR, tool calling nativo y control de modo thinking.

La relevancia actual radica en que demuestra que un modelo MoE multimodal de 35.037.607.040 parametros totales (el autor cita 56,8B en su model card, discrepancia que se detalla mas abajo) puede correr en un MacBook de 24 GB con velocidades de 56-77 tok/s en streaming y 632 tok/s de prefill en frio sobre prompts de 12.5K tokens. Combina calibracion GPTQ sobre 1,05M de tokens disjuntos, decodificacion especulativa con la cabeza MTP K=3 de Qwen y una tabla de lookup de 10,88 GB que se lee directamente del SSD mediante `F_NOCACHE`.

La build v2 (B2-C6, publicada el 2026-12-10) mejora sobre la v1 en calidad recuperada frente a BF16 (47,2% combinado), velocidad en prompts largos (28% mas rapido) y mantiene las 4/4 pruebas de vision y OCR. Es un artefacto de nicho: solo funciona en macOS arm64 con Apple Silicon, no es compatible con Ollama, LM Studio ni `mlx_lm.server` estandar, y requiere el script `run.sh` incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con capas de vision y cabeza de decodificacion especulativa MTP |
| Parametros totales | 35.037.607.040 (segun safetensors); la model card cita 56,8B para el modelo base |
| Parametros activos | no disponible (MoE con 40 capas y 10.240 expertos calibrados; numero de expertos activos por token no especificado) |
| Longitud de contexto | no disponible (se han probado prompts de 12.5K tokens) |
| Tipos de cuantizacion | 3 bits GPTQ calibrado (B2-C6); existe revision v1-b1-hot64 alternativa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX, requiere macOS arm64) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas y 10.240 expertos en total, disenado para tareas image-text-to-text. Esta build no reentrena el modelo: aplica cuantizacion GPTQ de 3 bits calibrada sobre 1.048.576 tokens disjuntos sin solapamiento, manteniendo los controles internos de routing en precision completa y sin dividir los expertos MoE (zero-split). La calibracion cubre las 40 capas completas.

La innovacion tecnica principal es la combinacion de una tabla de lookup de 10,88 GB que se transmite desde el SSD con `F_NOCACHE` (evitando que macOS la cachee en RAM), capas de entrada con transformada FWHT, y la cabeza de borrador MTP K=3 actualizada de Qwen (`c93e56b`) para decodificacion especulativa. Esto reduce los lanzamientos de kernel por token de 210 a 105 al eliminar el splitting hot/cold de los kernels MoE. El resultado: 632 tok/s de prefill en frio a 12.5K tokens, 0,23 s en cache caliente, y el servidor duerme a 0,00 GB cuando esta idle, despertando en 5,31 s.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, con streaming a 56-77 tok/s a temperatura 0,7.
- Razonamiento con modo thinking controlable (etiquetas think), aunque el autor reporta un KL teacher-forced un 12,2% superior a la v1 en esta componente.
- Vision y OCR: las pruebas reportan 4/4 PASS con capacidades multimodales activadas.
- Tool calling / function calling nativo, integrable via API compatible con OpenAI.
- Generacion de codigo: perplexity en codigo de 2,779 frente a 2,788 del BF16 completo, con streaming a 76,8 tok/s en Python.
- Decodificacion especulativa integrada mediante cabeza MTP K=3.
- Servidor compatible con OpenAI en `http://127.0.0.1:8080/v1`, conectable a Open WebUI, Cursor, Cline y SDK de OpenAI.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso
- Asistente de codigo local en Mac: el modelo se integra en Cursor o Cline mediante el endpoint compatible con OpenAI y genera codigo Python a 76,8 tok/s, adecuado para autocompletado y refactorizacion sin enviar codigo a la nube.
- Procesamiento de documentos con OCR en local: la capacidad de vision y OCR 4/4 permite extraer texto de imagenes y PDFs escaneados en un portatil, sin depender de APIs externas, util para equipos con requisitos de privacidad.
- Agente con tool calling en flujos multi-paso: el soporte nativo de function calling y el modo thinking permiten construir agentes que encadenan llamadas a herramientas (busqueda, calculo, APIs internas) ejecutandose integramente en el dispositivo.
- Chat de atencion al cliente en ingles: el modelo mantiene conversaciones multi-turno con contexto de al menos 12.5K tokens, con prefill rapido en cache caliente (0,23 s) que reduce la latencia percibida en sesiones largas.
- Prototipado e investigacion de tecnicas de cuantizacion: el repo incluye informe de cuantizacion B2-C6, logs de verificacion y datasheet, lo que lo convierte en referencia para estudiar el impacto de GPTQ 3 bits sobre un MoE multimodal.
- Inferencia offline en entornos sin conectividad: al correr sobre MLX en un Mac de 24 GB con 25 GB de disco, sirve como backend de IA generativa en escenarios air-gapped o de campo.
- Evaluacion comparativa de builds: la posibilidad de cambiar a `--revision v1-b1-hot64` permite comparar dos estrategias de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento
Los datos disponibles son mediciones del autor recogidas en la model card (no benchmarks academicos estandar):

| Metrica | v2 (B2-C6) | v1 (B1_Hot64) | BF16 completo |
|---|---|---|---|
| Perplexity en codigo | 2,779 | no disponible | 2,788 |
| Brecha de prosa recuperada | 61,6% | no disponible | referencia |
| Brecha combinada recuperada | 47,2% | no disponible | referencia |
| KL teacher-forced en etiquetas think | 0,0665 | 0,0593 | no disponible |
| Trivia no vista | 24/24 | no disponible | no disponible |
| Prefill 12.5K en frio | 19,8 s (632 tok/s) | 25,4 s | no disponible |
| Prefill 12.5K en cache caliente | 0,23 s | no disponible | no disponible |
| Streaming codigo (temp 0,7) | 76,8 tok/s | no disponible | no disponible |
| Streaming prosa (temp 0,7) | 57,2 tok/s | no disponible | no disponible |
| Greedy | 73-93 tok/s | no disponible | no disponible |
| Vision y OCR | 4/4 PASS | no disponible | no disponible |
| Checks de verificacion | 22/22 PASS | no disponible | no disponible |
| RAM de carga GPU | 14,15 GB | no disponible | 113,7 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Mac con Apple Silicon (M1, M2, M3 o M4) y macOS arm64, con 24 GB o mas de memoria unificada.
- Espacio en disco: aproximadamente 25 GB (repo de 38,2 GB en Hugging Face, build en disco de 25,0 GB).
- VRAM estimada: 14,15 GB de GPU RAM en carga; 16,17 GB de pico en prompt frio de 12.5K tokens (1,00 GB por debajo del limite wired de macOS de 17,16 GB).
- Tabla de lookup de 10,88 GB transmitida desde SSD; el servidor consume 0,00 GB en idle y despierta en 5,31 s.
- No cabe en GPUs consumer NVIDIA ni en configuraciones sin memoria unificada de 24 GB; el formato MLX es exclusivo de Apple Silicon.
- Despliegue: exclusivamente mediante `./run.sh` del repo (compila lector `F_NOCACHE` con clang de Apple, crea un `.venv` fijado y levanta servidor OpenAI-compatible). No compatible con Ollama, LM Studio ni `mlx_lm.server` estandar.
- Latencia y throughput: primera ejecucion ~63 s, reinicio en caliente ~6,4 s; prefill 632 tok/s en frio y 0,23 s en cache caliente; streaming 56-77 tok/s a temp 0,7 y 73-93 tok/s greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-COTW-v2.5-MLX-24GB (este) | 35,0B totales (MoE) | no disponible (probado a 12.5K) | MLX 3 bits GPTQ, Apple Silicon 24 GB | Apache 2.0 | Hugging Face, 677 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B segun model card | no disponible | safetensors BF16, requiere 113,7 GB | Apache 2.0 | Hugging Face |
| Revision v1-b1-hot64 (mismo repo) | 35,0B totales (MoE) | no disponible | MLX 3 bits, Apple Silicon 24 GB | Apache 2.0 | Hugging Face, tag alternativo |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Exclusivo de macOS arm64 con Apple Silicon y 24 GB+ de memoria unificada; no funciona en Linux, Windows, GPUs NVIDIA ni en Ollama/LM Studio.
- El modo thinking presenta un KL teacher-forced un 12,2% superior a la v1 (0,0665 frente a 0,0593), lo que sugiere mayor desviacion del comportamiento BF16 en razonamiento explicito.
- El arranque consume 0,39 GB mas de RAM que la v1.
- Discrepancia de parametros: safetensors reporta 35.037.607.040 pero la model card cita 56,8B para el modelo base; conviene verificar cual es el recuento efectivo antes de planificar despliegues.
- Riesgo de alusionacion no cuantificado: no hay benchmarks academicos publicados (MMLU, HumanEval, GSM8K) que permitan estimar la fiabilidad en tareas de conocimiento factual.
- La cuantizacion a 3 bits implica perdida de calidad respecto a BF16; el autor reporta recuperar solo el 47,2% de la brecha combinada de perplexity.
- Dependencia de un script propietario (`run.sh`) y de capas personalizadas (FWHT, `F_NOCACHE`) no soportadas por herramientas estandar, lo que complica la portabilidad y el mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero la build incluye componentes (cabeza MTP, calibracion) cuya procedencia conviene auditar antes de produccion.
- El rendimiento medido es del autor, sin verificacion independiente; tratar las cifras como indicativas.

## Enlaces
- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision v1: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/tree/v1-b1-hot64
- Datasheet PDF: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/assets/COTW-Qwen4-35B-A3B-B2-C6-Datasheet.pdf
- Informe de cuantizacion B2-C6: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/b2-c6-quantization-report.md
- Logs de verificacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/standalone-verification-log.md
- Dispatch 01 (vision general): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Dispatch 02 (analisis profundo): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Dispatch 03 (historia del proyecto): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Sitio del autor: https://thecodeofthewest.us
- Instagram del autor: https://www.instagram.com/thecodeofthewest
