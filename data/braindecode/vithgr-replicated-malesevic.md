# braindecode/vithgr-replicated-malesevic

## Resumen

ViTHGR (replicated on Malesevic 2021 HD-sEMG) es un checkpoint de replicación supervisada del modelo ViTHGR, desarrollado en el ecosistema BrainDecode (PR `braindecode/braindecode#2164`) y entrenado con el framework NeuralBench sobre el conjunto de datos Malesevic 2021 HD-sEMG, en la tarea de reconocimiento de gestos (`gesture`). No es un modelo de lenguaje: es una red neuronal para clasificación de señales electromiográficas de alta densidad (HD-sEMG), con 111.489 parámetros totales y entrenamiento desde cero.

El modelo se publica como artefacto de reproducibilidad: una ventana de 1,0 s a 2048 Hz, con partición cruzada entre sujetos (`SklearnSplit` por `subject`, val=0,2, test=0,2) y hasta 20 épocas con parada temprana. El checkpoint subido corresponde a la semilla 33 de una ejecución de tres semillas (33, 34, 35).

Su relevancia es metodológica más que de rendimiento: los resultados publicados son prácticamente equivalentes al azar (`test/acc` = 0,0152; `test/auroc` = 0,5019; `test/f1_score_macro` = 0,0005), lo que sirve como referencia negativa y como evidencia de que los modelos de este tipo entrenados desde cero sin pesos preentrenados rinden cerca del nivel aleatorio en evaluación cruzada entre sujetos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViTHGR (transformer de visión adaptado a señales HD-sEMG, según la referencia del PR `braindecode#2164`) |
| Parametros totales | 111.489 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de entrada de 1,0 s a 2048 Hz, es decir, 2048 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señales EMG, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`), 0,45 MB |

## Arquitectura y entrenamiento

ViTHGR es una variante de transformer de visión aplicada a señales de electromiografía de alta densidad, según la arquitectura descrita en el PR de BrainDecode (`braindecode/braindecode#2164`) y en el artículo de referencia sobre reconocimiento de gestos de mano con transformadores sobre HD-sEMG (Scientific Reports, 2023). El checkpoint tiene 111.489 parámetros totales y se entrenó desde cero, con inicialización aleatoria y sin pesos preentrenados de ningún modelo previo.

El entrenamiento se realizó con NeuralBench sobre el dataset Malesevic 2021 HD-sEMG en la tarea `gesture`, con ventana de 1,0 s (`start=0.0 s`, `duration=1.0 s`), frecuencia de muestreo de 2048 Hz y partición cruzada entre sujetos (`SklearnSplit` por `subject`, 20 % de validación y 20 % de test). Se optimizó un máximo de 20 épocas con parada temprana de paciencia 10 sobre `val/bal_acc`. El checkpoint publicado es el mejor de la semilla 33 dentro de una ejecución de tres semillas. No consta uso de RLHF, DPO ni técnicas de alineación, por tratarse de una tarea supervisada de clasificación de señales.

## Capacidades

- Clasificación de gestos a partir de ventanas de 1,0 s de señal HD-sEMG a 2048 Hz.
- Inferencia sobre señales preprocesadas según el protocolo estándar de NeuralBench.
- Modelo de tamaño reducido (111.489 parámetros) apto para ejecución en CPU y dispositivos embebidos.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes.
- No soporta visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- Reproducibilidad: el repositorio incluye `config.yaml` con la configuración completa de NeuralBench/`exca`, y los commits exactos de `neuralbench`/`neuraltrain` y `braindecode` empleados.

## Casos de uso

- Reproducción de experimentos de referencia: el checkpoint sirve como línea base para comparar nuevas arquitecturas de reconocimiento de gestos por EMG bajo el mismo protocolo (ventana de 1,0 s, 2048 Hz, partición cruzada entre sujetos) y detectar mejoras reales frente a un modelo cercano al azar.
- Evaluación de protocolos de validación cruzada entre sujetos: útil para medir el impacto de particiones dependientes del sujeto frente a particiones independientes en datasets de HD-sEMG.
- Pruebas de integración en BrainDecode: el modelo permite validar el pipeline de carga de checkpoints de PyTorch Lightning, preprocesado y métricas de NeuralBench en entornos de integración continua.
- Control de prótesis y dispositivos asistivos (fase de investigación): el modelo clasifica gestos a partir de señales de superficie; su tamaño reducido facilita prototipos en hardware de bajo consumo, aunque su rendimiento actual hace inviable el uso en producción.
- Docencia y formación en aprendizaje profundo aplicado a señales biomédicas: ejemplo compacto (111.489 parámetros) para ilustrar el flujo completo de un experimento supervisado con NeuralBench y BrainDecode.
- Auditoría de resultados publicados: permite contrastar los números del artículo original (configuración intra-sujeto) con los obtenidos en evaluación cruzada entre sujetos, cuantificando la brecha de rendimiento.

## Benchmarks y rendimiento

Resultados obtenidos en NeuralBench para el checkpoint publicado (semilla 33) y media de tres semillas:

| Metrica | Semilla 33 | Media 3 semillas ± std |
|---|---:|---:|
| `test/acc` | 0,0152 | 0,0152 ± 0,0000 |
| `test/bal_acc` | 0,0154 | 0,0154 ± 0,0000 |
| `test/f1_score_macro` | 0,0005 | 0,0005 ± 0,0000 |
| `test/f1_score_micro` | 0,0152 | 0,0152 ± 0,0000 |
| `test/auroc` | 0,5019 | 0,5004 ± 0,0056 |
| `test/auprc` | 0,0188 | 0,0189 ± 0,0005 |
| `test/loss` | 4,1798 | 4,1802 ± 0,0006 |
| `val/bal_acc` | 0,0154 | 0,0154 ± 0,0000 |

Los valores son consistentes con clasificación aleatoria: precisión cercana a 0,015 (compatible con un conjunto con decenas de clases), AUROC en torno a 0,50 y F1 macro de 0,0005. El artículo de referencia (Sci. Rep. 2023) publica resultados en configuraciones CT-HGR-V1 y CT-HGR-V2 sobre HD-sEMG de 128 canales, pero los valores numéricos no se han incluido en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 111.489 parámetros y un checkpoint de 0,45 MB, la huella de memoria es mínima y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no disponible; cualquier GPU moderna (o incluso CPU) es suficiente para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, y también en CPU.
- Opciones de despliegue: carga directa del checkpoint de PyTorch Lightning con `braindecode` y `neuralbench`/`neuraltrain`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViTHGR replicated (este) | 111.489 | Ventana HD-sEMG de 1,0 s a 2048 Hz | Cruzada entre sujetos (test/acc 0,0152) | MIT | Hugging Face, repo de 0,0 GB |
| ViTHGR original (PR `braindecode#2164`) | no disponible | no disponible | no disponible | no disponible | no disponible |
| CT-HGR-V1 / CT-HGR-V2 (articulo de referencia) | no disponible | 128 canales HD-sEMG, 64/128/256/512 muestras | Configuracion del articulo (no cruzada entre sujetos) | no disponible | no disponible |

La comparación directa con los modelos del artículo no es posible con los datos disponibles: el propio autor advierte que los resultados de NeuralBench no son comparables con configuraciones intra-sujeto o dependientes del sujeto.

## Limitaciones y advertencias

- Rendimiento cercano al azar: `test/acc` = 0,0152 y `test/auroc` = 0,5019 indican que el modelo no aprende una función útil para la tarea `gesture` en la partición cruzada entre sujetos. No debe usarse en producción.
- Sesgo de protocolo: la evaluación cruzada entre sujetos es más exigente que la evaluación intra-sujeto del artículo original; las cifras no son comparables.
- Entrenamiento desde cero: no se cargaron pesos preentrenados, lo que explica en parte el bajo rendimiento.
- Sin cuantizaciones publicadas ni artefactos ligeros para despliegue fuera de PyTorch Lightning.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el estado del modelo desaconseja cualquier uso real.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, audio ni multilingües, y las etiquetas de idioma declaradas en Hugging Face figuran como no disponibles.
- Ventana fija de 1,0 s a 2048 Hz: cualquier cambio en la frecuencia de muestreo o en la duración requiere reentrenamiento o remuestreo.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/vithgr-replicated-malesevic
- PR de BrainDecode con la definición de ViTHGR: `braindecode/braindecode#2164`
- Articulo de referencia: Transformer-based hand gesture recognition from instantaneous to fused neural decomposition of high-density EMG signals (Scientific Reports, 2023), DOI 10.1038/s41598-023-36490-w
- Repositorio BrainDecode: https://github.com/braindecode/braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`)
- Framework NeuralBench / `neuraltrain`: commit `a70d83f546228b706e474f8d3342e82c2894f63e`
