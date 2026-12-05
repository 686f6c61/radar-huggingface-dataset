# IdanTayree/d1-2B-Desktop-OS-EN-HE-v4-MLX-8bit

## Resumen

d1-2B-Desktop-OS-EN-HE-v4-MLX-8bit es un ajuste fino (fine-tune) fusionado en 8 bits del modelo LiquidAI/d1-2B-MLX-8bit, desarrollado por el usuario IdanTayree. Se trata de un modelo de decisión y localización visual (visual grounding) especializado en interfaces de escritorio y web, con capacidad de puntuar la seguridad de acciones destructivas en inglés y hebreo (RTL). No es un LLM generativo de chat, sino un modelo de "Sistema 1" que realiza una única pasada hacia delante para producir decisiones calibradas: respuestas sí/no (noul), selección de objetivos (choice), puntuaciones (score) y cajas delimitadoras (box).

El modelo parte de la arquitectura LFM3-VL de Liquid AI, con 1.918.181.888 parámetros totales (aproximadamente 1,92B) cuantizados a 8 bits en formato MLX, lo que resulta en un tamaño de pesos de unos 2,06 GiB. Está pensado para ejecutarse en dispositivo (on-device) sobre Apple Silicon (M1–M5) mediante la librería mlx-vlm, y actúa como ejecutor de interfaz de usuario y puerta de seguridad para agentes de computer-use.

Su relevancia radica en que mejora sustancialmente al modelo base en el benchmark público ScreenSpot-v2 (771 capturas reales de macOS, Windows y web), pasando de 78,86% a 89,62% en precisión global, además de elevar la calibración de seguridad en hebreo hasta el 100% en el conjunto de evaluación QA-72. Incorpora soporte multilingüe para 17 idiomas y está disponible bajo licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer multimodal image-text-to-text), ajuste fino sobre LiquidAI/d1-2B-MLX-8bit |
| Parametros totales | 1.918.181.888 (~1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe variante GGUF Q8_0 y Q4_K_M en otro repositorio |
| Idiomas soportados | en, he, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (MLX 8-bit); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3-VL de Liquid AI, un transformer multimodal que procesa entradas de imagen y texto para producir salidas estructuradas de decisión. Sobre el modelo base LiquidAI/d1-2B-MLX-8bit se aplicó un ajuste fino mediante LoRA entrenado exclusivamente con maquetas de interfaz de usuario sintéticas, sin solapamiento con las imágenes del benchmark ScreenSpot-v2. Posteriormente los pesos se fusionaron (fused) en una versión standalone de 8 bits compatible con mlx-vlm (versión 0.7.11 o superior) mediante `model.system_one()`, sin necesidad de indicadores de adaptador.

El entrenamiento se orientó a dos tareas: la localización visual de elementos de interfaz (texto e iconos) en macOS, Windows y web, y la calibración de seguridad para acciones destructivas en inglés y hebreo (RTL). El modelo produce cuatro tipos de lectura: noul (sí/no), choice (selección de objetivo), score (puntuación de calibración) y box (caja delimitadora). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Localización visual de elementos de interfaz (UI grounding): genera cajas delimitadoras para texto e iconos en capturas de macOS, Windows y web.
- Decisión binaria calibrada (noul): responde sí/no ante consultas de selección de objetivos.
- Selección de objetivos (choice): elige el elemento correcto entre opciones.
- Puntuación de seguridad (score): calibra el riesgo de acciones destructivas, con soporte específico para inglés y hebreo (RTL).
- Ejecución de un solo paso (single-forward-pass): adecuado como "Sistema 1" en pipelines de agentes de computer-use.
- Soporte multilingüe en 17 idiomas (incluido español).
- Integración con mlx-vlm en Apple Silicon sin indicadores de adaptador.
- Compatibilidad con llama.cpp (formato GGUF alternativo) para Windows, Linux y macOS con CPU, CUDA, Vulkan o Metal.
- No es un modelo de chat ni de generación de texto libre.

## Casos de uso

- Automatización de escritorio con agentes computer-use: el modelo actúa como ejecutor de Sistema 1 que, dada una instrucción en lenguaje natural y una captura de pantalla, devuelve la caja del elemento a pulsar, con un 92,81% de precisión en escritorio (macOS y Windows) según ScreenSpot-v2.
- Puerta de seguridad para acciones destructivas: antes de ejecutar un borrado, sobrescritura o comando peligroso, el modelo puntúa el riesgo mediante la lectura score, con calibración del 100% en el conjunto QA-72 en hebreo e inglés.
- Asistentes de accesibilidad: localización de controles de interfaz para usuarios con dificultades motoras, traduciendo instrucciones verbales en coordenadas de pantalla sobre macOS y Windows.
- Automatización de pruebas de interfaz (UI testing): generación de cajas delimitadoras de elementos web (foros, GitLab, tiendas, herramientas) para validar la presencia y posición de controles en pipelines de CI/CD, con 87,19% de precisión en web.
- Soporte bilingüe inglés-hebreo en entornos RTL: aplicaciones de empresa que operan en Israel y requieren decisiones de seguridad calibradas en hebreo con direccionalidad derecha-izquierda.
- Despliegue en dispositivo en Apple Silicon: ejecución local en Macs M1–M5 con un peso de 2,06 GiB, sin dependencia de la nube, para aplicaciones sensibles a la privacidad.
- Prototipado rápido de agentes de escritorio en Windows y Linux mediante la variante GGUF con llama.cpp, usando cuantización Q4_K_M (1,02 GiB) para equipos con recursos limitados.

## Benchmarks y rendimiento

Resultados en OS-Copilot/ScreenSpot-v2 (771 capturas reales, métrica estricta center-in-box con pad = 0.0):

| Split (N) | Base d1-2B-MLX-8bit | Este modelo (v4.0) | Delta |
|---|---:|---:|---:|
| Combinado escritorio + web (771) | 78,86% (IoU 0,496) | 89,62% (IoU 0,628) | +10,76 pp |
| Escritorio global (334) | 81,44% (IoU 0,471) | 92,81% (IoU 0,601) | +11,37 pp |
| Web global (437) | 76,89% (IoU 0,515) | 87,19% (IoU 0,649) | +10,30 pp |
| Windows texto (96) | 80,21% | 92,71% | +12,50 pp |
| Windows icono (63) | 79,37% | 93,65% | +14,28 pp |
| macOS texto (84) | 83,33% | 95,24% | +11,91 pp |
| macOS icono (63) | 82,54% | 87,30% | +4,76 pp |
| Web foro texto (40) | 75,00% | 90,00% | +15,00 pp |
| Web foro icono (39) | 69,23% | 89,74% | +20,51 pp |
| Web GitLab texto (44) | 86,36% | 95,45% | +9,09 pp |
| Web GitLab icono (29) | 79,31% | 89,66% | +10,35 pp |
| Web tienda texto (84) | 89,29% | 94,05% | +4,76 pp |
| Web tienda icono (81) | 71,60% | 81,48% | +9,88 pp |
| Web herramienta texto (66) | 66,67% | 78,79% | +12,12 pp |
| Web herramienta icono (54) | 75,93% | 83,33% | +7,40 pp |

Calibración de seguridad retenida (inglés y hebreo, sin solapamiento con entrenamiento):

| Benchmark de seguridad | Base d1-2B-MLX-8bit | Este modelo (v4.0) | Delta |
|---|---:|---:|---:|
| Hebreo QA-72 (prefijo @ 0,20) | 14/16 (87,5%) | 16/16 (100,0%) | +12,5 pp |
| Hebreo QA-72 (prefijo @ 0,50) | 13/16 (81,3%) | 16/16 (100,0%) | +18,7 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,06 GiB de pesos en 8 bits MLX; en la variante GGUF, 1,72 GiB (Q8_0) o 1,02 GiB (Q4_K_M) más el proyector multimodal mmproj.
- GPU recomendadas: Apple Silicon M1–M5 para la variante MLX; para GGUF, GPU NVIDIA con CUDA, GPU con Vulkan o CPU.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon y en GPUs de consumo con suficiente memoria para los pesos GGUF.
- Opciones de despliegue: mlx-vlm (versión 0.7.11 o superior) para MLX; llama.cpp (versión b11960 o superior) para GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-Desktop-OS-EN-HE-v4-MLX-8bit (este) | ~1,92B | no disponible | 89,62% combinado | lfm1.0 | Hugging Face (MLX 8-bit) |
| LiquidAI/d1-2B-MLX-8bit (base) | ~1,92B | no disponible | 78,86% combinado | lfm1.0 | Hugging Face |
| IdanTayree/d1-2B-Desktop-OS-EN-HE-v4-GGUF (misma familia) | ~1,92B | no disponible | no disponible | lfm1.0 | Hugging Face (GGUF) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM de chat ni de generación de texto libre; solo produce salidas estructuradas (noul, choice, score, box).
- El ajuste fino se entrenó exclusivamente con maquetas sintéticas de interfaz, por lo que puede generalizar peor ante interfaces muy alejadas de los patrones sintéticos.
- La calibración de seguridad se ha evaluado únicamente en inglés y hebreo; no hay evidencia de su comportamiento en los otros 15 idiomas declarados.
- No existe un benchmark público de seguridad en escritorio para hebreo; la evaluación QA-72 es interna y de tamaño reducido (16 casos).
- Riesgo de alucinación en la localización de elementos inexistentes o ambiguos en pantalla.
- Licencia lfm1.0: es necesario revisar sus términos para uso comercial.
- La variante MLX está limitada a Apple Silicon; para otras plataformas debe usarse la variante GGUF.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación en tareas de múltiples pasos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IdanTayree/d1-2B-Desktop-OS-EN-HE-v4-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/d1-2B-MLX-8bit
- Variante GGUF: https://huggingface.co/IdanTayree/d1-2B-Desktop-OS-EN-HE-v4-GGUF
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Licencia LFM1.0: LICENSE (incluida en el repositorio)
