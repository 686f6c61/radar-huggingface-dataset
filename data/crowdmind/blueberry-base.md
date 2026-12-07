# CrowdMind/Blueberry-base

## Resumen

Blueberry-base es un modelo de lenguaje de 125,8 millones de parametros desarrollado por Dustin Loring bajo la organizacion CrowdMind. Se trata de un transformer decoder-only con una arquitectura poco habitual: ocho bloques Transformer distintos en los que los cuatro bloques centrales se ejecutan tres veces cada uno con pesos compartidos, sumando un total de 16 ejecuciones de bloque. En cada frontera del bucle, una compuerta aprendida por token mezcla el estado que entra en la iteracion con el de la pasada anterior.

El modelo es el checkpoint preentrenado de completado de texto en el paso 1.280, entrenado sobre aproximadamente 336 millones de tokens con una longitud de contexto de 2.048 tokens. La ejecucion de entrenamiento registro una perdida de validacion de 0,9651 bits por byte en esta etapa. Existe una version con ajuste fino conversacional publicada como Blueberry en el mismo espacio de Hugging Face.

Su relevancia es fundamentalmente experimental y educativa: el codigo de entrenamiento se basa en NanoChat de Andrej Karpathy y explora tecnicas de comparticion de pesos y recurrencia en bloques intermedios, un area de investigacion activa para reducir el coste computacional manteniendo capacidad efectiva. No obstante, por tamano y volumen de datos de entrenamiento, esta muy lejos de los modelos de produccion actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloques recurrentes (8 bloques, 4 centrales ejecutados 3 veces, 16 ejecuciones totales) y compuerta aprendida por token en las fronteras del bucle |
| Parametros totales | 125.830.379 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `trust_remote_code=True` y Transformers 5.24.0) |
| Tamano del repositorio | 0,5 GB |
| Paso de entrenamiento | 1.280 |
| Tokens de entrenamiento | ~336 millones |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 125,8 millones de parametros con una modificacion estructural significativa: en lugar de apilar bloques independientes, define ocho bloques distintos y hace que los cuatro centrales se ejecuten tres veces cada uno reutilizando los mismos pesos. Esto da lugar a 16 ejecuciones de bloque con el coste de memoria de ocho. En cada frontera del bucle, una compuerta aprendida por token combina el estado de entrada a la iteracion con el de la pasada anterior, lo que permite al modelo modular la contribucion de cada pasada de forma dependiente del token.

El entrenamiento se realizo sobre aproximadamente 336 millones de tokens hasta el paso 1.280, con un contexto de 2.048 tokens, alcanzando una perdida de validacion de 0,9651 bits por byte. El codigo de entrenamiento esta disponible en el repositorio del proyecto Blueberry, que construye sobre NanoChat de Andrej Karpathy. No se dispone de informacion sobre la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y completado de texto auto-regresivo, en su modalidad base de preentrenamiento.
- Razonamiento y codigo: no se han documentado capacidades especificas ni resultados que las respalden.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas de entrenamiento.
- Capacidades especiales: la model card no documenta modo de razonamiento, vision ni audio. La unica particularidad arquitectonica es el bucle de bloques con compuerta por token.
- Version conversacional: existe un ajuste fino de chat publicado como Blueberry, separado de este checkpoint base.

## Casos de uso

- Experimentacion academica con arquitecturas recurrentes: el modelo sirve como referencia reproducible para estudiar comparticion de pesos y ejecucion repetida de bloques en modelos pequenos, con codigo de entrenamiento publico y una perdida de validacion documentada.
- Prototipado de completado de texto en entornos con recursos muy limitados: con 125,8 millones de parametros y un repositorio de 0,5 GB, se puede cargar en una unica GPU de consumo o incluso en CPU para pruebas de generacion con contexto corto.
- Base para ajuste fino de tareas concretas: al ser un checkpoint preentrenado, puede servir de punto de partida para fine-tuning supervisado en dominios especificos con corpus pequenos, dado su bajo coste de entrenamiento.
- Docencia sobre transformers y entrenamiento desde cero: el modelo, derivado de NanoChat, es adecuado para ilustrar el ciclo completo de preentrenamiento, evaluacion con bits por byte y publicacion en Hugging Face.
- Investigacion sobre compuertas de mezcla de estados: la compuerta aprendida por token en las fronteras del bucle es un mecanismo que puede aislarse y evaluarse en experimentos controlados con este modelo como banco de pruebas.
- Generacion de texto de baja latencia en dispositivos: su tamano permite despliegues en hardware modesto donde modelos mayores no caben, siempre que la calidad requerida sea baja y el contexto no supere los 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion proporcionado es la perdida de validacion de 0,9651 bits por byte en el paso 1.280.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 0,25 GB solo para pesos (125,8 millones de parametros); en la practica, con cache KV y overhead del runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. Tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI, y el codigo personalizado del modelo puede requerir adaptaciones para esos runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Blueberry-base | 125,8 M | 2.048 | no disponible | Hugging Face, transformers con codigo remoto | Bloques recurrentes con compuerta por token |
| GPT-2 small | 124 M | 1.024 | MIT | Amplia (transformers, llama.cpp, etc.) | Transformer clasico, sin recurrencia |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Amplia | Entrenado con muchos mas tokens, orientado a produccion |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | Amplia | Suite de investigacion con checkpoints intermedios |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte explicitamente de que, al ser un modelo pequeno, puede generar texto inexacto o sesgado.
- Riesgo elevado de alucinacion: con 336 millones de tokens de entrenamiento y 125,8 millones de parametros, su conocimiento factual es muy limitado.
- Contexto maximo de 2.048 tokens, insuficiente para tareas de contexto largo, RAG con muchos documentos o conversaciones extensas.
- No se especifican los idiomas de entrenamiento; el rendimiento fuera del ingles es incierto y probablemente deficiente.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene contactar con el autor antes de cualquier despliegue en produccion.
- Requiere `trust_remote_code=True` y una version concreta de Transformers (5.24.0), lo que implica ejecutar codigo del autor y anclar dependencias.
- No hay informacion sobre sesgos medidos, filtrado de datos ni evaluaciones de seguridad.
- El checkpoint corresponde al paso 1.280 de preentrenamiento; no ha pasado por RLHF ni por ajuste de instrucciones, por lo que no es adecuado para uso conversacional directo sin la version Blueberry.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrowdMind/Blueberry-base
- Version con ajuste fino conversacional: https://huggingface.co/CrowdMind/Blueberry
- Repositorio del proyecto Blueberry: https://github.com/blueberry-llm/blueberry
- NanoChat de Andrej Karpathy: https://github.com/karpathy/nanochat
