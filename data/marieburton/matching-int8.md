# MarieBurton/matching-int8

## Resumen

`matching-int8` es un repositorio experimental publicado por MarieBurton en Hugging Face que contiene una implementación propia de una arquitectura Perceiver orientada a tareas de *matching* (emparejamiento o correspondencia entre entradas). No se trata de un modelo entrenado ni de un checkpoint con resultados de benchmarks: la model card indica explícitamente que el archivo `model.safetensors` es un checkpoint de inicialización válido únicamente para *smoke tests*, no un modelo con pesos ajustados.

El repositorio incluye el código fuente (`main.py`), la configuración de arquitectura (`config.json`), los hiperparámetros por defecto del experimento (`training_args.json`) y el checkpoint de inicialización. La escala declarada es "small" y el recuento real de parámetros en safetensors es de 24.832, un tamaño mínimo que confirma el carácter didáctico y de prototipado del artefacto.

Su relevancia es limitada para producción: se posiciona como una base reproducible para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo. A pesar del sufijo "int8" en el nombre del repositorio, la model card no documenta ningún proceso de cuantización, y no se declaran idiomas soportados ni pipeline asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (implementación propia) |
| Parametros totales | 24.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del repo sugiere int8, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver de escala "small" con atención de ventana deslizante (*sliding window*), fusión de tensores (*tensor fusion*), activación GELU-Tanh y normalización por grupos (*groupnorm*). La implementación es personalizada, por lo que las APIs genéricas de carga automática requieren un adaptador explícito antes de poder utilizarse.

No se ha completado ningún entrenamiento: el checkpoint incluido es una inicialización para pruebas de humo. La receta por defecto del experimento emplea descenso de gradiente estocástico (SGD) con un esquema de *linear warmup*, valores de partida en el script y no evidencia de una ejecución finalizada. No se documentan volúmenes de tokens, composición del dataset, ni fases de RLHF o DPO.

## Capacidades

- No se declaran capacidades funcionales verificadas: el modelo no ha sido entrenado ni evaluado.
- Arquitectura apta para investigación en tareas de *matching* (emparejamiento de entradas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.

## Casos de uso

- Prototipado de arquitecturas Perceiver: sirve como base ejecutable para inspeccionar cambios de diseño (atención, fusión, normalización) antes de invertir en un entrenamiento completo.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite validar que el *script* de entrenamiento carga pesos, ejecuta el bucle y guarda resultados sin errores.
- Reproducción de experimentos académicos: la inclusión de `config.json` y `training_args.json` facilita replicar la receta por defecto con semillas controladas.
- Evaluación comparativa de baselines: la model card propone usar un conjunto de validación emparejado y reportar la métrica de la tarea con al menos tres semillas frente a un baseline de capacidad equivalente.
- Docencia y formación: el tamaño reducido (24.832 parámetros) permite ejecutar el modelo en CPU y explicar el flujo completo de un Perceiver sin infraestructura GPU.
- Integración como componente de *matching* en pipelines de investigación: una vez entrenado y validado, podría emplearse en tareas de correspondencia entre pares de entradas, aunque hoy no hay evidencia de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB dada la escala (24.832 parámetros); no se dispone de medición oficial.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna sería suficiente.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU.
- Opciones de despliegue: al ser una implementación personalizada, requiere un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matching-int8 (MarieBurton) | 24.832 | no disponible | sin benchmarks | MIT | Hugging Face |
| Perceiver IO (DeepMind) | ~ tens to hundreds of millions | hasta 2.048 tokens (config. estándar) | benchmarks publicados en tareas multimodales | Apache 2.0 | Hugging Face / repositorio oficial |
| Alternativas de matching: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Perceiver IO es únicamente orientativa por compartir familia arquitectónica; no existe una comparación de rendimiento válida al no haber entrenamiento en `matching-int8`.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: los pesos son una inicialización aleatoria, no un modelo funcional.
- No ha sido auditado en robustez, equidad ni transferencia de dominio.
- No se declaran idiomas soportados; no debe asumirse cobertura multilingüe.
- El sufijo "int8" del nombre no está respaldado por documentación de cuantización; no asumir pesos cuantizados.
- El uso comercial está permitido por la licencia MIT, pero deben revisarse por separado los términos de los datos de origen si se emplean datasets externos.
- Cualquier resultado de un futuro checkpoint entrenado deberá documentarse por separado de los valores por defecto incluidos.
- No apto para producción en su estado actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MarieBurton/matching-int8
- Perceiver IO (referencia arquitectónica): https://huggingface.co/deepmind/language-perceiver
- Repositorio oficial de Perceiver: https://github.com/deepmind/deepmind-research/tree/master/perceiver
