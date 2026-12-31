# Diablojet/Hy-MT3-1.8B-MLX-5bit

## Resumen

Hy-MT3 1.8B MLX 5-bit es una version cuantizada de tencent/Hy-MT3-1.8B, un modelo de traduccion automatica de 1.800 millones de parametros desarrollado por Tencent. La conversion ha sido realizada por el usuario Diablojet mediante MLX 0.33.0, aplicando cuantizacion afina de 5 bits con grupos de 64 y reorganizando los pesos en paginas de 16 KB para permitir su uso directo desde el archivo, sin etapa de carga y descomposicion previa.

El modelo original resuelve el problema de traduccion automatica neuronal con un tamano compacto de 1.8B, lo que permite ejecutarlo en hardware de consumo de Apple. Esta variante cuantizada reduce el peso a un unico archivo de pesos de 1,23 GB, aproximadamente 1,2 GB de repositorio, con el tokenizador sin modificar.

Es relevante ahora porque, a fecha de su publicacion (31 de diciembre de 2026), no hay descargas ni valoraciones registradas, es una publicacion reciente, y porque una cuantizacion de 5 bits con MLX orientada a Apple silicon facilita la inferencia local en Mac con chip de la serie M. El modelo no es una publicacion oficial de Tencent y no incluye archivo config.json, por lo que la aplicacion que cargue los pesos debe conocer de antemano la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de traduccion de la familia Hy-MT3 de Tencent; la model card no describe la arquitectura) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits afin (MLX, grupos de 64, paginas de 16 KB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (un unico archivo de pesos de 1,23 GB); sin config.json |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna (numero de capas, tipo de atencion, dimensiones del modelo) ni sobre el entrenamiento token a token del modelo original tencent/Hy-MT3-1.8B. Lo unico documentado es que se trata de un modelo de traduccion base de Tencent con 1.800 millones de parametros, de arquitectura no especificada en la informacion disponible.

La variante publicada cambia unicamente el formato de los pesos, que se cuantizan con MLX 0.33.0 en esquema afin de 5 bits con grupos de 64 y se reorganizan en paginas de 16 KB para lectura directa desde el archivo. Los pesos de origen corresponden a la revision 3e6f986e50bc409f31168973183bf653b236174d del modelo original. El tokenizador se mantiene sin cambios. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Traduccion automatica: pipeline de traduccion segun la etiqueta pipeline_tag del repositorio.
- Generacion de texto en tareas de traduccion, en funcion de las capacidades heredadas del modelo base tencent/Hy-MT3-1.8B.
- Ejecucion local en Apple silicon mediante MLX, gracias al formato de pesos y a la lectura directa por paginas de 16 KB.
- Carga sin configuracion automatica: la aplicacion debe conocer la arquitectura del modelo base.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Cobertura multilinguistica: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion local en Mac con chip Apple: el modelo se carga desde MLX con un archivo de 1,23 GB y puede ejecutar tareas de traduccion sin conexion, aprovechando la memoria unificada de los chips de la serie M.
- Aplicaciones de escritorio con privacidad de datos: al no requerir servicios en la nube, se puede integrar en editores de texto o herramientas de documentacion para traducir contenido sensible localmente.
- Traduccion por lotes en equipos de desarrollo: un unico archivo de pesos y el tokenizador permiten automatizar la traduccion de ficheros de recursos (por ejemplo, cadenas de interfaz) con un pipeline local reproducible.
- Prototipos de investigacion sobre cuantizacion de 5 bits: el repositorio incluye SHA256SUMS y manifest.json, lo que facilita validar la integridad de los pesos en experimentos comparativos frente al modelo original de Tencent.
- Procesamiento de documentos en entornos sin GPU dedicada: al estar pensado para MLX, puede desplegarse en portatiles Apple como alternativa a soluciones que exigen CUDA.
- Tests de calidad de traduccion y comparativa con el modelo base: el tokenizador identico permite comparar las salidas cuantizadas frente a tencent/Hy-MT3-1.8B en la misma arquitectura de aplicacion.
- Evaluacion de integracion en apps que ya conocen la arquitectura Hy-MT3: candidato directo para sustituir el modelo sin cuantizar reduciendo el espacio de almacenamiento a 1,23 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y memoria unificada: el repositorio pesa 1,2 GB y el archivo de pesos 1,23 GB; la inferencia requiere adicionalmente memoria para el tokenizador y los estados intermedios, cuya cifra exacta no esta disponible.
- GPU recomendadas: al ser un formato MLX, el hardware objetivo es Apple silicon (chips de la serie M); no se documenta compatibilidad con GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Apple con memoria unificada suficiente para el modelo y el entorno de ejecucion; los modelos concretos no se especifican en la informacion disponible.
- Opciones de despliegue: MLX 0.33.0 o superior; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diablojet/Hy-MT3-1.8B-MLX-5bit | 1.8B | no disponible | 5 bits MLX | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | sin cuantizar | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos de traduccion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de Tencent; el autor de la cuantizacion es Diablojet.
- No incluye archivo config.json: la aplicacion que cargue los pesos debe conocer la arquitectura de antemano, lo que complica la integracion con herramientas que dependen de la configuracion automatica.
- La cuantizacion de 5 bits puede degradar la calidad de traduccion respecto al modelo original de Tencent; no hay benchmarks publicados que cuantifiquen la perdida.
- No hay informacion sobre sesgos, idiomas cubiertos ni riesgo de alucinacion en la documentacion disponible.
- No se documenta el uso comercial mas alla de la licencia Apache 2.0 heredada del modelo original.
- Repositorio sin descargas ni valoraciones registradas: el soporte y la validacion comunitaria son inexistentes a fecha de publicacion.
- Compatibilidad limitada a entornos MLX; no se documenta funcionamiento con otras librerias de inferencia.
- Se recomienda verificar la integridad de los archivos con SHA256SUMS y manifest.json antes de su uso en produccion.

## Enlaces

- https://huggingface.co/Diablojet/Hy-MT3-1.8B-MLX-5bit
- https://huggingface.co/tencent/Hy-MT3-1.8B
