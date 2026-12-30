# alexhegit/microduck-policies

## Resumen

MicroDuck policies (UniLab) es un archivo comunitario de políticas de control para el robot cuadrúpedo MicroDuck de Pollen Robotics, distribuidas como ficheros ONNX y entrenadas mediante refuerzo (reinforcement learning) con la pila UniLab, históricamente sobre ROCm. Lo mantiene el usuario alexhegit y agrupa en un único repositorio un conjunto de políticas especializadas en habilidades motoras (caminar, correr, escalar, girar, rodar, sentarse/levantarse) y en pruebas competitivas de la Arena de MicroDuck (sprint, hill climb, sock heist, roller sprint, tug of war).

No es un modelo de lenguaje ni un modelo fundacional: cada política es una red neuronal pequeña que mapea observaciones sensoriales del robot a comandos de servo, empaquetada en formato ONNX para ejecución directa en el robot o en simulación. El repositorio actúa como copia canónica de políticas antes dispersas en repos individuales, con una convención de nombres `{stem}-{servo}-{trainer}-v{N}` y un índice legible por máquina en `manifest.json`.

Su relevancia es práctica: ofrece a la comunidad de robótica políticas listas para desplegar y comparar en eventos de la Arena, con métricas locales reportadas (por ejemplo, 1,389 s en hill climb o 9,690 s en sock heist, 5/5 en ambos casos) y compatibilidad con los servos XL330 de serie, lo que facilita reproducir resultados sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (reinforcement learning), exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (distribución en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de control motor, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policies/{id}/{id}.onnx`) |

## Arquitectura y entrenamiento

Cada entrada del repositorio es una política entrenada por refuerzo con UniLab, el stack de entrenamiento citado en la model card. Las políticas se ejecutan sobre los parámetros de servo XL330 (equipamiento de serie de Pollen Robotics), aunque algunas habilidades, como las de baile `last-pirouette` y `pirouette-soloist`, se entrenaron con parámetros de servo HD1910 y se ejecutan aquí sobre XL330; en esos casos la model card indica explícitamente que el resultado es solo en simulación. El repositorio menciona también que en el futuro podrían aparecer entrenadores alternativos (`isaac`, `mjwarp`, `mjlab`), lo que sugiere que UniLab es el stack actual y no necesariamente el único previsto.

No se documenta en la información disponible el número de parámetros, la topología de red, el número de pasos de entrenamiento, la composición de los datos ni el uso de técnicas como RLHF o DPO (no aplicables a este tipo de modelo). La innovación destacable es de ingeniería y organización: un esquema de nombres consistente (`stem`, `servo`, `trainer`, `vN`), un `manifest.json` legible por máquina, un `CONTRACT.md` con notas de interfaz y un `LEGACY_REDIRECTS.md` que preserva los identificadores antiguos con sufijo `-rocm` para no romper enlaces de la tabla de clasificación de la Arena.

## Capacidades

- Control motor de locomoción: marcha de sprint, carrera con retención de carril, ascenso de colina, sprint sobre ruedas y tira y afloja.
- Habilidades discretas: sentarse y levantarse mediante la señal `twist[0]`, roulade (voltereta) y dominó con patos.
- Rutinas de baile coreografiadas: pirueta solista de tres vueltas en 20 s y coreografía `last-pirouette` con varios patos, incluyendo giros de 360 grados y transiciones entre levantarse, caminar y girar.
- Variantes de comportamiento especializadas: sesgo de cabeza erguida (`sprint-head-upright`), variantes stop-and-go, búsqueda de picos y marchas entrenadas con recompensas densas.
- Ejecución en formato ONNX, portable a distintos runners de inferencia compatibles con ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competición en la Arena de MicroDuck: las políticas de categoría `arena` (sprint, hill climb, sock heist, roller sprint, tug of war) están entrenadas específicamente para los eventos de la tabla de clasificación y pueden desplegarse tal cual para competir o comparar tiempos.
- Reproducción de resultados de referencia: el repositorio reporta puntuaciones locales (1,389 s en hill climb, 9,690 s en sock heist, 1,398 s en sprint, todas con 5/5), lo que permite validar una instalación frente a una línea base conocida antes de entrenar políticas propias.
- Demostraciones y espectáculo robótico: las políticas `dance` (`last-pirouette`, `pirouette-soloist`) y `skill` (`roulade`, `sitstand`) permiten montar coreografías coordinadas con varios patos, útiles en ferias, aulas y vídeos de producto.
- Investigación en aprendizaje por refuerzo aplicado a robótica: el repositorio sirve como banco de políticas entrenadas con UniLab para analizar el efecto de variantes de recompensa (densa frente a contínua, stop-and-go, sesgo de cabeza erguida) sobre la marcha resultante.
- Integración en simuladores y pruebas de transferencia sim-to-real: al estar en ONNX y acompañadas de `CONTRACT.md`, las políticas pueden cargarse en runners de simulación para estudiar la brecha entre simulación y hardware real antes de desplegar en un pato físico.
- Punto de partida para ajuste fino o destilación: las políticas XL330 de categoría `arena` pueden servir como inicialización o como profesor en esquemas de destilación para nuevas tareas, aprovechando que el autor conserva copias canónicas y redirecciones de los repos antiguos.
- Mantenimiento de enlaces históricos: `LEGACY_REDIRECTS.md` y `manifest.json` permiten a herramientas y tablas de clasificación externas resolver identificadores antiguos con sufijo `-rocm` sin romper integraciones existentes.

## Benchmarks y rendimiento

| Política | Evento de Arena | Puntuación local | Tasa de éxito |
|---|---|---|---|
| `hill-dense-xl330-unilab-v1` | hill-climb-1m5 | 1,389 s | 5/5 |
| `sprint-cont-xl330-unilab-v1` | sprint-2m | 1,398 s | 5/5 |
| `heist-lights-xl330-unilab-v1` | sock-heist-6m | 9,690 s | 5/5 |
| `heist-fresh-xl330-unilab-v1` | sock-heist-6m | 9,723 s | 5/5 |
| `heist-dense-xl330-unilab-v1` | sock-heist-6m | 11,149 s | 5/5 |

No se han publicado en la información disponible resultados comparativos con modelos externos ni métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo. Las puntuaciones anteriores son las reportadas por el autor en la model card para ejecuciones locales en la Arena.

## Requisitos de hardware

- VRAM estimada: no disponible; las políticas ONNX de control robótico son típicamente ligeras y suelen ejecutarse en CPU, pero la información proporcionada no detalla tamaño de red ni memoria necesaria.
- GPU recomendadas: no disponibles; la model card indica que el entrenamiento se realizó históricamente sobre ROCm, pero no especifica el acelerador utilizado.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tipo de modelo es plausible la ejecución en CPU o en GPU modesta, pero no hay datos que lo respalden.
- Opciones de despliegue: el formato ONNX permite usar runners compatibles con ONNX; no se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; las únicas cifras publicadas son los tiempos de puntuación en la Arena recogidos en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Servo objetivo | Entrenador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-policies` | Archivo comunitario de políticas ONNX | XL330 (algunas entrenadas con HD1910 y ejecutadas en XL330) | UniLab | Apache 2.0 | Hugging Face, 905 descargas |
| `pollen-robotics/microduck-policies` | Paquete oficial de fábrica | XL330 | No disponible | No disponible | Hugging Face |
| Repos individuales heredados (`*-rocm` bajo `alexhegit`) | Una política por repositorio | XL330 | UniLab sobre ROCm | Apache 2.0 (según el repositorio actual) | Hugging Face, conservados con redirecciones |

No se dispone de datos de rendimiento del paquete oficial ni de los repos heredados para comparar puntuaciones de la Arena. La diferencia principal documentada es de alcance: el paquete oficial es la referencia de fábrica, mientras que este repositorio es un archivo comunitario agregado con convención de nombres propia.

## Limitaciones y advertencias

- No es el paquete oficial de fábrica: la model card indica explícitamente que este repositorio no es `pollen-robotics/microduck-policies`, sino una biblioteca agregada bajo `alexhegit`; quien busque la referencia oficial debe acudir al repositorio de Pollen Robotics.
- Políticas de baile entrenadas con parámetros HD1910 ejecutadas sobre XL330: `last-pirouette` y `pirouette-soloist` se entrenaron con parámetros de servo HD1910 y se ejecutan aquí sobre XL330, y la model card indica que el resultado es solo en simulación; no hay garantía de comportamiento equivalente en hardware.
- Desajuste de servo: cualquier política entrenada para un conjunto de parámetros de servo distinto del hardware objetivo puede degradarse al desplegarse, por lo que debe verificarse la coincidencia entre sufijo del identificador (`xl330`, `hd1910`) y el pato real.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de comportamiento fuera de distribución ante observaciones, comandos o condiciones físicas no vistas durante el entrenamiento.
- Idiomas y contexto: no aplica; el modelo no procesa lenguaje ni texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de avisos; conviene revisar las obligaciones de la licencia antes de integrar las políticas en productos.
- Revisión de terceros: el repositorio es un archivo comunitario sin sello de fábrica; en producción conviene validar cada política en el robot objetivo y registrar la versión exacta (`v1`, `v2`, etc.), dado que existen variantes con la misma tarea y versiones con orden inconsistente (por ejemplo, `hill-race-xl330-unilab-v2` se describe como anterior a `v1`).
- Duplicidad de bytes: la model card señala que `tug-xl330-unilab-v2` comparte bytes con `hill-race-xl330-unilab-v2`, por lo que no deben tratarse como políticas independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexhegit/microduck-policies
- Paquete oficial de fábrica: https://huggingface.co/pollen-robotics/microduck-policies
- Índice legible por máquina: `manifest.json` (dentro del repositorio)
- Mapa de redirecciones heredadas: `LEGACY_REDIRECTS.md` (dentro del repositorio)
- Notas de interfaz: `CONTRACT.md` (dentro del repositorio)
- Paper, blog o demo adicionales: no disponible en la información proporcionada
