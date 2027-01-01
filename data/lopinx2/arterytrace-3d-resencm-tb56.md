# Lopinx2/arterytrace-3d-resencm-tb56

## Resumen

ArteryTrace-3D ResEnc M TB56 es un modelo de segmentación volumétrica de vasos cerebrales desarrollado por el usuario Lopinx2 para la pista TB56 del desafío TopBrain 2026. Se trata de una única red nnU-Net v2.8.1 ResEnc M entrenada para etiquetar 56 clases de vasos en escáneres cerebrales CTA o MRA: 36 arterias, 12 clases de venas (solo en CTA) y 8 clases de carótida externa (solo en MRA).

El modelo no es una entrada completa al desafío, sino una pieza: la solución presentada combina las arterias de los tres modelos UZH TA36 publicados por los organizadores con este modelo, que aporta únicamente venas y carótidas externas. Es relevante porque demuestra la viabilidad de fine-tuning sobre pesos preentrenados médicos públicos (UZH ResEnc M TA36) con un conjunto pequeño de 40 escáneres de 20 pacientes.

Los resultados publicados por el autor muestran un Dice de 0,767, clDice de 0,849 y Side-road F1 de 0,873 en 10 escáneres locales; la entrada completa alcanzó el puesto 13 de 23 en la tabla final oculta del desafío. No es apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2.8.1 ResEnc M (red convolucional 3D de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no textual) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se mencionan cuantizaciones) |
| Idiomas soportados | no aplicable (modelo de imagen médica) |
| Licencia | no disponible explícitamente en el repo; los pesos base son CC BY 4.0 y los datos TopBrain exigen atribución y permiso del propietario para uso comercial |
| Formato de pesos | checkpoint nnU-Net (carpeta de modelo entrenado; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una red nnU-Net v2.8.1 con configuración ResEnc M, una arquitectura convolucional 3D de segmentación semántica multiclase con 57 etiquetas de salida (fondo más 56 clases de vasos). Se ha fine-tuneado durante 250 épocas a partir de los pesos ResEnc M TA36 de UZH (Huang, Yang et al., CC BY 4.0), conservando los pesos de salida de las 36 arterias compartidas.

El conjunto de entrenamiento son 40 escáneres de 20 pacientes procedentes de la publicación de datos TopBrain (Zenodo 21972006). Como aumento de datos, la mitad de los parches de entrenamiento se reflejaron de izquierda a derecha intercambiando las etiquetas izquierda y derecha. El checkpoint contiene únicamente pesos y campos necesarios para inferencia; no permite reanudar el entrenamiento. La inferencia debe ejecutarse sobre volúmenes en orientación LPS; en cualquier otra orientación las etiquetas resultan incorrectas.

## Capacidades

- Segmentación 3D multiclase de 56 clases de vasos cerebrales en CTA y MRA.
- Diferenciación entre 36 arterias, 12 clases de venas (solo CTA) y 8 clases de carótida externa (solo MRA).
- Etiquetado nombrado mediante el campo `labels` de `dataset.json`.
- Inferencia mediante el predictor de nnU-Net v2 (`nnUNetPredictor`), con opción de ejecución en GPU o CPU.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales fuera de imagen médica.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en segmentación vascular cerebral: uso como componente de un pipeline de análisis de angiografía para cuantificar la red arterial y venosa en estudios retrospectivos de CTA/MRA.
- Evaluación comparativa de algoritmos: referencia reproducible para comparar estrategias de segmentación de vasos finos en el benchmark TopBrain o en conjuntos propios anotados.
- Desarrollo de herramientas de formación clínica: generación de máscaras de vasos para material docente y revisión anatómica, siempre fuera de entorno clínico.
- Preprocesado para estudios de hemodinámica computacional: obtención de geometrías vasculares etiquetadas que alimenten simulaciones de flujo en investigación.
- Análisis de venas y carótidas externas en CTA/MRA: uso combinado con los modelos UZH TA36 para obtener la segmentación completa de 56 clases del track TB56.
- Validación de pipelines de orientación y preprocesado: el modelo sirve para comprobar que la conversión a LPS y el registro de volúmenes se ejecutan correctamente antes de pasos posteriores.
- Prototipado de sistemas de ayuda al diagnóstico en investigación: integración en cuadernos o scripts de análisis para medir métricas Dice, clDice y Side-road F1 sobre nuevos conjuntos.

## Benchmarks y rendimiento

| Qué se evaluó | Escáneres | Dice | clDice | Side-road F1 |
|---|---|---:|---:|---:|
| Este modelo solo | 10 locales | 0,767 | 0,849 | 0,873 |
| Entrada completa (con UZH) | 10 locales | 0,887 | 0,948 | 0,967 |
| Entrada completa (con UZH) | Test final oculto | 0,811 | 0,864 | 0,853 |

Por modalidad, este modelo solo obtuvo 0,742 de Dice en 5 escáneres CTA y 0,792 en 5 escáneres MRA. El autor advierte de que las puntuaciones locales están infladas porque UZH entrenó sus modelos, incluidos los pesos iniciales de este, con la misma publicación pública. Este modelo nunca se evaluó solo en el test oculto; la entrada completa quedó en el puesto 13 de 23 en la tabla final. El error medio de componentes es de 1,10 en los escáneres locales antes de cualquier limpieza.

## Requisitos de hardware

- VRAM/RAM: entre 4 y 14 GB por copia para las puntuaciones de 57 clases en escáneres TopBrain, según el tamaño del volumen.
- GPU recomendadas: no se especifican modelos concretos; el autor usa `torch.device("cuda")` y advierte de que CPU es mucho más lenta.
- Cabe en GPU de consumo: no confirmado en la información disponible; el rango de 4 a 14 GB sugiere que puede ejecutarse en GPU con 16 GB o más, pero no se aportan pruebas.
- Opciones de despliegue: `nnUNetPredictor` de nnU-Net v2.8.1 (una sola hebra/proceso) y el comando `nnUNetv2_predict_from_modelfolder`, que falló en Windows por el paso de puntuaciones entre procesos.
- Latencia y throughput: no disponibles.
- Nota de orientación: el volumen debe estar en LPS; el script de ejemplo convierte con `SimpleITK` antes de inferir.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| ArteryTrace-3D ResEnc M TB56 | nnU-Net ResEnc M 3D | 56 | no disponible (base CC BY 4.0; datos con restricciones) | Hugging Face, 0 descargas, 0 me gusta | Dice 0,767 local |
| UZH TA36 (tres modelos) | nnU-Net ResEnc M 3D | 36 arterias | CC BY 4.0 | Zenodo 21959166 | Incluidos en la entrada completa del desafío |
| Otras soluciones TopBrain TB56 | no disponible | 56 | no disponible | Tabla del desafío | Hasta el puesto 13 de 23 en test oculto |

No se dispone de datos detallados de otros participantes del desafío para una comparativa cuantitativa más fina.

## Limitaciones y advertencias

- No es un dispositivo médico ni está destinado a uso clínico.
- Las puntuaciones locales están infladas: las 10 exploraciones provienen de cinco pacientes distintos, pero UZH entrenó sus modelos sobre la misma publicación pública.
- El modelo deja piezas sueltas: error medio de componentes de 1,10 en los escáneres locales sin limpieza posterior.
- Sensible a la orientación: fuera de LPS las etiquetas son incorrectas.
- Clases ausentes según modalidad: en CTA no existen las etiquetas 49–56 y en MRA no existen las 37–48; deben ponerse a cero.
- Uso comercial sujeto a permiso del propietario de los datos TopBrain; los pesos base son CC BY 4.0.
- El checkpoint no permite reanudar entrenamiento.
- Windows: `nnUNetv2_predict_from_modelfolder` puede fallar; se recomienda el script de una sola hebra con `nnUNetPredictor`.
- El modelo forma parte de una entrada mayor y no se evaluó de forma aislada en el test oculto.
- No hay información sobre sesgos, latencia ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Lopinx2/arterytrace-3d-resencm-tb56
- Desafío TopBrain 2026: https://topbrain2026.grand-challenge.org/
- Tabla final TB56: https://topbrain2026.grand-challenge.org/evaluation/finaltest-tb56-seg/leaderboard/
- Modelos UZH TA36: https://zenodo.org/records/21959166
- Datos TopBrain: https://doi.org/10.5281/zenodo.21972006
- Informe TopBrain: https://doi.org/10.64898/2026.05.28.26354312
- Benchmark TopCoW: https://doi.org/10.1056/AIdbp2500994
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
