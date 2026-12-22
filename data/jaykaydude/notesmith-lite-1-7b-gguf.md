# JayKayDude/Notesmith-Lite-1.7B-GGUF

## Resumen

Notesmith-Lite-1.7B-GGUF es la version cuantizada en Q4_K_M del modelo Notesmith-Lite-1.7B, desarrollado por JayKayDude. Se trata de un ajuste fino del modelo base LiquidAI/LFM3-1.7B, especializado en generar notas estructuradas (resumen breve, secciones por tema, decisiones y elementos de accion) a partir de transcripciones de reuniones, llamadas, memorandos de voz y clases. El modelo esta disenado para ejecucion local en dispositivos con recursos limitados, y su distribucion en GGUF facilita su despliegue con llama.cpp.

La arquitectura LFM3 combina capas de convolucion con atencion completa y atencion de ventana deslizante (ventana de 256), con 24 capas en total. El modelo fue entrenado con ejemplos de hasta 32K tokens, aunque la arquitectura admite hasta 262K. Esta version cuantizada ocupa 1,1 GB en disco y esta orientada a escenarios de baja memoria o alto rendimiento donde el modelo hermano Notesmith-4B resulta demasiado lento o grande.

Su relevancia actual radica en que ofrece una alternativa ligera para tareas de resumen de reuniones en local, con soporte para ingles y espanol (este ultimo entrenado de forma ligera), y con un formato de salida estructurado que facilita su integracion en flujos de productividad personal o empresarial sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3: 24 capas, 13 de convolucion, 6 de atencion completa y 5 de atencion de ventana deslizante (ventana 256) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento con ejemplos de hasta 32K tokens; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base dispone de bf16 safetensors y MLX 4-bit DWQ |
| Idiomas soportados | Ingles; espanol entrenado de forma ligera |
| Licencia | LFM Open License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (Q4_K_M); el modelo base en safetensors bf16 y MLX 4-bit |

## Arquitectura y entrenamiento

El modelo se basa en LFM3, una arquitectura hibrida que combina capas de convolucion (13) con capas de atencion completa (6) y capas de atencion de ventana deslizante (5, con ventana de 256 tokens). Esta combinacion busca reducir el coste computacional de la atencion en secuencias largas manteniendo la capacidad de modelar dependencias locales y globales. El modelo fue entrenado con ejemplos de hasta 32K tokens, aunque la arquitectura subyacente acepta hasta 262K.

El ajuste fino de Notesmith-Lite-1.7B se realizo con los mismos datos y receta que Notesmith-4B, sobre una base de 1.7B optimizada para velocidad. El proceso incluyo una etapa de SFT (supervised fine-tuning) seguida de preference tuning. Segun la model card, en un panel anterior la etapa de SFT por si sola igualo la cobertura del LFM3-1.7B sin ajustar (75,4% frente a 75,0%) mientras reducia a la mitad las afirmaciones inventadas; el preference tuning anadio las mejoras posteriores. El modo de razonamiento (thinking) esta desactivado para todas las tareas, y se recomienda explicitamente `enable_thinking=False` en la generacion, ya que la plantilla de chat de LFM3 activa el razonamiento por defecto.

## Capacidades

- Generacion de notas estructuradas a partir de transcripciones: resumen breve, secciones por tema, decisiones y elementos de accion con formato `Owner: task (deadline)`.
- Procesamiento de memorandos de voz, reuniones cortas, llamadas, conversaciones y clases.
- Soporte de transcripciones con multiples hablantes (formato `Speaker 1: ...` por linea).
- Adjuntado de documentos externos mediante una linea `---` y cabeceras `Document "name" contents:`.
- Clasificacion del tipo de nota (309 de 395 aciertos en la evaluacion reportada).
- Capacidades multilingues limitadas: ingles como idioma principal y espanol entrenado de forma ligera.
- Modo de razonamiento (thinking) disponible en la arquitectura base pero desactivado por defecto para todas las tareas de Notesmith.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Memorandos de voz: el modelo genera una nota limpia y rapida a partir de una grabacion breve, con una cobertura del 96,6% de los hechos clave (frente al 97,3% del 4B sin ajustar). Es adecuado para capturar ideas rapidas en movil o escritorio sin conexion.
- Reuniones cortas y llamadas: produce decisiones y elementos de accion con el formato `Owner: task (deadline)`, lo que facilita el seguimiento posterior en herramientas de gestion de tareas.
- Despliegue en dispositivos con poca memoria: al ocupar 1,1 GB en Q4_K_M, cabe en equipos con 4-8 GB de RAM y se ejecuta con llama.cpp, lo que permite procesar transcripciones localmente sin enviar datos sensibles a la nube.
- Flujos de alta concurrencia: su velocidad (aproximadamente el doble que el 4B, segun la model card) lo hace adecuado para procesar lotes de transcripciones en servidores modestos donde el 4B seria demasiado lento.
- Clasificacion y enrutado de notas: el modelo puede identificar el tipo de nota (309 de 395 aciertos) para dirigir la transcripcion a la plantilla de sistema adecuada en un pipeline de procesamiento.
- Resumen de documentos adjuntos: mediante el formato de documento adjunto, puede incorporar informacion de documentos externos a la nota generada, util en actas de reunion con material de apoyo.
- Aplicaciones de productividad personal en local: integracion en apps de notas o grabadoras que necesiten generar resumenes estructurados sin depender de APIs externas, con soporte para ingles y espanol basico.

## Benchmarks y rendimiento

Evaluacion sobre 60 grabaciones reservadas en siete tipos de nota, con un juez LLM ciego que desconocia el modelo autor:

| Metrica | Notesmith-Lite-1.7B | Solo SFT | NeoHorse-1-4B (4B sin ajustar) |
|---|---|---|---|
| Cobertura de hechos clave | 79,7% | 75,3% | 90,0% |
| Errores por nota | 5,42 | 7,02 | 4,20 |
| Errores graves por nota | 1,72 | 2,20 | 0,88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1-5) | 3,40 | 3,08 | 4,15 |
| Posicion media (de 3 modelos) | 2,05 | 2,48 | 1,37 |

Otros datos medidos:
- Por tipo de nota: memorandos de voz con 96,6% de cobertura (4B sin ajustar: 97,3%); conversaciones y clases quedan 20 puntos o mas por debajo del 4B.
- Grabaciones largas (32-128K tokens): aproximadamente el 35% de los hechos clave conservados (Notesmith-4B: 55%).
- Clasificacion del tipo de nota: 309 de 395.
- Velocidad: aproximadamente el doble que el 4B (el dato queda truncado en la model card).
- Divergencia KL del build MLX DWQ respecto a bf16: 0,53 (frente a 0,70 del 4-bit plano; acuerdo top-1 del 70% frente al 66%).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo Q4_K_M, mas overhead de contexto; con contexto de 32K se recomienda al menos 2-3 GB de memoria disponible.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-server) con soporte LFM3 (builds de finales de octubre de 2026 o posteriores); MLX para Apple Silicon (mlx-lm con soporte LFM3 desde el 16 de diciembre de 2026, o mlx-swift-lm 3.33.0+); Transformers con `trust_remote_code=True` para la version bf16.
- Latencia y throughput estimados: la model card indica una velocidad aproximadamente el doble que Notesmith-4B, pero el dato concreto queda truncado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (cobertura de hechos) |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B-GGUF | 1,7B | 32K entrenamiento / 262K arquitectura | LFM Open License v1.0 | GGUF Q4_K_M | 79,7% |
| Notesmith-4B | no disponible | no disponible | no disponible | no disponible | 90,0% (4B sin ajustar) / 97,3% en memorandos de voz |
| NeoHorse-1-4B (4B sin ajustar) | 4B | no disponible | no disponible | no disponible | 90,0% |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- En grabaciones largas (32-128K tokens) conserva solo aproximadamente el 35% de los hechos clave, frente al 55% de Notesmith-4B; para conversaciones y clases queda 20 puntos o mas por debajo del 4B.
- El espanol esta entrenado de forma ligera, por lo que la calidad en este idioma puede ser inferior a la del ingles.
- Riesgo de alucinacion: se registraron 28 afirmaciones inventadas en 60 notas, aunque es el mejor valor de los tres modelos comparados.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar los terminos del archivo LICENSE antes de desplegar en produccion.
- El modo de razonamiento (thinking) de la plantilla de chat de LFM3 esta activado por defecto; es obligatorio desactivarlo (`enable_thinking=False`) para obtener el comportamiento esperado del modelo.
- Los resultados de benchmarks provienen del build Q4_K_M GGUF; el build MLX DWQ se verifico con ejemplos reservados pero no se evaluo en los paneles.
- Requiere versiones recientes de las herramientas de inferencia con soporte LFM3 (llama.cpp de finales de octubre de 2026 o posterior, mlx-lm del 16 de diciembre de 2026 o posterior).

## Enlaces

- Repositorio GGUF: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF
- Modelo base (full precision): https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Version MLX 4-bit: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit
- Modelo hermano Notesmith-4B: https://huggingface.co/JayKayDude/Notesmith-4B
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: archivo LICENSE en el repositorio de Hugging Face
