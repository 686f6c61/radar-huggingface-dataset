# kiel2/Kiel-3-Luna

## Resumen

Kiel-3-Luna es un modelo publicado en Hugging Face por el usuario kiel2 bajo el identificador `kiel2/Kiel-3-Luna`. La informacion disponible se reduce a los metadatos del repositorio y a una model card practicamente vacia, que unicamente incluye etiquetas (`kiel`, `astra-branded`, `luna`) y un encabezado con un icono de marca "Astra". No se documenta ni la arquitectura, ni el proceso de entrenamiento, ni las capacidades del modelo.

El repositorio ocupa 4.9 GB, un tamano compatible con pesos en precision de 16 bits de un modelo de aproximadamente 2.000 a 2.500 millones de parametros (asumiendo 2 bytes por parametro y sin contar posibles ficheros adicionales), aunque esta cifra es una estimacion indirecta y no un dato declarado por el autor. El modelo registra 33 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

Su relevancia practica es baja en el estado actual: al no existir documentacion tecnica, licencia declarada ni evaluaciones publicadas, no es posible recomendarlo para entornos de produccion ni verificar su procedencia o sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el tamano del repo, 4.9 GB, sugiere del orden de 2.000-2.500 millones en FP16, estimacion no confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene 4.9 GB de ficheros, pero no se especifica si son safetensors, GGUF u otro formato) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura hibrida o un modelo de espacio de estados. Tampoco se indica el numero de capas, dimensiones de atencion, tipo de tokenizador ni vocabulario.

Respecto al entrenamiento, no hay datos sobre el volumen de tokens utilizados, la composicion del dataset, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre tecnicas destacables como decodificacion especulativa o atencion lineal. Las etiquetas `astra-branded` y `luna` sugieren una posible marca o familia interna del autor, pero no aportan informacion tecnica verificable.

## Capacidades

No se han documentado capacidades en la informacion disponible. En concreto, no consta:

- Generacion de texto, razonamiento, codigo o matematicas.
- Soporte de tool calling o function calling.
- Soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues.
- Modo de razonamiento extendido (etiquetas think), vision, audio u otras modalidades.

Cualquier afirmacion sobre estas capacidades requeriria probar el modelo directamente, algo que no se ha hecho en esta ficha.

## Casos de uso

No es posible proponer casos de uso concretos y realistas con garantias, porque se desconocen las capacidades, el contexto y la licencia del modelo. A modo de orientacion general, un modelo de este tamano (si la estimacion de 2.000-2.500 millones de parametros es correcta) podria emplearse en tareas de generacion de texto y clasificacion en local, pero no hay evidencia publicada que respalde un uso concreto. Se recomienda no desplegarlo en produccion hasta que el autor publique documentacion tecnica, licencia y evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Si se confirma un tamano de 2.000-2.500 millones de parametros, en FP16 requeriria aproximadamente 5-6 GB de VRAM (pesos mas cache KV), y en cuantizacion de 4 bits del orden de 2-3 GB. Son estimaciones no verificadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano del repositorio (4.9 GB) seria plausible en tarjetas con 8 GB o mas de VRAM, pero no hay documentacion que lo respalde.
- Opciones de despliegue: no disponible (no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al desconocerse la arquitectura, el tamano exacto y la licencia, no es posible establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, datos de entrenamiento ni evaluaciones.
- Licencia no declarada: no se puede determinar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion.
- Procedencia incierta: el autor no publica informacion sobre el origen de los datos de entrenamiento, lo que impide evaluar riesgos de sesgo, contaminacion de benchmarks o problemas de derechos de autor.
- Riesgo de alucinacion desconocido: sin benchmarks ni pruebas, no hay forma de estimar la fiabilidad de las respuestas.
- Idiomas y contexto desconocidos: no se puede planificar su uso multilingue ni en tareas que requieran ventanas largas.
- Adopcion muy baja (33 descargas, 0 likes): no existe comunidad ni soporte que permita contrastar experiencias.
- Posible marca o modelo interno: las etiquetas `astra-branded` y `luna` sugieren un origen experimental o privado, no un lanzamiento publico maduro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kiel2/Kiel-3-Luna
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
