# epshteinmatthew/hebrew-simplify

## Resumen

`epshteinmatthew/hebrew-simplify` es un paquete de pesos abiertos publicado en Hugging Face que da soporte al proyecto homónimo [hebrew-simplify](https://github.com/epshteinmatthew/hebrew-simplify), un simplificador offline de texto y noticias en hebreo orientado a estudiantes de niveles A1 a C1. No se trata de un único modelo, sino de un conjunto de artefactos: un modelo generativo derivado de `dicta-il/DictaLM-3.0-1.7B-Instruct` afinado con LoRA para simplificación multinivel, y un verificador de factualidad NLI derivado de `ronke21/hebnli-neodictabert` que detecta corrupción semántica sutil en el texto simplificado.

El modelo generativo principal cuenta con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) y se distribuye en formato GGUF cuantizado a `Q4_K_M`, lo que permite ejecución local sin GPU dedicada. La arquitectura subyacente es la de Qwen3-1.7B-Base, sobre la que DICTA construyó DictaLM-3.0 con vocabulario y capacidades de instrucción adaptadas al hebreo. El contexto, los datos de entrenamiento y los benchmarks no están detallados en la información disponible.

Su relevancia actual radica en dos factores: por un lado, cubre un nicho poco atendido como es la simplificación de textos hebreos para aprendices, con control explícito de nivel (A1–B2 en el estudiante, hasta C1 en el sistema completo); por otro, incorpora una etapa de verificación de factualidad basada en NLI, un patrón de diseño que reduce el riesgo de que la simplificación altere el significado original. La licencia Apache 2.0 del estudiante facilita su reutilización comercial, aunque el verificador NLI queda bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B-Base vía DictaLM-3.0); verificador NLI basado en NeoDictaBERT (encoder) |
| Parametros totales | 1.720.574.976 (modelo generativo `news_student`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (publicado); safetensors en el modelo base |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache 2.0 (estudiante generativo); CC BY 4.0 (verificador NLI) |
| Formato de pesos | GGUF (`hebsimp-news-q4_k_m.gguf`), safetensors (base), `model_meta.json` |

## Arquitectura y entrenamiento

El componente generativo `news_student` parte de `dicta-il/DictaLM-3.0-1.7B-Instruct`, un modelo decoder-only inicializado desde `Qwen/Qwen3-1.7B-Base` y adaptado al hebreo por DICTA. Sobre esa base se aplicó un ajuste fino con LoRA sobre pares de simplificación multinivel (A1–B2) de noticias y artículos de Wikipedia en hebreo, destilados desde `google/gemma-3-27b-it`. Posteriormente el adaptador se fusionó en los pesos base y el conjunto se cuantizó a 4 bits en formato GGUF `Q4_K_M`. El repositorio incluye además un `model_meta.json` con metadatos del proceso.

El verificador de factualidad `factuality_nli` se construye sobre `ronke21/hebnli-neodictabert`, a su vez derivado de `dicta-il/neodictabert`. Se afinó sobre 7.080 pares NLI de factualidad específicos de simplificación en hebreo, con el objetivo de detectar corrupción sutil de significado entre el texto original y el simplificado. El sistema completo emplea además, sin modificar, `dicta-il/dictalm2.0-instruct-GGUF` (`Q4_K_M`) para el desglose de frases en pasadas posteriores y la generación de definiciones de una palabra para aprendices. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en hebreo con control de nivel de dificultad (A1–B2 en el estudiante; hasta C1 en el pipeline completo).
- Simplificación de noticias y artículos de Wikipedia en hebreo.
- Desglose de frases complejas en pasadas sucesivas mediante el modelo auxiliar DictaLM 2.0 Instruct.
- Generación de definiciones de una palabra para aprendices de hebreo.
- Verificación de factualidad mediante NLI: detección de corrupción de significado entre original y simplificado.
- Ejecución completamente offline (todos los pesos se descargan localmente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el pipeline sí encadena pasadas.
- Capacidades multilingües: limitadas al hebreo (`he`).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Aprendizaje de hebreo como lengua extranjera: el modelo genera versiones simplificadas de noticias ajustadas a los niveles A1–B2, lo que permite a profesores producir materiales graduados a partir de prensa real sin conexión a servicios en la nube.
- Elaboración de materiales didácticos para ulpán: a partir de un artículo original, el pipeline produce una versión simplificada y definiciones de una palabra para el vocabulario desconocido, reduciendo el trabajo manual del docente.
- Lectura asistida offline en entornos con conectividad limitada: al ejecutarse con llama.cpp sobre GGUF cuantizado, puede desplegarse en portátiles o equipos sin GPU y funcionar sin acceso a internet.
- Verificación de fidelidad en pipelines de simplificación: el verificador NLI permite filtrar automáticamente simplificaciones que alteran el significado original, un control de calidad útil en cualquier sistema de reescritura.
- Investigación en simplificación de texto para lenguas semíticas: el par de modelos (generador + verificador) sirve como línea base reproducible para experimentos de simplificación controlada por nivel.
- Integración en herramientas de accesibilidad lingüística: organizaciones que publican contenido en hebreo pueden ofrecer versiones simplificadas para lectores con dificultades, con la etapa NLI como salvaguarda frente a distorsiones.
- Prototipado de asistentes de estudio: el modelo auxiliar DictaLM 2.0 Instruct permite generar explicaciones y definiciones contextuales dentro de una aplicación de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `Q4_K_M` del estudiante ocupa aproximadamente 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4–8 GB de VRAM; el verificador NLI añade unos 1,4 GB en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también es viable la ejecución en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM; incluso en CPU mediante llama.cpp.
- Opciones de despliegue: `llama-cpp-python` (usado por el propio proyecto), llama.cpp, y cualquier runtime compatible con GGUF; el repo declara `endpoints_compatible`. No se indica soporte explícito de vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `epshteinmatthew/hebrew-simplify` (news_student) | 1,72 B | no disponible | Simplificación hebrea A1–B2 + verificación NLI | Apache 2.0 (generador) / CC BY 4.0 (verificador) | Hugging Face, GGUF |
| `dicta-il/DictaLM-3.0-1.7B-Instruct` | 1,7 B (aprox.) | no disponible | Instrucción general en hebreo | Apache 2.0 | Hugging Face |
| `dicta-il/dictalm2.0-instruct-GGUF` | no disponible | no disponible | Instrucción en hebreo, GGUF | Apache 2.0 | Hugging Face |
| `ronke21/hebnli-neodictabert` | no disponible | no disponible | NLI en hebreo (encoder) | CC BY 4.0 | Hugging Face |

La comparación directa de rendimiento no es posible porque no se han publicado benchmarks en la información disponible. La diferencia principal frente a DictaLM-3.0 es la especialización: el modelo aquí descrito está afinado para simplificación controlada por nivel y acompañado de un verificador de factualidad, mientras que el base es de propósito general.

## Limitaciones y advertencias

- El modelo solo cubre hebreo; no debe esperarse calidad en otros idiomas.
- Los pares de entrenamiento se destilaron de `google/gemma-3-27b-it`, cuyos términos de uso y política de usos prohibidos pueden afectar a la redistribución y al uso del derivado, pese a la licencia Apache 2.0 del modelo base.
- El verificador NLI está bajo CC BY 4.0, lo que exige atribución y difiere de la licencia del generador; conviene revisar ambas por separado antes de un uso comercial.
- Riesgo de alucinación y de corrupción semántica en la simplificación: la propia existencia de la etapa NLI sugiere que el generador puede introducir alteraciones de significado; el verificador mitiga pero no elimina el problema.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad ni comparaciones objetivas con alternativas.
- Se desconoce la longitud de contexto soportada, lo que limita la planificación para documentos largos.
- El proyecto tiene un volumen de descargas bajo (144) y ningún "like", lo que reduce la evidencia de validación por la comunidad.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epshteinmatthew/hebrew-simplify
- Repositorio del proyecto: https://github.com/epshteinmatthew/hebrew-simplify
- Modelo base generativo: https://huggingface.co/dicta-il/DictaLM-3.0-1.7B-Instruct
- Modelo base del verificador: https://huggingface.co/ronke21/hebnli-neodictabert
- Modelo NeoDictaBERT: https://huggingface.co/dicta-il/neodictabert
- Modelo auxiliar DictaLM 2.0 Instruct GGUF: https://huggingface.co/dicta-il/dictalm2.0-instruct-GGUF
- Modelo Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Informe técnico DictaLM 3.0: https://www.dicta.org.il/publications/DictaLM_3_0___Techincal_Report.pdf
- Paper DictaLM 2.0 (arXiv 2407.07080): https://arxiv.org/abs/2407.07080
- Paper NeoDictaBERT (arXiv 2510.20386): https://arxiv.org/abs/2510.20386
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
