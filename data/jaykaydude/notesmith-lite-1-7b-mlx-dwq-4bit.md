# JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit

## Resumen

Notesmith-Lite-1.7B-MLX-DWQ-4bit es una cuantizacion de 4 bits en formato MLX (con cuantizacion DWQ) del modelo Notesmith-Lite-1.7B, un modelo afinado por JayKayDude para generar notas estructuradas a partir de transcripciones de audio, reuniones y memorandos de voz. Es el hermano pequeno de Notesmith-4B: comparte datos de entrenamiento y receta, pero parte de una base de 1,7B parametros (LiquidAI/LFM3-1.7B) pensada para velocidad y despliegue en dispositivos con poca memoria.

El modelo resuelve un problema muy concreto: convertir transcripciones con marcas de hablante en notas con resumen breve, secciones por tema, decisiones y elementos de accion en formato `Owner: task (deadline)`. Su relevancia practica esta en el despliegue local (Apple Silicon, llama.cpp) con un peso de 1,0 GB y un contexto de entrenamiento de hasta 32K tokens, lo que permite procesar grabaciones cortas y medianas sin salir del dispositivo.

La arquitectura subyacente es LFM3, un modelo hibrido de 24 capas con 13 capas de convolucion, 6 de atencion completa y 5 de atencion de ventana deslizante (ventana de 256). La cuantizacion DWQ de 4 bits reduce el peso de 3,5 GB (bf16) a 1,0 GB, con una divergencia KL respecto a bf16 de 0,53 frente a 0,70 de la cuantizacion de 4 bits convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 hibrida: 24 capas (13 convolucion, 6 atencion completa, 5 atencion de ventana deslizante de 256) |
| Parametros totales | 1,7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenamiento con ejemplos de hasta 32K tokens; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | MLX 4-bit con DWQ (esta ficha); tambien existe bf16 safetensors y GGUF Q4_K_M |
| Idiomas soportados | Ingles; espanol entrenado ligeramente |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (MLX); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, una arquitectura hibrida que combina capas de convolucion con atencion completa y atencion de ventana deslizante. Este diseno reduce el coste computacional frente a un transformer de atencion completa pura, algo coherente con el objetivo de velocidad del modelo. El contexto de entrenamiento llega a 32K tokens, aunque la arquitectura soporta hasta 262K.

El entrenamiento se realizo en dos fases segun la model card: primero un ajuste supervisado (SFT) y despues un ajuste de preferencias. Segun los datos del autor, la fase de SFT por si sola igualo la cobertura de hechos clave del LFM3-1.7B sin afinar (75,4% frente a 75,0%) mientras reducia a la mitad las afirmaciones inventadas; el ajuste de preferencias aporto las mejoras adicionales. El modelo se entreno con las etiquetas think desactivadas en todas las tareas (`enable_thinking=False`), aunque la plantilla de chat de LFM3 piensa por defecto. La cuantizacion DWQ se valido frente al modelo completo en ejemplos reservados, con una divergencia KL de 0,53 respecto a bf16 (frente a 0,70 de la cuantizacion de 4 bits estandar) y una coincidencia top-1 del 70% (frente al 66%).

## Capacidades

- Generacion de notas estructuradas a partir de transcripciones: resumen breve, secciones por tema, decisiones y elementos de accion en formato `Owner: task (deadline)`.
- Procesamiento de transcripciones con marcas de hablante, una intervencion por linea (`Speaker 1: ...`).
- Soporte de documentos adjuntos: se insertan tras una linea `---`, cada uno bajo una cabecera `Document "name" contents:`.
- Clasificacion del tipo de nota: 309 de 395 casos correctos segun los datos del autor.
- Capacidad multilingue limitada: ingles como idioma principal y espanol entrenado ligeramente.
- Modo de razonamiento desactivado por defecto en todas las tareas; la plantilla de chat admite el parametro `enable_thinking`.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Memorandos de voz: genera una nota limpia y rapida a partir de una grabacion corta, con una cobertura de hechos clave del 96,6% (frente al 97,3% del 4B sin afinar). Es el caso donde el modelo rinde mas cerca de su hermano mayor.
- Reuniones y llamadas cortas: extrae decisiones y elementos de accion con responsable y fecha limite en el formato `Owner: task (deadline)`, lo que permite volcar las tareas directamente a un gestor de tareas.
- Despliegue local en Apple Silicon: con 1,0 GB de peso en MLX 4-bit, cabe en portatiles Mac y permite procesar grabaciones sin enviar datos a la nube, relevante para contenido confidencial.
- Procesamiento por lotes de alto rendimiento: el autor indica que es aproximadamente el doble de rapido que el 4B, por lo que resulta adecuado para pipelines que procesan muchas grabaciones cortas en paralelo.
- Clasificacion previa de notas: el modelo distingue el tipo de nota (309 de 395 aciertos) antes de aplicar la plantilla de sistema correspondiente, util como paso de enrutamiento en un pipeline de transcripcion.
- Integracion en servidor llama.cpp: mediante `llama-server` con contexto de 32768 tokens y los parametros de generacion recomendados, se puede exponer como API local para una aplicacion de toma de notas.
- Resumen de documentos adjuntos a una transcripcion: el formato de prompt admite documentos tras una linea `---`, lo que permite combinar la grabacion con material de apoyo en una sola peticion.

## Benchmarks y rendimiento

Evaluacion del autor sobre 60 grabaciones reservadas en siete tipos de nota, juzgadas a ciegas por un juez LLM que no conocia el modelo autor:

| Metrica | Notesmith-Lite-1.7B | Solo SFT | NeoHorse-1-4B (4B sin afinar) |
|---|---|---|---|
| Cobertura de hechos clave | 79,7% | 75,3% | 90,0% |
| Errores por nota | 5,42 | 7,02 | 4,20 |
| Errores graves por nota | 1,72 | 2,20 | 0,88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1-5) | 3,40 | 3,08 | 4,15 |
| Posicion media (de 3 modelos) | 2,05 | 2,48 | 1,37 |

Datos adicionales reportados por el autor:

- Por tipo de nota: memorandos de voz con 96,6% de cobertura (4B sin afinar: 97,3%); conversaciones y clases quedan 20 puntos o mas por debajo del 4B.
- Grabaciones largas (32-128K tokens): aproximadamente el 35% de los hechos clave conservados (Notesmith-4B: 55%).
- Clasificacion del tipo de nota: 309 de 395.
- Cuantizacion: divergencia KL de 0,53 respecto a bf16 (4-bit estandar: 0,70); coincidencia top-1 del 70% (4-bit estandar: 66%).
- Estas cifras provienen del GGUF Q4_K_M; el build MLX DWQ se valido frente al modelo completo en ejemplos reservados, no en los paneles de evaluacion.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,0 GB en MLX 4-bit DWQ; la version bf16 ocupa 3,5 GB y la GGUF Q4_K_M 1,1 GB.
- GPU recomendadas: Apple Silicon para MLX (el autor indica que requiere mlx-lm con soporte LFM3, GitHub main desde el 16 de diciembre de 2026, o la primera release posterior; en Swift, mlx-swift-lm 3.33.0 o superior). Para GGUF, cualquier build de llama.cpp con soporte LFM3 (finales de octubre de 2026 o posterior). No se especifican GPU NVIDIA concretas en la informacion disponible.
- Cabida en GPU de consumo: por tamano (1,0-1,1 GB en 4 bits) es viable en GPU de consumo, aunque los datos disponibles se centran en Apple Silicon y llama.cpp.
- Opciones de despliegue: mlx-lm (Python), mlx-swift-lm (Swift), llama.cpp / llama-server (GGUF) y Transformers con `trust_remote_code=True` (bf16). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el autor afirma que es aproximadamente el doble de rapido que Notesmith-4B; no se publican cifras absolutas de tokens por segundo.
- Parametros de generacion recomendados: `enable_thinking=False`, temperatura 0,1, top-k 50, penalizacion de repeticion 1,1 y hasta 4096 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura de hechos clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B-MLX-DWQ-4bit | 1,7B | 32K entrenamiento (262K arquitectura) | 79,7% | LFM Open License v1.0 | Hugging Face (MLX, GGUF, bf16) |
| Notesmith-4B | no disponible (4B por nombre) | no disponible | 55% en grabaciones de 32-128K | no disponible | Hugging Face |
| NeoHorse-1-4B (4B sin afinar) | no disponible (4B por nombre) | no disponible | 90,0% | no disponible | no disponible |
| LiquidAI/LFM3-1.7B (base sin afinar) | 1,7B | 32K entrenamiento (262K arquitectura) | 75,0% en el panel de SFT | LFM Open License v1.0 | Hugging Face |

Nota: la comparativa con NeoHorse-1-4B y Notesmith-4B se basa en las cifras del panel del autor; los datos de licencia y contexto de esos modelos no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- En grabaciones largas, conversaciones y clases el modelo captura notablemente menos hechos que el 4B: en el rango de 32-128K tokens solo conserva aproximadamente el 35% de los hechos clave. El autor recomienda usar el 4B en esos casos.
- Riesgo de alucinacion: 28 afirmaciones inventadas en 60 notas, frente a 84 del 4B sin afinar; es su mejor metrica relativa, pero sigue habiendo invenciones.
- Cobertura de hechos clave inferior al 4B sin afinar (79,7% frente a 90,0%) y utilidad media inferior (3,40 frente a 4,15).
- El espanol solo esta entrenado ligeramente; el ingles es el idioma principal. No se garantiza calidad en espanol.
- Licencia LFM Open License v1.0: es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- El modelo requiere builds recientes de mlx-lm o llama.cpp con soporte LFM3; versiones anteriores no cargaran la arquitectura.
- La plantilla de chat de LFM3 piensa por defecto; es imprescindible pasar `enable_thinking=False` para el comportamiento esperado.
- Las cifras de rendimiento provienen del GGUF Q4_K_M, no de esta cuantizacion MLX DWQ, que solo se valido mediante divergencia KL y coincidencia top-1.
- El recuento de parametros no esta verificado; el tamano de 1,7B procede del nombre del modelo.
- El modelo esta especializado en generacion de notas; no se documentan capacidades generales de codigo, matematicas, tool calling ni agentes.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit
- Modelo base en precision completa: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Version GGUF: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF
- Hermano mayor Notesmith-4B: https://huggingface.co/JayKayDude/Notesmith-4B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Formato de prompt de Notesmith-4B: https://huggingface.co/JayKayDude/Notesmith-4B#prompt-format
- Definicion de metricas: https://huggingface.co/JayKayDude/Notesmith-4B#performance
