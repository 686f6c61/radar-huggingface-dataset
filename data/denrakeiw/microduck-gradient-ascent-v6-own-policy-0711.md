# DenRakEiw/microduck-gradient-ascent-v6-own-policy-0711

## Resumen

`DenRakEiw/microduck-gradient-ascent-v6-own-policy-0711` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada en Hugging Face por el usuario DenRakEiw. Se distribuye como artefacto ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon de microduck, y corresponde a una entrada de Arena (competición simulada de locomoción), no a un modelo validado para un robot físico.

Técnicamente no es un modelo de lenguaje, sino una red neuronal pequeña de dos capas ocultas de 256 unidades entrenada con PPO para producir patrones de marcha a 50 Hz, a partir de observaciones de 61 dimensiones y con 14 acciones de salida. La variante v6 añade al espacio de observación altura, velocidad y distancia. El autor indica que el fichero publicado **no contiene la red entrenada**, sino que reproduce cinco recorridos grabados desde las cinco posiciones de salida oficiales de la Arena, reconocidas por la pose inicial; para cualquier otra pose inicial entra en juego una red anterior denominada `songkran-duck_6027`.

Es relevante ahora como ejemplo de un ecosistema incipiente de políticas robóticas de bajo coste publicadas en Hugging Face con formato ONNX y manifiestos estandarizados, y como caso de estudio de licencias informales y de artefactos cuyas limitaciones (no transferible a robot real, red ausente del repositorio, tamaño 0.0 GB) conviene evaluar antes de reutilizarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (perceptrón multicapa) con dos capas ocultas de 256 unidades; entrenada con PPO. Política de control robótico, no un modelo de lenguaje |
| Parametros totales | No disponible (la red entrenada no está incluida en el repositorio; el fichero publicado reproduce grabaciones) |
| Parametros activos | No aplica (no es un modelo Mixture-of-Experts) |
| Longitud de contexto | No disponible. La política opera como controlador perpetuo a 50 Hz sobre observaciones de 61 dimensiones |
| Tipos de cuantizacion | No disponible (exportación ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico). Idiomas: no disponibles |
| Licencia | No disponible. El autor propone una regla informal "on your honour": si solo se pulen, editan o empalman sus recorridos grabados, la política resultante debe llamarse "DenRakEiw's Unpaid Intern"; para uso como profesor (reentrenar desde ella) no pone condiciones |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de dos capas ocultas de 256 neuronas que consume 61 dimensiones de observación y emite 14 acciones a 50 Hz. Según la model card, se entrenó primero imitando el comportamiento de la red incluida por `dafrost22` en `dafrost22/microduck-rosscomp-hill-get-your-own-policy` (cuyo autor invita a continuar el entrenamiento) y después se optimizó para velocidad con PPO en una copia GPU de la física de la Arena. Durante parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) la política de `jrubiosainz` (`microduck-hill-d36-own-policy-64d902d3` y `microduck-hill-d46-own-policy-d22fe3a6`), sin utilizar acciones grabadas de esa política. No se emplean recorridos grabados de `dafrost22`, en todo ni en parte.

La innovación declarada es la ampliación del espacio de observación con altura, velocidad y distancia, junto con un tamaño de red reducido (dos capas de 256). Es importante señalar que el repositorio no contiene la red entrenada: el artefacto publicado reproduce cinco ejecuciones grabadas en las cinco salidas oficiales de la Arena, reconocidas por la pose inicial, y recurre a la red previa `songkran-duck_6027` para cualquier otra pose. El código se desarrolló con agentes de IA. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

## Capacidades

- Generación de patrones de locomoción (marcha) para el robot microduck a 50 Hz, con 14 acciones de salida y 61 dimensiones de observación.
- Comportamiento "perpetuo": la política se ejecuta de forma continua hasta que se le indica lo contrario, cargada en una ranura de política del daemon.
- Reproducción de cinco recorridos grabados (0,711 s por ejecución) en las cinco posiciones de salida oficiales de la Arena, reconocidas por la pose inicial.
- Fallback a la red previa `songkran-duck_6027` si la pose inicial no coincide con ninguna de las cinco reconocidas.
- Normalizador de observaciones integrado en `policy.onnx`: se alimentan observaciones en bruto.
- Integración con `robotctl` mediante manifiesto compatible con el esquema 2 del daemon de microduck.
- No dispone de capacidades de lenguaje, visión, audio, razonamiento simbólico, tool calling ni agentes.

## Casos de uso

- Participación en la Arena de microduck (simulación): el modelo se publica como entrada de Arena y reproduce los cinco recorridos grabados desde las salidas oficiales, por lo que sirve para medir velocidad y comparar políticas en el entorno simulado.
- Punto de partida para entrenamiento (destilación o inicialización): el autor permite explícitamente usarlo como "profesor" sin condiciones, de modo que otros equipos pueden iniciar sus propias políticas PPO desde este comportamiento.
- Evaluación de arquitecturas de política pequeñas: sirve como referencia reproducible de una red de dos capas de 256 unidades frente a arquitecturas mayores en tareas de locomoción simulada.
- Investigación sobre espacios de observación enriquecidos: permite estudiar si añadir altura, velocidad y distancia mejora la marcha en comparación con observaciones base, mediante ablaciones sobre la rama `denrakeiw-070` de `pollen-robotics/microduck_rl`.
- Integración en el daemon de microduck mediante `robotctl policy load <slot>` para probar la carga, el formato de manifiesto y el pipeline de exportación ONNX en un flujo de despliegue real de políticas.
- Pruebas de remezcla y empalme de recorridos: el autor acepta explícitamente la edición o el empalme de sus grabaciones, lo que permite ensayar técnicas de composición de políticas basadas en reproducción de trayectorias.
- Auditoría de licencias y procedencia en repositorios de robótica: caso práctico para evaluar políticas sin licencia formal, con artefactos que no contienen los pesos entrenados y con reglas de atribución informales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una duración de ejecución de 0,711 s para las cinco ejecuciones grabadas; no se aportan métricas de distancia, velocidad media, recompensa ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una exportación ONNX que reproduce cinco trayectorias grabadas con fallback a una red pequeña, la huella esperada es ínfima, pero no se publica ningún dato de memoria ni tamaño real de los pesos (el repositorio figura como 0.0 GB).
- GPU recomendadas: no disponibles. El entrenamiento con PPO se describe como realizado "en una copia GPU de la física de la Arena", sin especificar modelo de GPU ni horas de cómputo.
- ¿Cabe en GPU de consumo? No disponible explícitamente; por el tamaño declarado de la red (dos capas de 256) es previsible que sí, aunque no se aportan mediciones.
- Opciones de despliegue: ejecución en robot o simulador mediante el daemon de microduck con `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v6-own-policy-0711`, o bien carga directa de `policy.onnx` con un runtime ONNX estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. El control opera a 50 Hz (periodo de 20 ms), pero no se publican mediciones de latencia ni uso de CPU/GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Observaciones / acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v6-own-policy-0711 | Política de locomoción microduck, ONNX | No disponible (red ausente del repo) | 61 obs. / 14 acciones, 50 Hz | No disponible (regla informal de atribución) | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política de locomoción microduck (modelo base) | No disponible | no disponible en la información | No disponible | Hugging Face |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política de locomoción microduck | No disponible | no disponible en la información | No disponible | Hugging Face |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política de locomoción microduck | No disponible | no disponible en la información | No disponible | Hugging Face |

No se dispone de datos de tamaño, contexto ni rendimiento de las alternativas citadas en la model card; la única comparación cualitativa publicada es que estas políticas de `jrubiosainz` se usaron como referencia de ritmo (distancia sobre tiempo) durante parte del entrenamiento.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "simulation only, not for a real robot". No debe cargarse en un microduck físico sin validación previa.
- El repositorio no contiene la red entrenada: el artefacto reproduce cinco recorridos grabados y solo activa una red previa (`songkran-duck_6027`) en poses iniciales distintas de las cinco oficiales. Por tanto, no generaliza a condiciones de salida arbitrarias.
- Tamaño de repositorio declarado de 0.0 GB y 0 descargas: no hay evidencia externa de que el artefacto se haya validado en otros entornos.
- Licencia: no se publica una licencia estándar. La única regla es informal, "on your honour", aplicable al pulir, editar o empalmar sus recorridos; su valor legal para uso comercial es dudoso y conviene consultar al autor antes de producción.
- Dependencia de terceros: el entrenamiento parte de la política de `dafrost22` y usa como referencia de ritmo las de `jrubiosainz`; los derechos de redistribución y uso comercial de esos modelos base no se detallan aquí.
- Entrenamiento parcialmente no reproducible: exportado desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`) y con código generado con agentes de IA.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe el riesgo análogo de que la política reproduzca trayectorias memorizadas que diverjan de la física real.
- Sesgos conocidos: no disponibles; no hay análisis de sesgo ni de robustez frente a perturbaciones físicas.
- Idiomas: no aplica, al no ser un modelo de lenguaje.
- Advertencia de uso: la política es "perpetua" por diseño (se ejecuta hasta que se le indica lo contrario), lo que en un robot físico exigiría mecanismos externos de parada de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v6-own-policy-0711
- Modelo base (dafrost22): https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Política de referencia de ritmo (jrubiosainz, d36): https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Política de referencia de ritmo (jrubiosainz, d46): https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
