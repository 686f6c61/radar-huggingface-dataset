# Eyght/eyght-builder-v1-rl

## Resumen

Eyght Builder v1-RL es un modelo de generacion de codigo ajustado mediante aprendizaje por refuerzo sobre la familia Gemma, publicado por el usuario Eyght en Hugging Face. Su proposito es la construccion "one-shot": a partir de una sola frase de instruccion, el modelo genera en una unica respuesta software completo y autocontenido (webs, juegos, aplicaciones con HTML, CSS y JavaScript embebidos). La model card cita una base de la familia Gemma de 11.9B de parametros.

El modelo se distribuye unicamente en formato GGUF cuantizado en Q5_K_M, con un tamano de fichero de aproximadamente 8.0 GB, pensado para ejecutarse en Ollama, llama.cpp o LM Studio. Su entrenamiento con RL busca eliminar los bucles de planificacion e investigacion, de modo que el modelo escriba directamente ficheros completos y funcionales en lugar de describir pasos.

Es relevante para desarrolladores que quieren un generador de prototipos o aplicaciones pequenas en local, sin dependencias externas, con una disciplina de salida orientada a ficheros completos y verificacion en navegador headless. No obstante, la ficha publica es muy escasa: no hay datos de benchmarks, ni de tokens de entrenamiento, ni de composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma (detalle no disponible) |
| Parametros totales | 11.9B (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (valor recomendado en los ejemplos de uso; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q5_K_M (unica disponible en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la familia Gemma (11.9B) y se ha ajustado mediante aprendizaje por refuerzo con el objetivo declarado de inducir un comportamiento de "one-shot build": generar directamente ficheros completos y ejecutables en una sola respuesta, sin fases de planificacion ni investigacion. La model card no detalla la arquitectura interna concreta (atencion, capas, cabezas), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni el algoritmo de RL empleado (PPO, GRPO u otro).

Como innovacion operativa, el autor describe una disciplina de escritura por bloques (`FILE` con marcadores EOF) para proyectos multi-fichero y una verificacion automatizada en la que cada build se carga en un navegador headless real y debe ejecutarse sin errores de JavaScript antes de considerarse valido. El modelo esta afinado para gastar tokens en codigo y no en razonamiento, por lo que se recomienda una temperatura baja (0.15-0.3) y un presupuesto de razonamiento minimo o nulo.

## Capacidades

- Generacion de codigo en una sola pasada: produce aplicaciones web, juegos y utilidades completas y autocontenidas.
- Salida sin dependencias externas: HTML con `` y `
