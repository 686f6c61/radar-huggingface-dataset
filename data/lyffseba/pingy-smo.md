# lyffseba/pingy-smo

## Resumen

pingy-smo es un checkpoint de prueba (smoke test) publicado por el desarrollador independiente lyffseba como parte del proyecto PINGI, un entorno de entrenamiento y evaluacion de agentes construido sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo terminado ni de un lanzamiento de producto: es un artefacto de validacion que comprueba que la cadena de herramientas funciona de extremo a extremo, desde el bucle del agente `pi` hasta el grader Harbor, la sesion de Tinker y la publicacion del checkpoint.

El modelo base es Inkling-2-Mini, desarrollado por Thinking Machines, sobre el que se ha aplicado un ajuste fino con LoRA de rango 32 que cubre atencion, MLP y unembed, optimizado con AdamW. El entrenamiento documentado consiste en tan solo 3 pasos sobre el benchmark terminal-bench-2.0 en modo de razonamiento `none`, por lo que el checkpoint no representa una mejora sustancial de capacidades respecto al modelo base.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para quien quiera verificar el funcionamiento de la infraestructura PINGI y de Tinker, y demuestra el flujo de publicacion de checkpoints entre cuentas de Tinker mediante `publish_checkpoint_from_tinker_path`. Los pesos no se almacenan en el repositorio de Hugging Face, ya que Thinking Machines deshabilita las descargas de ficheros para este modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini de Thinking Machines; ajuste LoRA sobre atencion, MLP y unembed) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en el repositorio (pesos publicados en Tinker, descargas deshabilitadas en Hugging Face) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini. Lo que si se documenta es el procedimiento de ajuste: un LoRA de rango 32 aplicado sobre los modulos de atencion, MLP y unembed, entrenado con el optimizador AdamW. El entrenamiento se ejecuto en Tinker, la plataforma de Thinking Machines, dentro de una sesion identificada como `e7bba24a-6366-5c8c-93b8-21e624a621a6`.

El proceso consistio en 3 pasos de un smoke test sobre terminal-bench-2.0 con el modo de razonamiento desactivado. Los resultados por paso fueron: paso 0 con `test_passed` de 1.0, recompensa 1.015 y 12 turnos; paso 1 con `test_passed` de 0.0, recompensa 0.0 y 15 turnos (alcanzando el limite de turnos); paso 2 con `test_passed` de 1.0, recompensa 1.054 y 11 turnos. No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset, ya que el objetivo no era entrenar un modelo funcional sino validar el pipeline.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Inkling-2-Mini, aunque no cuantificados en la informacion disponible.
- Ejecucion de tareas de agente en terminal mediante el bucle de herramientas `pi`, validado sobre terminal-bench-2.0.
- Integracion con el grader Harbor para evaluacion automatizada de episodios.
- Modo de razonamiento configurable (el smoke test se ejecuto con `none`).
- Publicacion y carga de checkpoints entre cuentas de Tinker.
- Capacidades multilingues, de codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Validacion de pipelines de agentes: el checkpoint permite comprobar que el bucle `pi`, el grader Harbor y la sesion de Tinker funcionan de extremo a extremo antes de lanzar entrenamientos reales.
- Reproduccion de experimentos: cualquier cuenta de Tinker puede cargar los pesos publicados y repetir la evaluacion sobre terminal-bench-2.0 para verificar resultados.
- Prueba de integracion de Tinker: sirve para verificar que `create_sampling_client` y `publish_checkpoint_from_tinker_path` operan correctamente con una ruta de checkpoint concreta.
- Desarrollo de infraestructura de evaluacion: util para equipos que construyen graders o entornos de benchmark y necesitan un checkpoint de referencia ligero.
- Formacion y documentacion: ejemplo didactico de como se estructura un ajuste LoRA y su publicacion en Tinker.
- Depuracion de limites de turnos: el paso 1 agoto el limite de 15 turnos, lo que permite estudiar el comportamiento del agente bajo restricciones de presupuesto.
- No es adecuado para despliegue en produccion, atencion al cliente ni generacion de codigo real, dado que es un artefacto de prueba.

## Benchmarks y rendimiento

Resultados del smoke test sobre terminal-bench-2.0, modo de razonamiento `none`:

| Paso | test_passed | Recompensa | Turnos / episodio |
|---:|---:|---:|---:|
| 0 | 1.0 | 1.015 | 12 |
| 1 | 0.0 | 0.0 | 15 (limite de turnos) |
| 2 | 1.0 | 1.054 | 11 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parametros no se documentan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos se cargan a traves del cliente de Tinker (`tinker.ServiceClient`), no mediante vLLM, llama.cpp u Ollama, ya que las descargas de ficheros estan deshabilitadas en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del modelo base que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo terminado: el propio autor lo describe como un smoke test de 3 pasos, no como un modelo de codigo finalizado.
- Pesos no descargables: Thinking Machines deshabilita las descargas de ficheros para Inkling-2-Mini, por lo que los pesos solo son accesibles a traves de Tinker.
- Los pesos del piloto completado permanecen privados; solo se publican los del smoke test.
- El paso 1 del entrenamiento fallo y agoto el limite de turnos, lo que indica inestabilidad en el comportamiento del agente bajo ciertas condiciones.
- Sin datos sobre sesgos, alucinacion, cobertura idiomatica ni rendimiento en tareas reales.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base Inkling-2-Mini antes de cualquier uso derivado.
- No apto para produccion: su uso previsto es la validacion de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyffseba/pingi-smo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio PINGI en GitHub: https://github.com/lyffseba/pingi
- Hub principal de PINGI: https://huggingface.co/lyffseba/pingi
- Space xai: https://huggingface.co/spaces/lyffseba/xai
- Tinker Console: https://tinker-console.thinkingmachines.ai
