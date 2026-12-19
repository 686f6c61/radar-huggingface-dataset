# adamyhe/procap-atlas-bpnet

## Resumen

`adamyhe/procap-atlas-bpnet` es una colección de modelos BPNet (Base Pair Network) entrenados para predecir la señal de iniciación de la transcripción específica de hebra a partir de secuencia de ADN en el genoma humano GRCh38/hg38. El repositorio lo desarrollan Adam Y. He, Claire Tian, Chang M. Yun y Anshul Kundaje (Kundaje Lab, Stanford) y contiene 224 modelos específicos de experimento que cubren 126 biosamples únicos del atlas ENCODE PRO-cap, con siete pliegues de validación cruzada por experimento.

Cada modelo recibe una ventana de ADN de 2.114 pb codificada en one-hot y predice un perfil de iniciación PRO-cap de 1.000 pb para las hebras positiva y negativa, junto con predicciones de recuento asociadas. No es un modelo de lenguaje: es un modelo de secuencia-a-función (sequence-to-function) orientado a genómica reguladora, útil para analizar determinantes de secuencia de los sitios de inicio de transcripción (TSS), la iniciación promotor-proximal y la forma de la señal PRO-cap.

Su relevancia actual radica en que ofrece un recurso sistemático y a escala de atlas para explorar efectos de variantes, análisis de motivos y comparación de programas de iniciación entre tipos celulares y tejidos, con workflows de interpretabilidad (DeepLIFT/SHAP, TF-MoDISco) y una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPNet (red convolucional basada en bpnet-lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de entrada de 2.114 pb de ADN; salida de 1.000 pb de perfil |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de genómica; organismo Homo sapiens, GRCh38/hg38) |
| Licencia | MIT |
| Formato de pesos | Módulos `bpnetlite.bpnet.BPNet` (checkpoints por pliegue) |

## Arquitectura y entrenamiento

La arquitectura es BPNet, una red convolucional de tipo base-pair resolution implementada con la librería `bpnet-lite`. La configuración por defecto emplea 512 filtros, 8 capas BPNet y un peso de pérdida de recuento de 100. Cada modelo produce dos cabezas de predicción (perfil de 1.000 pb y recuento) para cada una de las dos hebras, a partir de la ventana one-hot de 2.114 pb.

El entrenamiento se realiza por experimento ENCODE PRO-cap, con siete pliegues cromosómicos definidos en `configs/chrom_splits.yaml`: para el pliegue `i`, el pliegue `i` se reserva para test, el `(i + 1) % 7` para validación y el resto para entrenamiento. Se usan negativos emparejados por contenido GC a una ratio de 1/7 negativos por ejemplo positivo, aumento por reverse-complement, jitter de secuencia de hasta 200 pb, optimizador AdamW, tamaño de lote 64 y tasa de aprendizaje 5e-4. Los datos de entrada provienen de las pistas de señal plus y minus de ENCODE PRO-cap y de conjuntos de picos procesados por el pipeline `procap-atlas`.

## Capacidades

- Predicción de perfiles de iniciación de transcripción específicos de hebra (plus y minus) a resolución de pares de bases sobre ventanas de 2.114 pb.
- Predicción de recuentos de señal PRO-cap asociados a cada perfil.
- Modelado específico de biosample: 224 modelos que cubren 126 biosamples únicos, uno por accesión de experimento ENCODE.
- Evaluación por pliegue cromosómico retenido, con métricas de correlación de perfil, distancia Jensen-Shannon, correlación de log-recuenos y Spearman de recuentos.
- Interpretabilidad: workflows de atribución DeepLIFT/SHAP, conversión de atribuciones de nucleótido observado a BigWig y descubrimiento de motivos con TF-MoDISco.
- Integración con genoma browsers mediante UCSC track hub y resultados de motivos en el repositorio `adamyhe/procap-atlas-motifs`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Análisis de determinantes de secuencia de TSS: usar un modelo de un biosample concreto para predecir el perfil de iniciación en loci de interés y comparar la contribución de motivos y nucleótidos mediante atribuciones DeepLIFT/SHAP.
- Exploración de efectos de variantes: introducir variantes en la ventana de 2.114 pb y medir el cambio en el perfil y el recuento predichos para priorizar variantes no codificantes en regiones promotoras o enhancer.
- Descubrimiento de motivos reguladores: ejecutar TF-MoDISco sobre las atribuciones generadas por los modelos para identificar motivos de factores de transcripción asociados a la iniciación, comparando con el MotifCompendium del atlas.
- Comparación de programas de iniciación entre tipos celulares y tejidos: seleccionar los modelos de dos biosamples y contrastar sus predicciones sobre las mismas secuencias para detectar diferencias específicas de contexto celular.
- Construcción de pistas genómicas anotadas: generar BigWig de atribuciones de nucleótido observado y visualizarlos junto a las pistas PRO-cap en un genome browser para validar regiones candidatas.
- Filtrado y priorización en pipelines de genómica reguladora: integrar las predicciones de recuento y perfil como componente de un workflow de investigación para clasificar loci candidatos antes de validación experimental.
- Análisis de promotores y enhancers: evaluar la forma del perfil de iniciación predicho en regiones promotor-proximal y enhancer para estudiar la arquitectura de la iniciación en un biosample dado.

## Benchmarks y rendimiento

Mediana de rendimiento genome-wide sobre los 224 ficheros de benchmark de experimentos presentes en el proyecto, evaluados en cromosomas de test retenidos:

| Metrica | Mediana |
|---|---:|
| Correlacion Pearson de perfil | 0,490 |
| Distancia Jensen-Shannon de perfil | 0,357 |
| Correlacion Pearson de log-recuenos | 0,687 |
| Correlacion Spearman de recuentos | 0,701 |

Los resultados exactos por experimento se escriben en `performance_metrics/bpnet/{experiment}.json`. El rendimiento depende fuertemente del tamaño de librería, la calidad y los detalles de construcción de la librería PRO-cap.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 40,3 GB en total, pero ese tamaño corresponde a los 224 experimentos con siete pliegues cada uno, no a un checkpoint individual.
- GPU recomendadas: no disponibles de forma específica; al tratarse de una red convolucional pequeña (512 filtros, 8 capas) es razonable esperar que un checkpoint individual quepa en GPU consumer, aunque no se aportan cifras confirmadas.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga como módulos `bpnetlite.bpnet.BPNet`; el proyecto incluye workflows en `src/bpnet` del repositorio `kundajelab/procap-atlas`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, BPNet es la arquitectura base de modelos de secuencia-a-función para genómica reguladora, pero no se aportan datos de otros modelos concretos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenados para secuencia humana GRCh38/hg38; no se debe asumir transferencia a otras especies.
- Las predicciones son señales de iniciación de tipo PRO-cap cerca de loci de pico entrenados, no estimaciones generales de expresión génica.
- Secuencias de fondo del genoma o secuencias completamente sintéticas son probablemente OOD y pueden mostrar comportamientos extraños; centrómeros, LTR y otras secuencias repetitivas son problemáticos.
- La cobertura de biosamples en ENCODE es desigual; el comportamiento puede variar según tipo celular, tejido, nivel de cobertura y calidad del ensayo. Consultar los flags de calidad en el repositorio de metadatos.
- El rendimiento varía por experimento y profundidad de lectura; revisar los resultados de benchmark por experimento antes de usar un modelo en análisis downstream.
- Son artefactos de investigación y no deben usarse para toma de decisiones clínicas o diagnósticas.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el uso en producción debe validarse para los loci, biosamples y ajustes de análisis propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamyhe/procap-atlas-bpnet
- Metadatos del atlas: https://huggingface.co/datasets/adamyhe/procap-atlas-metadata
- Dataset de pistas complementario: https://huggingface.co/datasets/adamyhe/procap-atlas-tracks
- Resultados de descubrimiento de motivos: https://huggingface.co/datasets/adamyhe/procap-atlas-motifs
- Repositorio de código: https://github.com/kundajelab/procap-atlas
- UCSC track hub: https://mitra.stanford.edu/kundaje/oak/ayhe/procap-atlas/hub/hub.txt
