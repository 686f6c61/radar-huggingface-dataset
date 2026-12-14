# lyffseba/pingi-smo

## Resumen

`pingi-smo` es un checkpoint de smoke test publicado por el desarrollador independiente lyffseba como parte del proyecto PINGI, un experimento de ajuste fino sobre el modelo base `thinkingmachines/Inkling-2-Mini` de Thinking Machines. No se trata de un modelo entrenado para uso general, sino de una prueba de extremo a extremo cuyo objetivo es verificar que la cadena de herramientas del proyecto (bucle de agente `pi`, evaluador Harbor, sesión de Tinker y publicación de checkpoints) funciona correctamente sobre `terminal-bench-2.0`.

El ajuste se realizó mediante LoRA de rango 32 aplicada a las capas de atención, MLP y unembed, con optimizador AdamW y un total de 3 pasos de entrenamiento en modo de razonamiento `none`. Los pesos no se alojan en el repositorio de Hugging Face: Thinking Machines desactiva las descargas de ficheros para este modelo base (error 403), por lo que los pesos se publican exclusivamente en Tinker mediante rutas `tinker://` cargables por otras cuentas de la plataforma.

Su relevancia es, por tanto, metodológica y de trazabilidad: documenta un flujo reproducible de ajuste y evaluación de agentes sobre Tinker, con resultados por paso publicados. No debe evaluarse como un modelo de código terminado ni como una alternativa de producción, tal y como advierte el propio autor en la model card. La licencia declarada es Apache 2.0, aunque la disponibilidad efectiva de los pesos depende de la plataforma Tinker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `thinkingmachines/Inkling-2-Mini`; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se sirven via Tinker, no como ficheros cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en el repositorio (descargas desactivadas por el proveedor del modelo base, error 403); pesos accesibles como rutas `tinker://` en la plataforma Tinker |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 32 sobre `thinkingmachines/Inkling-2-Mini`, aplicada a las capas de atención, MLP y unembed. El entrenamiento se ejecutó en Tinker con AdamW y un total de 3 pasos, en el contexto de una prueba de humo (smoke test) en Docker sobre el benchmark `terminal-bench-2.0` con el modo de razonamiento desactivado (`none`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica del trabajo no reside en el ajuste en sí, sino en la infraestructura que valida: el bucle de agente `pi`, el evaluador Harbor y el mecanismo `publish_checkpoint_from_tinker_path`, que permite que otra cuenta de Tinker cargue los pesos publicados. Los checkpoints publicados son dos rutas: una de pesos (`.../weights/final`) y otra de pesos de sampler (`.../sampler_weights/final`), asociadas a la sesión de consola `e7bba24a-6366-5c8c-93b8-21e624a621a6`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `Inkling-2-Mini`; las capacidades concretas del base no se detallan en la información proporcionada.
- Ejecución de tareas de terminal dentro de un bucle de agente (`pi`), validado sobre `terminal-bench-2.0`.
- Soporte de modo de razonamiento configurable: la prueba se ejecutó con `thinking mode: none`.
- Integración con la plataforma Tinker para muestreo remoto mediante `create_sampling_client`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Validación de pipelines de ajuste fino: sirve como referencia para comprobar que un flujo LoRA sobre Tinker, con publicación de checkpoints, funciona de extremo a extremo antes de lanzar entrenamientos mayores.
- Pruebas de integración de agentes en terminal: permite verificar que el bucle `pi` y el evaluador Harbor ejecutan episodios completos sobre `terminal-bench-2.0` y devuelven recompensas coherentes.
- Reproducción de resultados de smoke test: al estar publicadas las rutas de pesos y sampler, otra cuenta de Tinker puede cargar el checkpoint y replicar el muestreo con el código de ejemplo de la model card.
- Auditoría de trazabilidad de experimentos: los resultados por paso (test_passed, reward y turnos por episodio) quedan documentados, lo que facilita comparar ejecuciones futuras del mismo pipeline.
- Base para experimentos de ajuste con LoRA: el rank 32 sobre atención, MLP y unembed sirve como configuración de partida para quien quiera explorar ajustes similares sobre el mismo modelo base.
- Docencia y divulgación técnica: el checkpoint y su informe asociado ilustran cómo se estructura un experimento de ajuste con evaluación por benchmark y publicación de pesos en una plataforma gestionada.

## Benchmarks y rendimiento

Resultados del smoke test publicado en la model card sobre `terminal-bench-2.0`, con 3 pasos y modo de razonamiento `none`:

| Paso | test_passed | reward | Turnos / episodio |
|---:|---:|---:|---:|
| 0 | 1.0 | 1.015 | 12 |
| 1 | 0.0 | 0.0 | 15 (límite de turnos) |
| 2 | 1.0 | 1.054 | 11 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que este no es un modelo de código terminado y que los resultados del piloto completado, con pares de evaluación held-out, se encuentran en el informe del proyecto PINGI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base `Inkling-2-Mini`, que no se especifica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el acceso a los pesos se realiza a través de Tinker (`create_sampling_client` con rutas `tinker://`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, y las descargas de ficheros del modelo base están desactivadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- No es un modelo terminado: el propio autor lo describe como un smoke test de 3 pasos para validar herramientas, no como un modelo de código listo para uso.
- Resultados inestables por diseño: uno de los tres pasos falló (test_passed 0.0) al alcanzar el límite de 15 turnos, lo que refleja la naturaleza exploratoria del experimento.
- Pesos no descargables desde Hugging Face: Thinking Machines desactiva las descargas del modelo base (error 403); el acceso requiere una cuenta de Tinker y las rutas publicadas.
- Dependencia de plataforma: el uso práctico queda ligado a la infraestructura de Tinker y a la disponibilidad del modelo base subyacente.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; al heredarse del modelo base, conviene consultar su model card.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Apache 2.0 declarada, pero la disponibilidad efectiva de los pesos está condicionada por las políticas del proveedor del modelo base y de la plataforma de publicación.
- Los pesos del piloto completado permanecen privados; solo se publican los del smoke test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyffseba/pingi-smo
- Repositorio del proyecto PINGI: https://github.com/lyffseba/pingi
- Hub principal del proyecto: https://huggingface.co/lyffseba/pingi
- Space de xai: https://huggingface.co/spaces/lyffseba/xai
- Consola de Tinker: https://tinker-console.thinkingmachines.ai
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
