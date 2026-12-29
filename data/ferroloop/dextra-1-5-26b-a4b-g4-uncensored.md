# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored

## Resumen

Dextra-1.5-26B-A4B-G4-Uncensored es un modelo de vision-lenguaje (image-text-to-text) publicado por FerroLoop, derivado de una cadena de ajustes finos sobre google/gemma-4-26B-A4B-it y sobre la variante "heretic" de trohrbaugh. Se trata de un modelo con arquitectura Mixture-of-Experts (indicado por el sufijo A4B, con 4.000 millones de parametros activos sobre una base nominal de 26.000 millones), orientado a tareas de computer-use, GUI grounding, generacion de trayectorias de cursor y vision "foveal zoom".

El modelo incorpora tecnicas de abliteracion (eliminacion de direcciones de rechazo en los pesos) para reducir las restricciones de seguridad heredadas del modelo base, lo que lo hace relevante para desarrolladores que necesitan un VLM sin filtros para entornos de investigacion, automatizacion de escritorio y agentes visuales. Su pipeline es image-text-to-text y sus unicos idiomas declarados son el ingles.

La ficha se publica con acceso restringido (gated) bajo licencia Apache 2.0, con un tamano de repositorio de 52,7 GB. Los datos tecnicos disponibles en la model card son limitados, por lo que numerosos parametros se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en gemma4; transformer de vision-lenguaje (image-text-to-text) |
| Parametros totales | 26B (segun la nomenclatura del modelo; recuento no verificado por el autor) |
| Parametros activos | 4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; tamano de repo 52,7 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Dextra-1.5-26B-A4B-G4-Uncensored es un ajuste fino de tipo "uncensored/abliterated" construido sobre una cadena de modelos: google/gemma-4-26B-A4B-it como base original, trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 como modelo intermedio de abliteracion y FerroLoop/Dextra-1-26B-A4B-G4-Uncensored como base inmediata de esta version 1.5. La nomenclatura A4B indica una arquitectura MoE con aproximadamente 4B de parametros activos sobre un total nominal de 26B. El modelo se distribuye para transformers con pesos safetensors y pipeline image-text-to-text, lo que confirma su naturaleza de VLM multimodal.

No se dispone en la informacion proporcionada de cifras de tokens de entrenamiento, composicion del dataset, ni del proceso de RLHF/DPO aplicado. La innovacion tecnica destacada por los tags de la model card es el soporte de GUI grounding, computer-use, pure-vision, cursor-trajectory y foveal-zoom, junto con la abliteracion heredada de la cadena de modelos base.

## Capacidades

- Generacion de texto conversacional en ingles con contexto multimodal (imagen + texto).
- GUI grounding: localizacion de elementos de interfaz a partir de capturas de pantalla.
- Computer-use y control de escritorio mediante trayectorias de cursor (cursor-trajectory).
- Vision "pure-vision" y foveal-zoom, orientadas a lectura detallada de regiones de imagen.
- Razonamiento multimodal multi-paso para agentes que interactuan con entornos visuales.
- Modo "uncensored/abliterated": pesos modificados para reducir direcciones de rechazo.
- No se indica soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio agente: el modelo puede interpretar capturas de pantalla y generar trayectorias de cursor para completar tareas en aplicaciones GUI, gracias a su capacidad de GUI grounding y computer-use.
- Testing de interfaz asistido por modelo: integracion en pipelines que verifican que elementos de una UI son localizables y cliqueables a partir de imagenes, usando foveal-zoom para regiones pequenas.
- Asistentes de accesibilidad visual: descripcion de pantallas y localizacion de controles para usuarios con discapacidad visual, aprovechando Pure-Vision.
- Investigacion en seguridad y alineacion: al ser un modelo abliterated, es util como referencia para estudiar la eliminacion de direcciones de rechazo y comparar comportamientos frente al modelo base.
- Automatizacion de tareas de vision especializada: lectura de documentos, formularios y paneles donde el foveal-zoom mejora la resolucion efectiva de zonas concretas.
- Prototipado de agentes multimodales en laboratorio: entorno controlado para validar estrategias de razonamiento visual multi-paso antes de pasar a un modelo base con filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 52,7 GB en safetensors; con 26B de parametros totales y 4B activos, la inferencia en precision completa (bf16) requeriria aproximadamente 52 GB de VRAM mas el overhead del runtime. Con cuantizacion 8-bit rondaria 26-28 GB y en 4-bit aproximadamente 13-14 GB, estimaciones teoricas no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por el peso del repo, encajan A100 80GB, H100 80GB o dos GPUs de 24 GB para bf16; una sola RTX 4090 (24 GB) solo cabria con cuantizacion agresiva de 4 bits.
- Compatibilidad con consumer GPU: probable en RTX 3090/4090 con cuantizacion 4-bit, segun la estimacion teorica anterior; no confirmado.
- Opciones de despliegue: transformers (libreria declarada). Al ser MoE multimodal con safetensors, vLLM y TGI son candidatos teoricos pero no se confirma soporte en la informacion disponible; llama.cpp/Ollama no se declaran en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dextra-1.5-26B-A4B-G4-Uncensored | 26B totales / 4B activos (MoE) | no disponible | Apache 2.0 | VLM uncensored con GUI grounding y computer-use; gated |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible en la info | no indicada | Modelo base oficial de Google, con filtros de seguridad |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26B totales / 4B activos (MoE) | no disponible en la info | no indicada | Variante abliterated intermedia |

El resto de alternativas comparables (mismo tamano MoE unicamente de vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la ficha; al derivar de Gemma 4 y aplicar abliteracion, los sesgos del modelo base pueden verse alterados de forma no controlada.
- Riesgo de alucinacion: no se reportan evaluaciones; los VLM uncensored sin filtros suelen ser mas propensos a generar contenido incorrecto por ausencia de rechazo.
- Limitaciones de idioma: solo ingles; no se declara soporte multilingue.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el acceso en Hugging Face esta restringido (gated) y requiere aceptar condiciones. Ademas, el modelo base de Google puede imponer condiciones adicionales no reflejadas en la ficha.
- Caveat de produccion: el modelo esta abliterated/uncensored, lo que compromete la seguridad; no se recomienda su despliegue en aplicaciones de cara al publico sin una capa de moderacion externa.
- No se han publicado benchmarks ni datos de entrenamiento, por lo que el rendimiento real no puede evaluarse mas alla de los tags de la model card.
- Recuento de parametros no verificado: segun la propia ficha, el tamano no debe inferirse de los pesos ni usarse para calcular VRAM de forma definitiva.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
- Modelo base inmediato: https://huggingface.co/FerroLoop/Dextra-1-26B-A4B-G4-Uncensored
- Modelo intermedio: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
