# lazarbicolli01/llm-assignment1

## Resumen

`lazarbicolli01/llm-assignment1` es un repositorio de Hugging Face que contiene un modelo de lenguaje de tipo baseline y una variante, ambos implementados como modelos personalizados de PyTorch. Segun la model card, se trata de una entrega de un trabajo de curso ("Course model submission"), no de un modelo de produccion ni de un lanzamiento de una organizacion de investigacion. El paquete incluye codigo fuente separado para el baseline y la variante, pesos guardados como `best.pt` en cada carpeta, un fichero `environment.txt` con las dependencias de entrenamiento y pruebas de estudiante en `tests/`.

La informacion publica es muy limitada: el repositorio ocupa 0,2 GB, no tiene descargas ni likes, y no declara licencia, idiomas, pipeline ni arquitectura en los metadatos de Hugging Face. La model card solo describe como ejecutar inferencia y evaluacion mediante scripts de linea de comandos (`tools.py generate` y `tools.py evaluate`) sobre CPU.

Por tanto, esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que no aparece en la informacion proporcionada. No debe considerarse un modelo listo para uso general: es un artefacto academico con instrucciones de ejecucion acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo personalizado de PyTorch; no se especifica transformer, MoE ni SSM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `best.pt`, formato PyTorch nativo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best.pt`) en las carpetas `baseline/` y `variant/` |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | No disponible |
| Dependencias | Registradas en `environment.txt` (PyTorch y tokenizer del entorno del curso) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de "custom PyTorch models" con dos variantes: un baseline y una variante, cada una con su propio codigo fuente en Python y sus pesos `best.pt`. No se detalla el tipo de arquitectura (transformer, MoE, SSM o hibrida), el numero de parametros, la longitud de contexto, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato operativo sobre el entrenamiento es que existe un fichero `environment.txt` que registra los paquetes usados durante el entrenamiento, y que el paquete incluye un `manifest.json` y el SHA del commit en el Hub que deben preservarse. Las pruebas del estudiante se encuentran en `tests/`. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto mediante el comando `python baseline/source/tools.py generate baseline/best.pt --device cpu --prompt A --tokens 2` (y el equivalente para la variante).
- Evaluacion sobre un texto externo mediante `python baseline/source/tools.py evaluate baseline/best.pt --text EVAL_TEXT --device cpu`.
- Ejecucion en CPU (`--device cpu`), sin requisitos de GPU documentados.
- Dos configuraciones comparables: baseline y variante, pensadas para contrastar resultados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluacion academica de modelos: el paquete permite reproducir la generacion y la evaluacion del baseline y de la variante sobre un texto de evaluacion suministrado por separado, util para comparar dos configuraciones en un contexto docente.
- Reproducibilidad de trabajos de curso: al preservar `manifest.json` y el SHA del commit del Hub, se puede verificar que los resultados corresponden exactamente a la entrega original.
- Pruebas de integracion en CPU: los comandos documentados se ejecutan con `--device cpu`, lo que permite validar el pipeline en maquinas sin GPU.
- Analisis de diferencias entre baseline y variante: al mantener codigo fuente separado, se puede inspeccionar que cambios introduce la variante respecto al baseline.
- Docencia sobre empaquetado de modelos: sirve como ejemplo de estructura de entrega (codigo, pesos, entorno, tests y manifiesto) para cursos de aprendizaje automatico.
- Verificacion de entorno: el fichero `environment.txt` permite reconstruir las dependencias de entrenamiento y comprobar compatibilidad con el entorno del curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, pero no se detalla el reparto entre pesos, codigo y dependencias.
- GPU recomendadas: no disponibles; los comandos documentados usan `--device cpu`.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: ejecucion mediante los scripts `tools.py` del propio paquete con el entorno del curso (PyTorch y tokenizer). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la informacion publica no especifica arquitectura, tamano, contexto ni rendimiento, y se trata de una entrega academica sin benchmarks publicados.

## Limitaciones y advertencias

- La model card advierte explicitamente: "Only run source you trust". El paquete incluye codigo Python ejecutable que no ha sido auditado en esta ficha.
- No hay licencia declarada, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingue.
- No se declaran benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- No se documenta el volumen ni la procedencia de los datos de entrenamiento, por lo que no se pueden evaluar sesgos ni riesgo de alucinacion de forma fundamentada.
- La evaluacion requiere un texto (`EVAL_TEXT`) suministrado por separado, que no forma parte del repositorio.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- Es un artefacto academico: no esta pensado para produccion ni para uso en aplicaciones reales sin una evaluacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lazarbicolli01/llm-assignment1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
