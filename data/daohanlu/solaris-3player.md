# daohanlu/solaris-3player

## Resumen

Solaris Three-Player es un modelo de mundo (world model) vídeo-generativo entrenado específicamente para simular partidas multijugador de Minecraft. Lo desarrolla el grupo de investigación encabezado por Oscar Michel, Daohan Lu y Saining Xie (proyecto Solaris, publicado en NeurIPS 2026), y esta versión concreta constituye la prueba de concepto de tres jugadores de Solaris v2. El modelo predice fotogramas futuros de una escena de Minecraft condicionados por las acciones de varios agentes simultáneos, lo que lo convierte en una herramienta de investigación sobre modelos de mundo accionables y simulación multiagente.

El repositorio publica únicamente los pesos del modelo en formato JAX (fichero `3_player_sf_1200.pt`), obtenidos tras aplicar Self Forcing sobre un checkpoint bidireccional de dos jugadores (`mp_bidirectional_120000.pt`) y entrenado con el dataset Trio. No se trata de un modelo de lenguaje: no genera texto ni código, sino secuencias de vídeo de Minecraft. La relevancia actual radica en que aborda uno de los problemas abiertos de los modelos de mundo: la coherencia entre múltiples agentes que actúan en el mismo entorno.

La información disponible sobre arquitectura interna, número de parámetros, longitud de contexto y datos de entrenamiento es muy limitada; el autor remite al paper y al repositorio de GitHub para los detalles técnicos. El tamaño del repositorio es de 6,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mundo vídeo-generativo; pesos en JAX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX (`.pt`), requiere pesos CLIP y VAE de `nyu-visionx/solaris` |

## Arquitectura y entrenamiento

El modelo es un world model de vídeo condicionado por acciones, es decir, genera fotogramas futuros de una escena de Minecraft a partir del estado visual previo y de las acciones de los jugadores. La model card indica que la versión publicada se obtiene aplicando Self Forcing (una técnica de entrenamiento que alinea el modelo con su propio régimen de generación autoregresiva) sobre el checkpoint bidireccional de dos jugadores `mp_bidirectional_120000.pt`. El entrenamiento se realizó sobre el dataset Trio, alojado en `daohanlu/solaris-trio`, y sigue el procedimiento descrito en la sección "Three-player model" del README del repositorio Solaris v2.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo de este tipo). Tampoco se detalla la arquitectura interna (tipo de transformer, mecanismo de atención, resolución de vídeo o número de parámetros). Para inferencia se necesitan, además de los pesos del modelo, los pesos de CLIP y VAE del repositorio `nyu-visionx/solaris`, que deben descargarse en el mismo directorio y usarse con la configuración `config/inference_trio.yaml`.

## Capacidades

- Generación de vídeo de Minecraft condicionada por acciones de tres jugadores simultáneos.
- Simulación multiagente coherente: el modelo predice la evolución de la escena teniendo en cuenta las acciones de los tres agentes a la vez.
- Modelado de mundo accionable (action-conditioned): las acciones de los jugadores condicionan la generación de fotogramas futuros.
- Generación autoregresiva de secuencias de vídeo tras el entrenamiento con Self Forcing.
- No soporta generación de texto, código, matemáticas ni tool calling; no es un LLM.
- No se documentan capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Investigación en modelos de mundo: servir como banco de pruebas para estudiar cómo se comportan los modelos generativos de vídeo cuando varios agentes actúan simultáneamente en el mismo entorno.
- Simulación de entornos de Minecraft para agentes de IA: permite generar rollouts visuales de partidas de tres jugadores que pueden usarse para entrenar o evaluar agentes que aprenden por refuerzo en entornos tipo Minecraft.
- Estudio de coherencia multiagente: analizar si el modelo mantiene consistencia temporal y espacial cuando las acciones de los jugadores entran en conflicto o se solapan.
- Comparación de técnicas de entrenamiento: la disponibilidad del checkpoint bidireccional de dos jugadores y del modelo final de tres jugadores permite comparar el efecto de Self Forcing y del aumento de agentes.
- Reproducción de experimentos académicos: el paper de NeurIPS 2026 y el repositorio de GitHub permiten replicar los resultados con los pesos publicados y la configuración de inferencia proporcionada.
- Generación de datos sintéticos de vídeo: producir secuencias de Minecraft con múltiples agentes para aumentar datasets de entrenamiento de otros modelos de visión o de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el repositorio pesa 6,0 GB, pero se desconocen los requisitos reales de memoria en tiempo de ejecución).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los pesos están en JAX y requieren CLIP y VAE adicionales, lo que aumenta los requisitos.
- Opciones de despliegue: inferencia con JAX usando la configuración `config/inference_trio.yaml` del repositorio Solaris; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Agentes | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solaris Three-Player | World model de vídeo en Minecraft | 3 | Apache 2.0 | Pesos en Hugging Face (JAX) |
| Solaris Two-Player | World model de vídeo en Minecraft | 2 | no disponible | Pesos en `nyu-visionx/solaris` |
| Alternativas de world models de vídeo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento, parámetros ni contexto de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: es una prueba de concepto de tres jugadores, no un producto listo para producción.
- Dominio muy restringido: solo genera vídeo de Minecraft; no es aplicable a otros entornos ni tareas.
- No es un modelo de lenguaje: no genera texto, código ni responde a instrucciones en lenguaje natural.
- Requiere pesos adicionales (CLIP y VAE de `nyu-visionx/solaris`) y una configuración de inferencia específica; no funciona de forma autónoma.
- Pesos en JAX: el ecosistema de despliegue es más limitado que el de formatos como GGUF o safetensors estándar.
- Sin datos publicados de benchmarks, sesgos o tasas de alucinación visual en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de pesos CLIP y VAE cuyas licencias deben verificarse por separado.
- Sin descargas ni likes en el momento de la consulta: ecosistema de usuarios muy reducido y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/daohanlu/solaris-3player
- Pesos del modelo de dos jugadores, CLIP y VAE: https://huggingface.co/nyu-visionx/solaris
- Dataset Trio: https://huggingface.co/datasets/daohanlu/solaris-trio
- Página del proyecto: https://solaris-wm.github.io/
- Paper (arXiv): https://arxiv.org/abs/2602.22208
- Repositorio GitHub: https://github.com/solaris-wm/solaris
- Sección "Three-player model" del README: https://github.com/solaris-wm/solaris/tree/v2#three-player-model
