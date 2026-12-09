# maxstrobl/llm-assignment1

## Resumen

`maxstrobl/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario maxstrobl que contiene lo que la model card describe como una entrega de curso ("course model submission"). No se trata de un modelo entrenado y publicado para uso general, sino de un paquete de artefactos de un ejercicio academico: dos modelos de PyTorch personalizados (etiquetados como "baseline" y "variant"), cada uno con su propio codigo fuente Python, pesos guardados en formato `.pt` y un fichero `environment.txt` que registra las dependencias de entrenamiento.

La informacion publica es extremadamente limitada. No hay pipeline declarado, no se especifica licencia, no se indican idiomas soportados, no hay model card con especificaciones de arquitectura, numero de parametros o longitud de contexto, y el repositorio no tiene descargas ni "likes". El tamano del repo es de 0,2 GB, lo que sugiere pesos de un modelo pequeno, pero no permite inferir la arquitectura ni el numero de parametros con rigor.

Por tanto, esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre. No debe interpretarse como una evaluacion de capacidades del modelo, sino como una descripcion del artefacto publicado y de sus limitaciones para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica "custom PyTorch models") |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`baseline/best.pt` y `variant/best.pt`) |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos. Solo afirma que son "custom PyTorch models" y que existen dos variantes con codigo fuente Python guardado por separado: `baseline` y `variant`. No se especifica si son transformers, MoE, SSM o hibridos, ni se detalla el numero de capas, dimensiones ocultas, cabezas de atencion o vocabulario del tokenizer.

Respecto al entrenamiento, la unica informacion disponible es que el paquete incluye un fichero `environment.txt` con los paquetes usados durante el entrenamiento y que el entorno de ejecucion requiere PyTorch y las dependencias del tokenizer del curso. No se indica el volumen de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO o fine-tuning supervisado, ni ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.). La model card menciona que el texto de evaluacion se suministra por separado y que los tests del estudiante estan en `tests/`, lo que refuerza la naturaleza academica del artefacto.

## Capacidades

- Generacion de texto mediante el script `tools.py` con los subcomandos `generate` y los argumentos `--device`, `--prompt` y `--tokens`.
- Evaluacion sobre un texto externo mediante el subcomando `evaluate` y el argumento `--text`.
- Ejecucion en CPU (`--device cpu` aparece en los ejemplos de la model card).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- No hay evidencia de capacidades multilingues declaradas.
- No hay evidencia de modo "thinking", vision, audio ni otras capacidades especiales.
- No se documentan capacidades de codigo, matematicas ni razonamiento mas alla de lo que pueda emerger de un modelo de curso sin especificar.

## Casos de uso

- Reproduccion de un ejercicio academico: el paquete esta pensado para ejecutarse desde su propio directorio con el entorno del curso, de modo que un evaluador pueda lanzar `generate` y `evaluate` sobre los pesos `baseline/best.pt` y `variant/best.pt` y comparar ambas variantes.
- Docencia y evaluacion de practicas: un profesor o asistente puede inspeccionar el codigo fuente incluido, ejecutar los tests de `tests/` y verificar que la entrega cumple los requisitos del enunciado sin necesidad de infraestructura adicional.
- Estudio de tecnicas de entrenamiento en PyTorch: al incluir `environment.txt` y el codigo fuente, sirve como referencia para reproducir un pipeline de entrenamiento minimo en un entorno controlado.
- Pruebas de humo de tooling de inferencia: dado que los pesos son `.pt` y el script de generacion es propio, puede usarse para validar flujos de carga de checkpoints PyTorch en CPU antes de migrar a modelos mayores.
- Comparacion baseline vs. variante en un contexto de investigacion: el diseno con dos modelos separados permite medir el efecto de una modificacion concreta sobre una misma tarea de evaluacion, siempre que se disponga del texto de evaluacion que la model card indica que se suministra aparte.
- Ejemplo educativo de empaquetado de modelos: el repositorio ilustra como publicar pesos, codigo y manifiesto (`manifest.json`) junto con el SHA del commit en el Hub, util para ensenar buenas practicas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (0,2 GB) sugiere que el modelo podria caber en GPU de consumo, pero no hay datos de parametros ni de cuantizacion para confirmarlo.
- GPU recomendadas: no disponible. La model card solo documenta ejecucion en CPU (`--device cpu`).
- Compatibilidad con GPU de consumo: no confirmada; el unico modo de ejecucion documentado es CPU.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El unico mecanismo descrito es el script `tools.py` incluido en el paquete, que requiere el entorno del curso (PyTorch y dependencias del tokenizer).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la informacion publicada no especifica arquitectura, parametros, contexto ni tarea objetivo, y el artefacto es una entrega de curso sin benchmarks ni licencia declarada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial, redistribucion ni modificacion. Cualquier uso en produccion requeriria contactar con el autor.
- Artefacto academico sin model card tecnica: no hay especificaciones de arquitectura, parametros, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para tareas reales.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma y contexto: no documentadas.
- Dependencia de un entorno especifico: la ejecucion requiere PyTorch y las dependencias del tokenizer del curso, y el texto de evaluacion se suministra por separado, por lo que el paquete no es autosuficiente.
- Advertencia de seguridad de la propia model card: "Only run source you trust". El codigo se ejecuta localmente y no ha sido auditado por terceros.
- Trazabilidad: la model card pide preservar `manifest.json` y el SHA del commit del Hub; alterar cualquiera de los dos invalida la entrega.
- Cero descargas y cero "likes": no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxstrobl/llm-assignment1
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
