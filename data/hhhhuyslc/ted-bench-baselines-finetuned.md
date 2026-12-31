# hhhhuyslc/TED-Bench-baselines-finetuned

## Resumen

TED-Bench-baselines-finetuned es un repositorio de puntos de control (checkpoints) de modelos de eliminacion de ruido de senales EEG, publicados como parte del benchmark TED-Bench (Evaluating the Effects of EEG Denoising on Downstream Decoding). Lo desarrolla el grupo de investigacion encabezado por Yilin Han, Aiping Liu, Heng Cui, Jin Yin y Xun Chen, y esta orientado a neurociencia computacional: su proposito es evaluar como afecta el preprocesado de denoising EEG al rendimiento de tareas de decodificacion posteriores.

El repositorio contiene 418 checkpoints de 19 arquitecturas de denoisers profundos, ajustadas de forma especifica para cada cohorte de datos objetivo (BCIC IV 2a, DEAP, MASS SS3, OpenBMI, SSVEP Benchmark y SSVEP Beta). No es un modelo de lenguaje ni un modelo generativo: es un conjunto de pesos de redes neuronales para una tarea concreta de procesado de senales biomedicas. Su relevancia radica en que permite reproducir experimentos de transferencia entre cohortes de EEG con pesos ya entrenados, evitando reentrenar 19 arquitecturas sobre cada conjunto.

El tamano total del repositorio ronda los 18,17 GiB (6,1 GB reportados en los metadatos de Hugging Face), por lo que la descarga completa no es practica para la mayoria de usuarios; la model card recomienda descargar solo el subconjunto de cohorte y modelo necesario mediante la CLI del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 19 arquitecturas de denoisers profundos (por ejemplo, SimpleCNN); arquitectura especifica por checkpoint no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de senales EEG) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; procesa senales EEG, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (libreria pytorch); inventario en manifest.json y checksums SHA-256 en SHA256SUMS.json |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de 19 denoisers profundos, ajustados (fine-tuned) para cada cohorte objetivo. La model card no detalla la arquitectura interna de cada denoiser mas alla de citar SimpleCNN como ejemplo, ni especifica el numero de parametros, la composicion del dataset de entrenamiento o el numero de tokens o senales utilizadas. El entrenamiento consiste en un ajuste especifico por cohorte: los pesos se han especializado para cada uno de los seis conjuntos de datos objetivo, lo que explica el elevado numero de checkpoints (418).

La distribucion de ficheros por cohorte es la siguiente: bcic_iv_2a (171 ficheros, 7.981,47 MB), deap (95 ficheros, 4.434,31 MB), mass_ss3 (19 ficheros, 887,16 MB), openbmi (95 ficheros, 4.434,31 MB), ssvep_benchmark (19 ficheros, 886,86 MB) y ssvep_beta (19 ficheros, 886,86 MB). No se reporta informacion sobre funciones de perdida, regimen de optimizacion ni si se emplearon tecnicas como data augmentation o validacion cruzada.

## Capacidades

- Eliminacion de ruido (denoising) de senales EEG para seis cohortes de datos: BCIC IV 2a, DEAP, MASS SS3, OpenBMI, SSVEP Benchmark y SSVEP Beta.
- Soporte de experimentos de transferencia entre cohortes mediante checkpoints especificos por objetivo.
- Integracion en el flujo de evaluacion del benchmark TED-Bench para medir el efecto del denoising en tareas de decodificacion posteriores.
- Descarga selectiva por cohorte y modelo mediante la CLI `ted-bench download`, con verificacion de integridad (`--verify`) y comprobacion de checksums SHA-256.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de experimentos de transferencia en EEG: cargar el checkpoint correspondiente a la cohorte objetivo y al denoiser concreto para replicar los resultados de referencia del benchmark sin reentrenar.
- Evaluacion comparativa de denoisers: ejecutar los 19 modelos sobre una misma cohorte para medir el impacto del preprocesado en tareas de decodificacion como clasificacion de intencion motora o de estados afectivos.
- Preprocesado de senales en pipelines de investigacion en neurociencia: aplicar el denoiser ajustado a la cohorte antes de alimentar un clasificador downstream, reduciendo artefactos y ruido de adquisicion.
- Estudio de robustez entre cohortes: usar los checkpoints especificos por cohorte para analizar como varia el rendimiento del denoising cuando el modelo se aplica a datos con caracteristicas distintas.
- Desarrollo de nuevas lineas base (baselines): servir como referencia fija contra la que comparar nuevos metodos de denoising EEG propuestos por otros grupos.
- Validacion metodologica de benchmarks: emplear el inventario de ficheros y los checksums SHA-256 para garantizar reproducibilidad y trazabilidad de los resultados publicados.
- Formacion y docencia en procesado de senales biomedicas: ilustrar el flujo completo de descarga selectiva, verificacion y evaluacion de denoisers profundos sobre datos EEG publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados de referencia del repositorio de codigo (docs/REFERENCE_RESULTS.md), pero no incluye cifras en el propio repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del denoiser concreto (SimpleCNN y otras 18 arquitecturas) y de la longitud de las senales EEG procesadas. Los checkpoints individuales son pequenos en comparacion con el total del repositorio (18,17 GiB repartidos en 418 ficheros), por lo que la inferencia de un unico modelo es ligera.
- GPU recomendadas: no disponible; al tratarse de redes convolucionales o similares sobre senales EEG, es previsible que funcionen en GPU consumer, aunque la model card no lo confirma.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano por checkpoint sugiere que si, pero no hay datos confirmados.
- Opciones de despliegue: PyTorch (libreria declarada); la CLI `ted-bench` del repositorio de codigo gestiona la descarga selectiva. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de denoising EEG ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni utilizarse con expectativas de generacion de texto, razonamiento o codigo.
- Los pesos son de investigacion y no contienen grabaciones EEG ni bancos de artefactos; los datos deben obtenerse de los proveedores originales respetando los acuerdos de acceso (incluidas las aprobaciones de DEAP y MASS).
- Uso clinico prohibido explicitamente: la model card indica que no se utilice este benchmark para decisiones clinicas.
- Riesgo de deserializacion insegura: los ficheros de PyTorch y pickle pueden ejecutar codigo al cargarse; solo deben cargarse checkpoints de confianza.
- El repositorio completo ocupa 18,17 GiB; se recomienda descarga selectiva por cohorte y modelo para evitar consumos innecesarios de almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias y acuerdos de los conjuntos de datos originales y las notas de terceros del proyecto.
- No se dispone de informacion sobre sesgos, alucinacion (no aplica) ni limitaciones de contexto o idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/hhhhuyslc/TED-Bench-baselines-finetuned
- Codigo: https://github.com/hanyilinn/TED-Bench
- Acceso a datos: https://github.com/hanyilinn/TED-Bench/blob/main/docs/DATA_ACCESS.md
- Resultados de referencia: https://github.com/hanyilinn/TED-Bench/blob/main/docs/REFERENCE_RESULTS.md
- Licencia: https://github.com/hanyilinn/TED-Bench/blob/main/LICENSE
- Notas de terceros: https://github.com/hanyilinn/TED-Bench/blob/main/NOTICE
- Inventario de ficheros: manifest.json (en el repositorio de Hugging Face)
- Checksums SHA-256: SHA256SUMS.json (en el repositorio de Hugging Face)
