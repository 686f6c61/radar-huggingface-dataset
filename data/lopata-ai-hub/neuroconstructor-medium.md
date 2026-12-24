# LOPATA-AI-Hub/neuroconstructor-medium

## Resumen

LOPATA Neuroconstructor · Medium es un paquete especialista local y multimodal creado por LOPATA-AI-Hub, disenado para una tarea muy concreta: seleccionar una de cuatro celdas de una pantalla 2x2 a partir de una instruccion breve y dos grabaciones de audio en formato WAV PCM mono. El modelo devuelve la posicion de la celda elegida, con 0 en la esquina superior izquierda.

No se trata de un modelo de lenguaje generativo clasico, sino de un ensamblaje de diez componentes preentrenados (Qwen3-ASR-0.6B para reconocimiento de voz, Qwen3-VL-2B-Instruct para caracteristicas visuales, Paddle OCR, Florence-2, OmniParser y un encoder de frases multilingue) unidos mediante conexiones aprendidas en un unico artefacto de 10.181.055.906 bytes en formato propietario `.lopatanet`.

Su relevancia radica en que demuestra un enfoque de "neuroconstructor": componentes abiertos de terceros fusionados y ajustados para ejecutarse de forma completamente offline en un PC local, con una mejora medida de 13/32 a 23/32 en un conjunto de 32 tareas reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje multimodal de componentes preentrenados (ASR, vision-lenguaje, OCR, detector de iconos, encoder de frases) con conexiones aprendidas |
| Parametros totales | no disponible (el artefacto ocupa 10.181.055.906 bytes; no se desglosa el recuento de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | component-specific (other), con condiciones por componente en ATTRIBUTION.md |
| Formato de pesos | `.lopatanet` (paquete propietario, formato 2, exportado desde LOPATA 0.9.3-dev) |

## Arquitectura y entrenamiento

El paquete integra diez modelos base: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` para representacion textual, `Qwen/Qwen3-ASR-0.6B` para audio, `microsoft/OmniParser-v2.0`, `microsoft/Florence-2-base` y `Florence-2-base-ft` para vision, tres componentes PaddleOCR (`PP-OCRv5_mobile_det`, `en_PP-OCRv5_mobile_rec`, `eslav_PP-OCRv5_mobile_rec`) y `PaddleOCR-VL` para deteccion de iconos y lectura de texto y estructura, y `Qwen/Qwen3-VL-2B-Instruct` para caracteristicas visuales. Sobre estos componentes se aprenden conexiones que se fusionan en un unico archivo ejecutable offline.

El entrenamiento se realizo sobre un conjunto sintetico de 64 ejemplos de entrenamiento, 24 de validacion y 32 comandos reservados para evaluacion. Se completaron seis ciclos de ajuste; para la exportacion se eligio el ciclo 1 en funcion de los 24 ejemplos de validacion. En las 32 tareas reservadas, la ejecucion independiente obtuvo 13/32 y la version fusionada 23/32; en 48 y 64 tareas nuevas se obtuvieron 27 y 32 aciertos respectivamente. La latencia media con los modelos cargados paso de 2,74 a 2,50 segundos por tarea en un equipo con i9-13900KF y RTX 4090.

## Capacidades

- Reconocimiento de voz en ruso e ingles sobre audio WAV PCM mono mediante Qwen3-ASR-0.6B.
- Comprension visual de una pantalla 2x2 con cuatro iconos y deteccion de sus posiciones.
- Lectura de texto y estructura de documentos e iconos mediante componentes PaddleOCR y Florence-2.
- Seleccion de celda a partir de una instruccion corta y dos audios comparados.
- Ejecucion completamente offline una vez instaladas las dependencias locales.
- Paquete fusionado en un unico archivo `.lopatanet` con conexiones aprendidas mas los componentes originales atribuidos.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Interfaces de accesibilidad por voz: un usuario dicta una instruccion y dos audios de referencia, y el sistema identifica que celda de una cuadricula 2x2 debe activarse, util en paneles de control con cuatro botones.
- Automatizacion de escritorio local sin conexion: el paquete puede ejecutarse en un PC aislado para elegir entre cuatro opciones visuales a partir de comandos hablados, sin enviar audio ni imagenes a la nube.
- Evaluacion de ensamblajes multimodales: sirve como banco de pruebas reproducible para medir como la fusion de componentes preentrenados mejora tareas de seleccion visual-audio respecto a la ejecucion independiente (13/32 frente a 23/32).
- Prototipado de asistentes de voz para personas con movilidad reducida: la seleccion de una de cuatro celdas mediante voz y audio de referencia cubre interacciones basicas con menus de cuatro opciones.
- Investigacion sobre "neuroconstructores": permite estudiar el coste de transferencia (2.144 bytes por tarea contabilizados en mensajes del grafo, excluyendo la subida de imagen, el trafico del subproceso OCR y la sobrecarga del driver) y la latencia de paquetes fusionados.
- Demostraciones interactivas de IA local: el espacio de Hugging Face permite escuchar y comparar respuestas del paquete con el ejemplo de dos audios incluido en la documentacion de ejecucion.

## Benchmarks y rendimiento

| Evaluacion | Ejecucion independiente | Paquete fusionado |
|---|---|---|
| Tareas reservadas (32) | 13/32 | 23/32 |
| Tareas nuevas (48) | no disponible | 27 |
| Tareas nuevas (64) | no disponible | 32 |
| Latencia media por tarea | 2,74 s | 2,50 s |

Equipo de medida: i9-13900KF con RTX 4090. Coste de transferencia contabilizado: 2.144 bytes por tarea en mensajes del grafo, sin incluir la subida de imagen original, el trafico del subproceso OCR ni la sobrecarga del driver.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 10,2 GB, por lo que se necesita al menos ese espacio en disco y VRAM proporcional al cargar los componentes en memoria.
- GPU de referencia empleada en las pruebas: RTX 4090 (equipo con i9-13900KF).
- Compatibilidad con GPU de consumo: la RTX 4090 es una GPU de consumo y fue el hardware de medida, por lo que el paquete cabe en esa clase de GPU; no se documentan pruebas en GPU de gama inferior.
- Opciones de despliegue: runtime `lopata-neuro` 1.2.0 con instrucciones en RUN.md; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 2,50 segundos por tarea tras cargar los modelos (2,74 segundos en la version independiente).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (paquetes especialistas fusionados para seleccion de celdas por voz y vision).

## Limitaciones y advertencias

- Alcance muy restringido: una unica tarea sintetica de seleccion de iconos en una cuadricula 2x2, con instrucciones y audios de referencia; no es un modelo de proposito general.
- Evaluacion limitada: 64 ejemplos de entrenamiento, 24 de validacion y 32 comandos reservados, en un unico PC fisico.
- Idiomas limitados a ruso e ingles; no hay soporte documentado de castellano.
- Licencia "component-specific": cada componente incluido tiene sus propios terminos recogidos en ATTRIBUTION.md, por lo que el uso comercial exige revisar las condiciones de cada modelo base.
- Riesgo de alucinacion y sesgo: no evaluado en la informacion disponible; al basarse en OCR y reconocimiento de voz, los errores de transcripcion o lectura pueden propagarse a la seleccion final.
- Dependencia de un runtime propietario (`lopata-neuro` 1.2.0) y de un formato de paquete especifico (`.lopatanet`), lo que limita la portabilidad frente a formatos estandar como safetensors o GGUF.
- El contador de transferencia de 2.144 bytes por tarea no incluye la subida de la imagen original, el trafico del subproceso OCR ni la sobrecarga del driver, por lo que el coste real de comunicacion es mayor.
- Integridad del artefacto verificable mediante SHA-256 `43fa7ce4fc61f6ffc2ae758e4a5ab526d4cb3edde8413ee97e7a1c337f778f89`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-medium
- Descarga del paquete `.lopatanet`: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-medium/resolve/main/LOPATA-medium-6.lopatanet?download=true
- Espacio de estudio y comparacion de respuestas: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study
- Instrucciones de ejecucion: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/RUN.md
- Estudio y ajustes: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/STUDY.md
- Atribucion de componentes y terminos: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-medium/blob/main/ATTRIBUTION.md
- Repositorio LOPATA en GitHub: https://github.com/PiTrolKun/LOPATA
- Perfil GitHub de PiTrolKun: https://github.com/PiTrolKun
- YouTube: https://youtube.com/@lopata_ai_hub
- VK: https://vk.ru/lopata_ai_localhub
- Telegram: https://t.me/LOPATA_AI_Hub
