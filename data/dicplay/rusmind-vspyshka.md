# DICPlay/RusMind-Vspyshka

## Resumen

RusMind Vspyshka (Вспышка, "destello" en ruso) es un modelo de lenguaje de 7.518.069.290 parámetros desarrollado por DICPlay, un proyecto que se presenta como "IA nacional" rusa. Se distribuye exclusivamente en formato GGUF y está diseñado para ejecución local en dispositivo (on-device), sin conexión a internet, en ordenadores de altas prestaciones y teléfonos de gama alta. Deriva del modelo base google/gemma-4-E4B-it, según declara el autor en los metadatos del repositorio.

El modelo se posiciona por su rendimiento en MERA v2, el benchmark independiente de referencia para modelos en ruso gestionado por el Alianza en el ámbito de la inteligencia artificial (con Sber, Yandex, MTS, VK, Gazprom Neft y RFDI entre sus fundadores). Según la model card, la versión 4.7 obtiene un 0,191 de puntuación global, lo que la situaría en segunda posición entre todos los modelos de hasta 10.000 millones de parámetros, solo por detrás de otro modelo de la misma familia (RusMind Sokol 4.7).

La relevancia del modelo radica en su enfoque: un tamaño contenido (7,5 B) con cuantizaciones desde 3,8 GB, orientado a ruso e inglés, con soporte declarado de llamada a herramientas y una licencia propia (rusmind-license) que requiere contacto con el autor para uso organizacional. El repositorio ocupa 167,8 GB e incluye todas las versiones guardadas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones desde 3,8 GB (niveles concretos no especificados) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | rusmind-license (license: other) |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo base declarado es google/gemma-4-E4B-it, del que hereda presumiblemente la estructura transformer, pero la model card no especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica relevante es el proceso de ajuste: el autor declara una mejora del 18 % en la puntuacion global de MERA v2 respecto a la version 4.5, y presenta la version 4.7 como la recomendada. Se menciona tambien un modo de razonamiento en el modelo hermano Sokol 4.7 (que "piensa paso a paso antes de responder"), pero no se confirma que Vspyshka incorpore ese modo. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento logico y resolucion de problemas (puntuacion 0,385 en la seccion de razonamiento de MERA v2).
- Correccion ortografica y de puntuacion en ruso (0,719 en SAGE, con 0,760 en signos de puntuacion).
- Respuestas adoptando la voz de personajes (0,537 en Characters).
- Comprension lexica y semantica: relacion palabra-texto (0,465 en LIMUR) y palabras con significados opuestos (0,373 en Enantiosemy).
- Llamada a herramientas y funciones (tool calling / function calling): 0,302 en GorillaHard, con seleccion correcta de herramienta en el 86 % de los casos y resistencia del 100 % a la suplantacion de instrucciones.
- Seguimiento de instrucciones complejas (0,300 en IFHard).
- Conocimiento de cultura y regiones de Rusia (0,228) y de tareas centradas en personas (0,257).
- Comprension del humor (0,196).
- Ejecucion local sin conexion en dispositivos de altas prestaciones y telefonos de gama alta.
- No se declaran capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think para este modelo concreto.

## Casos de uso

- Asistencia ortografica y de estilo en ruso: el modelo obtiene 0,719 en la tarea SAGE de MERA, por lo que resulta adecuado para corregir y puntuar textos en produccion editorial, periodistica o academica en ruso, ejecutandose localmente sin enviar el contenido a terceros.
- Atencion al cliente en ruso con privacidad: al funcionar on-device y sin internet, permite desplegar un asistente conversacional en entornos con requisitos de confidencialidad (banca, sanidad, administracion) sin depender de APIs externas.
- Agentes con llamada a herramientas: su 86 % de seleccion correcta de herramienta y su robustez frente a la suplantacion de instrucciones lo hacen apto para agentes que consultan APIs internas, bases de datos o sistemas de ticketing en flujos multi-paso.
- Educacion y tutoria: con buen rendimiento en razonamiento (0,385) y en tareas centradas en personas (0,257), puede emplearse como tutor de apoyo en ruso para explicar conceptos, resolver ejercicios y mantener conversaciones multi-turno.
- Generacion de codigo asistida en entornos locales: aunque no hay benchmarks de codigo publicados, el soporte de tool calling y su formato GGUF permiten integrarlo en asistentes de IDE o pipelines de CI/CD que necesiten un modelo ligero y offline para sugerencias y automatizacion.
- Procesamiento de documentos y clasificacion semantica: sus resultados en LIMUR (0,465) y Enantiosemy (0,373) lo hacen util para tareas de extraccion de relaciones palabra-texto, desambiguacion y organizacion de corpus en ruso.
- Aplicaciones moviles y de escritorio offline: con cuantizaciones desde 3,8 GB, puede empaquetarse en aplicaciones para telefonos de gama alta o portatiles sin conexion, ofreciendo generacion de texto y resumen local.
- Contenido creativo con personajes: su 0,537 en Characters permite usarlo en videojuegos, narrativa interactiva o chatbots de rol que requieran mantener una voz consistente.

## Benchmarks y rendimiento

Datos de MERA v2 (octubre de 2026) segun la model card del autor:

| Seccion MERA v2 | RusMind Vspyshka (7,5 B) | Qwen3.5-9B (9 B) | Gemma 4 E4B (8 B) | T-lite (8 B) | A-Vibe (8 B) |
|---|---|---|---|---|---|
| Puntuacion global | 0,191 | 0,186 | 0,170 | 0,130 | 0,113 |
| Razonamiento | 0,385 | 0,339 | 0,367 | 0,218 | 0,187 |
| Tareas centradas en personas | 0,257 | 0,218 | 0,172 | 0,169 | 0,132 |
| Cultura y regiones de Rusia | 0,228 | 0,118 | 0,199 | 0,196 | 0,171 |

| Comparativa con modelos mayores | RusMind Vspyshka (7,5 B) | RuadaptQwen3-32B (32 B) | Zero-Mistral (24 B) |
|---|---|---|---|
| Puntuacion global | 0,191 | 0,163 | 0,160 |
| Razonamiento | 0,385 | 0,342 | 0,213 |
| Tareas centradas en personas | 0,257 | 0,177 | 0,235 |

| Tarea especifica | Puntuacion |
|---|---|
| Correccion ortografica y de puntuacion (SAGE) | 0,719 (puntuacion: 0,760) |
| Respuestas como personajes (Characters) | 0,537 |
| Palabra-texto (LIMUR) | 0,465 |
| Palabras con significados opuestos (Enantiosemy) | 0,373 |
| Logica e ingenio (NewReasoning) | 0,330 |
| Preguntas de opcion multiple (RUBIN) | 0,328 |
| Llamada a herramientas (GorillaHard) | 0,302 (herramienta correcta 86 %, robustez ante suplantacion 100 %) |
| Instrucciones complejas (IFHard) | 0,300 |
| Comprension del humor (Humor) | 0,196 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; las cuantizaciones parten de 3,8 GB, por lo que una cuantizacion Q4 requerira aproximadamente 4-5 GB de VRAM o memoria unificada.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB deberian poder alojar cuantizaciones intermedias; para precision completa (unos 15 GB en FP16) seria necesaria una GPU de 16 GB o superior.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM usando cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mencionados en la model card para el modelo hermano Sokol) y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Vspyshka | 7,5 B | no disponible | 0,191 | rusmind-license | GGUF en Hugging Face |
| RusMind Sokol 4.7 | 8,9 B | no disponible | 0,279 | no disponible | Pesos completos y GGUF |
| Qwen3.5-9B | 9 B | no disponible | 0,186 | no disponible | Hugging Face |
| Gemma 4 E4B | 8 B | no disponible | 0,170 | no disponible | Hugging Face |
| T-lite (T-Bank) | 8 B | no disponible | 0,130 | no disponible | no disponible |

La comparativa se limita a los datos de MERA v2 aportados por el autor; no se dispone de informacion sobre contexto, licencia o rendimiento en otros benchmarks de los modelos alternativos.

## Limitaciones y advertencias

- La licencia rusmind-license es de tipo "other" y el autor indica que el uso organizacional requiere contactar con el para obtener una licencia; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El modelo esta optimizado para ruso e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Los benchmarks proceden de MERA v2 y de la propia model card del autor; no hay validacion independiente en benchmarks estandar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinacion inherente a los modelos de 7,5 B, especialmente en tareas de conocimiento factual y en dominios especializados.
- La puntuacion en humor (0,196) y en preguntas de opcion multiple (0,328) es baja, lo que sugiere limitaciones en matices y conocimiento general.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al estar orientado a contenido ruso, puede reflejar sesgos culturales de sus datos de entrenamiento.
- El repositorio ocupa 167,8 GB por acumular todas las versiones; conviene descargar solo la carpeta de la version 4.7.
- No se confirma que herede el modo de razonamiento con etiquetas think del modelo hermano Sokol.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Version 4.7 (carpeta de pesos): https://huggingface.co/DICPlay/RusMind-Vspyshka/tree/main/v4.7
- Demo y acceso web: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo hermano RusMind Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo de la gama inferior RusMind Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo RusMind Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo RusMind Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
