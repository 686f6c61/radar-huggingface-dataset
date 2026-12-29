# halokkaya/imza-karsilastirma-tr3

## Resumen

`halokkaya/imza-karsilastirma-tr3` es un modelo de verificación de firmas manuscritas desarrollado por el usuario de Hugging Face halokkaya. Su función es determinar si dos imágenes de firmas pertenecen a la misma persona: convierte cada firma en un vector de 384 dimensiones y compara la distancia entre ambos para emitir una decisión. Está orientado específicamente al idioma turco (el nombre significa "comparación de firmas tr3") y se distribuye como un repositorio PyTorch ligero de aproximadamente 0,1 GB.

El modelo parte de la arquitectura DetailSemNet (proyecto open source de la Universidad Nacional Yang Ming Chiao Tung, Taiwán) y sobre ella se aplicaron tres fases de entrenamiento adicional. No es un modelo generativo ni un LLM: es un modelo de visión por computador especializado en biometría de firma, con umbrales de decisión calibrados y métricas publicadas sobre conjuntos de datos de firmas turcas.

Su relevancia radica en que ofrece una solución autocontenida (los pesos y el código van en el mismo repositorio y no requiere conexión a internet en tiempo de ejecución) para un problema clásico de verificación documental, con transparencia sobre tasas de error y limitaciones, aunque con advertencias claras sobre la licencia de los pesos base y el rendimiento frente a imitaciones expertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DetailSemNet (red de visión tipo transformer, verificación de firmas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; dimensión de embedding de 384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (orientado al idioma del dataset); no disponibles otros |
| Licencia | other / see-below (componentes MIT/Apache-2.0; pesos base con restricciones de BHSig260 sin aclarar) |
| Formato de pesos | PyTorch (repositorio de 0,1 GB, `library_name: pytorch`) |

## Arquitectura y entrenamiento

El modelo se basa en DetailSemNet, un modelo de verificación de firmas offline publicado en el repositorio `nycu-acm/DetailSemNet_OSV`. Cada imagen de firma se procesa para producir un embedding de 384 números; la comparación entre dos firmas se realiza mediante la distancia entre esos embeddings. La construcción final del modelo consistió en tres entrenamientos sucesivos partiendo de los pesos de DetailSemNet preentrenados con BHSig260 (lenguaje de signos/escritura hindi).

Los datos de entrenamiento adicional incluyen conjuntos publicados bajo licencia CC BY 4.0: los datasets de Mendeley `ghvhwcpkbg` y `mvdb8by7yv`, y el conjunto `123yohei/stamps` de Hugging Face. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset de entrenamiento. Tampoco se indica si hubo fases de refuerzo o ajuste fino con pares positivos/negativos que permitan reproducir el proceso.

## Capacidades

- Comparación biométrica de dos firmas manuscritas y salida de una distancia numérica.
- Conversión de cada firma en un vector de 384 dimensiones para consulta o almacenamiento.
- Clasificación por umbrales calibrados: distancia ≤ 0,70 "coincide", 0,70–1,00 "dudoso", ≥1,00 "no coincide".
- Ejecución autocontenida sin acceso a internet: pesos y código en el mismo repositorio.
- Uso con GPU CUDA si está disponible y con CPU en caso contrario (la versión se probó en macOS y CPU; CUDA no fue probado).
- Interfaz programática (`imza.Imza().uzaklik("a.png", "b.png")`) y línea de comandos (`python imza.py a.png b.png`).
- No soporta generación de texto, tool calling, agentes, visión general, audio ni capacidades multilingües más allá del turco.

## Casos de uso

- Verificación de firmas en trámites con una única firma de referencia: el modelo compara la firma en un documento con una firma registrada y devuelve un valor de distancia; resulta adecuado porque los umbrales están calibrados para ese escenario, con una tasa de aceptación correcta del 66 % y un falso negativo del 5,2 % en firmas reales.
- Detección de documentos con firmas incongruentes: en un lote de contratos o actas se pueden comprobar pares firma-firma para identificar casos donde la misma persona declarada presenta firmas muy distintas (distancia ≥ 1,00), que se derivan a revisión manual.
- Flujo de banca o notaría con "tercer estado" para revisión humana: el rango 0,70–1,00 marca el caso como "dudoso", lo que permite automatizar únicamente los casos claros y enrutar los ambiguos a un operador, que es el uso recomendado por el propio autor.
- Archivado y agrupación de firmas: con el embedding de 384 dimensiones se pueden clusterizar firmas de un expediente para detectar qué imagen corresponde a qué firmante, sirviendo como paso previo a la verificación uno a uno.
- Preprocesado en macOS y entornos sin internet: al no depender de descargas en tiempo de ejecución, el modelo se puede desplegar en equipos de escritorio aislados para verificación local con CPU.
- Generación de alertas en firmas con sello o kašé: aunque los falsos positivos suben en firmas selladas (hasta 30,9 % de error en CEDAR/imitación experta), el modelo se puede usar para señalizar los casos que requieren inspección humana obligatoria antes de aceptar un documento.

## Benchmarks y rendimiento

El autor publica tasas de error calculadas sobre 16 personas y 103 firmas turcas tomadas de documentos públicos no usados en entrenamiento, con 3 referencias por persona y umbrales de igualdad de error. Los resultados se comparan respecto a los conjuntos CEDAR y SOHI de imitación experta:

| Prueba | Tasa de error |
|---|---|
| Firma sin sello | 4,0 % |
| Firma con sello (solo 11 ejemplos) | 12,4 % |
| Imitación experta, CEDAR | 16,1 % |
| Imitación experta, SOHI | 12,7 % |
| Imitación experta con kašé (CEDAR / SOHI) | 30,9 % / 24,6 % |

Con los umbrales 0,70 / 1,00 y una sola referencia, el autor indica que el 66 % de las firmas reales se declaran "coinciden", el 5,2 % se clasifican erróneamente como "no coinciden" y las firmas de otra persona se clasifican como "coinciden" en el 1,4 % de los casos. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño de visión que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: el autor no indica modelos concretos; el funcionamiento está probado con CPU y macOS, y no se ha probado con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del repo (0,1 GB) y la arquitectura DetailSemNet, aunque la afirmación no está confirmada por el autor para CUDA.
- Opciones de despliegue: Python con PyTorch (script `imza.py` y módulo `imza`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión no generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de verificación de firmas en la información disponible. Los únicos parámetros comparativos aportados por el autor son las tasas de error sobre CEDAR y SOHI, que son benchmarks de imitación experta y no especificaciones de otros modelos. No obstante, como referencia de categoría:

| Modelo | Tipo | Contexto / embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| `halokkaya/imza-karsilastirma-tr3` | Verificación de firmas offline | Embedding de 384 d | other / see-below | Hugging Face, repo 0,1 GB |
| DetailSemNet (base, `nycu-acm/DetailSemNet_OSV`) | Verificación de firmas offline | no disponible | MIT / Apache-2.0 (según archivo) | GitHub |
| Modelos de verificación de firma en BHSig260 | Verificación de firmas offline | no disponible | A confirmar | Hugging Face / papers |
| Herramientas de firma comercial (p. ej. servicios SaaS de verificación) | Verificación de firmas en la nube | no disponible | Propietaria | Comercial |

La comparación con modelos de la misma tarea está limitada porque la información proporcionada no incluye especificaciones de alternativas concretas.

## Limitaciones y advertencias

- No es fiable por sí solo frente a imitaciones expertas: tasas de error de 12,7 %–16,1 % en CEDAR/SOHI y del 24,6 %–30,9 % cuando la firma está sellada.
- Las firmas con sello (kašé) deben revisarse manualmente, y los casos en el rango "dudoso" (0,70–1,00) también.
- Riesgo de alucinación no aplica como tal (no es generativo), pero sí hay falsos positivos y falsos negativos medidos: 1,4 % de falsos positivos con una sola referencia y 5,2 % de falsos negativos.
- La entrada debe ser una firma recortada ajustadamente sobre fondo blanco; el texto impreso, los espacios en blanco o las firmas vecinas que entren en el recorte degradan el resultado.
- El texto impreso bajo la firma influye en la decisión: el falso positivo se duplica aproximadamente cuando otra persona firma sobre el mismo nombre.
- Licencia con advertencias: el código `dsn/` es MIT (con nota Apache-2.0 en `transformer.py`), pero los pesos se inicializaron con pesos de BHSig260 (hindi) cuyas condiciones de uso comercial no están claras; el autor recomienda verificarlas antes de incorporar el modelo a un producto.
- Los datos de entrenamiento adicionales son CC BY 4.0 (Mendeley y `123yohei/stamps`); deben respetarse sus condiciones de atribución.
- El modelo está orientado al turco; no hay evidencia de rendimiento en otros idiomas o alfabetos.
- CUDA no fue probado por el autor; el despliegue en GPU debe validarse en destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halokkaya/imza-karsilastirma-tr3
- Repositorio base DetailSemNet: https://github.com/nycu-acm/DetailSemNet_OSV
- Dataset Mendeley `ghvhwcpkbg`: https://data.mendeley.com/datasets/ghvhwcpkbg
- Dataset Mendeley `mvdb8by7yv`: https://data.mendeley.com/datasets/mvdb8by7yv
- Dataset `123yohei/stamps`: https://huggingface.co/datasets/123yohei/stamps
