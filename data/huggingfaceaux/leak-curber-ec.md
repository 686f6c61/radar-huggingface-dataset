# huggingfaceaux/leak-curber-ec

## Resumen

Leak CURBER enzyme classification es un sistema de clasificacion de enzimas que predice un numero EC (Enzyme Commission) de cuatro niveles por cada secuencia unica de proteina. Lo desarrolla el usuario `huggingfaceaux` y esta disenado para ejecutarse integramente en CPU y sin conexion a red durante la inferencia, lo que lo hace adecuado para entornos aislados o competiciones con restricciones estrictas de tiempo y recursos. El repositorio ocupa 0,1 GB e incluye pesos en formato safetensors.

El enfoque es hibrido: combina una busqueda de homologia con MMseqs2 sobre 186.488 secuencias de entrenamiento etiquetadas, seguida de una votacion de EC ponderada por similitud, y un clasificador basado en embeddings de ESM-2 8M mas un MLP para los casos en que la mejor coincidencia no supera el umbral de identidad. No es un modelo generativo, sino un pipeline de clasificacion con salvaguardas de tiempo y fallbacks deterministas.

Su relevancia es practica: demuestra una alternativa ligera (pico de 1,6 GB de RAM, unos 180 s nativos para 11.367 secuencias) a modelos de lenguaje de proteinas de gran tamano para anotacion funcional a escala, con tiempos predecibles dentro de un limite de 15 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: busqueda de homologia MMseqs2 (k-NN ponderado por similitud) + embeddings ESM-2 8M con cabeza MLP |
| Parametros totales | ESM-2 8M (8 millones en el encoder); el resto del sistema no tiene parametros entrenables aparte de la cabeza MLP |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de secuencias de proteinas, sin ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modalidad: secuencias de aminoacidos) |
| Licencia | No disponible en los metadatos del repo; ESM-2 8M es MIT y MMseqs2 GPLv3 (no redistribuido) |
| Formato de pesos | safetensors (repo); `weights/mlp_esm2_8M.pt` (PyTorch) y `weights/esm2_8M/` para el encoder |

## Arquitectura y entrenamiento

El pipeline se compone de cinco pasos deterministas. Primero se deduplican secuencias identicas como hace el evaluador. Despues MMseqs2 (release 19-ab57c, sensibilidad 5,7, 2 hilos) busca cada entrada frente a 186.488 secuencias unicas de entrenamiento (`weights/ref/train_ref.fasta.gz`). Sobre las 10 mejores coincidencias se calcula una votacion de EC ponderada: `score(ec) = Σ bits² · [ec ∈ ECs(hit)] / |ECs(hit)|`. Las entradas cuyo mejor hit queda por debajo del umbral de identidad (o sin hit) se embeben con ESM-2 8M (facebook/esm2_t6_8M_UR50D, pooling de media) y se puntuan con un MLP entrenado con etiquetas suaves 1/n; su softmax se fusiona con la votacion de MMseqs2. Un guardia de tiempo detiene este paso si el proceso se acerca al limite de 15 minutos.

Los hiperparametros (umbral, peso de fusion, k, potencia) estan en `weights/config.json` y se eligieron sobre un holdout consciente de similitud: los datos de entrenamiento se agruparon al 50% de identidad con MMseqs2, se retuvieron clusters completos y se repondero para igualar la distribucion de identidad entre entrenamiento y validacion. La salida siempre contiene entre 1 y 10 EC distintos de `ec_vocabulary.json` (ExPASy ENZYME, release 02-Sep-2026, CC BY 4.0), ordenados de mejor a peor, con fallbacks en cascada (solo ESM, luego el EC mas frecuente del entrenamiento) si falla MMseqs2 o ESM.

## Capacidades

- Clasificacion de secuencias de proteina en un numero EC de cuatro niveles (L4/L3/L2/L1) con lista ordenada de hasta 10 candidatos.
- Ejecucion 100% en CPU y sin red en inferencia; el acceso a red solo se usa en la construccion de la imagen Docker.
- Busqueda de homologia a gran escala con MMseqs2 sobre 186.488 secuencias de referencia.
- Clasificacion de respaldo mediante embeddings de proteina ESM-2 8M y una cabeza MLP.
- Deduplicacion exacta de secuencias de entrada para reducir computo.
- Gestor de tiempo automatico: reduce la sensibilidad de busqueda en entradas grandes (mas de 16.000 secuencias unicas) y omite el paso ESM si se acerca al limite de 15 minutos.
- Fallbacks deterministas que garantizan la escritura del fichero de salida incluso ante fallos.
- Registro de progreso en stderr con segundos transcurridos.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades multilingues o multimodales.

## Casos de uso

- Anotacion funcional masiva de metagenomas: el sistema procesa miles de secuencias por lotes en CPU; con 11.367 entradas unicas tarda unos 180 s nativos y 403-456 s bajo emulacion x86, con un pico de 1,6 GB de RAM, lo que permite anotar conjuntos completos en un servidor sin GPU.
- Clasificacion de proteinas noveles sin homologos cercanos: cuando el mejor hit de MMseqs2 queda por debajo del umbral de identidad, el embedding de ESM-2 8M y el MLP aportan una prediccion complementaria fusionada con la votacion.
- Entornos aislados o con requisitos de cumplimiento: la inferencia se ejecuta con `--network none`, lo que encaja en instalaciones sin salida a internet o con auditoria de dependencias.
- Competiciones y evaluaciones con limite de tiempo: el guardia de tiempo y los fallbacks garantizan que el fichero de salida se escriba dentro del limite de 15 minutos incluso en entradas grandes.
- Enriquecimiento de bases de datos de enzimas: la salida multietiqueta (1-10 EC ordenados) permite conservar candidatos alternativos para revision manual y asignar confianza relativa.
- Deteccion de duplicados y consolidacion de catalogos: la deduplicacion exacta previa evita recalcular y permite mapear secuencias repetidas a una unica prediccion.
- Integracion en pipelines de biocuracion: el CLI (`python /app/predict.py --input INPUT.parquet --output OUTPUT.jsonl`) acepta parquet con columnas `id` y `sequence` y produce JSONL, facil de encadenar con scripts de control de calidad.
- Prototipado en portatiles: el modelo corre en un Mac con emulacion x86 en menos de 8 minutos para el conjunto de validacion, con 2 CPUs y 16 GB de memoria asignados.

## Benchmarks y rendimiento

Resultados locales declarados en la model card (holdout consciente de similitud, reponderado a la distribucion de validacion; 19.085 secuencias):

| Metodo | L4 | L3 | L2 | L1 |
|---|---|---|---|---|
| Leak CURBER (pipeline completo) | 0,753 | 0,929 | 0,941 | 0,961 |
| Baseline EC mas frecuente (starter) | 0,010 | 0,043 | 0,130 | 0,387 |

Rendimiento de ejecucion en las 11.367 entradas unicas de validacion con `--cpus 2 --memory 16g --network none --user 1000:1000`:

| Metrica | Valor |
|---|---|
| Tiempo nativo | ~180 s |
| Tiempo bajo emulacion x86 (Apple silicon) | 403-456 s |
| Pico de RAM | 1,6 GB |
| Limite de la tarea | 15 minutos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de proteinas.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es solo CPU.
- Memoria RAM: 1,6 GB de pico observados en el conjunto de validacion; la imagen se ejecuta con `--memory 16g` en el ejemplo de la model card.
- CPU: 2 hilos configurados (`--cpus 2`, 2 hilos para MMseqs2); no se reportan requisitos minimos de CPU mas alla de eso.
- GPU: no se requiere ni se menciona soporte GPU. No hay recomendaciones de A100, H100 ni RTX 4090 porque no aplican.
- Opciones de despliegue: Docker (imagen construida con `docker build -t leak-curber-ec .`, ~3 min; anadir `--platform linux/amd64` en Apple silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~180 s para 11.367 secuencias unicas en nativo (unas 63 secuencias/s); 403-456 s bajo emulacion x86 (unas 25-28 secuencias/s). En entradas mayores de 16.000 secuencias unicas se reduce automaticamente la sensibilidad de busqueda.
- Disco: repositorio de 0,1 GB; el build descarga MMseqs2 y dependencias pip, por lo que necesita red solo en esa fase.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion documentada es frente al baseline de EC mas frecuente del starter, con la tabla de rendimiento indicada arriba. Como referencia interna, el propio pipeline incluye dos componentes conocidos: busqueda de homologia con MMseqs2 (alternativa clasica a BLAST/HMMER para asignacion de EC) y embeddings de ESM-2 8M (encoder de proteinas de 8 millones de parametros). No hay numeros en la informacion disponible para compararlos con otros clasificadores de EC.

## Limitaciones y advertencias

- Licencia del modelo no declarada en los metadatos del repositorio: antes de uso comercial hay que verificar la licencia del paquete completo. El encoder ESM-2 8M es MIT, la base de vocabulario ExPASy ENZYME es CC BY 4.0 (requiere atribucion) y MMseqs2 es GPLv3, aunque no se redistribuye (se descarga en el build), lo que puede afectar a la distribucion de la imagen resultante.
- La prediccion depende en gran medida de la similitud con las 186.488 secuencias de referencia de entrenamiento; las proteinas sin homologos cercanos dependen del componente ESM-2 8M y de la calidad del MLP entrenado con etiquetas suaves.
- Riesgo de error en niveles EC mas especificos: el rendimiento cae de 0,961 en L1 a 0,753 en L4 en el holdout consciente de similitud.
- El resultado es multietiqueta (hasta 10 EC ordenados); no debe interpretarse la primera etiqueta como una certeza absoluta, especialmente cuando el mejor hit no supera el umbral de identidad.
- Los umbrales y pesos de fusion se ajustaron sobre un holdout especifico; el rendimiento real en dominios taxonimicos o familias enzimaticas poco representadas en el entrenamiento puede diferir.
- Degradacion controlada en entradas muy grandes: al reducirse la sensibilidad de MMseqs2 o saltarse el paso ESM por el guardia de tiempo, la calidad de las predicciones en esas entradas puede ser inferior.
- No hay informacion sobre sesgos taxonomicos del conjunto de 186.488 secuencias de referencia; es esperable que familias mejor representadas en el entrenamiento se predigan con mas fiabilidad.
- Requisitos operativos: la imagen Docker debe construirse con acceso a red; la inferencia posterior funciona sin red. En Apple silicon se necesita emulacion x86 (mas lenta).
- El fichero de salida se escribe igualmente ante fallos de MMseqs2 o ESM usando fallbacks (solo ESM, luego EC mas frecuente), por lo que una ejecucion sin errores no garantiza que todas las predicciones provengan del pipeline completo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/huggingfaceaux/leak-curber-ec
- ESM-2 8M (encoder base): https://huggingface.co/facebook/esm2_t6_8M_UR50D
- MMseqs2: Steinegger & Söding, Nature Biotechnology 2017 (GPLv3) — descargado en tiempo de build desde la release oficial; no se redistribuye en el repositorio.
- ESM-2: Lin et al., Science 2023 (MIT).
- Vocabulario EC: ExPASy ENZYME, release 02-Sep-2026, SIB, CC BY 4.0.
