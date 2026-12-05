# AnanyaPathak/esmc-300m-homology-maxsim-v1

## Resumen

ESMC-LI 300M Homology v1 es un modelo de lenguaje de proteinas derivado de ESM-C 300M, desarrollado por AnanyaPathak, orientado especificamente a la recuperacion de homologos locales y remotos mediante interaccion tardia a nivel de residuo (late interaction con MaxSim). A diferencia de los embeddings globales por secuencia, este modelo produce representaciones de 960 dimensiones por residuo que se proyectan a 128 dimensiones y se comparan mediante una suma MaxSim entre residuos de consulta y candidato, lo que permite capturar similitud funcional y estructural con mayor granularidad.

El modelo parte del backbone ESM-C 300M de EvolutionaryScale (332 millones de parametros) y se afina sobre dominios SCOPe 2.08 ASTRAL 40%, ajustando unicamente los tres ultimos bloques transformer y la LayerNorm final, seguido de una proyeccion lineal de 960 a 128 dimensiones con filas normalizadas en L2. Se distribuye como encoder en formato GGUF (F16, 634 MiB) junto con una cabeza de proyeccion congelada en formato NumPy (480 KiB), y se integra a traves del paquete Python `esmc-li` y del runtime nativo `esmc.cpp`.

Su relevancia practica radica en que ofrece busqueda de homologos de forma local, sin depender de servicios externos como BLAST o MMseqs2, con resultados reportados superiores a MMseqs2 en recuperacion (cR@10 de 0,8974 frente a 0,8304 en Swiss-Prot 100K) y en sensibilidad a nivel de superfamilia (0,6048 frente a 0,4765). Esta pensado para indexar y consultar colecciones de proteinas propias directamente en portatiles y estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-C (encoder de proteinas) con cabeza de proyeccion lineal 960 a 128 y scoring MaxSim a nivel de residuo |
| Parametros totales | 332.013.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens; cadenas largas divididas en fragmentos de 2046 residuos con solapamiento de 128 |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de proteinas); no disponible como idioma natural |
| Licencia | Cambrian Open License Agreement (EvolutionaryScale) con Acceptable Use Policy asociada |
| Formato de pesos | GGUF (encoder) y `.npy` (cabeza de proyeccion 128x960) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ESM-C de EvolutionaryScale, un transformer encoder que genera embeddings por residuo de 960 dimensiones. Sobre esa base, el autor congela la mayor parte de la red y afina los tres ultimos bloques transformer junto con la LayerNorm final sobre dominios SCOPe 2.08 ASTRAL 40%, utilizando pares positivos de superfamilia. Posteriormente aplica una proyeccion lineal de 960 a 128 dimensiones con filas normalizadas en L2, que actua como cabeza de recuperacion congelada y se distribuye como fichero `.npy` separado.

El scoring se realiza mediante MaxSim: para cada residuo de la consulta se toma el maximo producto escalar contra los residuos del candidato y se suman esos maximos, lo que equivale a una interaccion tardia tipo ColBERT adaptada a secuencias de proteinas. El entrenamiento uso semilla 0 y el modelo se evalua sobre un split congelado del proyecto. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de features por residuo (960 dimensiones) y proyeccion a 128 dimensiones para recuperacion.
- Busqueda de homologos locales y remotos mediante MaxSim sobre indices de proteinas.
- Busqueda de motivos y dominios a nivel de residuo.
- Ranking de candidatos para analisis downstream (anotacion funcional, filogenia, etc.).
- Indexacion de FASTA propios y consulta por secuencia con `esmc-li`.
- Backend de busqueda Metal fusionado opcional en macOS.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo de embeddings, no generativo.
- Capacidades multilingues: no aplica.

## Casos de uso

- Busqueda de homologos en colecciones propias: indexar un proteoma o un conjunto de dominios en formato FASTA con `esmc-li build` y consultar secuencias nuevas para recuperar candidatos remotos sin depender de BLAST ni de servicios externos.
- Anotacion funcional asistida: usar los homologos recuperados como evidencia para transferir anotaciones de forma controlada, siempre con validacion independiente, aprovechando la sensibilidad a nivel de superfamilia reportada (0,6048 frente a 0,4765 de MMseqs2).
- Busqueda de motivos y dominios: consultar fragmentos cortos contra un indice de dominios SCOPe para identificar familias estructurales o funcionales, gracias al scoring por residuo que preserva la localizacion de la senal.
- Priorizacion en pipelines de biologia estructural: rankear candidatos remotos antes de lanzar predicciones estructurales o estudios de docking, reduciendo el espacio de busqueda.
- Curacion de datasets de proteinas: detectar duplicados o near-duplicates por homologia remota en conjuntos de entrenamiento o evaluacion, con busqueda exacta interactiva a 100K proteinas.
- Analisis en entornos con recursos limitados: desplegar busqueda local en portatiles o estaciones de trabajo (macOS arm64 y Linux x86_64) sin GPU dedicada, dado el tamano del encoder (634 MiB en F16).
- Investigacion en recuperacion de proteinas: servir como baseline reproducible para comparar estrategias de late interaction frente a embeddings globales o metodos clasicos de alineamiento.

## Benchmarks y rendimiento

| Benchmark | ESMC-LI 300M | MMseqs2 |
|---|---|---|
| SCOPe ASTRAL40, cR@10 | 0,9065 (media de tres semillas) | no disponible |
| Swiss-Prot 100K longitud completa, cR@10 | 0,8974 | 0,8304 |
| Swiss-Prot 100K longitud completa, sensibilidad a nivel de superfamilia | 0,6048 | 0,4765 |
| Smoke test 1K SCOPe, top-1 superfamilia | 10/10 | no disponible |

Los resultados corresponden al split de evaluacion congelado del proyecto. No se han publicado en la informacion disponible resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings de proteinas.

## Requisitos de hardware

- VRAM estimada: el encoder en F16 ocupa aproximadamente 634 MiB; la cabeza de proyeccion anade unos 480 KiB. La inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas, y el runtime nativo puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 4 GB de VRAM es suficiente. No se documentan requisitos para A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo moderno (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: paquete `esmc-li` (PyPI), runtime nativo `esmc.cpp`, backend Metal fusionado en macOS arm64 (`pip install "esmc-li[metal]"`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: busqueda exacta interactiva a 100K proteinas y orientada a lotes a 1M; no se publican cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMC-LI 300M Homology v1 | 332 M | 2048 tokens (chunks de 2046) | Embeddings por residuo + MaxSim para recuperacion | Cambrian Open License | GGUF + `.npy` en Hugging Face |
| ESM-C 300M (base) | 332 M | no disponible | Embeddings de proteinas de proposito general | Cambrian Open License | Hugging Face |
| MMseqs2 | no aplica (alineamiento) | no aplica | Alineamiento y busqueda por homologia clasica | GPL-3.0 (herramienta) | Binarios y codigo abierto |
| BLAST | no aplica (alineamiento) | no aplica | Alineamiento local por heuristicas | Dominio publico (NCBI) | Binarios y codigo abierto |

La comparativa con otros modelos de embeddings de proteinas tipo ESM-2 o ProstT5 no esta disponible en la informacion proporcionada. Frente a MMseqs2, el modelo reporta mejor cR@10 y sensibilidad a nivel de superfamilia en el split evaluado, aunque se trata de metodologias distintas (recuperacion densa frente a alineamiento).

## Limitaciones y advertencias

- No apto para anotacion funcional sin validacion independiente.
- No disenado para prediccion de estructura, uso clinico ni diagnostico.
- El modelo se entreno sobre dominios SCOPe; el comportamiento en proteinas de longitud completa esta evaluado pero no garantizado para todas las familias.
- La busqueda exacta es interactiva a 100K proteinas y orientada a lotes a 1M; no escala de forma sublineal.
- El paquete solo soporta macOS arm64 y Linux x86_64; no hay wheel para Windows ni macOS Intel en la version 1.
- Los binarios del runtime en macOS no estan firmados.
- La descarga inicial del modelo es de aproximadamente 664 MB.
- Licencia Cambrian Open License Agreement con Acceptable Use Policy: revisar restricciones de uso comercial y de uso aceptable antes de desplegar en produccion.
- No existe afiliacion oficial con EvolutionaryScale; el autor lo declara explicitamente.
- Riesgo de falsos positivos en homologos remotos: el scoring MaxSim puede priorizar similitud de embedding sobre homologia evolutiva real, por lo que conviene combinar con alineamiento o validacion estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnanyaPathak/esmc-300m-homology-maxsim-v1
- Repositorio GitHub: https://github.com/AnanyaP-WDW/esmc-li
- Paquete PyPI: https://pypi.org/project/esmc-li/
- Paper del proyecto: https://github.com/AnanyaP-WDW/esmc-li/blob/main/paper/main.md
- Indices publicados: https://huggingface.co/datasets/AnanyaPathak/esmc-li-indexes
- Modelo base ESM-C 300M: https://huggingface.co/EvolutionaryScale/esmc-300m-2024-12
- Licencia Cambrian Open License Agreement: https://www.evolutionaryscale.ai/policies/cambrian-open-license-agreement
- Acceptable Use Policy: https://www.evolutionaryscale.ai/policies/acceptable-use-policy
- Copia de la licencia en el repositorio: https://github.com/AnanyaP-WDW/esmc-li/blob/main/CAMBRIAN-OPEN-LICENSE.md
