# DICPlay/RusMind-Zernyshko-2.0

## Resumen

RusMind Zernyshko 2.0 es un modelo de lenguaje compacto de 342 millones de parametros desarrollado por DICPlay, entrenado desde cero y especializado en ruso. Forma parte de la familia RusMind, una linea de modelos de tamano creciente (desde Zernyshko hasta Znanie) que el autor presenta como "IA nacional" rusa. El modelo emplea una arquitectura transformer decoder con RMSNorm, RoPE, SwiGLU y atencion GQA con proporcion 16/4, con 26 capas de 1024 dimensiones y un tokenizador propio de 48.000 tokens entrenado sobre texto ruso.

El modelo resuelve el problema de disponer de un LLM ligero, totalmente offline y ejecutable en portatil o telefono, con capacidades practicas de aritmetica, generacion de codigo, salida en JSON y llamada a herramientas (tool calling). Su ventana de contexto es de 4096 tokens y su formato de dialogo es ChatML. El entrenamiento se realizo sobre 4.500 millones de tokens procedentes de Wikipedia en ruso, web rusa, dialogos propios, codigo y tareas, seguido de un ajuste fino orientado a habilidades practicas.

Es relevante por su caracter "from scratch": pesos, tokenizador y datos son propios, y el autor documenta la curva de perdida del entrenamiento para respaldar esa afirmacion. Su tamano reducido (685 MB en bf16) lo hace adecuado para despliegue en hardware de consumo, aunque su rendimiento absoluto es muy limitado y su licencia restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RMSNorm, RoPE, SwiGLU, GQA 16/4) |
| Parametros totales | 342.283.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay), licencia propia |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de 26 capas con anchura 1024, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y atencion con query agrupada (GQA) en proporcion 16/4. El tokenizador es propio, con un vocabulario de 48.000 tokens entrenado especificamente sobre texto ruso, lo que lo diferencia de los vocabularios derivados de Llama. La implementacion del modelo es propia (`modeling_rusmind_ai.py`), una reimplementacion en PyTorch sin clases de otras arquitecturas, lo que obliga a usar `trust_remote_code=True` al cargarlo con transformers.

El entrenamiento se realizo desde cero sobre 4.500 millones de tokens que combinan Wikipedia en ruso, web rusa, dialogos propios, codigo y tareas. Posteriormente se aplico un ajuste fino orientado a habilidades practicas: calculo aritmetico, generacion de codigo, salida estructurada en JSON, traduccion, llamada a herramientas, cortesia y calibracion de la honestidad (decir "no lo se" cuando corresponde). El autor documenta la curva de perdida (perdida 9,13 en el paso 50, frente a aproximadamente 10,8 de una inicializacion aleatoria con vocabulario de 48.000) y publica el registro completo de entrenamiento como evidencia de que no se partio de pesos preentrenados. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ruso con formato de dialogo ChatML.
- Razonamiento aritmetico basico y resolucion de problemas verbales sencillos (sumas, calculo de velocidad, etc.).
- Generacion de codigo, segun la model card.
- Salida estructurada en JSON a partir de instrucciones en lenguaje natural.
- Llamada a herramientas (tool calling): emite objetos JSON con nombre de herramienta y argumentos.
- Traduccion (mencionada entre las habilidades de ajuste fino, sin detalle de pares de idiomas).
- Calibracion de honestidad: el modelo declara desconocimiento cuando no sabe.
- Capacidad de ejecucion totalmente offline en dispositivos de consumo.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional offline en ruso: el modelo puede gestionar dialogos multi-turno con hasta 4096 tokens de contexto en un portatil o telefono sin conexion, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Extraccion de datos estructurados: convertir texto libre en JSON (por ejemplo, extraer producto y precio de una frase) para pipelines de procesamiento de documentos o formularios.
- Enrutamiento de herramientas en agentes ligeros: dado un conjunto de funciones disponibles, el modelo emite la llamada JSON con los argumentos correctos, lo que permite construir agentes simples de bajo coste.
- Prototipado educativo de LLM: al ser un modelo from scratch de 342 M con pesos y codigo abiertos, sirve para estudiar el entrenamiento, la tokenizacion y la inferencia de un transformer desde sus fundamentos.
- Tareas de calculo y matematicas basicas en entornos embebidos: resolucion de operaciones aritmeticas y problemas verbales simples donde no se requiere un modelo grande.
- Generacion de codigo asistida en local para fragmentos pequenos, integrable en editores o scripts sin dependencia de la nube.
- Filtrado y clasificacion de texto en ruso en aplicaciones moviles, gracias a su reducido tamano (219 MB en Q4_K_M).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MERA 2.0 (puntuacion global) | 0,054 | Mejor de la linea Zernyshko segun el autor |
| Test practico interno (120 preguntas) | 74 puntos | Frente a 53,5 de la misma base antes del ajuste fino |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de MERA 2.0 y del test interno proceden del autor y no son directamente comparables con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB en bf16 (685 MB de pesos); en torno a 0,4 GB en GGUF Q8_0 (367 MB) y 0,25 GB en GGUF Q4_K_M (219 MB), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria compartida. Para despliegue en servidor, A100 o H100 no aportan ventaja por el tamano del modelo.
- Cabe en GPU de consumo y en CPU: disenado explicitamente para ejecucion offline en portatil y telefono.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp, LM Studio y Ollama mediante el repositorio GGUF oficial. Compatible con vLLM y TGI solo si se anade soporte para la arquitectura propia (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 2.0 | 342 M | 4096 | Ruso | RusMind License (comercial restringido) | Hugging Face, GGUF |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Multilingue | Apache 2.0 | Hugging Face, GGUF, Ollama |
| SmolLM2-360M | 360 M | 8192 | Ingles principalmente | Apache 2.0 | Hugging Face, GGUF |
| TinyLlama-1.1B | 1,1 B | 2048 | Ingles principalmente | Apache 2.0 | Hugging Face, GGUF |

Los modelos comparables de la misma escala (Qwen2.5-0.5B, SmolLM2-360M) ofrecen contextos mayores, licencias permisivas y soporte multilingue, pero no estan especializados en ruso ni entrenados desde cero con vocabulario propio. No se dispone de datos de rendimiento comparativo directo entre estos modelos y RusMind Zernyshko 2.0.

## Limitaciones y advertencias

- Rendimiento absoluto muy limitado: 342 M de parametros y una puntuacion MERA 2.0 de 0,054 indican capacidad reducida para tareas complejas de razonamiento.
- Entrenamiento de solo 4.500 millones de tokens, muy por debajo de los modelos de referencia de su escala, lo que limita la cobertura de conocimiento.
- Especializado exclusivamente en ruso; no se documenta soporte fiable de otros idiomas.
- Riesgo elevado de alucinacion en cuestiones factuales fuera del dominio de entrenamiento; la calibracion de honestidad es un objetivo declarado, no una garantia.
- Ventana de contexto de 4096 tokens, inferior a la de alternativas contemporaneas de tamano similar.
- Licencia restrictiva: uso gratuito solo para fines personales, no comerciales, de investigacion y evaluacion. El uso comercial, la reventa, la distribucion de versiones modificadas y la integracion en productos requieren contrato escrito con DICPlay.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_rusmind_ai.py` antes de usarlo en produccion.
- Los datos de rendimiento proceden del propio autor y no han sido verificados de forma independiente.
- La model card incluye afirmaciones de marketing ("IA nacional") que no deben tomarse como evaluacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0
- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0-GGUF
- Version 2.0.1 de Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Registro de entrenamiento: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0/blob/main/training/train_300m.log
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
