# Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF

## Resumen

DR-Tulu2-4B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo allenai/DR-Tulu2-4B, producida por Beer-Gut-Boomer dentro de su colección Pascal Factory. Está específicamente optimizada para GPUs NVIDIA Pascal (arquitectura sm_61, desde GP108 hasta GP102), una familia que carece de Tensor Cores y tiene una tasa FP16 nativa muy baja (1:64), pero que sí soporta aceleración INT8 mediante `__dp4a`.

El paquete va más allá de una cuantización convencional: aplica un LoRA de fine-tuning dirigido a código y tool calling (140 pasos sobre 3.783 ejemplos verificados), calibración con `llama-imatrix` sobre un corpus de unos 630K tokens centrado en Python, C++17 y CUDA, y una auditoría estricta que elimina cuantizaciones no lineales (IQ*, Q3_K, Q5_K, MXFP4, BF16, F16) para garantizar compatibilidad total con sm_61. El resultado son perfiles lineales Q4_K, Q6_K y Q8_0 con pesos en F32 para normas y routers.

El contexto del proyecto es el despliegue de modelos de 4B parámetros en hardware de gama baja o viejo (GTX 1050 Ti, Quadro P2000/P2200, GTX 1060) y en hosts con CPU AVX1 sin AVX2, donde la mayoría de los GGUF comunitarios rinden por debajo de lo esperado. El modelo base tiene una ventana de contexto y una licencia Apache 2.0, aunque los datos específicos de arquitectura y contexto no están detallados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/DR-Tulu2-4B; no se detalla en la ficha) |
| Parámetros totales | 4B (según nombre del modelo base; no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (lineales, sin IQ*, sin Q3_K ni Q5_K); pesos F32 para normas y routers |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base allenai/DR-Tulu2-4B, un transformer de aproximadamente 4B parámetros orientado a generación de texto con soporte conversacional. La model card no detalla la arquitectura interna del modelo original (número de capas, dimensión, mecanismo de atención, etc.).

Sobre ese base, el autor aplica un pipeline de tres etapas: (1) un LoRA SFT dirigido a código y tool calling (r=16, lora_alpha=32, lr=2e-5, schedule coseno, 140 pasos) entrenado sobre 3.783 ejemplos de código y tool calls verificados, con solapamiento cero respecto a holdouts de evaluación; (2) calibración `llama-imatrix` sobre un corpus de ~630K tokens (40% Python/C++17/CUDA sm_61, 25% tool_call/JSON, 20% matemáticas/razonamiento, 15% prosa) para proteger los pesos sensibles a sintaxis y esquemas de herramienta durante la cuantización; y (3) cuantización lineal a Q4_K/Q6_K/Q8_0 con auditoría automática que verifica la ausencia de tensores prohibidos (0 BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K, 0 MXFP4) y publicación de checksums SHA256.

El diseño técnico busca que los bloques `block_q4_K` (144 bytes, `qs[128]`) se alineen con las líneas de caché de 128 bytes de la GPU y se desempaqueten con solo 2 operaciones ALU antes de ejecutar `__dp4a`, evitando tablas de búsqueda de las cuantizaciones IQ y tráfico adicional de máscaras de bits de Q5_K. Para GPUs en modo out-of-VRAM, el proyecto recomienda PolyStrata (strata-poly), que evita la sobrecarga de offload convencional.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Generación y asistencia de código en Python, C++17 y CUDA (reforzado mediante SFT y calibración imatrix sobre esos lenguajes).
- Tool calling / function calling con formato `<tool_call>` JSON, reforzado específicamente en el LoRA.
- Razonamiento matemático y de resolución de problemas (20% del corpus de calibración; capacidad inherente del base).
- Modo thinking: la model card menciona la etiqueta think en el contexto de GRPO sobre flagships MoE, pero no está confirmado que esta variante de 4B la utilice.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan capacidades de visión, audio ni función específica de agentes multi-paso adicionales a lo descrito.

## Casos de uso

- Autocompletado de código en editores locales: el LoRA y la calibración imatrix protegen especialmente la generación de Python, C++17 y CUDA, lo que hace al modelo apto para asistencia de código dentro de un IDE en una estación sin GPU moderna.
- Generación de tool calls en asistentes ligeros: el modelo está entrenado específicamente para producir JSON de `<tool_call>` limpio, lo que permite usarlo como router de herramientas en aplicaciones con recursos limitados.
- Despliegue en hardware Pascal de bajo presupuesto: con Q4_K cabe en los 4 GB de memoria de una GTX 1050 Ti y en los 5 GB de una Quadro P2000/P2200, adecuado para prototipado o servicios internos.
- Inferencia en hosts con CPU AVX1 sin AVX2: al limitarse a cuantizaciones lineales Q4_K/Q6_K/Q8_0, se evita el conjunto de instrucciones y tablas que lastra las cuantizaciones IQ* en CPUs antiguas.
- Análisis y generación de texto en español y otros idiomas: no confirmado explícitamente pero heredable del base; úsese con precaución y validación por idioma.
- Cadena de pruebas CI/CD en entornos sin Tensor Cores: el modelo puede integrarse en pipelines que necesiten razonamiento básico de código sin capacidad de NVIDIA moderna.
- Fines educativos o de estudio de cuantización: el proyecto publica auditoría, checksums y guías de arquitectura que pueden servir para experimentos comparativos en sm_61.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (orientativa según cuantización, no verificada): Q4_K alrededor de 2,5–3 GB, Q6_K alrededor de 3–4 GB, Q8_0 alrededor de 4–5 GB para un modelo de 4B; el repo completo pesa 10.5 GB.
- GPUs recomendadas por el autor (Pascal sm_61): GTX 1050 Ti (4 GB, Q4_K/Q6_K), Quadro P2000/P2200 (5 GB, Q8_0), GTX 1060; el ecosistema cubre desde GT 1030 a Tesla P40 y GTX 1080 Ti.
- Cabe en GPU consumer: sí, en Pascal de gama baja; no se documentan pruebas en Ampere/Ada.
- Opciones de despliegue: llama.cpp e ik_llama.cpp (variantes sm_61), y PolyStrata (strata-poly) para escenarios out-of-VRAM. No se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles; el autor menciona ventajas de usar `__dp4a` y bloques alineados a 128 B, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DR-Tulu2-4B-Pascal-sm61-GGUF (este) | ~4B | No disponible | Apache 2.0 | Hugging Face, orientado a Pascal sm_61 |
| allenai/DR-Tulu2-4B (base) | ~4B | No disponible | Apache 2.0 | Hugging Face |
| GGUF comunitarios genéricos del base | ~4B | Depende de la variante | Apaches y otras | Hugging Face, sin auditoría sm_61 |

No se dispone de una comparativa con otros modelos de 4B en la información proporcionada; esta tabla se limita al propio linaje del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo base allenai/DR-Tulu2-4B hereda los sesgos de su entrenamiento.
- Riesgo de alucinación: habitual en modelos de 4B; la Verificación de código y hechos en producción es obligatoria.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar rendimiento multilingüe o conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no añade avisos sobre el LoRA propio; conviene revisar los términos del proyecto.
- Caveat de producción: el recuento de parámetros no está verificado según la propia ficha; no se deben inferir tamaños de pesos ni VRAM a partir del número del nombre. Las cuantizaciones disponibles son exclusivamente lineales, lo que puede dar un tamaño mayor que alternativas IQ en otros entornos.
- El modelo está optimizado para Pascal sm_61; en Ampere/Hopper puede no aprovechar Tensor Cores y ofrecer rendimiento subóptimo frente a otros GGUF.
- La variante no está claramente marcada como basada en MoE; no se asumen capacidades de razonamiento tipo thinking mode reforzado más allá de lo indicado.
- El autor indica que el LoRA "reinforces" el formato tool_call pero no publica métricas de mejora; el impacto real no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Engine Model Matrix: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
