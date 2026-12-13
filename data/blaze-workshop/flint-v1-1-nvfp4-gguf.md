# Blaze-Workshop/Flint-v1.1-NVFP4-GGUF

## Resumen

Flint-v1.1-NVFP4-GGUF es una conversión a formato GGUF del modelo RecursiveSI/flint-v1.1-nvfp4, publicada por Blaze-Workshop. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 39,8 mil millones de parámetros totales y 2,5 mil millones de parámetros activos por token, lo que permite una inferencia mucho más ligera que su tamaño total sugiere. El modelo base emplea una repartición de pesos en W4A16_NVFP4 (cuantización de 4 bits en pesos, activaciones en 16 bits) y esta conversión GGUF preserva ese esquema bajo el `file_type=39`.

El modelo resuelve el problema de desplegar un MoE de casi 40B en hardware de gama baja: el archivo GGUF ocupa 21,34 GiB (22,91 GB) frente a los aproximadamente 80 GB que requeriría en BF16. Según la model card, conserva el 98,7 % de la calidad del modelo base de precisión completa (90,8 % frente a 92,0 % de media en seis suites de agentes de código de Recursive). Es relevante ahora porque demuestra que un MoE grande con contexto nativo de 262.144 tokens puede ejecutarse en portátiles con 4 GB de VRAM o incluso solo con CPU.

La arquitectura `FlintForCausalLM` consta de 49 capas, 256 expertos con enrutamiento top-6 y 2 capas frontales densas, con un vocabulario de 150.144 tokens. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `FlintForCausalLM` (transformer Mixture-of-Experts) |
| Parametros totales | 39.785.323.896 (~39,8B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W4A16_NVFP4 (`file_type=39`); solo se publica el GGUF NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Flint-v1.1-NVFP4.gguf`) |

Otros datos: 49 capas, 256 expertos (top-6) más 2 capas densas frontales, vocabulario de 150.144 tokens, 1.264 tensores, plantilla de chat oficial `chat_template.jinja` embebida, tamaño del repo 22,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 49 capas, de las cuales las dos primeras son densas y el resto enrutan cada token a los 6 expertos más relevantes de un total de 256. Esta configuración mantiene 39,8B parámetros almacenados pero solo activa 2,5B por token, lo que reduce el coste computacional de la inferencia a niveles de un modelo pequeño mientras conserva la capacidad de representación de uno grande.

La conversión GGUF aplica una repartición W4A16_NVFP4: pesos en FP4 con metadatos de escala NVFP4 y activaciones en 16 bits, con `file_type=39`. Según el autor, esta cuantización retiene el 98,7 % del rendimiento del modelo base (90,8 % frente a 92,0 % en seis suites de agentes de código). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La model card menciona etiquetas think en el contexto del modelo base, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento y resolución de tareas de agentes de código, evaluado en seis suites de coding-agent de Recursive.
- Soporte de plantilla de chat oficial embebida (`chat_template.jinja`), lo que facilita el formateo correcto de conversaciones.
- Compatibilidad con servidores locales compatibles con la API de OpenAI (`kinetrex serve`), lo que habilita tool calling a través de esa capa.
- Ejecución en entornos con recursos muy limitados: 4 GB de VRAM o solo CPU.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): mencionado en el contexto del modelo base, sin detalles adicionales.

## Casos de uso

- Asistencia de código en portátiles de gama baja: con 2,5B parámetros activos y un GGUF de 21,34 GiB, el modelo puede ejecutarse en un portátil con GTX 1650 (4 GB VRAM) y generar código a 26,6 t/s, adecuado para autocompletado y revisión en local sin conexión.
- Agentes de programación autónomos: las suites de coding-agent de Recursive y el contexto de 262k tokens permiten mantener el estado de un repositorio completo en una sola ventana y encadenar pasos de razonamiento multi-turno.
- Servidor local compatible con OpenAI: mediante `kinetrex serve` se expone una API compatible con OpenAI a 24-27 t/s, lo que permite integrar el modelo en herramientas que ya consumen esa interfaz sin cambiar el cliente.
- Procesamiento de documentos largos: libros, expedientes o bases de código de cientos de miles de tokens caben en la ventana nativa, útil para resumen, extracción y preguntas sobre documentos extensos.
- Despliegue en entornos aislados o sin GPU: el modo CPU-only alcanza 13,38 t/s (74,7 ms/token), suficiente para asistentes internos en máquinas sin GPU dedicada.
- Prototipado e investigación de MoE: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con enrutamiento de expertos, cuantización NVFP4 y evaluación de agentes sin infraestructura de datacenter.
- Educación y demos interactivas: la velocidad de 26,8 t/s incluso a 16k de contexto permite sesiones interactivas fluidas en un portátil estándar.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-07 en un portátil Windows con AMD Ryzen 5 5600H, 16 GB DDR4, NVIDIA GTX 1650 (4 GB VRAM) y SSD NVMe PCIe:

| Modo | Velocidad | Notas |
|---|---|---|
| Live ConPTY, contexto 4k | 26,6 t/s | Sesión interactiva en caliente |
| Live ConPTY, contexto 16k | 26,8 t/s | Sesión interactiva en caliente |
| Warm Serve (`kinetrex serve`) | 24,11–26,70 t/s | Servidor local compatible con OpenAI |
| `kinetrex bench` | 25,15 t/s | 23,92 t/s (4k) / 23,61 t/s (16k q8) en frío |
| CPU-only Tier 1 (x86_64, sin GPU) | 13,38 t/s | 74,7 ms/token (baseline v1.0 Tier 1) |

Calidad relativa al modelo base de precisión completa:

| Métrica | Valor |
|---|---|
| Retención de calidad global | 98,7 % |
| Media en 6 suites de coding-agent (cuantizado) | 90,8 % |
| Media en 6 suites de coding-agent (base) | 92,0 % |
| Diferencia | ~1,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF pesa 21,34 GiB; con offload completo en GPU se necesita algo más de esa cifra, pero el autor demuestra ejecución con solo 4 GB de VRAM mediante offload parcial a RAM.
- GPU recomendadas: GTX 1650 (4 GB) como mínimo validado; para carga completa en VRAM conviene una GPU de 24 GB o más (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, con offload parcial; en tarjetas de 24 GB cabe con comodidad.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--jinja -ngl 99 -fa on`), KineT-rex (`kinetrex pull flint`, `kinetrex chat flint`, `kinetrex serve`) y cualquier runtime compatible con GGUF que soporte `file_type=39` y flash attention.
- Latencia y throughput: 26,6-26,8 t/s en GTX 1650 con contexto 4k-16k; 13,38 t/s en CPU-only; 23,61-23,92 t/s en modo frío con cuantización q8 del contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-NVFP4-GGUF | 39,8B | 2,5B | 262.144 | Apache 2.0 | GGUF en HF |
| RecursiveSI/flint-v1.1-nvfp4 (base) | 39,8B | 2,5B | 262.144 | Apache 2.0 | Pesos NVFP4 en HF |
| RecursiveSI/flint-v1.1 | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica una cuantización NVFP4; no hay variantes GGUF en Q4_K_M, Q8_0 u otros formatos, lo que limita la elección según el hardware.
- El runtime debe soportar `file_type=39` (NVFP4); versiones antiguas de llama.cpp u otros motores pueden no cargar el archivo.
- La cuantización introduce una pérdida de calidad de aproximadamente 1,2 puntos porcentuales en las suites de coding-agent; no se han publicado evaluaciones en otras tareas.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- El contexto nativo es de 262.144 tokens, pero las pruebas del autor solo llegan a 16k; el rendimiento más allá de esa ventana no está validado.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo `LICENSE` del repositorio y las condiciones del modelo base.
- Las velocidades reportadas corresponden a un único hardware de referencia y no deben extrapolarse sin medir en el equipo objetivo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Blaze-Workshop/Flint-v1.1-NVFP4-GGUF
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Modelo base de precisión completa: https://huggingface.co/RecursiveSI/flint-v1.1
- Web e benchmarks interactivos de KineT-rex: https://kinet-rex.pages.dev/
- Instaladores de Windows (Hugging Face): https://huggingface.co/Blaze-Workshop/KineT-rex
- Documentación, benchmarks e issues: https://github.com/Blaze-Workshop/KineT-rex-Docs
