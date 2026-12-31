# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una cuantizacion en 4 bits para MLX del modelo Huihui-Qwen3-8B-abliterated-v2, que a su vez es una version "abliterated" de Qwen/Qwen3-8B: se ha eliminado ortogonalizando la direccion de rechazo de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estandar declinaria, manteniendo coherencia en tareas normales. La abliteracion original es de huihui-ai; la conversion a MLX la publica divinetribe.

El modelo tiene 8.000 millones de parametros en una arquitectura Qwen3 de 36 capas y ocupa 4,6 GB en disco, lo que permite ejecutarlo en un Mac con 16 GB de RAM unificada sin conexion a la nube ni clave de API. Esta pensado para inferencia local en Apple Silicon (chips M1 a M5) mediante la libreria mlx-lm, y se distribuye bajo licencia Apache 2.0.

Es relevante para desarrolladores que quieren un asistente de texto sin filtros de seguridad en un portatil Mac y para quienes necesitan ejecutar agentes locales con una API compatible con Anthropic a traves del proyecto Claude Code Local del mismo autor. El repo acumula 2.545 descargas y 1 like, con ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, 36 capas) |
| Parametros totales | 8B (segun identificador y etiquetas del repo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via mlx_lm.convert) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

Arquitectura Qwen3 de tipo transformer decoder-only con 36 capas, derivada de Qwen/Qwen3-8B y posteriormente modificada por huihui-ai mediante abliteracion: la direccion de rechazo se ortogonaliza fuera de los pesos, lo que suprime el comportamiento de negativa del modelo instruct original. Sobre esa version, divinetribe aplica una conversion a 4 bits afines con tamano de grupo 64 usando mlx_lm.convert.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La conversion MLX esta destinada exclusivamente a ejecucion local en Apple Silicon con mlx_lm, LM Studio u otros lectores de modelos MLX.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles.
- Responde a instrucciones que un modelo instruct estandar rechazaria (modelo uncensored por diseno).
- Mantiene coherencia en tareas ordinarias pese a la abliteracion, segun la model card.
- Ejecucion 100% en local y on-device en chips Apple M1 a M5.
- Integrable como agente local mediante el servidor MLX nativo de API Anthropic del proyecto Claude Code Local.
- Soportado por LM Studio y cualquier herramienta que lea modelos MLX.
- No se documentan capacidades de vision, audio, tool calling explicito ni thinking mode en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac sin conexion: ejecucion directa con mlx_lm.generate o via API local en un Mac de 16 GB, util para entornos con datos sensibles que no deben salir del dispositivo.
- Agente de codificacion local: integrado en Claude Code Local, el modelo actua como "fighter" ejecutando tareas de agente sobre el sistema de archivos sin depender de la nube.
- Generacion de contenido sin filtros: redaccion de temas delicados (seguridad, ficcion, analisis de riesgos) en los que un modelo instruct convencional declinaria, gracias a la abliteracion.
- Prototipado de aplicaciones de chat en Python: la API de mlx_lm (load/generate con apply_chat_template) permite integrarlo en scripts y notebooks con pocas lineas.
- Investigacion sobre seguridad en IA: analisis de cuando y como fallan los mecanismos de rechazo en modelos abliterated frente a sus versiones originales.
- Educacion y pruebas offline: demos interactivas en aulas o talleres con hardware Mac, sin coste de API ni requisitos de red.
- Evaluacion comparativa de cuantizaciones: uso como caso de prueba de calidad 4-bit frente al modelo base Qwen3-8B en tareas de razonamiento y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,6 GB en disco para los pesos; la model card indica que 16 GB de RAM unificada en Mac son "comodos" para inferencia.
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 y M5 (ejecucion on-device mediante MLX). No se soporta GPU NVIDIA al no ser formato GGUF ni usar CUDA.
- Cabe en consumer: si, en Mac con 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (linea de comandos y API Python), LM Studio, y el servidor MLX de API Anthropic de Claude Code Local. No compatible con llama.cpp, Ollama (formato GGUF) ni vLLM.
- Latencia y throughput: no disponibles.
- Requiere pip install mlx-lm para el uso por linea de comandos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx | 8B | No disponible | MLX safetensors / Apple Silicon | Apache 2.0 | Hugging Face, 2.545 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | No disponible | Safetensors (sin cuantizar) | Apache 2.0 | Hugging Face; modelo base de este repo |
| Qwen/Qwen3-8B | 8B | No disponible en la info | Safetensors (multi-plataforma) | Apache 2.0 | Hugging Face; modelo base original sin abliterar |

El diferencial de esta variante es la combinacion de abliteracion y cuantizacion 4-bit MLX para Mac, frente a las versiones base en safetensors sin cuantizar, que requieren mas memoria y no estan optimizadas para MLX.

## Limitaciones y advertencias

- Modelo uncensored por diseno: puede generar contenido que un modelo instruct rechazaria. El usuario es responsable del uso y del cumplimiento legal aplicable.
- Riesgo de alucinacion propio de modelos de 8B; la abliteracion puede degradar la coherencia en tareas de seguridad o rechazo de peticiones daninas.
- Idiomas: solo ingles segun la etiqueta language: en; el comportamiento en castellano no esta garantizado.
- Longitud de contexto no documentada en esta ficha; consultar la model card de Qwen3-8B y de la version abliterated para el valor real.
- Restriccion de plataforma: solo Apple Silicon via MLX; no se ejecuta en GPU NVIDIA ni en CPU x86 con llama.cpp.
- La cuantizacion 4-bit affine con group size 64 introduce perdida de calidad respecto al modelo en precision completa.
- Licencia Apache 2.0 heredada de Qwen3-8B; verificar que la abliteracion no imponga terminos adicionales en la model card de huihui-ai.
- El recuento de parametros no esta verificado segun la nota del propio repo.
- La model card incluye avisos y estadisticas de popularidad autopublicadas (estrellas, descargas totales) que no deben interpretarse como benchmarks de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Patrocinio GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
