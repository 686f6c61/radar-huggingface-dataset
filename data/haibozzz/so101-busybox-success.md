# haibozzz/so101-busybox-success

## Resumen

SO-101 BusyBox success discriminator es un modelo de clasificación de vídeo desarrollado por el usuario haibozzz (repositorio de código bajo el alias codemasterzhao) para detectar automáticamente si un episodio de manipulación robótica con un brazo SO-101 ha tenido éxito. Concretamente, el modelo determina si el robot ha conseguido pulsar el botón verde del tablero BusyBox y estima en qué fotograma se produjo la pulsación. Resuelve un problema clásico en el aprendizaje por refuerzo y la robótica de imitación: la necesidad de etiquetar automáticamente el éxito de episodios largos sin supervisión humana.

El modelo tiene 26,7 millones de parámetros y se basa en una arquitectura de visión compartida (ResNet-50 con inicialización ImageNet y batch norm congelada) que procesa tres vistas de cámara (front, top y wrist) de forma sincronizada. La puntuación del episodio se obtiene mediante múltiples-instancia learning: el logit máximo sobre los fotogramas evaluados determina el éxito, y el primer fotograma con logit positivo estima el momento de la pulsación. Se distribuye bajo licencia Apache 2.0 en formato safetensors y PyTorch.

Es relevante ahora porque automatiza la evaluación de políticas robóticas en entornos reales, un cuello de botella habitual en pipelines de aprendizaje por refuerzo y evaluación de políticas. El modelo se entrenó sobre 6.000 episodios reales de LeRobot v3.0 y reporta un AUROC de 0,981 en datos fuera de distribución, lo que lo hace útil como discriminador de éxito en sistemas de evaluación automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 compartida por vista) + MLP de fusión temporal |
| Parametros totales | 26.720.193 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vídeo de episodio completo, 20 fps nominal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo procesa un paso temporal como tres fotogramas (uno por cámara: front, top y wrist), cada uno de los cuales pasa por una ResNet-50 compartida con inicialización ImageNet y batch norm congelada. Las tres características de 2048 dimensiones se concatenan y una MLP produce un logit por paso temporal. La puntuación del episodio es el logit máximo sobre los fotogramas evaluados (múltiples-instancia learning): se evalúa cada segundo fotograma contando hacia atrás desde el último, más cada uno de los últimos 16 fotogramas.

El entrenamiento utilizó las etiquetas de episodio y, donde el tablero registró la pulsación, etiquetas de fotograma (positivas dentro de la ventana de pulsación registrada, negativas mucho antes). Se realizaron 12 épocas en 8 GPUs durante aproximadamente una hora; los pesos liberados son los pesos EMA finales, no un checkpoint seleccionado. Los datos de entrenamiento provienen de 5.000 episodios del conjunto principal y 1.000 episodios del conjunto OOD (posiciones de tablero, políticas e iluminación nuevas). Los fotogramas se redimensionan a 416 × 240 (las fuentes de 1280 × 720 se comprimen, no se recortan) y se comprimen en JPEG con calidad 90, igual que en entrenamiento.

## Capacidades

- Clasificación binaria de éxito/fracaso de episodios de manipulación robótica con brazo SO-101.
- Estimación temporal de la pulsación del botón mediante el campo `onset_frame` (primer fotograma con logit positivo).
- Procesamiento de tres vistas de cámara sincronizadas (front, top, wrist) con el mismo número de fotogramas.
- Puntuación de episodios completos de datasets LeRobot v3.0, ya sea desde directorio local o desde un id de dataset de Hugging Face.
- Acepta vídeos sueltos (`.mp4`) o arrays de fotogramas uint8 RGB con forma [T, H, W, 3].
- Interfaz de línea de comandos que emite una línea JSON por episodio.
- Funciona con cualquier resolución de entrada (redimensiona internamente a 416 × 240).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Evaluación automática de políticas robóticas: en un pipeline de entrenamiento por refuerzo o imitación, el modelo puntúa cada episodio de rollout y genera la señal de recompensa binaria sin intervención humana, sustituyendo la revisión manual de vídeos.
- Etiquetado de datasets de robótica: dado un conjunto de episodios grabados con LeRobot, el modelo asigna etiquetas de éxito y el fotograma de pulsación, permitiendo filtrar y curar datos de entrenamiento automáticamente.
- Detección de fallos en producción: integrado en un bucle de control, el modelo puede monitorizar episodios en curso y marcar aquellos que no alcanzarán el éxito, activando recuperación o reinicio.
- Análisis de ablaciones de política: al comparar dos políticas sobre el mismo tablero, el modelo proporciona una métrica objetiva de tasa de éxito y latencia de pulsación (onset_frame) para cada variante.
- Investigación en aprendizaje por imitación: el discriminador sirve como componente de recompensa en métodos de RL offline o como filtro de calidad en datasets de demostración.
- Verificación de episodios en entornos OOD: gracias a su entrenamiento con posiciones de tablero, políticas e iluminación nuevas, puede evaluar rollouts en configuraciones no vistas durante el entrenamiento, con un AUROC reportado de 0,981.
- Automatización de benchmarks de manipulación: el modelo puede integrarse en un harness de evaluación que ejecute episodios y reporte F1 de éxito y precisión temporal de la pulsación sin revisión manual.

## Benchmarks y rendimiento

Resultados reportados en la model card con umbral 0, sin ajuste en ninguno de los splits:

| split | episodios (éxito / fallo) | F1 éxito | F1 fallo | F1 medio | AUROC | pulsación detectada en 5 fotogramas |
|---|---|---|---|---|---|---|
| OOD held-out | 200 (45 / 155) | 0,864 | 0,962 | 0,913 | 0,981 | 82,5 % |
| ID | 250 (121 / 129) | 0,886 | 0,897 | 0,892 | 0,946 | 79,6 % |

Comprobación de sobreajuste (mismos pesos y protocolo, muestra de entrenamiento del mismo tamaño que cada split held-out):

| conjunto | split | episodios | F1 éxito | F1 fallo | F1 medio | AUROC | éxitos sin luz detectada |
|---|---|---|---|---|---|---|---|
| ID | muestra de entrenamiento | 250 | 0,940 | 0,940 | 0,940 | 0,981 | 87 % |
| ID | held out | 250 | 0,891 | 0,901 | 0,896 | 0,946 | 61 % |
| OOD | muestra de entrenamiento | 200 | 0,905 | 0,971 | 0,938 | 0,994 | 57 % |
| OOD | held out | 200 | 0,864 | 0,962 | 0,913 | 0,981 | 40 % |

La brecha es moderada (F1 medio −0,04 en ID, −0,03 en OOD) y proviene principalmente de éxitos en los que la luz del botón nunca se enciende.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 26,7 M de parámetros el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con CUDA; el modelo usa CUDA si está disponible. No se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (26,7 M) y el tamaño del repo (0,1 GB).
- Opciones de despliegue: paquete Python `busybox_success` instalable vía `pip install git+https://github.com/codemasterzhao/so101-busybox-success`; requiere PyTorch, torchvision, PyAV (para decodificar vídeos AV1), pyarrow, safetensors y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Se trata de un modelo muy específico (discriminador de éxito para una tarea concreta de un brazo SO-101 sobre un tablero BusyBox) y no se dispone de alternativas con especificaciones comparables en la información suministrada.

## Limitaciones y advertencias

- Solo se ha validado con grabaciones reales de este tablero con estas tres cámaras; no se ha probado con vídeo sintético o generado.
- La señal principal es el encendido del botón verde, visible casi exclusivamente por la cámara wrist. Alrededor del 15 % de los éxitos nunca muestran la luz (el tablero no registró la pulsación); la mayoría de los éxitos no detectados son de este tipo.
- Los episodios etiquetados como `fail` (el tablero muestra una pulsación pero el episodio se juzgó fallido; 24 de 6.000) se excluyeron del entrenamiento y de la evaluación.
- Riesgo de sobreajuste moderado a los episodios de entrenamiento, especialmente en éxitos sin luz visible (87 % detectados en entrenamiento frente a 61 % en held-out ID).
- El modelo espera el episodio completo hasta su último fotograma; un episodio exitoso termina justo tras la pulsación, por lo que la evidencia está en los últimos fotogramas.
- Requiere las tres vistas con el mismo número de fotogramas y a la frecuencia de grabación original (20 fps nominal).
- No dispone de capacidades de lenguaje, tool calling ni agentes; su uso está acotado a clasificación de vídeo de esta tarea.
- Licencia Apache 2.0: permite uso comercial, pero no se han documentado sesgos específicos más allá de los derivados de la distribución de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haibozzz/so101-busybox-success
- Código: https://github.com/codemasterzhao/so101-busybox-success
- Dataset principal: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Dataset OOD: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_ood_20261125
