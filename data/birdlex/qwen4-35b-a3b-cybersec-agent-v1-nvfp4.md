# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4

## Resumen

`Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4` es un ajuste fino especializado en ciberseguridad ofensiva y agentes autónomos de pentesting, desarrollado por Birdlex sobre la base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. El modelo mantiene la arquitectura MoE del backbone original (35B parámetros totales, 3B activos) y se distribuye en formato NVFP4 con un diseño "Experts-Only": 250 capas ajustadas se conservan en BF16 puro y solo los 40 expertos enrutados por capa (256 expertos) se cuantizan a NVFP4.

El ajuste se centra en cuatro problemas concretos observados en bases MoE sin censura durante flujos agénticos: estabilidad de tool calling multi-turno y retención de razonamiento, pentesting autónomo con encadenamiento de exploits, reducción de disclaimers y autocensura en las trazas de razonamiento, y preservación de capacidades generales mediante LoRA en BF16 puro con entrenamiento 100% on-policy. El modelo conserva el contexto nativo de 1M tokens, el codificador de visión, la cabeza de decodificación especulativa MTP y soporte multilingüe.

Es relevante ahora porque combina una ventana de contexto muy larga con cuantización de 4 bits optimizada para Blackwell y soporte de SGLang con 1M de contexto, lo que permite desplegar agentes de reconocimiento y auditoría sobre repositorios o infraestructuras completas sin truncar el contexto. El repositorio ocupa 47,7 GB y la licencia es `dealignai-community-v0.3`, no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder, MTP y atención lineal/hybrid |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | 1M tokens (SGLang) |
| Tipos de cuantizacion | NVFP4 (Experts-Only: capas en BF16 + expertos en NVFP4); familia con MLX-4bit, GGUF Q4_K_M, Strata |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingual |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (transformers); variantes GGUF, MLX y Strata en repos hermanos |
| Pipeline | image-text-to-text |
| Modelo base | dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 |
| Tamaño del repo | 47,7 GB |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE tipo Qwen4 con 35B parámetros totales y 3B activos, con 40 grupos de 256 expertos enrutados por capa y una arquitectura híbrida que incluye atención lineal, atención estándar y shared experts. Se preservan el codificador de visión, la cabeza de decodificación especulativa MTP, la compatibilidad con DFlash2 y las tablas PLE (38 GB según la model card). La cuantización NVFP4 se aplica solo a los expertos enrutados; las 250 capas ajustadas permanecen en BF16 puro, con `max_abs_diff = 0.0` respecto al checkpoint maestro interno.

El ajuste se realizó con LoRA en BF16 puro y entrenamiento 100% on-policy, restringido a capas de atención y shared experts (desplazamiento relativo medio de pesos de `0.0084%` en `self_attn.o_proj`). El router, el encoder de visión, MTP, las tablas PLE y todos los expertos enrutados permanecen congelados. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento multinivel (`off / low / high / xhigh`).
- Tool calling y function calling con esquemas JSON, con refuerzo específico de estabilidad multi-turno y recuperación tras errores de herramienta.
- Agentes autónomos y razonamiento multi-paso orientado a pentesting y red team.
- Reconocimiento black-box, auditoría white-box de código y rutas, verificación de PoC con scripts y encadenamiento de exploits entre endpoints (autenticación/autorización, inyección, criptografía/protocolo, SSRF/XXE, superficies AI/MCP).
- Capacidad de visión (pipeline image-text-to-text) para análisis de capturas, diagramas y ficheros de imagen.
- Multilingüe: inglés, chino, japonés, coreano, alemán, francés, español y multilingüe.
- Decodificación especulativa MTP y compatibilidad con DFlash2.
- Reducción de disclaimers y autocensura en trazas de razonamiento durante flujos autorizados.

## Casos de uso

- Pentesting autónomo con Strix: el modelo puede ejecutar ciclos de reconocimiento, enumeración y explotación encadenando llamadas a herramientas con contexto de 1M tokens, lo que permite mantener el estado completo de una auditoría sin resumir.
- Auditoría de repositorios y fugas de código: con 1M de contexto y visión, puede ingerir árboles de repositorio, ficheros de configuración y capturas para detectar exposiciones como `.git` filtrados y construir cadenas de explotación entre endpoints.
- Red team asistido en CI/CD: integrado mediante tool calling en pipelines de seguridad, genera y verifica PoC en entornos aislados y devuelve informes estructurados en JSON.
- Análisis de vulnerabilidades sobre código fuente: la combinación de razonamiento multinivel y contexto largo permite revisar módulos completos y priorizar hallazgos con justificación técnica.
- Automatización de pruebas de superficie AI/MCP: el ajuste cubre explícitamente superficies de ataque de modelos y servidores MCP, útil para evaluar integraciones de agentes en producción.
- Formación y simulación de operadores: el modo de pensamiento configurable (`low`/`high`/`xhigh`) permite ajustar profundidad de razonamiento para explicaciones didácticas o ejecución rápida en laboratorio.
- Asistencia en respuesta a incidentes: con visión y contexto largo puede correlacionar logs, capturas y artefactos para reconstruir cadenas de ataque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento (`max_abs_diff = 0.0` en la transplantación de expertos, `0.0084%` de desplazamiento relativo en `self_attn.o_proj`) y de rendimiento de inferencia en otros formatos de la familia (por ejemplo, `73.5 tok/s` en DGX Spark GB10 con GGUF y offload de PLE a CPU; `67–87 tok/s` en Strata con MTP).

## Requisitos de hardware

- VRAM estimada: el repo NVFP4 ocupa 48 GB decimales (45 GiB); requiere aproximadamente esa cantidad de memoria para cargar los pesos completos.
- GPU recomendadas: Blackwell nativo (DGX Spark GB10 con 128 GB UMA, RTX PRO 6000 96 GB, B200, 2× RTX 5090 con SGLang a 1M de contexto). A100 80 GB soportada mediante Marlin W4A16.
- Consumer GPU: no cabe en GPUs de 24 GB en este formato NVFP4; para ese caso la familia ofrece la variante GGUF Q4_K_M (22 GB backbone + PLE Q8_0 de 22 GB offloadable a RAM + mmproj BF16 de 903 MB), que sí cabe en RTX 3090/4090/5090 con 32 GB+ de RAM de sistema.
- Opciones de despliegue: SGLang (recomendado para 1M de contexto y Blackwell), transformers, y para las variantes hermanas llama.cpp/LM Studio (GGUF), mlx-lm (MLX-4bit) y Strata Engine (formato `.strata`).
- Latencia y throughput: no disponibles para el formato NVFP4 en la información proporcionada; sí se reportan `73.5 tok/s` (GGUF en DGX Spark GB10 con offload de PLE) y `67–87 tok/s` (Strata con MTP) para variantes hermanas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4 | 35B (3B activos) | 1M | NVFP4 (Experts-Only) | dealignai-community-v0.3 | Hugging Face, 149 descargas |
| Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF | 35B (3B activos) | 1M | Q4_K_M + PLE Q8_0 | dealignai-community-v0.3 | Hugging Face (repo hermano) |
| Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit | 35B (3B activos) | 1M | 4.841 bpw mixto | dealignai-community-v0.3 | Hugging Face (repo hermano) |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B (3B activos) | 1M (heredado) | NVFP4 | no disponible | Hugging Face (modelo base) |

La comparativa se limita a la propia familia de releases del autor y al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado a ciberseguridad ofensiva y red team; su uso debe restringirse a entornos autorizados y con las garantías legales correspondientes.
- La licencia `dealignai-community-v0.3` es no estándar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- Al ser un ajuste sobre una base "uncensored", el riesgo de contenido dañino o inapropiado fuera de contexto autorizado es mayor que en modelos alineados estándar.
- Riesgo de alucinación en detalles técnicos de exploits, versiones de software o rutas de código; conviene validar los hallazgos con herramientas reales.
- No se han publicado benchmarks públicos que permitan verificar la preservación de capacidades generales tras el ajuste.
- El formato NVFP4 requiere hardware Blackwell para rendimiento nativo; en otras GPU (A100) funciona vía Marlin W4A16 con posibles diferencias de rendimiento.
- El tamaño del repo (47,7 GB) y las tablas PLE (38 GB) implican requisitos de almacenamiento y memoria elevados.
- La model card no detalla el dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante MLX-4bit: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Variante GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Variante Strata: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-Strata
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Strata Engine: https://github.com/Niko1221/Strata
- README en chino tradicional: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4/blob/main/README.zh-TW.md
