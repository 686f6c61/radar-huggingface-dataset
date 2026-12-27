# jrubiosainz/microduck-hill-d45-own-policy-c8b5a6d9

## Resumen
`microduck-hill-d45-own-policy-c8b5a6d9` es una política entrenada para la categoría Hill Climb de 1,5 m de la competición simulada Microduck Arena. La desarrolla el usuario jrubiosainz y se publica como un ajuste fino del modelo `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` bajo la librería `microduck` y el pipeline `robotics`.

El artefacto no es un modelo general de lenguaje ni un controlador para un robot físico: es un fichero ONNX que reproduce acciones grabadas sobre cinco posiciones de salida oficiales. La política subyacente es una red pequeña de dos capas ocultas de 256 neuronas, entrenada con PPO en una réplica exacta del simulador de la Arena, con observaciones que incluyen altura, velocidad y distancia.

Su relevancia es acotada: sirve como referencia reproducible de una política de escalada con un tiempo medio de 0,697 s en las cinco salidas oficiales, medido con el runner de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). La licencia y los idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de dos capas ocultas de 256 neuronas (política de control); artefacto exportado en ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; política de control por observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Modelo base | dafrost22/microduck-rosscomp-sprint-get-your-own-policy |
| Relacion con el base | finetune |
| Tamano del repositorio | 0.0 GB |
| SHA-256 de la politica | c8b5a6d99f1b8477fa3510ac56a693a87bc4b9c719b9e43af5b3ec5ce4b46e42 |

## Arquitectura y entrenamiento
La política es una red de dos capas ocultas de 256 neuronas que observa altura, velocidad y distancia, variables que la Arena no proporciona a los participantes. Por ese motivo la política no se incluye en el fichero publicado: el artefacto ONNX reproduce las acciones grabadas, no ejecuta el control en línea.

El entrenamiento se realizó con refuerzo (PPO) en una copia exacta del simulador de la Arena, sobre las cinco salidas oficiales. El proceso fue incremental: primero se aprendió a caminar partiendo de la red que dafrost22 incluye en `rosscomp-sprint-get-your-own-policy`, después se optimizó la velocidad en el Sprint llano de 2 m, y finalmente se entrenó en pendientes de 4, 6 y 7 grados y en los 8 grados del evento. Las grabaciones resultantes se aceleraron mediante una búsqueda propia del autor, incluida la salida. La idea de búsqueda por fila más cercana sigue a `a1rb4Ck/microduck-heist`. No se reutiliza ninguna carrera grabada de dafrost22, ni total ni parcialmente, conforme a lo indicado en su model card.

## Capacidades
- Reproducción determinista de acciones sobre las cinco salidas oficiales del Hill Climb de 1,5 m.
- Escalada en pendientes de 4, 6, 7 y 8 grados dentro del simulador.
- Ejecución de una política entrenada con PPO con observaciones de altura, velocidad y distancia (no incluida en el artefacto).
- Exportación en ONNX para inferencia con ONNX Runtime.
- Validación reproducible mediante el runner 5 de la Arena y el recibo `x86-replay-receipt.json`.
- No dispone de generación de texto, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Reproducción de resultados en Microduck Arena: cargar el ONNX y ejecutar el runner 5 sobre las cinco salidas oficiales para verificar el tiempo medio declarado de 0,697 s y el SHA-256 de la política.
- Línea base en competiciones de Hill Climb: usar las cinco marcas (0,695 s, 0,700 s, 0,690 s, 0,700 s y 0,700 s) como referencia contra la que comparar nuevas políticas.
- Investigación en aprendizaje por refuerzo: emplear el esquema de entrenamiento incremental (caminar, sprint llano, pendientes crecientes) como plantilla reproducible en MuJoCo.
- Validación de cadenas de herramientas: comprobar la compatibilidad de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64 frente a la traza de referencia.
- Integración en pipelines de evaluación: automatizar la comprobación del recibo `x86-replay-receipt.json` en CI para detectar regresiones de tiempos o de traza.
- Benchmarking de formatos ONNX en robótica simulada: medir el coste de carga y ejecución de una política pequeña de dos capas de 256 neuronas.

## Benchmarks y rendimiento
Resultados declarados por el autor en el Hill Climb de 1,5 m (runner 5 de la Arena, medido dos veces en Linux x86_64):

| Semilla | Tiempo (s) |
|---|---:|
| 1 | 0,695 |
| 2 | 0,700 |
| 3 | 0,690 |
| 4 | 0,700 |
| 5 | 0,700 |
| Media | 0,697 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; la red descrita (dos capas ocultas de 256 neuronas) es de tamano muy reducido y el repositorio pesa 0,0 GB.
- GPU recomendadas: no disponibles; ONNX Runtime permite ejecución en CPU o GPU según el proveedor configurado.
- GPU de consumo: compatible en principio con cualquier CPU o GPU moderna, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime 1.24.4 con el runner 5 de la Arena; otras herramientas (vLLM, llama.cpp, Ollama, TGI) no aplican a este artefacto.
- Latencia y throughput: no disponibles; el único dato temporal son los tiempos de carrera por semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| microduck-hill-d45-own-policy-c8b5a6d9 | Política RL en ONNX | No disponible | No aplica | 0,697 s de media en 5 salidas (Hill Climb 1,5 m) | No disponible |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política base para Sprint | No disponible | No aplica | No disponible | No disponible |
| a1rb4Ck/microduck-heist | Referencia metodológica (búsqueda por fila más cercana) | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias
- Solo simulación: el autor indica expresamente que no es un controlador para un robot real.
- No es un caminante general: solo cubre las cinco salidas oficiales; fuera de ellas no se garantiza comportamiento válido.
- La política no está dentro del fichero publicado; el ONNX reproduce acciones grabadas y no ejecuta el control en línea con las observaciones de la Arena.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica; el sistema no genera texto.
- Restricciones de licencia: las fuentes no declaran licencia y ninguna obra se relicencia aquí; el uso comercial no está autorizado explícitamente.
- No se permite copiar, editar ni empalmar carreras grabadas de dafrost22.
- Los tiempos reportados dependen de la versión exacta de las dependencias (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y de la plataforma Linux x86_64.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor pide abrir una discusión si algún autor original objeta.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d45-own-policy-c8b5a6d9
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
