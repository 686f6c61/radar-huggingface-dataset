# Djioni/Safha-LLM

## Resumen

Safha-LLM es un modelo de generacion de texto derivado de QCRI/Fanar-2-27B-Instruct, publicado por el usuario Djioni en Hugging Face. Se distribuye como una cuantizacion de 4 bits en formato MLX (safetensors), orientada a ejecucion en hardware Apple Silicon, y esta enfocada en traduccion y generacion conversacional en arabe estandar moderno (MSA) con soporte RTL, aunque tambien declara capacidad en ingles.

El modelo se presenta bajo la etiqueta de "soberano", lo que sugiere un enfasis en despliegue local y control del modelo en lugar de dependencia de APIs externas. Su relevancia actual radica en que empaqueta un modelo base de 27 mil millones de parametros en un repositorio de 15,2 GB, lo que lo hace candidato a inferencia local en equipos Apple con memoria unificada, y en que la licencia es propia (safha-community-license-1.0) y de acceso restringido mediante gated access.

No obstante, la informacion publicada en la model card es muy escasa: no se detallan datos de entrenamiento, benchmarks ni configuracion de cuantizacion mas alla de la etiqueta "4-bit", por lo que la mayoria de especificaciones tecnicas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), derivada de QCRI/Fanar-2-27B-Instruct |
| Parametros totales | 27B segun el modelo base (recuento del repositorio sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | Arabe estandar moderno (MSA) e ingles (la model card declara solo "en", las etiquetas incluyen "ar" y "msa") |
| Licencia | safha-community-license-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia gemma3_text, segun la etiqueta del repositorio, y el modelo es un fine-tuning o derivado cuantizado de QCRI/Fanar-2-27B-Instruct. El repo pesa 15,2 GB, coherente con pesos de un modelo de 27B en 4 bits, y la libreria declarada es MLX, lo que implica que los pesos estan preparados para el runtime de MLX en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni de innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica informacion funcional es la orientacion a traduccion arabe-ingles y a generacion conversacional con soporte RTL, declarada en las etiquetas y en la descripcion del proyecto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Traduccion entre arabe estandar moderno e ingles.
- Soporte de texto en direccion derecha-a-izquierda (RTL) para arabe.
- Capacidad de razonamiento y codigo: no disponible (no confirmado en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; la arquitectura es de texto.
- Modo thinking: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica arabe-ingles: el modelo puede procesar textos tecnicos en MSA y generar traducciones al ingles (o viceversa) de forma local, sin enviar contenido sensible a APIs externas.
- Atencion al cliente en arabe: despliegue local de un asistente conversacional que responda en MSA con formato RTL correcto, adecuado para entornos con requisitos de soberania de datos.
- Procesamiento de formularios y correspondencia en paises arabofonos: extraccion y reformulacion de texto administrativo en arabe, aprovechando el soporte RTL.
- Asistentes internos con requisitos de privacidad: al ejecutarse via MLX en Apple Silicon, permite inferencia en escritorio sin salida de datos, util para entornos juridicos o administrativos.
- Prototipado de aplicaciones de traduccion en macOS/iOS: la libreria MLX facilita integrar el modelo en aplicaciones nativas de Apple mediante el stack de desarrollo de Apple.
- Evaluacion de modelos "soberanos" en investigacion: como punto de partida para estudios comparativos de cuantizacion 4-bit en modelos de 27B con foco en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 15,2 GB por los pesos en 4 bits, mas overhead de contexto y activaciones; orientado a memoria unificada de Apple Silicon, no a VRAM discreta.
- GPU recomendadas: equipos Apple con al menos 24-32 GB de memoria unificada (MacBook Pro, Mac Studio) para una inferencia comoda; no se documenta soporte para GPUs NVIDIA por el formato MLX.
- ¿Cabe en consumer GPU? No en el sentido habitual: el formato MLX esta pensado para Apple Silicon; en GPUs NVIDIA requeriria conversion a otro formato (no documentada en la informacion disponible).
- Opciones de despliegue: libreria MLX (unica mencionada); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| Safha-LLM | 27B (base) | no disponible | safetensors MLX 4-bit | safha-community-license-1.0 | Restringido (gated) |
| QCRI/Fanar-2-27B-Instruct (base) | 27B | no disponible | safetensors | no disponible | Abierto en HF |
| Alternativas de traduccion arabe-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con otros modelos; la comparacion se limita a formato, licencia y acceso.

## Limitaciones y advertencias

- La model card no documenta evaluacion de sesgos, por lo que se desconocen sesgos conocidos en arabe o ingles.
- Riesgo de alucinacion no cuantificado; al ser un modelo derivado de un base instruct, hereda los riesgos tipicos de generacion libre.
- La etiqueta de idiomas declara unicamente "en" en el campo de idiomas, aunque las tags mencionan "ar" y "msa": existe ambiguedad sobre el soporte real de arabe.
- Licencia propia (safha-community-license-1.0) con acceso restringido: es necesario aceptar condiciones en Hugging Face y revisar los terminos antes de cualquier uso comercial.
- Cuantizacion 4-bit no verificada formalmente en la model card; puede haber degradacion de calidad respecto al modelo base de 27B.
- Formato MLX limita el despliegue a entornos Apple Silicon.
- Repositorio con muy poca traccion (2 descargas, 1 like): baja validacion comunitaria.
- Recuento de parametros sin verificar segun el propio aviso de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Djioni/Safha-LLM
- Modelo base: https://huggingface.co/QCRI/Fanar-2-27B-Instruct
- Libreria MLX: no disponible (no se enlaza documentacion en la informacion proporcionada)
- Paper, blog o demo: no disponible
