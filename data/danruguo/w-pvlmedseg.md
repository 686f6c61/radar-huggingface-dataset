# DanRuguo/W-PVLMedSeg

## Resumen

W-PVLMedSeg es un modelo de segmentación de imágenes médicas guiado por texto, desarrollado por DanRuguo y aceptado en la conferencia AAAI 2027. El modelo aborda el problema de traducir semántica visión-lenguaje en máscaras de píxeles espacialmente precisas, un reto especialmente difícil en imágenes médicas donde los límites ambiguos y las lesiones pequeñas se difuminan con los tokens de parche gruesos (16x16) de los modelos visión-lenguaje preentrenados. Se construye sobre un esqueleto congelado UniMedCLIP con adaptadores visión-lenguaje probabilísticos (PVL) entrenables.

La arquitectura combina dos diseños acoplados: una organización de evidencia local-global condicionada por prompt, que mantiene separados un flujo CNN local de alta resolución y una pirámide de características ViT global multinivel hasta fusionarlos mediante cuatro puentes alineados por escala y condicionados por texto; y una reconstrucción densa iterativa semánticamente anclada mediante un decodificador en forma de W de dos pasadas. El modelo está diseñado para ser eficiente en datos y generalizable entre dominios.

El modelo es relevante porque demuestra que es posible obtener segmentaciones precisas con tan solo el 10% de los datos de entrenamiento, manteniendo un rendimiento competitivo en transferencia entre conjuntos de datos no vistos. Su licencia Apache 2.0 y su enfoque en eficiencia de datos lo hacen atractivo para entornos clínicos donde las anotaciones son escasas y costosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN-ViT con esqueleto UniMedCLIP congelado, adaptadores PVL, decodificador W de dos pasadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

W-PVLMedSeg se construye sobre un esqueleto UniMedCLIP congelado, al que se añaden adaptadores visión-lenguaje probabilísticos (PVL) entrenables. La arquitectura se organiza en dos componentes principales. Primero, un flujo CNN local de alta resolución y una pirámide de características ViT global multinivel que permanecen estrictamente separados hasta que cuatro puentes alineados por escala y condicionados por texto fusionan el detalle de límites con el contexto global alineado con el prompt, abarcando resoluciones desde 56x56 hasta 7x7. Segundo, un decodificador en forma de W de dos pasadas que forma una hipótesis multiescala en la primera pasada y la refina en la segunda mediante memoria de primera pasada por escala y un reanclaje semántico grueso directo, junto con una proyección híbrida CLIP/W-PVL que preserva el anclaje preentrenado de alineación imagen-texto.

No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, aunque se mencionan 16 conjuntos de datos configurados y experimentos en seis modalidades (radiografía de tórax, ecografía pancreática, ecografía mamaria, resonancia magnética cerebral, endoscopia y dermatoscopia). El modelo se evalúa con prompts descriptivos y se entrena con un esquema de eficiencia de datos que incluye fracciones del 10%, 25%, 50% y 100% de los datos de entrenamiento. No se menciona el uso de RLHF o DPO, lo cual es esperable en un modelo de segmentación.

## Capacidades

- Segmentación de imágenes médicas guiada por texto: genera máscaras de píxeles a partir de imágenes médicas y prompts de texto descriptivos.
- Eficiencia de datos: mantiene un rendimiento alto con tan solo el 10% de los datos de entrenamiento (DSC medio de 83.87% en seis modalidades).
- Generalización entre dominios: transferencia a 10 conjuntos de datos no vistos (OOD) con un DSC medio de 80.87%.
- Procesamiento multimodal: combina información visual de alta resolución con semántica de texto.
- Segmentación multiescala: maneja resoluciones desde 56x56 hasta 7x7 mediante fusión de características locales y globales.
- Refinamiento iterativo: decodificador de dos pasadas que mejora la hipótesis inicial mediante reanclaje semántico.
- Mapas de incertidumbre: el script de evaluación incluye entrada de entropía predictiva.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Segmentación de lesiones en radiografías de tórax: el modelo puede delimitar regiones de interés en imágenes de Covid19 con un DSC del 84.34% usando el 100% de los datos, o del 80.64% con solo el 10%, lo que lo hace útil en entornos con pocas anotaciones.
- Segmentación de tumores pancreáticos en ecografía endoscópica: con un DSC del 92.52% al 100% de datos, puede asistir en la delineación de lesiones en imágenes ecográficas de difícil interpretación.
- Detección y segmentación de cáncer de mama en ecografía: logra un DSC del 86.19% al 100% de datos y del 72.86% con solo el 10%, adecuado para sistemas de apoyo al diagnóstico en cribado mamario.
- Segmentación de tumores cerebrales en resonancia magnética: alcanza un DSC del 90.30% al 100% de datos, útil para planificación quirúrgica y seguimiento de lesiones.
- Segmentación de pólipos en endoscopia: con un DSC del 90.89% al 100% de datos, puede integrarse en sistemas de colonoscopia asistida para resaltar pólipos en tiempo real.
- Segmentación de lesiones cutáneas en dermatoscopia: logra un DSC del 92.70% al 100% de datos, aplicable a herramientas de diagnóstico dermatológico automatizado.
- Transferencia a nuevos dominios clínicos: gracias a su capacidad de generalización OOD (DSC medio de 80.87% en 10 conjuntos no vistos), puede desplegarse en modalidades de imagen para las que no fue entrenado explícitamente, con un ajuste mínimo.
- Investigación en eficiencia de datos: el modelo sirve como base para estudiar cómo reducir la dependencia de anotaciones densas en segmentación médica, con configuraciones para 16 conjuntos de datos y divisiones exactas disponibles.

## Benchmarks y rendimiento

### Eficiencia de datos multimodales (prompt descriptivo, media de 3 semillas ± desviación estándar)

| Conjunto de datos | 10% DSC | 10% NSD | 25% DSC | 25% NSD | 50% DSC | 50% NSD | 100% DSC | 100% NSD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Covid19 (CXR) | 80.64±0.08 | 86.69±0.13 | 82.80±0.07 | 88.60±0.08 | 83.37±0.08 | 89.20±0.15 | 84.34±0.10 | 90.01±0.13 |
| EUS (ecografía pancreática) | 91.96±0.20 | 92.69±0.20 | 92.46±0.04 | 93.20±0.06 | 92.68±0.03 | 93.41±0.06 | 92.52±0.18 | 93.26±0.18 |
| BUSI (ecografía mamaria) | 72.86±0.42 | 75.26±0.46 | 82.34±0.90 | 84.71±0.91 | 82.94±0.68 | 85.21±0.71 | 86.19±0.24 | 88.55±0.27 |
| BTMRI (resonancia cerebral) | 83.68±0.38 | 86.88±0.69 | 86.94±0.11 | 90.28±0.18 | 88.69±0.17 | 92.00±0.23 | 90.30±0.08 | 93.71±0.16 |
| Kvasir (endoscopia) | 83.15±0.44 | 85.21±0.45 | 87.59±0.63 | 89.58±0.72 | 90.36±0.44 | 92.26±0.46 | 90.89±0.19 | 92.72±0.18 |
| ISIC (dermatoscopia) | 90.93±0.07 | 91.89±0.08 | 91.75±0.17 | 92.70±0.18 | 92.54±0.05 | 93.48±0.12 | 92.70±0.02 | 93.65±0.02 |
| Media seis modalidades | 83.87 | 86.44 | 87.31 | 89.84 | 88.43 | 90.93 | 89.49 | 91.98 |

### Transferencia entre conjuntos de datos (4 fuente + 10 OOD no vistos)

| Método | Procedencia | DSC 14 conjuntos | NSD 14 conjuntos | DSC 10 OOD | NSD 10 OOD |
|---|---:|---:|---:|---:|---:|
| MedCLIPSeg | Publicado | 81.90 | -- | 79.02 | -- |
| CAT-Seg | Publicado | 77.86 | -- | 74.57 | -- |
| VLSM-Adapter | Publicado | 76.85 | -- | 73.28 | -- |
| ProLearn | Reproducción local | 81.45 | 84.71 | 78.80 | 82.40 |
| FMISeg | Reproducción local | 80.07 | 83.01 | 76.91 | 79.53 |
| STPNet | Reproducción local | 79.02 | 83.79 | 75.60 | 81.34 |
| MTGT | Reproducción local | 76.42 | 77.98 | 72.34 | 74.06 |
| W-PVLMedSeg | Propio (3 semillas) | 83.46 | 86.45 | 80.87 | 84.21 |

### Ablaciones controladas (BUSI 25%)

- Eficiencia con una sola muestra (K=1): supera a MedCLIPSeg reentrenado en +4.61 DSC / +4.52 NSD (75.67% vs. 71.06% DSC) a 62.8 ms/imagen.
- Control con capacidad y FLOPs igualados: supera a un decodificador de una sola pasada con parámetros de decodificador/puente conectados a la salida dentro de <1% (14.50M vs. 14.58M) y FLOPs del decodificador (5.73G vs. 5.78G) en +1.93 DSC / +1.92 NSD.
- Transferencia OOD con selección en fuente: logra una ganancia macro de +1.79 DSC / +1.61 NSD en cuatro objetivos externos de ecografía mamaria (BUSBRA, BUSUC, BUID, UDIAT), superando a MedCLIPSeg reentrenado en cada objetivo y en cada semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 79.4 GB, lo que sugiere checkpoints de gran tamaño, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. Dado el uso de un esqueleto UniMedCLIP congelado y un decodificador con 14.50M de parámetros conectados a la salida, se requiere una GPU con suficiente memoria para el modelo base completo; no se detallan modelos concretos.
- ¿Cabe en GPU de consumo? no disponible. El tamaño del repositorio (79.4 GB) hace improbable que quepa en GPU de consumo sin cuantización, pero no se confirma.
- Opciones de despliegue: PyTorch (train.py y test.py incluidos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de segmentación.
- Latencia y throughput: se reporta 62.8 ms/imagen en la ablación con K=1 en BUSI 25%, pero no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DSC 14 conjuntos | DSC 10 OOD | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| W-PVLMedSeg | no disponible | no aplica | 83.46 | 80.87 | Apache 2.0 | Hugging Face |
| MedCLIPSeg | no disponible | no aplica | 81.90 | 79.02 | no disponible | Publicado |
| CAT-Seg | no disponible | no aplica | 77.86 | 74.57 | no disponible | Publicado |
| VLSM-Adapter | no disponible | no aplica | 76.85 | 73.28 | no disponible | Publicado |

No se dispone de datos de parámetros totales ni de contexto para los modelos comparados en la información proporcionada. La comparativa se limita a los resultados de segmentación reportados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al ser un modelo entrenado en datos médicos, puede heredar sesgos de los conjuntos de datos utilizados (posible infrarrepresentación de ciertas demografías).
- Riesgo de alucinación: en segmentación, el equivalente sería generar máscaras incorrectas o falsos positivos; no se cuantifica en la información disponible. Los mapas de incertidumbre (entropía predictiva) pueden ayudar a mitigarlo.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés como idioma de prompt. No se especifica la longitud máxima de contexto textual.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución. Sin embargo, se debe revisar THIRD_PARTY_LICENSES.md para las licencias del esqueleto VLM y de los conjuntos de datos, que pueden imponer restricciones adicionales.
- Caveats para producción: el modelo está diseñado para investigación y no se ha validado clínicamente. El rendimiento en datos OOD es inferior al rendimiento en datos en dominio (80.87% vs. 89.49% DSC). La eficiencia de datos es alta pero no elimina la necesidad de datos representativos. No se proporcionan métricas de latencia en hardware específico ni requisitos de VRAM, lo que dificulta la planificación de despliegue. El tamaño del repositorio (79.4 GB) implica una infraestructura de almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/DanRuguo/W-PVLMedSeg
- Conferencia AAAI: https://aaai.org/
- PyTorch: https://pytorch.org/
- Licencia Apache 2.0: https://huggingface.co/DanRuguo/W-PVLMedSeg/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/DanRuguo/W-PVLMedSeg/blob/main/THIRD_PARTY_LICENSES.md
