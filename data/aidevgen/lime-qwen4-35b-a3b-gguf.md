# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime-Qwen4-35B-A3B-GGUF es una variante cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de un experimento de investigacion intermedio, identificado internamente como `mixB_e3`, que combina la receta de tensores densos de Mango (413 tensores de lectura obligada en Q4_K, salvo el grupo de hiperconexion en Q5_K) con una cuantizacion adicional a Q3_K de todos los expertos enrutados de las capas MoE.

La relevancia de esta ficha es fundamentalmente negativa: el propio autor declara que el archivo **no paso su control de calidad** y no lo recomienda para produccion. Se mantiene publico por transparencia investigadora, para documentar por que la receta Q3_K para expertos no llego a ser un archivo distribuido. Los datos de divergencia KL (0,1516 ± 0,0064) superan en unas seis veces el umbral estricto de calidad (KL ≤ 0,024) y en un 50 % el presupuesto permisivo de ~0,10 aprobado para variantes con perdida.

El modelo base es un MoE de Qwen con 56.376.690.560 parametros en los metadatos del Hub y una arquitectura interna cuyos pesos cuantizados ocupan 27,8 GB repartidos en dos partes (16,27 GB + 11,52 GB). La ventana de contexto recomendada en los comandos del autor es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura GGUF `qwen4exp`), transformer con expertos enrutados |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en los comandos de ejemplo del autor; no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | GGUF k-quant: tensores densos Q4_K, grupo de hiperconexion Q5_K, expertos enrutados Q3_K; cuantizacion con imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | aidevgen-community-license-1.0 (etiqueta Hub: other) |
| Formato de pesos | GGUF, dividido en dos partes (16,27 GB + 11,52 GB), ~27,8 GB totales |

## Arquitectura y entrenamiento

El archivo no implica entrenamiento nuevo: es una cuantizacion del modelo Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con la arquitectura GGUF `qwen4exp`. La innovacion concreta de esta variante esta en la receta de cuantizacion: se parte del esquema denso de Mango (413 tensores siempre leidos en Q4_K, con el grupo de hiperconexion elevado a Q5_K) y se baja un nivel adicional los expertos enrutados a Q3_K en todas las capas MoE, dos niveles k-quant por debajo del enfoque distribuido en Cherry.

La cuantizacion emplea una matriz de importancia (imatrix) y el autor menciona como referencia un piloto de rotacion de Hadamard sobre la misma familia de tensores, cuyo resultado documentado es que la metrica de 300 preguntas no es lo bastante sensible para detectar el dano que si captura la puerta de KL. No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO), ya que la model card no los incluye. El autor menciona soporte de decodificacion especulativa por MTP (`--spec-type draft-mtp`) en los comandos de ejecucion, con vocabulario de borrador de 65536 entradas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modelo de tipo MoE con expertos enrutados, pensado para inferencia local en CPU mediante llama.cpp, ik_llama.cpp o el motor de aidevgen.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Decodificacion especulativa por MTP en los comandos recomendados por el autor.
- Cuantizacion orientada a reducir el peso a ~28 GB para ejecucion local.
- Multilingue: unicamente ingles declarado; no hay soporte declarado de otros idiomas.
- Tool calling, modo razonamiento, vision o audio: no disponibles segun la informacion proporcionada (el modelo base declarado es de texto).

## Casos de uso

- Investigacion sobre cuantizacion de MoE: el archivo sirve como referencia reproducible para medir el coste en calidad de bajar expertos enrutados a Q3_K frente a recetas con un nivel menos agresivo como Cherry.
- Reproduccion de la puerta de calidad KL: util para validar pipelines internos de evaluacion (KLD, same-top-token, ratio de perplejidad) frente a umbrales estrictos (KL ≤ 0,024, same-top ≥ 93 %) y permisivos (~0,10).
- Banco de pruebas de decodificacion especulativa MTP: los comandos del autor activan `draft-mtp` con vocabulario de borrador, por lo que el archivo permite estudiar el comportamiento de esa combinacion, siempre sin garantias de calidad.
- Experimentos academicos en CPU: con 27,8 GB de pesos y ejecucion forzada con `-ngl 0`, puede desplegarse en maquinas sin GPU para comparar recetas de cuantizacion con control de presupuesto de memoria.
- Evaluacion de sensibilidad de metricas: el caso documentado de la prueba de 300 preguntas (96,33 % frente a 95,33 % de Mango, sin significancia estadistica) frente al fracaso en KL sirve como material didactico para ilustrar metricas insuficientes.
- Ajuste de parches locales en llama.cpp: al requerir llama.cpp b12969 o posterior, es util para probar compatibilidad de la arquitectura `qwen4exp` con nuevas versiones del motor.

## Benchmarks y rendimiento

| Metrica | Lime (Q3_K en expertos) | Umbral estricto del autor | Umbral permisivo (~0,10) |
|---|---|---|---|
| KLD medio frente al archivo original | 0,1516 ± 0,0064 | ≤ 0,024 (falla) | ~0,10 (falla, ~50 % por encima) |
| Same-top-token | 84,98 % ± 0,71 % | ≥ 93 % (falla) | no disponible |
| Ratio de perplejidad | 1,0147 ± 0,0149 | no disponible | no disponible |
| Prueba de 300 preguntas | 96,33 % (frente a 95,33 % de Mango, no significativo) | metrica no considerada fiable por el autor | no disponible |
| Velocidad | no medida | no disponible | no disponible |

El autor concluye que el archivo **falla** la puerta de calidad estricta por unas seis veces, y que la metrica de 300 preguntas no debe tratarse como autoritativa cuando contradice el resultado de KL. No hay benchmarks publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Tamanio en disco y memoria para pesos: ~27,8 GB (dos partes de 16,27 GB y 11,52 GB); la descarga total indicada por el autor es de unos 28 GB.
- Ejecucion en CPU documentada: los comandos de ejemplo usan `-ngl 0` (sin capas en GPU) y `-ot "per_layer_token_embd.weight=CPU"`, pensados para equipos con RAM suficiente (por encima de 28 GB para los pesos mas contexto y buffers).
- GPU: no se especifican modelos recomendados; la variante GPU del mismo autor es Cherry (`Cherry-Qwen4-35B-A3B-GPU-GGUF`).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- Latencia y throughput: no medidos; el autor indica explicitamente que el archivo se evaluo como sonda de calidad y no se llevo a un benchmark de velocidad.
- Opciones de despliegue: llama.cpp b12969 o posterior, ik_llama.cpp, llama-server (`-hf aidevgen/Lime-Qwen4-35B-A3B-GGUF`), y el lanzador del motor de aidevgen en v1.2.4 o superior, que **no** selecciona Lime automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Receta de cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Lime (esta ficha) | 56.376.690.560 (metadatos Hub) | Densos Q4_K, hiperconexion Q5_K, expertos Q3_K | 8192 (ejemplo del autor) | aidevgen-community-license-1.0 | Fallo la puerta de calidad, no recomendado |
| Mango-Qwen4-35B-A3B-GGUF | mismos pesos base | Densos Q4_K + hiperconexion Q5_K | no disponible | no disponible | Distribuido, orientado a CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismos pesos base | Un nivel k-quant por debajo en expertos (dos por debajo de Lime) | no disponible | no disponible | Distribuido, orientado a GPU |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | mismos pesos base | 1 bit | no disponible | no disponible | Distribuido |
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF | mismos pesos base | Ternario | no disponible | no disponible | Distribuido |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | mismos pesos base | no censurado, cuantizacion no detallada | no disponible | no disponible | Distribuido |

## Limitaciones y advertencias

- **Fallo explicito de calidad**: el autor declara que el archivo falla su puerta de calidad y **no recomienda su uso en produccion**. El KLD (0,1516) multiplica por seis el limite estricto y supera en un 50 % el limite permisivo de ~0,10.
- Restricciones de licencia: la licencia aidevgen-community-license-1.0 es una licencia propia del autor no estandar; las condiciones exactas de uso comercial no se recogen en el texto disponible y deben consultarse en el archivo LICENSE del repositorio.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Contexto: el ejemplo de ejecucion fija `-c 8192`; no hay dato del maximo arquitectonico, por lo que ventanas mayores no estan verificadas.
- Alucinacion y sesgos: no hay evaluacion publicada especifica para este archivo; el fallo de calidad frente a los pesos originales amplifica el riesgo de degradacion en tareas sensibles.
- Dependencia de version: requiere llama.cpp b12969 o posterior; los comandos con `--dld-profile exact_fast` exigen el motor de aidevgen v1.2.4 o superior y, segun el autor, este archivo no formo parte de las pruebas que igualaron las respuestas con el perfil `exact`.
- Metrica enganosa: la comparacion de 300 preguntas muestra un resultado aparentemente favorable que el propio autor considera no sensible frente al dano real que detecta el KLD.
- Requisitos de memoria: ~28 GB de pesos en disco y en RAM para ejecucion en CPU, fuera del alcance de portatiles convencionales.
- Descargas y popularidad bajas en el Hub (3605 descargas, 1 like en la fecha de actualizacion), lo que limita el soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado como `base_model` en el Hub)
- Variante Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Kiwi (1 bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Ternberry (ternario): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
