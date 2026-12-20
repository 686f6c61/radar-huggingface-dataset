# eschatialabs/Deixis-4B-GGUF

## Resumen

Deixis-4B-GGUF es la distribucion en formato GGUF para llama.cpp de Deixis-4B, un modelo multimodal pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs especializado en grounding de interfaces graficas: recibe una captura de pantalla y una instruccion en lenguaje natural y devuelve una accion concreta (un click con coordenadas, un bounding box, un arrastre o la respuesta "not found" si el elemento no esta visible).

El modelo resuelve el problema de la automatizacion de GUI cuando el arbol de accesibilidad no expone el control objetivo, algo habitual en aplicaciones web complejas, canvas o juegos. Funciona como componente de percepcion dentro de agentes de computer-use y automatizacion de escritorio; de hecho, es el modelo que utiliza localdive, la alternativa local y open source a OpenAI Skydive.

La relevancia actual reside en que ofrece grounding visual de calidad util en un tamano de 4B que cabe en GPU de consumo y en equipos edge, con soporte para seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y licencia Apache-2.0. El repositorio incluye cuantizaciones desde F16 (8,42 GB) hasta Q3_K_M (2,30 GB), con Q2_K descartada por degradacion severa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura base no detallada en la informacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (Q2_K descartada) |
| Idiomas soportados | ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision separado `mmproj-*.gguf` (F16 y Q8_0) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que es un modelo multimodal de tipo image-text-to-text con 4.205.751.296 parametros y que se distribuye como pesos GGUF para llama.cpp, con un proyector de vision independiente (`mmproj-*.gguf`) que debe acompanar a cada cuantizacion del modelo de texto. El repositorio ofrece dos proyectores: F16 (usado en las mediciones publicadas) y Q8_0 (mas pequeno, sin evaluacion propia).

El modelo esta especializado en una tarea muy concreta: localizar elementos en una captura de pantalla y emitir una accion en JSON estricto (`{"x": ..., "y": ...}`, un bounding box, un arrastre o `{"not_found": true}`). La model card indica que el resultado en llama.cpp F16 queda a menos de 1 punto del baseline en bf16 con Transformers en todas las metricas, lo que sugiere una cuantizacion cuidadosa. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Grounding de GUI: localiza elementos en capturas de pantalla a partir de una instruccion en lenguaje natural.
- Salida estructurada en JSON: click con coordenadas (`x`, `y`), bounding box, arrastre o `{"not_found": true}` cuando el objetivo no esta visible.
- Deteccion de objetivos ausentes: rechaza explicitamente instrucciones cuyo elemento no aparece en la pantalla (tasa de rechazo correcto del 75-80 % segun cuantizacion).
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Uso en agentes de computer-use: pensado para integrarse en bucles de automatizacion de escritorio y web.
- Modo conversacional con etiquetas think desactivables (`"think": False` en la API de Ollama).
- Compatible con endpoints OpenAI (`/v1/chat/completions`) y con el servidor de llama.cpp.
- No se documentan capacidades de generacion de texto general, codigo o matematicas fuera del ambito de grounding.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo actua como capa de percepcion cuando el arbol de accesibilidad no expone el control objetivo; recibe la captura y devuelve las coordenadas del click, integrándose en bucles de control tipo localdive.
- RPA de aplicaciones web sin API: para flujos sobre aplicaciones legacy o canvas donde los selectores DOM no son fiables, Deixis-4B localiza botones y campos por descripcion visual ("the Save button").
- Testing de interfaz guiado por lenguaje natural: permite escribir pruebas end-to-end que describen acciones en lenguaje natural en lugar de selectores fragiles, ejecutandose en local con llama-server.
- Asistentes de accesibilidad: un usuario describe el control que quiere activar y el modelo devuelve su posicion en pantalla, habilitando control por voz o por texto en seis idiomas.
- Automatizacion de juegos y aplicaciones graficas: el modelo base tiene una variante especifica (Deixis-0.8B-Games) para tableros y pantallas de juegos; Deixis-4B puede usarse en escenarios similares donde no hay arbol de accesibilidad.
- Despliegue en edge y equipos sin GPU dedicada: con Q4_K_M (2,74 GB) o Q3_K_M (2,30 GB) cabe en portatiles y mini-PC, manteniendo tasas de acierto de click del 58-62 %.
- Pipelines de agentes web multi-paso: combinado con un LLM planificador, Deixis resuelve el paso de "donde hacer click" en cada iteracion, con rechazo explicito cuando el objetivo no esta en pantalla para evitar acciones erroneas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el subconjunto fijo de 280 items de DeixisBench (100 click, 100 box, 40 absent-target, 40 drag), en porcentajes:

| Cuantizacion | Tamano texto | Parse | Click | Box IoU50 | Drag | Absent refused | False refusals | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 8,42 GB | 100,0 | 64,0 | 52,0 | 37,5 | 75,0 | 7,0 | Keep |
| Q8_0 | 4,48 GB | 100,0 | 64,0 | 51,0 | 40,0 | 75,0 | 8,0 | Keep |
| Q6_K | 3,46 GB | 100,0 | 62,0 | 52,0 | 37,5 | 75,0 | 8,0 | Keep |
| Q5_K_M | 3,09 GB | 100,0 | 64,0 | 51,0 | 40,0 | 80,0 | 7,0 | Keep |
| Q4_K_M | 2,74 GB | 100,0 | 62,0 | 49,0 | 32,5 | 77,5 | 9,0 | Keep |
| IQ4_XS | 2,57 GB | 100,0 | 61,0 | 49,0 | 37,5 | 77,5 | 10,0 | Keep |
| Q3_K_M | 2,30 GB | 100,0 | 58,0 | 48,0 | 27,5 | 67,5 | 5,0 | Keep |
| Q2_K | 1,97 GB | 2,5 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Dropped |

Baseline bf16 con Transformers: parse 100,0, click 65,0, box IoU50 52,0, drag 37,5, absent refused 75,0, false refusals 6,0. El resultado F16 en llama.cpp queda a menos de 1 punto del baseline en todas las metricas.

Medicion via Ollama 0.40.22 (Q4_K_M, imagen en mensaje separado): click 61,0, box 52,0, drag 35,0, absent refused 77,5 en ambos endpoints (`/api/chat` y `/v1/chat/completions`), a menos de 3 puntos de la fila Q4_K_M de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,2 GB con Q4_K_M o Q3_K_M (mas el proyector de vision, que anade unos cientos de MB en F16); unos 4,8 GB con Q8_0; en torno a 9 GB con F16.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema; en servidor, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas usando Q4_K_M o Q3_K_M; tambien en CPU via llama.cpp para despliegue edge.
- Opciones de despliegue: llama-mtmd-cli, llama-server, Ollama (`ollama pull mertkayacs/deixis-4b`), LM Studio, Docker Hub (`mertkayacs/deixis-4b`) y endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-GGUF | 4,2 B | no disponible | Grounding de GUI (click, box, drag, not_found) en 6 idiomas | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-0.8B | 0,8 B (aprox.) | no disponible | Misma tarea de grounding de GUI en 6 idiomas | no disponible en la informacion | Hugging Face, Ollama, ModelScope |
| Deixis-0.8B-Games | 0,8 B (aprox.) | no disponible | Grounding de tableros de juegos y pantallas de apps | no disponible en la informacion | Hugging Face, Ollama, ModelScope |

Deixis-4B es la variante grande de la familia Deixis y ofrece mayor precision que la version 0.8B (la model card cita, por ejemplo, 19 de 40 aciertos de click con imagen primero en Deixis-0.8B frente a los 62 % de Deixis-4B Q4_K_M), a cambio de un mayor consumo de memoria. No se dispone de datos de otros modelos comparables de grounding visual en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad al orden de entrada: la imagen debe enviarse antes que el texto. En Ollama, dentro de un mismo mensaje, el texto se coloca antes de la imagen y el modelo falla la mayoria de objetivos; hay que enviar la imagen en un mensaje propio y el prompt en otro.
- Riesgo de alucinacion de coordenadas: aunque el modelo devuelve `not_found` en el 75-80 % de los objetivos ausentes, aun produce falsos positivos (7-10 % de falsos rechazos y entre el 20-25 % de objetivos ausentes no rechazados).
- Precision moderada en arrastres: la metrica de drag es la mas debil (27,5-40,0 % segun cuantizacion), por lo que no es fiable para acciones de arrastre criticas.
- Q2_K inutilizable: la cuantizacion Q2_K degrada el parseo al 2,5 % y todas las metricas a 0; no debe usarse.
- Contexto e idiomas: la longitud de contexto no esta documentada; el soporte multilingue se limita a los seis idiomas listados (no incluye espanol).
- Restricciones de licencia: el modelo de texto es Apache-2.0 (uso comercial permitido); la licencia del proyector de vision no se detalla de forma separada en la informacion disponible.
- Caveat de produccion: el modelo esta especializado en grounding de GUI; no debe esperarse de el generacion de texto general ni razonamiento fuera de esa tarea.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Deixis-4B-GGUF
- Hugging Face (modelo base): https://huggingface.co/eschatialabs/Deixis-4B
- Hugging Face (Deixis-0.8B): https://huggingface.co/eschatialabs/Deixis-0.8B
- Hugging Face (Deixis-0.8B-Games): https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Ollama: https://ollama.com/mertkayacs/deixis-4b
- Ollama (0.8B): https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-GGUF
- ModelScope (0.8B): https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B
- Codigo: https://github.com/EschatiaLabs/Deixis
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Sitio de Deixis: https://deixisai.com
- Contacto de patrocinio: founders@eschatialabs.com
