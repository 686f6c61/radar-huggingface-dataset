# AnanyaPathak/esmc-li-300m-homology-v1

## Resumen

ESMC-LI 300M Homology v1 es un modelo de lenguaje de proteinas derivado de ESM-C 300M, desarrollado por AnanyaPathak, orientado especificamente a la recuperacion de homologos proteicos locales y remotos mediante interaccion tardia a nivel de residuo (late interaction con MaxSim). A diferencia de un uso generativo del backbone, este modelo se emplea como codificador de caracteristicas: produce embeddings de residuo de 960 dimensiones que, tras una proyeccion lineal congelada de 960 a 128, se comparan mediante MaxSim para ordenar candidatos en un indice de proteinas.

El modelo resuelve un problema concreto de bioinformatica: la busqueda de similitud de secuencias con mayor sensibilidad que las herramientas clasicas de alineamiento, como demuestran sus resultados frente a MMseqs2 en Swiss-Prot 100K. Se distribuye como un unico fichero GGUF de cuantizacion f16 (634 MiB) mas una cabeza de proyeccion en formato NumPy, y se integra en el ecosistema del paquete `esmc-li` y del runtime nativo `esmc.cpp`.

Es relevante ahora porque ofrece una alternativa de recuperacion densa, ejecutable en local, con licencia Cambrian Open License Agreement y un rendimiento declarado de cR@10 de 0,9065 en el split de evaluacion congelado del proyecto. El modelo base subyacente es EvolutionaryScale/esmc-300m-2024-12, con 332.013.120 parametros reales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ESM-C 300M) con cabeza de proyeccion lineal 960 a 128 y scoring MaxSim a nivel de residuo |
| Parametros totales | 332.013.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens; cadenas largas fragmentadas en trozos de 2046 residuos con solapamiento de 128 |
| Tipos de cuantizacion | f16 (fichero GGUF distribuido); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | Cambrian Open License Agreement (EvolutionaryScale) |
| Formato de pesos | GGUF (codificador) y `.npy` (cabeza de proyeccion 128×960) |

## Arquitectura y entrenamiento

El backbone es ESM-C 300M, un transformer que genera embeddings de residuo de 960 dimensiones. El ajuste fino se aplico unicamente a los ultimos 3 bloques del transformer y a la LayerNorm final, seguido de una proyeccion lineal de 960 a 128 dimensiones con filas normalizadas en L2. La cabeza de proyeccion queda congelada tras el entrenamiento. El scoring combina las filas de residuo de consulta y candidato mediante una suma MaxSim sin normalizacion adicional.

Los datos de entrenamiento son dominios SCOPe 2.08 ASTRAL 40%, con pares positivos de superfamilia. La semilla usada fue 0. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en este tipo de modelo). La innovacion tecnica destacable es el uso de late interaction a nivel de residuo sobre un codificador de proteinas, combinado con un indice exacto y un backend de busqueda fusionado opcional en Metal para macOS.

## Capacidades

- Extraccion de caracteristicas de secuencias proteicas: genera embeddings de residuo de 960 dimensiones por secuencia.
- Recuperacion de homologos locales y remotos mediante MaxSim sobre vectores de residuo proyectados a 128 dimensiones.
- Busqueda de motivos y dominios proteicos en indices construidos a partir de ficheros FASTA propios.
- Ranking de candidatos para analisis posteriores (priorizacion de secuencias para validacion experimental).
- Construccion de indices locales a partir de FASTA mediante el comando `esmc-li build`.
- Busqueda sobre indices preconstruidos, como `scope-1k`, con recuperacion top-k.
- Soporte de backend de busqueda fusionado en Metal en macOS (instalacion opcional `esmc-li[metal]`).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Busqueda de homologos remotos en proteomas completos: el modelo permite indexar un conjunto de proteinas (por ejemplo, Swiss-Prot 100K) y recuperar candidatos por similitud con mayor sensibilidad que MMseqs2 a nivel de superfamilia, segun los resultados declarados.
- Anotacion funcional asistida por transferencia: dado un candidato recuperado, se puede usar la anotacion de la proteina de referencia como hipotesis inicial, siempre con validacion independiente.
- Busqueda de motivos y dominios: al operar a nivel de residuo con MaxSim, permite localizar regiones parcialmente similares dentro de cadenas largas fragmentadas en trozos de 2046 residuos.
- Priorizacion de candidatos en pipelines de biologia estructural: ordenar secuencias por similitud antes de seleccionar entradas para prediccion estructural o estudios experimentales.
- Construccion de bases de datos internas de recuperacion: el comando `esmc-li build` permite indexar FASTA propios y consultarlos con `esmc-li search`, util para equipos con colecciones privadas de secuencias.
- Integracion en flujos de analisis reproducibles: el paquete `esmc-li` en PyPI y el runtime `esmc.cpp` permiten ejecutar la recuperacion en local, sin depender de servicios externos, en macOS arm64 y Linux x86_64.
- Filtrado rapido en exploracion de familias proteicas: la busqueda exacta es interactiva a 100K proteinas y orientada a lotes a 1M, lo que permite cribar conjuntos medianos antes de analisis mas costosos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SCOPe ASTRAL40, cR@10 | 0,9065 (media de tres semillas) |
| Swiss-Prot 100K a longitud completa, cR@10 | 0,8974 (MMseqs2: 0,8304) |
| 100K a longitud completa, sensibilidad a nivel de superfamilia | 0,6048 (MMseqs2: 0,4765) |
| Smoke test SCOPe 1K, top-1 superfamilia | 10/10 |

Estos resultados corresponden al split de evaluacion congelado del proyecto. El protocolo, las lineas base y las limitaciones se detallan en el paper del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador GGUF f16 ocupa 634 MiB; con la cabeza de proyeccion (480 KiB) y margen de trabajo, la inferencia cabe holgadamente en GPUs de 4 GB o menos, aunque no se documenta un requisito minimo oficial.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cualquier GPU consumer reciente es suficiente. El proyecto menciona un backend Metal fusionado para macOS arm64.
- Cabe en GPU consumer: si, dado el tamano del modelo (332 millones de parametros, f16).
- Opciones de despliegue: paquete `esmc-li` (PyPI), runtime nativo `esmc.cpp`, backend Metal opcional en macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que la busqueda exacta es interactiva a 100K proteinas y orientada a lotes a 1M.
- Plataformas soportadas: macOS arm64 y Linux x86_64; no hay wheel para Windows ni para macOS Intel en la version 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMC-LI 300M Homology v1 | 332 M | 2048 tokens (trozos de 2046 residuos) | Recuperacion densa con late interaction MaxSim | Cambrian Open License Agreement | GGUF + `.npy` en Hugging Face; paquete PyPI |
| ESM-C 300M (base) | 300 M aprox. | No disponible | Codificador de proteinas para embeddings | Cambrian Open License Agreement | Hugging Face |
| MMseqs2 | No aplica (herramienta de alineamiento) | No aplica | Busqueda por similitud de secuencias clasica | No disponible en la informacion | Herramienta de linea de comandos |

La comparacion con MMseqs2 se limita a los resultados de recuperacion declarados por el autor; no se dispone de datos de otros codificadores de proteinas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para anotacion funcional sin validacion independiente.
- No disenado para prediccion estructural ni para uso clinico o diagnostico.
- No existe afiliacion oficial con EvolutionaryScale; el modelo es un derivado de terceros.
- Entrenado sobre dominios SCOPe; el comportamiento a longitud completa esta evaluado pero no garantizado para todas las familias proteicas.
- La busqueda exacta es interactiva a 100K proteinas y orientada a lotes a 1M; no se documenta escalado a conjuntos mayores.
- Solo hay soporte para macOS arm64 y Linux x86_64; sin wheel para Windows ni macOS Intel en la version 1.
- Los binarios de runtime para macOS no estan firmados.
- El modelo se descarga en el primer uso (aproximadamente 664 MB).
- Riesgo de sesgo derivado de la composicion de SCOPe 2.08 ASTRAL 40%, que no representa de forma uniforme toda la diversidad proteica.
- La licencia Cambrian Open License Agreement impone condiciones de uso comercial y esta sujeta al Acceptable Use Policy de EvolutionaryScale; es necesario revisar ambos documentos antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnanyaPathak/esmc-li-300m-homology-v1
- Repositorio GitHub: https://github.com/AnanyaP-WDW/esmc-li
- Paquete PyPI: https://pypi.org/project/esmc-li/
- Paper: https://github.com/AnanyaP-WDW/esmc-li/blob/main/paper/main.md
- Indices en Hugging Face: https://huggingface.co/datasets/AnanyaPathak/esmc-li-indexes
- Licencia Cambrian Open License Agreement: https://www.evolutionaryscale.ai/policies/cambrian-open-license-agreement
- Acceptable Use Policy: https://www.evolutionaryscale.ai/policies/acceptable-use-policy
- Copia de la licencia en el repositorio: https://github.com/AnanyaP-WDW/esmc-li/blob/main/CAMBRIAN-OPEN-LICENSE.md
- Modelo base: https://huggingface.co/EvolutionaryScale/esmc-300m-2024-12
