# lorelaela/llm-assignment1

## Resumen

`lorelaela/llm-assignment1` es un repositorio de Hugging Face que contiene dos modelos de lenguaje en PyTorch personalizados, denominados "baseline" y "variant", presentados como entrega de un trabajo de curso. No se trata de un modelo publicado para uso general, sino de un artefacto academico: el autor incluye el codigo fuente Python de cada variante, los pesos entrenados (`best.pt`) y un fichero `environment.txt` con las dependencias necesarias para reproducir el entorno de ejecucion.

El repositorio no proporciona informacion sobre arquitectura, numero de parametros, longitud de contexto, tokenizador ni datos de entrenamiento mas alla de que se trata de modelos PyTorch custom. El tamano del repo (0,2 GB) sugiere pesos de escala reducida, coherente con un ejercicio docente, pero no permite inferir la arquitectura con rigor.

Su relevancia practica es muy limitada fuera del ambito del curso: no hay pipeline declarado, ni licencia, ni idiomas soportados, ni benchmarks. Se documenta aqui como ficha tecnica por completitud, indicando de forma explicita los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo PyTorch custom, sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints PyTorch: `baseline/best.pt`, `variant/best.pt`) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de modelos PyTorch personalizados, con codigo fuente separado para la variante baseline y la variante variant. No se especifica si la arquitectura es un transformer decoder-only, un modelo recurrente o cualquier otra familia, ni se detalla el numero de capas, dimensiones ocultas, cabezas de atencion o vocabulario.

Tampoco se documentan los datos de entrenamiento: no hay numero de tokens, composicion del corpus, ni mencion a fases de ajuste como RLHF, DPO o SFT. El unico dato operativo es que existe un fichero `environment.txt` que registra los paquetes usados durante el entrenamiento, lo que sugiere que la reproducibilidad depende de replicar exactamente ese entorno.

## Capacidades

- Generacion de texto mediante el comando `generate` incluido en `tools.py`, con argumentos de prompt, numero de tokens y dispositivo (por ejemplo, `--device cpu --tokens 2`).
- Evaluacion sobre texto externo mediante el comando `evaluate`, con el texto de evaluacion suministrado por separado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta vision, audio ni modo de razonamiento extendido.
- El alcance funcional declarado se limita a generacion y evaluacion de texto con los scripts del propio repositorio.

## Casos de uso

- Reproduccion de un ejercicio academico: ejecutar `python baseline/source/tools.py generate baseline/best.pt --device cpu --prompt A --tokens 2` para verificar el comportamiento del modelo baseline en un entorno controlado de curso.
- Comparacion baseline frente a variant: lanzar el mismo prompt y numero de tokens sobre ambos checkpoints para medir diferencias de salida dentro de las practicas del curso.
- Evaluacion sobre un corpus de validacion: usar el comando `evaluate` con el texto de evaluacion proporcionado por el instructor para obtener metricas comparables entre las dos variantes.
- Docencia sobre pipelines de PyTorch: el repositorio sirve como ejemplo de empaquetado de codigo de entrenamiento, pesos y dependencias (`environment.txt`) en un unico artefacto reproducible.
- Pruebas de integracion con CPU: el flag `--device cpu` permite ejecutar inferencia sin GPU, util para entornos de laboratorio sin acelerador.
- Verificacion de tests del estudiante: la carpeta `tests/` permite validar que los scripts y pesos cumplen los requisitos de la asignacion antes de la entrega.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion real, dado que no hay informacion sobre calidad, licencia ni seguridad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repo (0,2 GB) sugiere que los pesos caben holgadamente en memoria de CPU, pero no se confirma.
- GPU recomendadas: no disponible. Los ejemplos de la model card usan explicitamente `--device cpu`.
- Compatibilidad con GPU de consumo: no confirmada; por volumen de pesos es plausible que quepa en cualquier GPU consumer, pero no hay dato oficial.
- Opciones de despliegue: scripts propios (`baseline/source/tools.py` y `variant/source/tools.py`) sobre un entorno PyTorch completo definido en `environment.txt`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la model card no declara arquitectura, parametros ni tarea de referencia, y el artefacto corresponde a una entrega de curso sin publicacion asociada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso de uso comercial ni de redistribucion.
- Sin informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad; no apto para produccion.
- Riesgo de alucinacion no cuantificado y, previsiblemente alto, dado el caracter de ejercicio academico y la escala reducida.
- Longitud de contexto, idiomas y tokenizador desconocidos; no se puede garantizar comportamiento multilingue ni conversaciones multi-turno largas.
- La model card advierte explicitamente de ejecutar solo codigo de confianza: los scripts `tools.py` se ejecutan localmente y no han pasado auditoria externa.
- Dependencia de un entorno concreto (`environment.txt`) y de un tokenizador no incluido como artefacto estandar de Hugging Face; la portabilidad fuera del curso no esta garantizada.
- Se debe preservar `manifest.json` y el SHA del commit en el Hub, segun indica el autor, para mantener la integridad de la entrega.
- El texto de evaluacion se suministra por separado, por lo que las metricas no son reproducibles sin material externo al repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lorelaela/llm-assignment1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
