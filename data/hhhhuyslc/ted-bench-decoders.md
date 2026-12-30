# hhhhuyslc/TED-Bench-decoders

## Resumen

TED-Bench-decoders es el repositorio de checkpoints de decodificadores congelados ("frozen downstream decoders") del benchmark TED-Bench, desarrollado por Yilin Han, Aiping Liu, Heng Cui, Jin Yin y Xun Chen, y publicado por el usuario de Hugging Face hhhhuyslc. No es un modelo generativo de lenguaje: es un conjunto de clasificadores entrenados sobre senales EEG que permiten evaluar el efecto de distintos denoisedores de EEG en tareas de decodificacion posteriores sin necesidad de reentrenar los clasificadores.

El repositorio agrupa 3.027 checkpoints (7,70 GiB segun la model card) distribuidos en seis cohortes de datos EEG: BCIC-IV-2A, DEAP, MASS-SS3, OpenBMI, SSVEP-Benchmark y SSVEP-Beta. Cada cohorte contiene clasificadores para dos protocolos: P1, entrenado con datos limpios, y P2, entrenado con aumentacion de ruido.

Su relevancia actual reside en que estandariza la evaluacion de denoisedores de EEG, un campo donde los resultados suelen ser dificilmente comparables por diferencias en los pipelines de decodificacion. Al fijar los clasificadores, el benchmark aísla el efecto del denoiser sobre las metricas de decodificacion. La licencia es Apache 2.0 y el material se publica con el articulo enviado a IEEE Journal of Biomedical and Health Informatics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores de decodificacion EEG congelados; arquitectura concreta no disponible |
| Parametros totales | No disponible como cifra unica; repo de 7,70 GiB y 3.027 checkpoints |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No aplica (clasificadores sobre ventanas de EEG; longitud de ventana no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; datos de senales EEG, no texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (libreria pytorch) |

Desglose de cohortes indicado en la model card:

| Cohorte | Ficheros | Tamano (MB) |
|---|---:|---:|
| `bcic_iv_2a` | 36 | 1,45 |
| `deap` | 2.400 | 825,76 |
| `mass_ss3` | 60 | 4.816,87 |
| `openbmi` | 216 | 7,89 |
| `ssvep_benchmark` | 105 | 871,79 |
| `ssvep_beta` | 210 | 1.743,58 |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino 3.027 checkpoints de clasificadores entrenados para decodificar senales EEG ya denoisedas. La model card no detalla la arquitectura interna de cada clasificador (red convolucional, transformer, etc.), ni el numero de parametros por checkpoint, ni la composicion exacta de los datos de entrenamiento mas alla de la cohorte a la que pertenecen.

Cada cohorte incluye dos variantes de entrenamiento de los decodificadores: P1, entrenados exclusivamente con datos limpios, y P2, entrenados con aumentacion de ruido. Este diseno permite medir si un denoiser mejora la decodificacion tanto en condiciones ideales como en condiciones ruidosas. El flujo de uso previsto es sustituir el denoiser del pipeline y evaluar con los mismos clasificadores congelados, sin reentrenamiento. No se indica en la informacion disponible si hubo tecnicas de regularizacion, ajuste fino o validacion cruzada especificas.

El paquete se distribuye mediante una CLI (`ted-bench`) que permite descargar subconjuntos por cohorte (`ted-bench download --decoders --cohort ...`) y verificar la integridad con `ted-bench download --verify`, apoyandose en `manifest.json` y `SHA256SUMS.json`.

## Capacidades

- Decodificacion de senales EEG para tareas asociadas a seis cohortes publicas: BCIC-IV-2A, DEAP, MASS-SS3, OpenBMI, SSVEP-Benchmark y SSVEP-Beta.
- Evaluacion de denoisedores de EEG mediante clasificadores congelados, en protocolos P1 (datos limpios) y P2 (aumentacion de ruido).
- Ejecucion como checkpoints de PyTorch, cargables desde Python.
- Descarga selectiva por cohorte mediante la CLI del proyecto.
- Verificacion de integridad de los pesos con checksums SHA-256 incluidos.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de denoisedores de EEG: un investigador entrena o selecciona un denoiser y lo evalua con los clasificadores congelados de TED-Bench, obteniendo metricas reproducibles y comparables entre metodos sin reentrenar el pipeline de decodificacion.
- Reproduccion de resultados de referencia: el repositorio enlaza `REFERENCE_RESULTS.md`, lo que permite contrastar implementaciones propias frente a las cifras publicadas del benchmark.
- Desarrollo de pipelines de BCI no invasivo: los clasificadores de BCIC-IV-2A y OpenBMI sirven como punto de partida para decodificar tareas motoras o cognitivas en protocolos de interfaz cerebro-computadora.
- Estudio de deteccion de estados afectivos: la cohorte DEAP (2.400 ficheros, 825,76 MB) aporta decodificadores orientados a senales emocionales, utiles para comparar denoisedores en ese dominio.
- Analisis de senales visuales SSVEP: las cohortes SSVEP-Benchmark y SSVEP-Beta proporcionan clasificadores para evaluar el impacto del denoising en tareas de frecuencia de estimulacion visual.
- Integracion en pipelines de investigacion con seleccion de subconjuntos: la descarga por cohorte y la verificacion SHA-256 facilitan incorporar solo los pesos necesarios en entornos reproducibles de laboratorio.
- Validacion de robustez ante ruido: la variante P2 permite medir hasta que punto un denoiser aporta ventaja cuando el decodificador ya se ha entrenado con ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `REFERENCE_RESULTS.md` en el repositorio de codigo, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- Peso total del repositorio: 7,70 GiB (8.267.346.367 bytes) para los 3.027 checkpoints; la model card indica 0,6 GB como tamano del repo en Hugging Face, cifra que no coincide con el desglose por cohortes.
- La cohorte MASS-SS3 concentra 4.816,87 MB (60 ficheros), por lo que es la que mas espacio de disco y memoria requiere; DEAP (825,76 MB) y SSVEP-Beta (1.743,58 MB) son las siguientes en tamano.
- Al tratarse de clasificadores pequenos (BCIC-IV-2A ocupa 1,45 MB en 36 ficheros), es previsible que quepan en GPU de consumo e incluso en CPU; no se publican requisitos de VRAM especificos.
- GPU recomendadas: no disponible.
- Opciones de despliegue: carga directa de checkpoints de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye benchmarks ni referencias a otros repositorios de decodificadores EEG congelados comparables en tamano, cohortes o licencia.

## Limitaciones y advertencias

- Los checkpoints son pesos de investigacion: no contienen grabaciones EEG ni bancos de artefactos, que deben obtenerse de los proveedores originales respetando sus acuerdos de acceso, incluidos DEAP y MASS.
- Uso clinico no permitido: la model card advierte explicitamente de que no se utilice este benchmark para decisiones clinicas.
- Seguridad en la carga: son ficheros de PyTorch y pickle que pueden ejecutar codigo durante la deserializacion; la model card recomienda cargar solo checkpoints de confianza y mantener el diseno de ficheros original.
- La licencia Apache 2.0 cubre los pesos y el codigo, pero los conjuntos de datos subyacentes tienen sus propias condiciones de acceso y cita.
- La arquitectura de los clasificadores, el numero de parametros por modelo y la longitud de las ventanas de EEG no se documentan en la informacion disponible, lo que limita la evaluacion tecnica previa.
- La discrepancia entre el tamano del repo en Hugging Face (0,6 GB) y el total indicado en la model card (7,70 GiB) sugiere que el repo alojado no contiene todos los checkpoints; conviene descargar mediante la CLI y verificar con SHA-256.
- El benchmark corresponde a un articulo enviado (submitted) a IEEE Journal of Biomedical and Health Informatics, por lo que las cifras de referencia pueden revisarse en la version final.
- Posibles sesgos derivados de las cohortes: los resultados solo son extrapolables a los sujetos, equipos y protocolos de esas seis bases de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhuyslc/TED-Bench-decoders
- Codigo: https://github.com/hanyilinn/TED-Bench
- Acceso a datos: https://github.com/hanyilinn/TED-Bench/blob/main/docs/DATA_ACCESS.md
- Resultados de referencia: https://github.com/hanyilinn/TED-Bench/blob/main/docs/REFERENCE_RESULTS.md
- Licencia: https://github.com/hanyilinn/TED-Bench/blob/main/LICENSE
- Avisos de terceros: https://github.com/hanyilinn/TED-Bench/blob/main/NOTICE
- Inventario de ficheros: `manifest.json` (en el repositorio de Hugging Face)
- Checksums SHA-256: `SHA256SUMS.json` (en el repositorio de Hugging Face)
