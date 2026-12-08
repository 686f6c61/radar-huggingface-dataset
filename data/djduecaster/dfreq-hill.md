# djduecaster/dfreq-hill

## Resumen

dfreq-hill es un adaptador de controlador para el robot cuadrúpedo Microduck de Pollen Robotics, publicado por el usuario djduecaster en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de un artefacto de control en formato ONNX que transforma las observaciones del robot (61 dimensiones de entrada) en acciones de locomoción (14 dimensiones de salida) para la tarea de subida de colinas. Parte del modelo de referencia `pollen-robotics/microduck-hill-climb-1m5-reference`, del que deriva como fine-tune según los metadatos.

El modelo es relevante como ejemplo de optimización de políticas de control mediante búsqueda de parámetros (hill-climbing) sobre un adaptador fijo, sin entrenamiento neuronal adicional. El autor reporta una mejora del 33,36 % en tiempo de finalización frente a su propia línea base, con 100 de 100 episodios completados en un conjunto de resets independiente. Es un controlador especializado en un único evento de simulación, no un modelo de propósito general, y el propio autor advierte que los resultados son locales y no de servidor.

La ficha debe interpretarse con cautela: el repositorio tiene 0,0 GB y 22 descargas, no declara licencia y no publica benchmarks convencionales de IA. Toda la evidencia de rendimiento proviene de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de control sobre política de referencia Microduck; transformación de 61 observaciones a 14 acciones, sin estado oculto (memoryless) |
| Parametros totales | 8 parámetros fijos de transformación más residuos simétricos (cadera/rodilla/tobillo, hiproll, cuello/cabeza); 281 candidatos evaluados en búsqueda |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (controlador de tiempo real, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible; exportación ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor no declara licencia OSS independiente y no relicencia los pesos heredados |
| Formato de pesos | ONNX (runtime ONNX Runtime 1.24.4); parámetros del adaptador en `manifest.json` |
| Modelo base | pollen-robotics/microduck-hill-climb-1m5-reference (revisión d319208d92896353f581be754f6325d01f5e3732) |
| Libreria | microduck |
| Pipeline | robotics |
| Entorno de simulación | MuJoCo 3.10.0, NumPy 2.4.1 |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni MoE. Es un adaptador determinista y sin memoria que aplica ocho parámetros fijos para transformar el comando de avance y la gravedad proyectada, y añade residuos simétricos en articulaciones de cadera, rodilla, tobillo, hiproll y cuello/cabeza. La exportación ONNX consume 61 observaciones y produce 14 acciones, sin semilla de ejecución, reloj, estado oculto de simulación ni cambios de física en tiempo de ejecución. El historial real de acciones previas se conserva.

No hubo entrenamiento neuronal ni fine-tuning en sentido estricto: el autor indica explícitamente que el campo de entrenamiento heredado describe el entrenamiento de Pollen, no esta búsqueda. La optimización consistió en una búsqueda de hill-climbing sobre 281 candidatos de parámetros, con 562 combates (bouts) sobre dos semillas de diseño (1 y 3). Los 14 protobufs de inicialización de la línea base permanecen byte a byte idénticos. La evaluación se realizó con el runner oficial sin modificar sobre una rejilla de 18 comandos de velocidad en la semilla 1, y los tres mejores comandos se probaron en cinco arranques.

## Capacidades

- Control de locomoción de un robot cuadrúpedo Microduck en simulación MuJoCo, específicamente para la tarea de subida de colinas.
- Transformación determinista de observaciones (61) a acciones articulares (14) mediante adaptador ONNX.
- Ejecución sin estado oculto ni memoria de simulación, con conservación del historial real de acciones previas.
- Especialización en un evento concreto: el autor reporta 100/100 finalizaciones en un conjunto de resets independiente y 20/20 en un conjunto fresco.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es un modelo de generación de texto ni de código.

## Casos de uso

- Investigación en control de locomoción: servir como adaptador de referencia para estudiar cómo una transformación de pocos parámetros mejora el tiempo de finalización de una política base en una tarea de subida de colinas.
- Reproducción de experimentos de hill-climbing: el repositorio incluye `manifest.json`, `SHA256SUMS` y evidencias `local-*` que permiten auditar los parámetros desplegados y los resultados reportados.
- Evaluación comparativa de políticas de control: usar el adaptador como línea base mejorada frente al modelo de referencia de Pollen en entornos de simulación MuJoCo 3.10.0.
- Docencia y formación en robótica: ejemplo compacto de cómo parámetros de transformación simétricos afectan a la estabilidad y velocidad de marcha de un cuadrúpedo.
- Pruebas de robustez en simulación: el autor documenta 100 resets adicionales con 100/100 finalizaciones y un rango de 3,800–4,200 s, útil para validar metodologías de evaluación.
- Integración en pipelines de investigación con ONNX Runtime: el modelo se exporta a ONNX y puede ejecutarse con ONNX Runtime 1.24.4 y NumPy 2.4.1 en entornos de simulación.
- No se recomienda para despliegue en robot físico: el propio autor advierte que la seguridad en robot real no está validada.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y son evaluaciones locales, no de servidor.

| Metrica | dfreq-hill | Linea base propia | Referencia |
|---|---|---|---|
| Tiempo medio de finalizacion (5 arranques, 0,60 m/s) | 3,889 s (3,865–3,920) | 5,836 s | — |
| Mejora frente a linea base | 33,36 % | — | — |
| Finalizaciones (5 arranques) | 5/5 | no disponible | — |
| Resets frescos (20) | 20/20, media 3,89225 s (3,825–4,075) | 20/20, media 5,831 s | — |
| Resets adicionales (100) | 100/100, media 3,88560 s (3,800–4,200) | — | — |
| Umbral de tercer puesto observado | 0,739 s | — | — |
| Inclinacion maxima | 8,53 grados | — | — |
| Desplazamiento lateral | hasta 0,289 m en carril de 0,4 m | — | — |

El autor señala que el ritmo no es de podio (umbral de tercer puesto observado de 0,739 s) y que una variante más rápida (2,868 s) solo completó 89/100 resets, por lo que no fue promovida.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un adaptador ONNX de tamaño despreciable (repositorio de 0,0 GB) y no requiere GPU dedicada para inferencia.
- GPU recomendadas: no aplica; la carga principal es la simulación MuJoCo, no el adaptador.
- Cabe en cualquier GPU consumer e incluso en CPU; el cuello de botella es el simulador físico.
- Opciones de despliegue: ONNX Runtime 1.24.4 con NumPy 2.4.1 en MuJoCo 3.10.0; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el autor reporta tiempos de finalizacion de episodio, no latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dfreq-hill (djduecaster) | Adaptador de control ONNX | 8 parámetros fijos + residuos | no aplica | 3,889 s medio, 100/100 resets | no disponible | Hugging Face, 22 descargas |
| microduck-hill-climb-1m5-reference (Pollen Robotics) | Política de referencia | no disponible | no aplica | línea base 5,836 s según el autor | no disponible | Hugging Face |
| Variante speed-only 2,868 s (mencionada por el autor) | Adaptador de control | no disponible | no aplica | 2,868 s oficial, 89/100 resets | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Resultados locales, no de servidor: el autor advierte explícitamente que la publicación es distinta de un envío a Arena y que los resultados no son de servidor.
- No es un modelo de propósito general: no genera texto, código, ni soporta visión, audio o multilingüismo.
- Especializado en un único evento: el barrido completo de comandos incluye fallos en otras velocidades; no es una afirmación de éxito a todas las velocidades.
- Velocidad cero o negativa: la calibración heredada la mapea a positiva, por lo que el reposo, el frenado y la seguridad en robot real no están validados.
- Deriva lateral: el desplazamiento lateral alcanza 0,289 m dentro de un carril de 0,4 m, lo que el autor señala como limitación.
- Licencia: no se declara licencia OSS independiente; el autor no relicencia los pesos heredados y el historial de remezclas de Hugging Face no constituye una concesión de redistribución general.
- Reproducibilidad parcial: `source-binding.json` identifica una restauración parcial de la fuente de evaluación fijada; no se afirma que todos los archivos del sitio web se hayan actualizado.
- Evidencia visual limitada: el render omite mallas visuales del cuerpo y oculta el renderizado de paredes, aunque no la física.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero los resultados de rendimiento deben tratarse como evidencia del autor, no verificada de forma independiente.
- Sin benchmarks convencionales de IA (MMLU, HumanEval, GSM8K) por no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/djduecaster/dfreq-hill
- Modelo base: https://huggingface.co/pollen-robotics/microduck-hill-climb-1m5-reference
- Revisión del modelo base: https://huggingface.co/pollen-robotics/microduck-hill-climb-1m5-reference/tree/d319208d92896353f581be754f6325d01f5e3732
- Repositorio del autor (referencia de revisión): https://huggingface.co/djduecaster/dfreq-hill/tree/e070cbfbfb8a631a8065cc3c35b8eb1d73a634f7
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
