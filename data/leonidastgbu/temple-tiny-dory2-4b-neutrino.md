# LeonidasTGBU/Temple-Tiny-Dory2-4B-Neutrino

## Resumen

Temple-Tiny-Dory2-4B-Neutrino es un modelo de la familia Temple publicado por el usuario LeonidasTGBU en Hugging Face, distribuido en formato safetensors y con licencia Apache 2.0. Se trata de una variante "SuperTern-v3.5 vq4d_256" (v2) que ocupa 2,523 GB en el repositorio frente a los 8,232 GB de la version BF16 equivalente, con una similitud coseno media de 0,9469 en 443 capas lineales. El nombre comercial indica "4B", pero los metadatos del Hub registran 1.665.613.888 parametros totales, por lo que la relacion entre denominacion y tamano real no esta documentada.

El modelo se enmarca en el ecosistema de tags del autor: dory2, runa-os, temple-models, supertern-v3.5, dflash y engram-v2. La model card reporta una mejora sobre la version base en tres benchmarks estandar (ARC-Challenge, PIQA y WinoGrande), con un incremento medio de 4,24 puntos porcentuales, y menciona una aceleracion proyectada de 3,56x mediante "DFlash" hasta 536,15 tok/s.

Su relevancia actual es limitada y experimental: el repositorio registra 0 descargas y 0 likes, no declara pipeline ni idiomas soportados y el grueso de la informacion disponible proviene de la propia model card del autor, sin paper, blog ni evaluacion independiente asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la etiqueta como dory2 / supertern-v3.5 vq4d_256) |
| Parametros totales | 1.665.613.888 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | vq4d_256 (variante SuperTern-v3.5); no se detallan otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB (variante vq4d_256 de 2,523 GB) |

## Arquitectura y entrenamiento

La informacion publicada no describe la arquitectura interna: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Las etiquetas del autor apuntan a una arquitectura propia denominada "dory2" combinada con una tecnica de cuantizacion o destilacion llamada "SuperTern-v3.5" en configuracion vq4d_256, aplicada sobre 443 capas lineales con una similitud coseno media de 0,9469 respecto a la version BF16 de 8,232 GB. Esa compresion reduce el tamano de los pesos 3,26 veces.

Tampoco se detallan datos de entrenamiento: no consta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF, DPO o SFT. La model card menciona una variante "p1_nothink_33k_live", lo que sugiere una fase de ajuste posterior con una ventana de entrenamiento o de contexto asociada a 33k, aunque el dato no se explicita. El tag "dflash" se vincula a un mecanismo de aceleracion de decodificacion cuyos detalles tecnicos no se describen.

## Capacidades

- Generacion de texto basica y respuesta a tareas de razonamiento evaluadas en ARC-Challenge, PIQA y WinoGrande.
- No se documentan capacidades de codigo, matematicas, vision, audio ni multimodalidad.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Mecanismo de aceleracion "DFlash" con una velocidad proyectada de 536,15 tok/s y un factor de 3,56x sobre la base, segun medidas del propio autor.
- Variante "nothink" (etiquetas think desactivadas) en la version ajustada p1_nothink_33k_live.

## Casos de uso

- Evaluacion experimental de tecnicas de compresion de pesos: el caso mas directo es reproducir la comparativa BF16 (8,232 GB) frente a vq4d_256 (2,523 GB) con similitud coseno de 0,9469 para validar el metodo SuperTern-v3.5 sobre 443 capas lineales.
- Investigacion sobre aceleracion de decodificacion: el tag dflash y la cifra de 536,15 tok/s permiten probar estrategias de decodificacion especulativa o paralela en entornos de laboratorio.
- Prototipado de modelos ligeros en entornos con poca memoria: al ocupar 2,5 GB en disco, el modelo puede cargarse en GPU de consumo para pruebas de generacion de texto, siempre que no se requiera contexto largo ni multilinguismo.
- Benchmarking academico de razonamiento basico: sirve para reproducir las cifras declaradas en ARC-Challenge (45,82%), PIQA (76,12%) y WinoGrande (66,38%) y contrastarlas con implementaciones propias.
- Estudio de linaje de modelos "Temple" y del ecosistema runa-os: util para analizar como el autor encadena variantes (SuperTern, dflash, engram-v2) y que impacto tienen en calidad y tamano.
- Base para ajuste fino ligero en tareas cerradas: al ser Apache 2.0 y safetensors, puede servir como punto de partida para experimentos de fine-tuning en dominios muy acotados, asumiendo la ausencia de datos sobre contexto e idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, comparando la version base (base_native) con la version v2 (p1_nothink_33k_live):

| Benchmark / metrica | Antes (base) | Despues (v2) | Diferencia |
|---|---:|---:|---:|
| ARC-Challenge (acc_norm) | 39,68% | 45,82% | +6,14 pp |
| PIQA (acc_norm) | 72,52% | 76,12% | +3,59 pp |
| WinoGrande (acc) | 63,38% | 66,38% | +3,00 pp |
| Macro de los 3 benchmarks | 58,53% | 62,77% | +4,24 pp |
| Velocidad proyectada DFlash | 1,00x | 3,56x (536,15 tok/s) | supera el umbral de 300 tok/s |
| Tamano SuperTern-v3.5 (vq4d_256) | 8,232 GB (BF16) | 2,523 GB | 3,26x mas pequeno |

No se han publicado resultados de benchmarks independientes ni comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia basada en el tamano del repositorio, la variante vq4d_256 de 2,523 GB requeriria aproximadamente entre 3 y 4 GB de VRAM para pesos mas cache de atencion, y la version BF16 de 8,232 GB alrededor de 9-10 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, la variante comprimida seria apta para RTX 3060/4060 de 8 GB o superiores; la BF16 encajaria en RTX 4070/4080/4090 de 16-24 GB o en A100/H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente, en cualquier GPU con 8 GB o mas para la variante vq4d_256.
- Opciones de despliegue: no se documentan; al estar en safetensors, seria compatible con cargadores estandar de transformers siempre que la arquitectura dory2 este implementada, y con vLLM o TGI solo si existe soporte para dicha arquitectura. No hay GGUF ni integracion con Ollama publicada.
- Latencia y throughput: unica cifra disponible, 536,15 tok/s proyectados con DFlash (factor 3,56x); no se indica el hardware con el que se midio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de terceros que permitan establecer una comparativa fiable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Trazabilidad muy baja: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y toda la evidencia de calidad procede de la propia model card del autor.
- Discrepancia de tamano: el nombre indica "4B" pero los metadatos del Hub registran 1.665.613.888 parametros totales; conviene verificar el conteo real antes de planificar despliegues.
- Ausencia de datos sobre contexto e idiomas: no se puede asumir un soporte multilinguingue ni una ventana de contexto superior a la estandar.
- Los benchmarks declarados (ARC-Challenge, PIQA, WinoGrande) tienen valores moderados en terminos absolutos (macro de 62,77%) y no hay evaluaciones independientes que los confirmen.
- El rendimiento de 536,15 tok/s es una proyeccion ("Wave-A DFlash Projected Speedup") y no una medicion reproducible publicada; el hardware de referencia no se indica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos pequenos y sin datos de ajuste detallados es una advertencia habitual.
- Sesgos conocidos: no documentados. La ausencia de informacion sobre el dataset de entrenamiento impide evaluar sesgos de genero, idioma o dominio.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero no se detallan terminos adicionales del autor ni condiciones de uso responsable.
- Soporte de herramientas incierto: no hay evidencia de compatibilidad con llama.cpp, Ollama, vLLM ni de implementacion publica de la arquitectura dory2, lo que puede bloquear el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-Neutrino
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
