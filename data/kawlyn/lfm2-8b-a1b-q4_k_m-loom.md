# Kawlyn/lfm2-8b-a1b-q4_k_m-loom

## Resumen

LFM2-8B-A1B en cuantización Q4_K_M empaquetado como bundle HRX Loom v0.3.0 por el usuario Kawlyn. El modelo base es LiquidAI/LFM2-8B-A1B, un modelo MoE de Liquid AI con 32 expertos y alrededor de 1.500 millones de parámetros activos sobre un total de 8.339.930.560 parámetros. La cuantización Q4_K_M ocupa 5,14 GB y el repositorio completo 5,0 GB.

La relevancia de este bundle radica en que está compilado específicamente para GPUs de consumo AMD RDNA3 y RDNA4, con presets verificados en una Radeon RX 9060 XT de 8 GB (gfx1200): preset `chat` a 16K de contexto con 4 filas y preset `chat-8gb` a 8K de contexto con 1 fila. El modelo base usa un template de chat no-thinking parcheado para paridad exacta.

No es un modelo nuevo, sino un artefacto de despliegue optimizado para el stack Lemonade/loom-serve en hardware AMD, lo que lo hace útil para desarrolladores que quieran ejecutar un MoE de 8B en GPUs de gama media de AMD sin recurrir a ROCm sin optimizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 32 expertos, modelo base LiquidAI/LFM2-8B-A1B |
| Parametros totales | 8.339.930.560 |
| Parametros activos | Aproximadamente 1.500 millones (1A1B segun nomenclatura) |
| Longitud de contexto | 16.384 tokens (preset `chat`, rows=4); 8.192 tokens (preset `chat-8gb`, rows=1) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF, 5,14 GB) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF empaquetado como bundle HRX Loom (`hrx-loom`), compatible con loom-serve y Lemonade |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Liquid AI con 32 expertos y una fracción de parámetros activos de aproximadamente 1,5B sobre 8,34B totales. El bundle emplea la cuantización Q4_K_M, estándar de la familia GGUF, que combina cuantización de 4 bits con escalas de mayor precisión en capas críticas. El README indica que se aplicó un parche al template de chat no-thinking para lograr paridad exacta con el modelo de referencia.

El bundle HRX Loom v0.3.0 incorpora kernels compilados para AMD `gfx1200` (RDNA4) y RDNA3, lo que permitiría aprovechar el hardware sin depender de la pila estándar de llama.cpp en modo genérico. Los detalles sobre la composición del dataset, número de tokens de entrenamiento, proceso de post-entrenamiento (RLHF/DPO) y cualquier innovación técnica del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional (`chat`), con template no-thinking
- Razonamiento multi-paso y conversaciones multi-turno
- Uso de herramientas y salida estructurada: el bundle reporta 7/8 en JSON/Tools en pruebas de usabilidad
- Capacidad de recuperación en contexto largo: 3/3 en NIAH (Needle-in-a-Haystack) a 8K
- Rendimiento como MoE con activación reducida: aproximadamente 1,5B activos
- Capacidades multilingües: no disponibles en la información
- No se menciona soporte de visión, audio ni thinking mode (el template está parcheado a no-thinking)

## Casos de uso

- Asistente conversacional en escritorio con GPU AMD: el bundle está verificado en RX 9060 XT de 8 GB, con preset `chat` a 16K, lo que permite mantener conversaciones largas sin salir de VRAM.
- Generación de código asistida en local: 241,2 tok/s de generación de código en RX 9060 XT con Loom `@rdna4` (2,25 tok/s/W), adecuado para autocompletado y refactorizado interactivo.
- Pipelines de CI/CD con salida JSON estructurada: el soporte de JSON/Tools (7/8) permite usar el modelo como extractor y clasificador en pasos automatizados.
- Recuperación y resumen sobre documentos largos: la puntuación perfecta volatilizaciones 3/3 en NIAH a 8K con rows=1 permite usar el preset `chat-8gb` para tareas de extracción needle sobre corpus de hasta 8K tokens en una GPU de 8 GB.
- Agentes de multi-paso en local: la combinación de tool calling y 1,5B activos permite encadenar llamadas a APIs en un entorno controlado sin costes de inferencia externos.
- Despliegue en entornos sin acceso a nube: al ser un bundle GGUF portable con Lemonade, se puede usar en estaciones de trabajo con RDNA3/RDNA4 sin dependencia de servicios externos.
- Prototipado de aplicaciones sobre Lemonade: la integración con `lemonade pull Kawlyn/lfm2-8b-a1b-q4_k_m-loom` simplifica la instalación y permite alternar presets según VRAM disponible (8K vs 16K).

## Benchmarks y rendimiento

| Metrica | Valor (RX 9060 XT 8 GB, Loom @rdna4) |
|---|---|
| Generación de código | 241,2 tok/s |
| Eficiencia | 2,25 tok/s/W |
| Prefill 1K | 7.775 tok/s |
| Usabilidad general | 15/18 |
| JSON/Tools | 7/8 |
| NIAH a 8K | 3/3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,14 GB para los pesos Q4_K_M más overhead de contexto; el preset `chat-8gb` está pensado para GPUs de 8 GB
- GPU recomendadas: AMD Radeon RX 9060 XT 8 GB (verificado, gfx1200); GPUs con soporte RDNA4 y RDNA3
- Cabe en GPU de consumo: sí, en RX 9060 XT 8 GB con preset `chat-8gb` (8K) y `chat` (16K con rows=4)
- Opciones de despliegue: Lemonade (`lemonade pull`), loom-serve; biblioteca `hrx-loom` (no es compatible con llama.cpp, vLLM, Ollama ni TGI en su formato actual, según la información disponible)
- Latencia y throughput: 241,2 tok/s de generación de código; 7.775 tok/s de prefill a 1K; 2,25 tok/s/W

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-8B-A1B (Q4_K_M Loom) | 8.339.930.560 | ~1,5B | 8K-16K | other | Bundle HRX Loom para AMD RDNA3/RDNA4 |
| LiquidAI/LFM2-8B-A1B (original) | 8.339.930.560 | ~1,5B | no disponible | other | Hugging Face, pesos originales |
| Alternativas MoE similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos MoE de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- El repositorio pertenece a Kawlyn, no a Liquid AI; el bundle es una cuantización y empaquetado de terceros y no cuenta con aval oficial de Liquid AI.
- Licencia `other`: no se especifican los términos; debe verificarse antes de uso comercial, tanto en el bundle como en el modelo base.
- Compromiso de contexto: el preset `chat-8gb` limita a 8K tokens con rows=1; el preset `chat` permite 16K con rows=4, pero exige más VRAM.
- Usabilidad 15/18 y JSON/Tools 7/8 indican que hay casos fallidos documentados; no es un modelo con fiabilidad perfecta en tool calling ni en formato estructurado.
- No se han publicado datos de sesgo, alucinación, idiomas ni de evaluación de seguridad en la información disponible.
- El bundle solo está verificado en RX 9060 XT 8 GB (gfx1200); en otras GPUs RDNA3/RDNA4 el rendimiento puede variar y no hay pruebas publicadas.
- No es compatible con la mayoría de stacks estándar (llama.cpp, vLLM, Ollama, TGI) en su formato actual, lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/lfm2-8b-a1b-q4_k_m-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Dashboard de benchmarks: https://kawlyn.github.io/rx9070xt-loom-models/
