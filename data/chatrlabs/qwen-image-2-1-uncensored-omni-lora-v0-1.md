# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1

## Resumen

ChatR Labs Uncensored Omni LoRA v0.1 es un adaptador LoRA experimental de rango 128 fine-tuneado sobre el modelo base Qwen/Qwen-Image-2.1, orientado a generacion de imagen a partir de texto (text-to-image) y edicion de imagenes mediante instrucciones en lenguaje natural. Lo desarrolla ChatR Labs y se distribuye unicamente como pesos LoRA en formato safetensors (el transformer, el text encoder, el procesador y el VAE se descargan por separado del repositorio del modelo base). Su proposito es aplicar un ajuste "uncensored" (eliminacion de rechazos) manteniendo un unico adaptador para ambos flujos de trabajo, generacion y edicion.

El repositorio acumula 243.880 descargas y 227 likes, con un tamano de 4,4 GB y actualizaciones frecuentes entre octubre y diciembre de 2026. La relevancia actual radica en la incorporacion de LoRAs Turbo de 8 y 4 pasos con CFG 1.0, que reducen la generacion de 35 pasos con CFG 5.0 a 4-8 pasos (el autor reporta una aceleracion de aproximadamente 6-7x en la variante de 8 pasos), y en la publicacion de codigo de evaluacion y metodologia de benchmark abiertos.

No se dispone de datos sobre arquitectura interna, numero de parametros del modelo base, longitud de contexto ni idiomas soportados en la informacion proporcionada; todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen/Qwen-Image-2.1; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el adaptador es de rango 128; tamano del repo 4,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (adaptador principal); builds cuantizados del modelo combinado en GGUF, FP8, INT8, NVFP4 y NF4 en repositorio complementario |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (campo `license: other`, `license_name: qwen-research`) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 entrenado sobre Qwen/Qwen-Image-2.1, un modelo de difusion para generacion y edicion de imagenes. El adaptador se carga sobre el modelo base sin modificar sus pesos originales: el transformer, el text encoder, el procesador y el VAE provienen del repositorio de Qwen y se descargan aparte. El checkpoint v0.1 corresponde al paso 32.000 de entrenamiento, actualizado el 15 de octubre de 2026. El autor publico resultados de benchmark para los pasos 32.000 y 90.000, aunque no se detallan en la informacion disponible los hiperparametros, el dataset de entrenamiento ni el numero de tokens o imagenes utilizados.

La innovacion tecnica principal es la doble funcionalidad en un unico adaptador (generacion text-to-image y edicion instruccional) combinada con LoRAs Turbo de bajo numero de pasos. La variante de 8 pasos con CFG 1.0 es aproximadamente 6-7 veces mas rapida que la inferencia estandar de 35 pasos con CFG 5.0, y existe una variante de 4 pasos con CFG 1.0. El autor indica que el ajuste "uncensored" elimina rechazos del modelo base, y que la version v0.2 (20 de diciembre de 2026) mejora la anatomia y la adherencia a las palabras clave del prompt. No se especifica en la informacion disponible si se empleo RLHF, DPO u otra tecnica de alineacion durante el entrenamiento del adaptador.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con un adaptador LoRA sobre Qwen-Image-2.1.
- Edicion de imagenes existentes mediante instrucciones en lenguaje natural, aceptando de una a tres imagenes de referencia en la interfaz de playground.
- Generacion de poses (tag `pose-generation`).
- Inferencia en pocos pasos (few-step / turbo): 8 pasos y 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Comportamiento "uncensored": el autor declara que el adaptador elimina rechazos del modelo base.
- Integracion con la libreria diffusers y con flujos de trabajo de ComfyUI (el autor publica seis workflows de ComfyUI para la version v0.2, usando el sampler `er_sde` y el scheduler `simple`).
- Script de linea de comandos `inference.py` para text-to-image y edicion de imagen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio, video ni multilingues en la informacion disponible.

## Casos de uso

- Generacion de imagenes creativas en produccion: el adaptador se carga sobre Qwen-Image-2.1 en diffusers y genera imagenes a partir de prompts de texto; con el LoRA Turbo de 4 u 8 pasos se reduce el coste de inferencia frente a los 35 pasos estandar, lo que resulta adecuado para pipelines de generacion masiva donde el tiempo por imagen es critico.
- Edicion de imagenes con instrucciones en lenguaje natural: el mismo adaptador permite transformar imagenes existentes indicando el cambio deseado en texto, sin cambiar de modelo; la interfaz de playground admite hasta tres imagenes de referencia, lo que facilita tareas de edicion compuesta (por ejemplo, combinar sujetos o estilos).
- Generacion de poses para ilustracion y animacion: el tag `pose-generation` indica soporte especifico para generar figuras en poses controladas, util en flujos de concepto para animacion, storyboards o diseno de personajes.
- Prototipado rapido de conceptos visuales: con 4 pasos y CFG 1.0, un equipo de diseno puede iterar decenas de variantes por prompt en minutos sobre una GPU consumer, acelerando la exploracion creativa antes de pasar a render de mayor calidad.
- Integracion en ComfyUI para pipelines de estudio: el autor publica seis workflows de ComfyUI para la version v0.2 con el sampler `er_sde` y el scheduler `simple`, de modo que artistas tecnicos pueden montar grafos de generacion y edicion reutilizables sin escribir codigo.
- Investigacion sobre modelos de difusion sin censura: el adaptador se distribuye como release de investigacion con etiqueta `uncensored` y codigo de evaluacion abierto en github.com/chatrlabs/omni-eval, lo que permite reproducir metricas de General SFW, GEdit-Bench e identidad y comparar con otros modelos abiertos que hacen text-to-image y edicion.
- Automatizacion de generacion de assets mediante CLI: el script `inference.py` permite invocar generacion y edicion desde la linea de comandos, lo que encaja en pipelines de CI o scripts batch que produzcan imagenes de forma desatendida.
- Escritura de prompts asistida: el autor recomienda sus propios LLM GGUF sin censura (Qwen4-35B-A3B y Muse-Glimmer-1.5-30B) como generadores de prompts junto al LoRA, un flujo local completo para elaborar y expandir prompts antes de la generacion.

## Benchmarks y rendimiento

El autor publica codigo de evaluacion y metodologia abiertos (github.com/chatrlabs/omni-eval y BENCHMARK_METHOD.md), una tabla comparativa en LEADERBOARD.md frente a otros modelos abiertos que hacen text-to-image y edicion, y resultados para los pasos de entrenamiento 32.000 y 90.000, asi como para los LoRAs Turbo de 8 y 4 pasos combinados con Omni LoRA v0.1. Sin embargo, los valores numericos concretos no aparecen en la informacion proporcionada a esta ficha.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

| Metrica | Valor |
|---|---|
| General SFW | No disponible en la informacion proporcionada |
| GEdit-Bench (edicion) | No disponible en la informacion proporcionada |
| Identidad | No disponible en la informacion proporcionada |
| Pasos de generacion (estandar) | 35 pasos, CFG 5.0 |
| Pasos de generacion (Turbo 8) | 8 pasos, CFG 1.0, ~6-7x mas rapido que 35 pasos con CFG 5.0 |
| Pasos de generacion (Turbo 4) | 4 pasos, CFG 1.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base Qwen-Image-2.1 completo, no solo del LoRA de 4,4 GB).
- GPU recomendadas: no disponible en la informacion proporcionada para el LoRA; el autor si indica requisitos para sus LLM companeros (Qwen4-35B-A3B Q4_K_M 36 GB; Muse-Glimmer-1.5-30B Q4_K_M 16,9 GB y 24 GB+ de VRAM o 16 GB con offload), que no corresponden a este modelo de imagen.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; existen builds cuantizados del modelo combinado (GGUF, FP8, INT8, NVFP4, NF4) en el repositorio complementario Qwen-Image-2.1-Uncensored-Omni-Quantized, que reducen el requisito de memoria respecto a BF16.
- Opciones de despliegue: libreria diffusers (pipeline text-to-image), ComfyUI (el autor publica seis workflows para v0.2), script CLI `inference.py` y playground online en thechatr.ai/playground sin necesidad de cuenta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo de difusion.
- Latencia y throughput estimados: el autor reporta una aceleracion de aproximadamente 6-7x del LoRA Turbo de 8 pasos frente a 35 pasos con CFG 5.0; no se proporcionan latencias absolutas ni throughput en imagenes por segundo.

## Comparativa con modelos similares

El autor mantiene una tabla comparativa (LEADERBOARD.md) con otros modelos abiertos que hacen tanto text-to-image como edicion de imagenes, pero los modelos comparados y sus cifras no se detallan en la informacion proporcionada.

| Modelo | Tipo | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | LoRA sobre Qwen-Image-2.1, text-to-image y edicion, uncensored | 4-8 pasos (Turbo) o 35 pasos (estandar) | qwen-research | Hugging Face, diffusers, ComfyUI, playground online |
| Qwen/Qwen-Image-2.1 | Modelo base oficial | No disponible | No disponible en esta ficha | Hugging Face |
| LoRA estandar (sin Turbo) sobre Qwen-Image-2.1 | Adaptador de edicion/generacion | 35 pasos, CFG 5.0 | No disponible | No disponible |
| Otros modelos abiertos de text-to-image + edicion | Segun LEADERBOARD.md del autor | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia qwen-research: el campo de licencia es `other` con nombre `qwen-research`; debe revisarse el archivo LICENSE del repositorio antes de cualquier uso comercial, y no se garantiza que el uso comercial este permitido.
- El adaptador no es autocontenido: requiere descargar por separado el transformer, text encoder, procesador y VAE de Qwen/Qwen-Image-2.1, de modo que el consumo total de memoria y disco es muy superior a los 4,4 GB del repositorio.
- Naturaleza "uncensored": el adaptador elimina rechazos del modelo base, lo que implica riesgo de generar contenido sensible, NSFW o inapropiado; debe aplicarse filtrado y politicas de uso en cualquier despliegue publico.
- Riesgo de alucinacion visual y de adherencia imperfecta al prompt: el autor reconoce que la version v0.2 mejora la adherencia a las palabras clave y la anatomia, lo que implica que la v0.1 presenta limitaciones en esos aspectos.
- Etiqueta experimental: el propio autor describe el release como experimental; la version v0.1 se ha mantenido disponible en la raiz mientras la v0.2 se publica aparte, con riesgo de cambios y de calidad variable entre versiones.
- No hay datos sobre sesgos, idiomas soportados ni limitaciones de contexto, por lo que no puede evaluarse su comportamiento multilingue ni su robustez con prompts fuera del ingles.
- Los LoRAs Turbo requieren cargarse junto con el LoRA principal y solo funcionan con 4 u 8 pasos y CFG 1.0; usarlos fuera de esa configuracion puede degradar la calidad.
- Uso de imagenes de referencia en edicion: la interfaz de playground admite de una a tres imagenes, pero la informacion disponible no detalla el comportamiento con imagenes fuera de ese rango.
- Los datos de benchmark publicados por el autor no han podido verificarse de forma independiente y las cifras concretas no aparecen en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de builds cuantizados (GGUF, FP8, INT8, NVFP4, NF4): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Playground online: https://thechatr.ai/playground/
- Codigo y estandar de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard comparativo: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/LEADERBOARD.md
- Metodologia de benchmark: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/BENCHMARK_METHOD.md
- Script de inferencia: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/inference.py
- Peso del adaptador BF16 v0.1: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-lora-v0.1-bf16.safetensors
- LLM companero Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- LLM companero Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
