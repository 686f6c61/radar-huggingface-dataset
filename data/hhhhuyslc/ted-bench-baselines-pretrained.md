# hhhhuyslc/TED-Bench-baselines-pretrained

## Resumen

TED-Bench (baselines pretrained) es un repositorio de puntos de control (checkpoints) de referencia para la evaluación del efecto del denoising de EEG en tareas posteriores de decodificación neuronal. Lo publica el usuario hhhhuyslc en Hugging Face y acompaña al artículo «TED-Bench: Evaluating the Effects of EEG Denoising on Downstream Decoding» (Yilin Han, Aiping Liu, Heng Cui, Jin Yin y Xun Chen), enviado al IEEE Journal of Biomedical and Health Informatics.

No es un modelo de lenguaje ni un modelo generativo: es un paquete de 80 checkpoints de PyTorch, con un total de 3,30 GiB, que agrupa 19 denoisers profundos preentrenados en su dominio de origen (ASNet, BGMSCA, BandRouteNet, CT_DCENet, DenoiseMamba, Diff_ADN, DuoCL, EDGeNet, EEGDfus, EEGDiR, EEGDnet, EEGIFNet, EORNet, GCTNet, MSTPNet, MTGNet, ResCNN, STAND_Net y SimpleCNN). Por tanto, no tiene arquitectura, parámetros, contexto ni idiomas en el sentido habitual de una ficha de modelo generativo; esos campos se marcan como no disponibles.

Su relevancia es metodológica: permite reproducir una evaluación ciega (checkpoint fijo del dominio de origen) y una evaluación oracle (clase de artefacto conocida) del impacto del denoising sobre el análisis descendente de señales EEG, un problema abierto en neurociencia computacional e interfaces cerebro-computador (BCI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el sentido de LLM; 19 denoisers de EEG distintos (ASNet, BGMSCA, BandRouteNet, CT_DCENet, DenoiseMamba, Diff_ADN, DuoCL, EDGeNet, EEGDfus, EEGDiR, EEGDnet, EEGIFNet, EORNet, GCTNet, MSTPNet, MTGNet, ResCNN, STAND_Net y SimpleCNN), arquitecturas individuales no detalladas en la informacion disponible |
| Parametros totales | no disponible (80 checkpoints; 3,30 GiB / 3.547.697.918 bytes en total, desglose por modelo solo en tamano de ficheros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de texto; las ventanas de señal EEG no se especifican) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (orientado a señales EEG, no a texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ficheros PyTorch (checkpoints serializados; se advierte de posible ejecucion de codigo al deserializar) |

Tamanos por modelo indicados en la model card (MB, 4 ficheros salvo EEGIFNet con 8):

| Modelo | Ficheros | Tamano (MB) |
|---|---:|---:|
| ASNet | 4 | 11,27 |
| BGMSCA | 4 | 6,48 |
| BandRouteNet | 4 | 3,61 |
| CT_DCENet | 4 | 167,20 |
| DenoiseMamba | 4 | 42,28 |
| Diff_ADN | 4 | 4,38 |
| DuoCL | 4 | 589,13 |
| EDGeNet | 4 | 2,27 |
| EEGDfus | 4 | 128,00 |
| EEGDiR | 4 | 88,87 |
| EEGDnet | 4 | 2,99 |
| EEGIFNet | 8 | 247,24 |
| EORNet | 4 | 129,10 |
| GCTNet | 4 | 470,83 |
| MSTPNet | 4 | 329,56 |
| MTGNet | 4 | 143,61 |
| ResCNN | 4 | 135,51 |
| STAND_Net | 4 | 776,28 |
| SimpleCNN | 4 | 269,10 |

## Arquitectura y entrenamiento

El repositorio empaqueta 80 checkpoints preentrenados de 19 denoisers de EEG, cada uno con su propio diseno de red (convolutional, recurrente, basados en Mamba, en difusion —Diff_ADN— y otros), aunque la model card no detalla capa a capa ninguna de las arquitecturas. El protocolo de evaluacion propuesto distingue una evaluacion ciega, que usa un checkpoint fijo del dominio de origen, de una evaluacion oracle, que emplea la clase de artefacto conocida.

No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO (no aplicable a esta categoria). Los pesos son de investigacion y no contienen grabaciones de EEG ni bancos de artefactos: las señales deben obtenerse de los proveedores originales respetando sus acuerdos de acceso, incluidos DEAP y MASS. Para seleccionar subconjuntos de pesos existe una CLI (`ted-bench download --baselines-pretrained --models ...`), con inventario de ficheros en `manifest.json` y sumas SHA-256 en `SHA256SUMS.json`.

## Capacidades

- Denoising de señales EEG mediante 19 lineas base preentrenadas, cada una con sus checkpoints de origen.
- Evaluacion ciega y oracle del impacto del denoising en la decodificacion posterior (clasificacion u otras tareas descendentes sobre EEG).
- Descarga selectiva por modelo mediante CLI, con verificacion por SHA-256.
- Reproductibilidad de resultados de referencia del benchmark TED-Bench.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento de agentes: no aplica a este artefacto.
- No hay capacidades multilingues declaradas (idiomas: no disponibles).

## Casos de uso

- Evaluacion de denoisers de EEG en investigacion: cargar los checkpoints y ejecutar el protocolo de TED-Bench para medir como afecta el denoising a la decodificacion descendente, comparando los 19 modelos bajo una misma pipeline.
- Seleccion de linea base para un pipeline de BCI: descargar con la CLI solo los modelos candidatos (por ejemplo SimpleCNN y DenoiseMamba) y comparar su comportamiento antes de elegir un denoiser para clasificacion de imagineria motora.
- Reproduccion de resultados de referencia: usar los checkpoints fijos del dominio de origen para validar la evaluacion ciega frente a la tabla publicada en `REFERENCE_RESULTS.md`.
- Estudio del sesgo por tipo de artefacto: la evaluacion oracle (clase de artefacto conocida) permite cuantificar hasta que punto el rendimiento del denoising depende de conocer el artefacto presente.
- Comparativa de familias de arquitecturas de denoising (convolucionales, Mamba, difusion) bajo condiciones controladas de datos y metrica.
- Base para experimentos de transferencia entre conjuntos de datos EEG: los checkpoints preentrenados en un dominio sirven como punto de partida y el benchmark mide su comportamiento al cambiar de corpus, siempre que se obtenga acceso legal a DEAP, MASS u otros conjuntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla de resultados de referencia del repositorio de codigo (`docs/REFERENCE_RESULTS.md`), pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma agregada. El subconjunto completo ocupa 3,30 GiB en disco; los modelos individuales van de 2,27 MB (EDGeNet) a 776,28 MB (STAND_Net), por lo que la mayoria cabe holgadamente en cualquier GPU consumer con unos pocos GB libres, mientras que STAND_Net, DuoCL (589,13 MB) y GCTNet (470,83 MB) requieren mas memoria para activaciones.
- GPU recomendadas: no se especifican en la informacion disponible. Dada la escala de los checkpoints, una GPU consumer (RTX 3060, RTX 4090) es suficiente para inferencia en la mayoria de los modelos; GPU de datacenter (A100, H100) solo serian necesarias para procesar lotes grandes o reentrenar.
- Cabe en GPU consumer: si, para todos los denoisers segun su tamano de fichero, aunque el requisito exacto de VRAM depende de la longitud de ventana de EEG y del tamano de lote, no especificados.
- Opciones de despliegue: PyTorch nativo y la CLI `ted-bench` del repositorio (instalacion con `pip install -e ".[full]"`). No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables en parametros, contexto o rendimiento. Las 19 lineas base incluidas en el propio repositorio actuan como comparativa interna, pero no se ofrecen metricas de cada una en la model card.

## Limitaciones y advertencias

- Son pesos de investigacion: no aptos para decisiones clinicas, segun la propia model card.
- No contienen grabaciones de EEG ni bancos de artefactos; el uso de DEAP, MASS y otros conjuntos exige obtenerlos de los proveedores originales y respetar sus acuerdos de acceso.
- Los ficheros PyTorch y pickle pueden ejecutar codigo durante la deserializacion: cargar solo checkpoints de confianza y conservar el diseno de ficheros original.
- Cada checkpoint esta preentrenado en su dominio de origen; su comportamiento fuera de ese dominio o con clases de artefacto distintas no esta garantizado.
- Licencia Apache 2.0 con avisos de terceros adicionales en `NOTICE`, que deben revisarse antes de uso comercial o redistribucion.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: escasa validacion externa todavia, y el articulo asociado esta enviado, no publicado.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplican a un artefacto de denoising de señales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhhhuyslc/TED-Bench-baselines-pretrained
- Repositorio de codigo: https://github.com/hanyilinn/TED-Bench
- Acceso a datos: https://github.com/hanyilinn/TED-Bench/blob/main/docs/DATA_ACCESS.md
- Resultados de referencia: https://github.com/hanyilinn/TED-Bench/blob/main/docs/REFERENCE_RESULTS.md
- Licencia: https://github.com/hanyilinn/TED-Bench/blob/main/LICENSE
- Avisos de terceros: https://github.com/hanyilinn/TED-Bench/blob/main/NOTICE
- Inventario de ficheros: manifest.json (en el repositorio del modelo)
- Sumas SHA-256: SHA256SUMS.json (en el repositorio del modelo)
