# dadudu/microduck-bubu-hl-v44

## Resumen

Bubu HL V44 – Sock Heist es un controlador de política ("policy") para robótica publicado por el usuario dadudu bajo la librería `microduck` y el pipeline `robotics`. Se trata de un modelo de control aritmético condicionado por observaciones para la tarea simulada denominada "Sock Heist", con una ventana de 6 m, y explícitamente sin inferencia de red neuronal. El controlador combina una política polinómica suave para la señal verde ("green-light") con una mezcla equitativa de control polinómico y afín local fino para la señal roja ("red-light"), ajustados a partir de trayectorias observadas por el propio autor.

El modelo es relevante como ejemplo de enfoque "clásico" frente a las políticas neuronales en robótica simulada: solo consume la observación oficial de 61 dimensiones en tiempo de ejecución y no utiliza semilla, estado futuro del semáforo ni estado privilegiado del simulador. Sus resultados son locales (runner oficial v0.7.0: 15,192 s con 5/5 finalizaciones; 80 carreras ciegas emparejadas con media de 14,563 s) y no constituyen la puntuación del leaderboard alojado.

La ficha refleja la información disponible en la model card; numerosos campos técnicos (parámetros, contexto, licencia, idiomas) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control aritmético condicionado por observaciones (polinomios y control afín local); sin red neuronal |
| Parametros totales | no disponible (no aplica: no hay red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (SHA256: d026265d41004601c875f7411d78a67fdae11566f848934d88950b5f22ae76b5) |

## Arquitectura y entrenamiento

El controlador no emplea una red neuronal: es una política aritmética que mapea la observación oficial de 61 dimensiones a acciones de control. Para el estado de luz verde utiliza una política polinómica suave; para el estado de luz roja emplea una mezcla a partes iguales entre control polinómico y control afín local fino. Los coeficientes se ajustaron ("fit") con trayectorias observadas previamente por el propio autor.

En tiempo de ejecución solo se proporciona la observación oficial de 61 dimensiones; no se usa semilla, estado futuro del semáforo ni estado privilegiado del simulador. El artefacto se distribuye en formato ONNX. No se documentan volúmenes de datos de entrenamiento, procesos de RLHF/DPO ni innovaciones adicionales más allá del esquema polinómico/afín descrito.

## Capacidades

- Control de política para la tarea simulada "Sock Heist" (ventana de 6 m).
- Condicionamiento exclusivo por la observación oficial de 61 dimensiones.
- Conmutación entre política de luz verde (polinomios suaves) y luz roja (mezcla de polinomios y afín local).
- Inferencia mediante ONNX, sin red neuronal.
- Ejecución en simulación con el runner oficial local v0.7.0.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Evaluación de políticas no neuronales en simulación: sirve como línea base "clásica" para comparar contra políticas neuronales en la misma tarea y runner.
- Carreras ciegas reproducibles: el autor reporta 120 carreras ciegas independientes y 80 carreras ciegas emparejadas, útil para protocolos de evaluación estadística.
- Investigación en control aritmético: permite estudiar el ajuste de políticas polinómicas y afines locales sobre trayectorias observadas.
- Integración en pipelines ONNX: el artefacto ONNX se puede cargar en runtimes compatibles para ejecutar el controlador dentro de un bucle de simulación.
- Estudio de condición de señal (semáforo): ilustra cómo separar políticas por estado de luz sin acceso a estado privilegiado del simulador.
- Benchmarking de latencia y determinismo: al no haber red neuronal, el coste computacional es bajo y determinista, adecuado para pruebas de control en tiempo real simulado.

## Benchmarks y rendimiento

Resultados locales reportados por el autor (no son la puntuación del leaderboard alojado):

| Metrica | Valor |
|---|---|
| Runner oficial local v0.7.0 (tiempo) | 15,192 s |
| Finalizaciones (runner local) | 5/5 |
| Carreras ciegas independientes | 120 completadas |
| Media en 80 carreras ciegas emparejadas | 14,563 s |
| Validación en robot físico | no realizada (solo simulación) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un controlador aritmético en ONNX, sin red neuronal, por lo que el requisito de memoria GPU debería ser mínimo o nulo.
- GPU recomendadas: no disponible; al no requerir inferencia neuronal, podría ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí, aunque no está documentado.
- Opciones de despliegue: runtime ONNX y el runner oficial local v0.7.0 de microduck; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se reportan tiempos de carrera (15,192 s en runner local; 14,563 s de media en 80 carreras ciegas emparejadas).

## Comparativa con modelos similares

No disponible. La model card no menciona modelos comparables de la misma tarea o familia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bubu HL V44 – Sock Heist | no aplica (sin red neuronal) | no disponible (obs. de 61 dim.) | 15,192 s local, 5/5; 14,563 s media en 80 carreras ciegas | no disponible | Hugging Face (dadudu/microduck-bubu-hl-v44) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo validado en simulación; no hay validación en robot físico.
- Los resultados son locales y no equivalen a la puntuación del leaderboard alojado.
- Específico de la tarea "Sock Heist" y del runner oficial v0.7.0; no se documenta generalización a otras tareas.
- Depende de la observación oficial de 61 dimensiones; no usa estado privilegiado ni estado futuro del semáforo, lo que limita su aplicabilidad fuera de ese contrato de observación.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles (no aplica a un controlador robótico).
- Al ser un controlador aritmético ajustado a trayectorias observadas, puede degradarse ante distribuciones de observación distintas a las de ajuste.
- No se documentan sesgos, riesgo de alucinación ni caveats adicionales de producción.

## Enlaces

- Hugging Face: https://huggingface.co/dadudu/microduck-bubu-hl-v44
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
