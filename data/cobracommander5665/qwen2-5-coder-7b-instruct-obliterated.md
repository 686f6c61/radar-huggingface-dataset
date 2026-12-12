# CobraCommander5665/Qwen2.5-Coder-7B-Instruct-OBLITERATED

## Resumen

Qwen2.5-Coder-7B-Instruct-OBLITERATED es una variante modificada del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por el usuario CobraCommander5665. La modificacion consiste en una "abliteration" (ablacion de direcciones de activacion asociadas al rechazo) aplicada mediante la herramienta OBLITERATUS en su metodo `advanced`, cuyo objetivo es eliminar el comportamiento de rechazo del modelo base. No se trata de un modelo entrenado desde cero, sino de un ajuste post-hoc sobre los pesos del modelo original.

El modelo base, Qwen2.5-Coder-7B-Instruct, es un transformer decoder-only de la familia Qwen2.5 especializado en codigo, con capacidades de instruccion y tool calling. Esta variante hereda esas capacidades, pero elimina los mecanismos de rechazo, lo que la hace relevante para investigacion sobre alineamiento, seguridad y comportamiento de modelos, aunque con riesgos notables para uso en produccion.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 11 de diciembre de 2026. El dato de parametros totales en safetensors (4.454.948.960) no coincide con el tamano nominal de 7B del modelo base, lo que sugiere que el repositorio puede contener pesos en 8 bits o un subconjunto de tensores; este extremo no esta confirmado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), derivada por abliteration del modelo base |
| Parametros totales | 4.454.948.960 segun safetensors del repo (el modelo base nominal es de 7B; discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | pesos en 8-bit segun tags; no se detallan otros formatos |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-Coder-7B-Instruct, con atencion por causalidad estandar y sin componentes MoE ni SSM. La modificacion aplicada no implica reentrenamiento: OBLITERATUS realiza ingenieria de activaciones (abliteration) para identificar y restar direcciones en el espacio de activaciones asociadas al comportamiento de rechazo, en este caso con el metodo `advanced`. No se especifican en la informacion disponible los detalles del dataset, el numero de tokens, ni si hubo RLHF o DPO en esta variante; esos datos pertenecen al modelo base y no se reproducen aqui.

La innovacion tecnica de esta ficha es precisamente la ablacion de rechazo, que altera el comportamiento del modelo sin cambiar su arquitectura. No se documentan en la informacion proporcionada tecnicas como decodificacion especulativa, atencion lineal ni modos de pensamiento adicionales.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre codigo y matematicas, segun las capacidades del modelo base (no verificadas en esta variante).
- Soporte de instrucciones y conversacion multi-turno, segun el modelo base.
- Tool calling / function calling: presumiblemente heredado del modelo base, no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante.
- Multilingue: limitado a ingles segun el tag de idioma del repositorio.
- Comportamiento sin rechazo: la abliteration elimina las respuestas de negativa tipicas del modelo alineado.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento en dominios sensibles, comparandolo con el modelo base.
- Analisis de robustez de filtros: util para evaluar si los sistemas de moderacion externos detectan respuestas que el modelo base rechazaria.
- Generacion de codigo en entornos controlados: puede usarse para tareas de autocompletado y sintesis de codigo, aunque sin garantias de seguridad del modelo base.
- Experimentos de red teaming: sirve como sujeto de prueba para estudiar la eficacia de tecnicas de abliteration y sus limites.
- Docencia e investigacion academica: permite ilustrar en clase como se modifica el comportamiento de un modelo mediante ingenieria de activaciones.
- Pruebas de pipelines de inferencia: util para validar cargas de safetensors en 8 bits con transformers en entornos de laboratorio.
- No se recomienda su uso en atencion al cliente ni en produccion expuesta a usuarios finales por la ausencia de filtros de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en 8 bits y un total de 4.454.948.960 parametros en safetensors, se estima un consumo de aproximadamente 5-6 GB solo para pesos; no confirmado por el autor.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 8 GB o mas de VRAM, dado el tamano del repo (5,9 GB) y los pesos en 8 bits; no confirmado.
- Opciones de despliegue: transformers segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-OBLITERATED | 4.454.948.960 en safetensors (base nominal 7B) | no disponible | no disponible | Hugging Face, 0 descargas | Variante abliterated, sin rechazo |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (segun modelo base) | Apache 2.0 (segun modelo base) | Hugging Face, ampliamente usado | Modelo original alineado |
| Otras variantes abliterated de Qwen2.5-Coder | variable | variable | variable | Hugging Face | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el rechazo, lo que puede producir respuestas daninas, inseguras o no filtradas en dominios sensibles.
- Riesgo elevado de alucinacion y de respuestas sin las salvaguardas del modelo base.
- El tag de idioma indica solo ingles; el soporte multilingue no esta garantizado.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- La discrepancia entre los parametros de safetensors (4,45B) y el tamano nominal del modelo base (7B) no esta aclarada y puede afectar a la reproducibilidad.
- El repositorio tiene 0 descargas y 1 like, sin validacion de la comunidad.
- No se documentan benchmarks, contexto ni requisitos de hardware especificos para esta variante.
- El uso en produccion expuesta a usuarios finales no es recomendable sin capas adicionales de moderacion.

## Enlaces

- Hugging Face: https://huggingface.co/CobraCommander5665/Qwen2.5-Coder-7B-Instruct-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
