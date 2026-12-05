# avinash2468/SmolVLM-256M-GUI-Grounding

## Resumen

SmolVLM-256M-GUI-Grounding es un modelo de vision-lenguaje de 251 millones de parametros afinado especificamente para *GUI grounding*: dado un captura de pantalla y una instruccion en lenguaje natural ("pulsa el boton de exportar"), devuelve las coordenadas del punto a clicar. Lo desarrolla el usuario avinash2468 sobre SmolVLM-256M-Instruct de HuggingFaceTB, combinando un codificador visual SigLIP-B/16 con un modelo de lenguaje SmolLM2-135M.

El modelo resuelve un problema muy concreto dentro del ecosistema de agentes de ordenador: la traduccion de instrucciones a coordenadas sobre pantallas reales. Con un peso de unos 0,5 GB en bf16, esta disenado para ejecutarse en portatiles y dispositivos de borde, lo que lo hace relevante para pipelines de automatizacion de UI donde el coste por inferencia y la latencia importan.

La relevancia actual viene de su perfil de rendimiento: alcanza un 74,8 % de acierto en ScreenSpot-v2 con un unico pase, partiendo de un modelo base que practicamente no acierta (2,1 %). Es un fine-tune de parametros completos con supervision, entrenado con unas 30 GPU-horas en una H100, y su receta se comparte con un hermano mayor de 500M (SmolVLM2-500M-GUI-Grounding). La licencia es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (SigLIP-B/16 como codificador visual + SmolLM2-135M como modelo de lenguaje) |
| Parametros totales | 251.176.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (instrucciones) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (bf16, ~0,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SmolVLM: un codificador visual SigLIP-B/16 que procesa la captura de pantalla y un modelo de lenguaje SmolLM2-135M que recibe los tokens visuales junto con la instruccion de texto. La salida es un par `(x, y)` con enteros entre 0 y 100, interpretados como porcentaje del ancho y alto de la imagen, lo que desacopla la prediccion de la resolucion concreta de la pantalla.

El entrenamiento consistio en un ajuste fino supervisado de parametros completos, realizado en varias etapas sobre datos publicos de GUI y de *pointing*. El autor declara un coste de aproximadamente 30 GPU-horas en una NVIDIA H100 de 80 GB. No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el autor anuncia que publicara codigo de entrenamiento, evaluacion y un informe tecnico. La innovacion destacable no esta en la arquitectura sino en el procedimiento de refinamiento en tiempo de test (4 y 12 pases) que reexamina la pantalla antes de responder, aunque ese procedimiento no se incluye en esta release.

## Capacidades

- GUI grounding: localizacion de un elemento de interfaz descrito en lenguaje natural y devolucion de coordenadas normalizadas (0-100).
- Comprension de capturas de pantalla de aplicaciones de escritorio, movil y navegador.
- Razonamiento espacial basico sobre la UI: identifica celdas de hoja de calculo por columna y fila, iconos repetidos por su fila asociada, toggles por su etiqueta horaria, etc.
- Tolerancia a instrucciones con errores ortograficos o grafias aproximadas (por ejemplo, "opnvkarte" para "ÖPNVKarte").
- Capacidad de refinamiento iterativo mediante multiples pases (no incluida en esta release, solo reportada en la model card).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes multi-paso por si mismo: es un componente de grounding dentro de un agente mayor.
- Capacidades multilingues limitadas al ingles en las instrucciones.
- No dispone de modo thinking, vision mas alla de la captura de pantalla, audio ni otras modalidades.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo recibe una captura de la aplicacion y una instruccion ("pulsa el boton de guardar") y devuelve las coordenadas para que el framework de test ejecute el clic, reduciendo la dependencia de selectores fragiles.
- Agentes de computer-use en escritorio: se integra como modulo de grounding dentro de un agente mayor que planifica acciones; el agente decide que hacer y este modelo traduce la accion a un punto concreto de la pantalla.
- Asistencia a personas con discapacidad motriz: un usuario dicta una instruccion verbal y el modelo localiza el elemento correspondiente en la pantalla para facilitar el clic asistido.
- RPA ligera en portatiles: al pesar 0,5 GB y ejecutarse en CPU o GPU de consumo, permite automatizar tareas repetitivas en equipos sin infraestructura de servidor.
- Extraccion de informacion de formularios y hojas de calculo: localizar celdas concretas (por ejemplo, "la celda B21") a partir de una captura, util para pipelines de digitalizacion.
- Navegacion web automatizada: identificar enlaces, menus y controles en un navegador a partir de instrucciones en lenguaje natural, como complemento a selectores DOM cuando estos no estan disponibles.
- Prototipado rapido de agentes de UI: su tamano permite iterar en local con coste minimo antes de pasar a modelos mayores como el hermano de 500M o alternativas de 3B.

## Benchmarks y rendimiento

Resultados declarados por el autor (la metrica de acierto exige que el punto predicho caiga dentro de la caja del elemento objetivo). Los datos de 4 y 12 pases corresponden a un procedimiento de refinamiento no incluido en esta release.

| Inferencia | ScreenSpot-v2 (n=1.272) | ScreenSpot-Pro (n=1.581) | OSWorld-G (n=510) |
|---|---:|---:|---:|
| SmolVLM-256M-Instruct base, zero-shot | 2,1 | ~0 | ~0 |
| Este modelo, 1 pase | 74,8 | 14,3 | 33,3 |
| Este modelo, 4 pases | 76,0 | 37,3 | 44,7 |
| Este modelo, 12 pases | 77,8 | 40,0 | 44,9 |

El autor advierte que doce pases de un modelo de 256M cuestan aproximadamente lo mismo que un pase de un modelo de 3B, por lo que las cifras de 12 pases deben compararse con modelos de ~3B a igual computo, no interpretarse como una ganancia de eficiencia gratuita. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en bf16 (pesos de 0,5 GB mas activaciones y cache del procesador de imagen).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el autor entreno en una H100 de 80 GB, pero la inferencia no requiere nada parecido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (version >= 5.0) con `AutoModelForImageTextToText` y `AutoProcessor`, tal como muestra el quick start del autor. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El autor solo indica el coste de entrenamiento (~30 GPU-horas en H100) y la equivalencia computacional de los 12 pases con un pase de un modelo de 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 (1 pase) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM-256M-GUI-Grounding | 251M | no disponible | 74,8 | CC-BY-NC-4.0 | Hugging Face |
| SmolVLM-256M-Instruct (base) | 251M | no disponible | 2,1 | no disponible en la informacion | Hugging Face |
| SmolVLM2-500M-GUI-Grounding (hermano) | ~500M | no disponible | no disponible | no disponible en la informacion | Hugging Face |

El autor menciona explicitamente el hermano mayor de 500M entrenado con la misma receta, pero no proporciona sus resultados en esta model card. No se dispone de datos de otros modelos de grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Solo acepta instrucciones en ingles; el rendimiento con otros idiomas no esta documentado y probablemente sea deficiente.
- El procedimiento de refinamiento multi-pase (4 y 12 pases) que eleva el acierto en ScreenSpot-Pro de 14,3 a 40,0 no esta incluido en esta release; solo se publican los pesos para un pase.
- Rendimiento bajo en pantallas profesionales de alta resolucion con un solo pase (14,3 % en ScreenSpot-Pro), lo que limita su uso directo en entornos de trabajo densos en informacion.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver un punto plausible pero incorrecto cuando el elemento no existe o la instruccion es ambigua.
- No es un agente autonomo: no planifica, no ejecuta acciones ni mantiene estado multi-paso por si mismo; debe integrarse en un pipeline mayor.
- El autor no documenta la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos o cobertura de dominios.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- La model card anuncia codigo de entrenamiento, evaluacion y un informe tecnico "proximamente", pero no estan disponibles en la fecha de la informacion.
- Requiere transformers >= 5.0, lo que puede suponer un problema en entornos con versiones anteriores fijadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avinash2468/SmolVLM-256M-GUI-Grounding
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Hermano mayor de 500M: https://huggingface.co/avinash2468/SmolVLM2-500M-GUI-Grounding
- Perfil del autor: https://huggingface.co/avinash2468
