# malper/CallCleaner

## Resumen

CallCleaner es un modelo de eliminación de ruido bioacústico (denoising) desarrollado por Michael Xie, Gašper Beguš y Morris Alper, publicado bajo el identificador `malper/CallCleaner` en Hugging Face. Su función es eliminar ruido de fondo (viento, lluvia, vehículos, vocalizaciones de otros animales) de grabaciones de sonidos animales, entregando una señal limpia de la vocalización de interés. Se trata de un modelo waveform-to-waveform de tan solo 18,8 millones de parámetros que no requiere detector externo, prompt de texto ni GPU para funcionar.

El modelo se construye mediante destilación de conocimiento desde SAM-Audio (un modelo fundacional de separación de fuentes de Meta, `facebook/sam-audio-small`), que actúa como profesor generando pseudo-etiquetas y estimaciones de ruido. El alumno es la arquitectura Demucs de Biodenoising (`biodenoising16k_dns48`), inicializada con los pesos de Biodenoising y entrenada durante 2.000 pasos sobre segmentos de 4 segundos extraídos de corpus públicos de bioacústica.

Su relevancia radica en que consigue un equilibrio práctico entre calidad de limpieza y coste computacional: según el autor, deja 11 dB menos de ruido alrededor de la llamada que Biodenoising (el principal denoiser bioacústico neural con pesos públicos) y corre aproximadamente 90 veces más rápido que tiempo real en la CPU de un portátil. Esto lo hace adecuado para procesar grandes volúmenes de grabaciones de campo sin infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demucs (denoiser de Biodenoising, `biodenoising16k_dns48`), waveform-to-waveform |
| Parametros totales | 18.867.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio; segmentos de 4 s en entrenamiento, procesamiento por chunks solapados en inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | SAM License (`sam-license`, licencia "other") |
| Formato de pesos | safetensors (`model.safetensors`) |
| Frecuencia de muestreo | 16 kHz, mono |
| Tamano del repo | 0,1 GB |
| Pipeline | audio-to-audio |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

CallCleaner emplea la arquitectura Demucs del proyecto Biodenoising, un modelo de denoising de forma de onda que opera a 16 kHz en mono. Los pesos se inicializan desde el checkpoint `biodenoising16k_dns48` de Biodenoising y se ajustan mediante destilación desde SAM-Audio. El profesor se invoca con el prompt de texto "animal sound" y con intervalos temporales proporcionados por un detector simple de actividad vocal animal (VAD); su flujo objetivo genera las pseudo-etiquetas y su flujo residual se interpreta como estimación de ruido.

El entrenamiento utiliza 4 segundos de audio (1,8 horas en total) extraídos de los corpus públicos con los que se entrenó Biodenoising: DCASE few-shot bioacoustics, Orchive y cinco corpus de aves, ninguno compartido con el benchmark de evaluación. La mitad de cada lote se remezcla (bootstrapped remixing): al pseudo-label de un segmento se le añade el residual de otro segmento, de modo que el modelo aprende a separar ruido real de señal. El ajuste total es de solo 2.000 pasos, lo que refleja que la mayor parte del conocimiento proviene de la inicialización y de la destilación, no de un entrenamiento extensivo desde cero.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de vocalizaciones animales: viento, lluvia, vehículos y sonidos de otros animales.
- Procesamiento waveform-to-waveform sin necesidad de detector, prompt de texto ni etapa de separación externa en inferencia.
- Funcionamiento en CPU: aproximadamente 90 veces más rápido que tiempo real en un portátil, según el autor.
- Procesamiento de grabaciones largas mediante chunks solapados con cross-fade (el script de línea de comandos del repositorio gestiona carpetas y otras frecuencias de muestreo).
- Salida a 16 kHz mono, adecuada para análisis bioacústico de aves, anfibios y mamíferos cuyas vocalizaciones se sitúan por debajo de 8 kHz.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Limpieza de archivos de grabadoras autónomas en campo: el modelo procesa carpetas completas mediante el script del repositorio, eliminando ruido de viento y lluvia de horas de audio sin necesidad de GPU, lo que permite preprocesar grandes volúmenes antes del análisis acústico.
- Análisis de cantos de aves para monitorización de biodiversidad: al reducir 11 dB el ruido alrededor de la llamada respecto a Biodenoising, mejora la relación señal-ruido de las grabaciones y facilita la detección y clasificación posterior de especies.
- Investigación en bioacústica con presupuesto computacional limitado: al correr en CPU a 90 veces tiempo real, un portátil puede limpiar horas de grabación en minutos, sin depender de clústeres con GPU.
- Preprocesado en pipelines de ecoacústica: integrable como etapa previa a extractores de embeddings o clasificadores de especies, ya que entrega waveform limpio a 16 kHz mono compatible con las herramientas habituales del sector.
- Docencia y prototipado rápido: la instalación vía `pip` y el ejemplo de pocas líneas de la model card permiten demostrar separación de fuentes y denoising en un cuaderno sin infraestructura especial.
- Limpieza de grabaciones de anfibios e insectos de banda limitada: para señales por debajo de 8 kHz, el modelo conserva la vocalización del llamador y atenúa el resto del entorno sonoro.
- Procesamiento de archivos históricos o de colecciones (por ejemplo, Orchive) para su reutilización en estudios comparativos, con la advertencia de revisar auditivamente la salida antes de usarla en análisis.

## Benchmarks y rendimiento

La model card reporta una comparación cualitativa y una métrica principal, pero no una tabla completa de resultados numéricos por benchmark. Los datos disponibles son:

| Metrica | Resultado |
|---|---|
| Benchmark | Benchmark de Biodenoising (47 clips × 4 SNR) |
| Reduccion de ruido alrededor de la llamada | 11 dB menos ruido que Biodenoising |
| Velocidad en CPU de portatil | ~90× tiempo real |
| Parametros | 18,9 M |
| Pasos de entrenamiento | 2.000 |

El autor indica que, entre los sistemas rápidos y ejecutables en CPU, CallCleaner empuja la frontera de Pareto entre eliminación de ruido y fidelidad de la llamada, y remite al paper para los resultados completos. No se han publicado en la información disponible resultados de métricas estándar tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,9 M de parámetros en fp32 los pesos ocupan aproximadamente 75 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, aunque el autor no publica cifras de throughput en GPU.
- Cabe en cualquier GPU consumer y en CPU de portátil; el propio autor destaca que no necesita GPU.
- Opciones de despliegue: PyTorch con la librería `biodenoising` y `safetensors`; script de línea de comandos del repositorio de código para procesamiento por lotes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: aproximadamente 90 veces más rápido que tiempo real en CPU de portátil, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Ruido eliminado (benchmark Biodenoising) | Ejecutable en CPU | Licencia |
|---|---|---|---|---|---|
| CallCleaner | 18,9 M | Destilacion de SAM-Audio sobre Demucs | 11 dB menos ruido que Biodenoising | Si, ~90× tiempo real | SAM License |
| Biodenoising (`biodenoising16k_dns48`) | no disponible | Denoiser bioacustico neural | Referencia base | Si | MIT |
| SAM-Audio (`facebook/sam-audio-small`) | no disponible | Separacion de fuentes fundacional con prompt | Superior a denoisers dedicados segun el autor, pero lento y hereda errores del detector | No documentado | SAM License |

El autor sitúa a Biodenoising como el principal denoiser bioacústico neural con pesos públicos y a SAM-Audio como el profesor de mayor calidad pero demasiado lento para uso práctico. No se dispone de datos comparativos con otros denoisers bioacústicos en la información proporcionada.

## Limitaciones y advertencias

- Salida limitada a 16 kHz: el contenido por encima de 8 kHz no se restaura, lo que excluye muchas llamadas de murciélagos y algunas de aves e insectos.
- Entrenado para preservar la vocalización de un único llamador: llamadas solapadas de otros animales pueden tratarse como ruido y eliminarse.
- Hereda errores del profesor SAM-Audio: puede perder llamadas silenciosas o conservar sonidos no objetivo de alta intensidad. El autor recomienda escuchar las salidas antes de usarlas en análisis.
- Licencia SAM License: los pesos son derivados de SAM-Audio y su uso o redistribución está sujeto a los términos de dicha licencia, que conviene revisar antes de un uso comercial. La arquitectura e inicialización de Biodenoising son MIT.
- Sin datos publicados sobre sesgos, tasas de alucinación (no aplica en el sentido de texto) ni rendimiento en idiomas, al ser un modelo de audio.
- El entrenamiento es muy corto (2.000 pasos) y el conjunto de datos reducido (1,8 horas), por lo que la generalización a especies o entornos acústicos no representados en los corpus de entrenamiento no está garantizada.
- Para grabaciones largas es necesario implementar el procesamiento por chunks solapados con cross-fade; un uso ingenuo del modelo sobre audio completo puede degradar la calidad en los bordes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malper/CallCleaner
- Pagina del proyecto: https://callcleaner.github.io
- Paper (arXiv): https://arxiv.org/abs/2611.11491
- Codigo (GitHub): https://github.com/morrisalp/CallCleaner
- Repositorio de Biodenoising: https://github.com/earthspecies/biodenoising
- Modelo profesor SAM-Audio: https://huggingface.co/facebook/sam-audio-small
