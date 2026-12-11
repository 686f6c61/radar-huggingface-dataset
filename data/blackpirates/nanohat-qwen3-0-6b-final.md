# blackpirates/nanohat-qwen3-0.6b-final

## Resumen

NanoHat-0.6B es un modelo de lenguaje ultracompacto de 0,6 mil millones de parámetros, desarrollado por el usuario blackpirates, especializado en la traducción de instrucciones en lenguaje natural a llamadas de sistema estructuradas (tool calling) para el harness de Linux NanoHat sobre Fedora Workstation. Se trata de un fine-tuning de Qwen/Qwen3-0.6B orientado a un dominio muy concreto: convertir peticiones coloquiales en payloads JSON de etiquetas tool_call que el CLI en Python del harness ejecuta localmente.

El modelo no opera de forma autónoma, sino bajo demanda, cuando el usuario lo invoca. Su relevancia radica en que demuestra que un SLM de menos de 600 millones de parámetros puede alcanzar tasas de acierto en selección de herramienta superiores al 99 % en un conjunto de evaluación de 299 consultas, con latencias P50 cercanas a los 600 ms en hardware de borde. Esto lo convierte en un caso práctico de inferencia local para automatización de sistemas operativos sin dependencia de la nube.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face y en la model card del autor. Los datos de benchmarks proceden de la evaluación interna del propio autor contra el modelo base, por lo que deben interpretarse como resultados autoinformados y no como una comparación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ha sometido a un fine-tuning específico para tool calling en el dominio de administración de sistemas Linux. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. El autor describe el resultado como un modelo que emite payloads `<tool_call>` en JSON o respuestas en texto plano para preguntas generales de Linux, aritmética y rechazos de seguridad.

La innovación principal no reside en la arquitectura, sino en el contrato de herramientas: el harness inyecta un esquema de 10 herramientas y el modelo ha sido ajustado para respetar ese contrato con alta fidelidad. La model card menciona un modo de razonamiento con etiquetas think que, activado, mejora la precisión canónica (93,98 % frente a 88,63 % con el modo desactivado) a costa de duplicar aproximadamente la latencia P50 (1307,6 ms frente a 595,7 ms). No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de llamadas a herramientas en formato JSON estructurado (tool calling y function calling) contra un esquema fijo de 10 herramientas de sistema Linux.
- Encadenamiento de múltiples herramientas en secuencias (multi-tool chains), con una tasa de cobertura parcial del 100 % en el benchmark del autor cuando el modo think está activo.
- Respuestas en texto plano para preguntas generales sobre Linux y operaciones aritméticas.
- Rechazo de peticiones destructivas o inseguras (tasa de rechazo del 100 % reportada en la versión v4.1.2).
- Modo de razonamiento con etiquetas think, activable o desactivable.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni agentes autónomos en segundo plano.

## Casos de uso

- Automatización de tareas de administración en Fedora Workstation: el modelo traduce peticiones como «muéstrame el uso de disco» en una llamada estructurada que el harness ejecuta localmente, sin que el usuario escriba comandos.
- Asistente de terminal bajo demanda: integrado en el CLI de NanoHat, permite a desarrolladores invocar operaciones del sistema en lenguaje natural con latencia inferior a un segundo en hardware de borde.
- Enrutamiento de intenciones en pipelines de automatización: al emitir JSON estricto, sus salidas pueden parsearse directamente por orquestadores que deciden qué herramienta ejecutar.
- Filtrado de seguridad en operaciones de sistema: el modelo rechaza peticiones destructivas, lo que permite usarlo como primera capa de validación antes de ejecutar comandos privilegiados.
- Despliegue en dispositivos con recursos limitados: al caber en cuantización GGUF en equipos de consumo, sirve para entornos sin GPU dedicada o sin conexión a la nube.
- Educación y formación en Linux: responde preguntas generales sobre el sistema y muestra la llamada estructurada correspondiente, útil en entornos de aprendizaje.
- Prototipado de agentes de sistema operativo: sirve como banco de pruebas para investigar tool calling de dominio específico con modelos pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos siguientes proceden de la evaluación autoinformada del autor sobre 299 consultas no vistas (239 de herramientas y 60 conversacionales, aritméticas y de seguridad), ejecutadas a través del harness NanoHat. No son resultados de una evaluación independiente.

| Metrica | Qwen3-0.6B base (think OFF) | NanoHat v4.1.2 (think OFF) | NanoHat v4.1.2 (think ON) |
|---|---|---|---|
| Tasa de formato tool_call nativo (239) | 82,43 % | 100,0 % | 100,0 % |
| Coincidencia exacta de herramienta (239) | 66,95 % | 92,89 % | 96,65 % |
| Coincidencia canónica de argumentos (239) | 51,05 % | 85,77 % | 92,89 % |
| Coincidencia estricta de argumentos (239) | 41,84 % | 84,94 % | 89,96 % |
| Tasa de llamadas duplicadas (menor es mejor) | 0,84 % | 0,84 % | 0,00 % |
| Tasa de paso en sandbox (239) | 73,64 % | 99,58 % | 99,58 % |
| Precisión canónica combinada (299) | 60,87 % | 88,63 % | 93,98 % |
| Latencia P50 | 580,4 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 1001,1 ms | 2518,2 ms |

En el desglose por intención, la versión v4.1.2 con think activo alcanza un 99,04 % de coincidencia exacta en consultas de una sola herramienta (209 consultas) y un 80,00 % de coincidencia exacta de secuencia en cadenas multi-herramienta (30 consultas). El modelo base obtiene un 73,68 % y un 20,00 % respectivamente en esos mismos buckets con think desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,2 GB solo para pesos; en cuantización GGUF de 4 bits, del orden de 400-500 MB, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; para GGUF cuantizado, es viable en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y Ollama (el autor publica el modelo en el registro de Ollama como asimansari-o/nanohat), además de transformers y text-generation-inference según los tags del repo.
- Latencia y throughput: el autor reporta P50 de 595,7 ms y P95 de 1001,1 ms con think desactivado en su hardware de evaluación; no se especifican las características exactas de dicho hardware ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B (v4.1.2) | 596 M | no disponible | Tool calling para Linux | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-0.6B | 596 M | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros SLM de tool calling de menos de 1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más significativa es contra su modelo base Qwen3-0.6B: NanoHat mejora la coincidencia exacta de herramienta del 66,95 % al 92,89 % (think OFF) y la precisión canónica combinada del 60,87 % al 88,63 %, según los datos del autor. No se dispone de comparaciones independientes con otros SLM especializados en tool calling.

## Limitaciones y advertencias

- El modelo está ajustado a un contrato fijo de 10 herramientas del harness NanoHat; fuera de ese esquema su utilidad se reduce drásticamente.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; deben tomarse con cautela.
- El soporte de idiomas se limita al inglés según los metadatos; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Riesgo de alucinación en consultas no relacionadas con herramientas: el autor reporta una tasa de alucinación espuria de herramienta del 0,00 % con think OFF en v4.1.2, pero versiones anteriores mostraron hasta un 16,67 %.
- El modo think duplica la latencia y puede no ser adecuado para aplicaciones con requisitos estrictos de tiempo real.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo depende del harness Python externo para ejecutar comandos, lo que añade una superficie de riesgo de seguridad en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias más allá del conjunto de seguridad del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackpirates/nanohat-qwen3-0.6b-final
- Repositorio del harness NanoHat: https://github.com/asimansari-git/NanoHat
- Modelo en el registro de Ollama: https://ollama.com/asimansari-o/nanohat
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
