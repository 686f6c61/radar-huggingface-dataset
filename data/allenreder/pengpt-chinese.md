# AllenReder/PenGPT-Chinese

## Resumen

PenGPT-Chinese es una familia de tres modelos transformer pequenos (0,83M, 1,9M y 5,2M de parametros) especializados en la generacion de escritura manual china en linea (online handwriting). El modelo, desarrollado por AllenReder, extiende el proyecto PenGPT de David Ha (greydanus), que originalmente escribia caracteres latinos prediciendo tokens de trazo de boligrafo. PenGPT-Chinese adapta ese enfoque a los caracteres chinos: se le indica que caracter debe escribir mediante los trazos estandar de ese caracter, de modo que puede escribir tambien caracteres que nunca vio durante el entrenamiento.

La relevancia del modelo es doble. Por un lado, es un ejemplo de generacion de secuencias de trazos (stroke tokens) en lugar de pixeles, lo que permite producir escritura vectorial con orden de trazos realista. Por otro lado, demuestra que un modelo de apenas 5,2M de parametros puede alcanzar puntuaciones de Content de 98,8 (frente a 94,4 de la escritura humana real segun la metrica SDT) en el conjunto de escritores de ICDAR 2013, con inferencia viable en CPU.

El modelo esta pensado exclusivamente para investigacion: los pesos derivan de CASIA-OLHWDB, un corpus con licencia research-only, por lo que no se permite su uso comercial. El repositorio de Hugging Face no contiene los pesos (tamano 0,0 GB); estos se distribuyen a traves de la release de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo sobre tokens de trazo (pen-stroke tokens), tres tamanos: 4 capas/ancho 96, 6/128 y 8/192 |
| Parametros totales | 0,83M / 1,9M / 5,2M segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt` en precision original) |
| Idiomas soportados | chino (zh) |
| Licencia | research-only (sin uso comercial); codigo Apache-2.0; trazos estandar bajo Arphic Public License |
| Formato de pesos | PyTorch pickle (`.pt`); datos de trazos en `.parquet` |

## Arquitectura y entrenamiento

PenGPT-Chinese es un transformer decoder de tipo GPT que modela la escritura como una secuencia de tokens de trazo (puntos y eventos de pluma) en lugar de pixeles. La condicion de entrada son los trazos estandar del caracter objetivo, extraidos de Make Me a Hanzi (6.864 caracteres en `glyph_kai.hand.parquet`), lo que permite la generalizacion a caracteres no vistos en entrenamiento. Las tres variantes comparten diseno y solo difieren en profundidad y anchura: 4 capas y ancho 96 (0,83M), 6 y 128 (1,9M), 8 y 192 (5,2M).

El entrenamiento se realizo durante 60.000 pasos sobre CASIA-OLHWDB1.0-1.2, usando 973 de sus 1.020 escritores y reservando 500 caracteres como conjunto held-out. No se menciona RLHF ni DPO; el objetivo es modelado autoregresivo de la secuencia de trazos. La evaluacion se hizo con los evaluadores publicados de SDT sobre los 60 escritores de ICDAR 2013 (ninguno en entrenamiento), con 3 caracteres de referencia por escritor y decodificacion greedy. En Apple Silicon se puede ejecutar en GPU via MLX, con una aceleracion de 1,6 a 2 veces respecto a CPU.

## Capacidades

- Generacion de escritura manual china en linea: produce secuencias de trazos con orden y direccion realistas, no imagenes raster.
- Generalizacion a caracteres no vistos: escribe caracteres fuera del conjunto de entrenamiento a partir de sus trazos estandar.
- Imitacion de estilo: puede condicionarse con caracteres de referencia de un escritor concreto (la model card advierte que la imitacion de mano es debil).
- Multiples tamanos para distintos compromisos velocidad/calidad.
- Inferencia en CPU (4 hilos) y en GPU Apple via MLX.
- No soporta tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al chino.

## Casos de uso

- Investigacion en sintesis de escritura: generar corpus sinteticos de escritura china para aumentar datos de entrenamiento de reconocedores (online y offline).
- Aumento de datos para OCR/HTR: producir muestras con distintos escritores sinteticos para mejorar la robustez de modelos de reconocimiento de escritura.
- Docencia y aprendizaje de orden de trazos: visualizar la secuencia correcta de trazos de un caracter a partir de sus trazos estandar.
- Pruebas de sistemas de evaluacion de escritura: generar muestras controladas para validar metricas como Content o DTW.
- Demos interactivas ligeras: al caber en CPU y en GPU de Apple, permite desplegar demos de escritura sin infraestructura GPU dedicada.
- Estudio de modelos generativos de secuencias: caso de referencia de un transformer diminuto (0,83M-5,2M) para experimentos de modelado autoregresivo de trazos.
- Generacion de caligrafia personalizada (uso no comercial): condicionar con caracteres de referencia de un escritor para explorar imitacion de estilo, con las limitaciones indicadas.

## Benchmarks y rendimiento

Resultados sobre los 60 escritores de ICDAR 2013 (ninguno en entrenamiento), 3 caracteres de referencia por escritor, decodificacion greedy, evaluadores de SDT. La escritura humana real obtiene 94,4 en Content.

| Modelo | Parametros | Capas, ancho | Content | Content (held-out) | DTW | Escritura (4 hilos CPU) |
|---|---|---|---|---|---|---|
| pengpt-chinese-5.2M.pt | 5,2M | 8, 192 | 98,8 | 98,2 | 0,880 | 2,6 caracteres/s |
| pengpt-chinese-1.9M.pt | 1,9M | 6, 128 | 98,8 | 97,4 | 0,889 | 3,5 caracteres/s |
| pengpt-chinese-0.83M.pt | 0,83M | 4, 96 | 97,6 | 96,9 | 0,915 | 6,8 caracteres/s |

La comparacion con SDT e InkFormer, asi como los detalles de medicion, estan en el repositorio de GitHub; la model card no incluye sus cifras numericas en esta pagina.

## Requisitos de hardware

- VRAM: practicamente despreciable; los modelos de 0,83M a 5,2M de parametros caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; en Apple Silicon se recomienda ejecucion via MLX (1,6-2x mas rapido que CPU).
- CPU: suficiente; el modelo de 5,2M genera 2,6 caracteres/s con 4 hilos, el de 0,83M hasta 6,8 caracteres/s.
- Despliegue: el codigo del repositorio de GitHub (scripts `write.py`), con dependencias en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato de pesos).
- Latencia/throughput: segun la tabla anterior, en el orden de 0,15-0,38 s por caracter en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PenGPT-Chinese | 0,83M-5,2M | Escritura china online | no disponible | Content 97,6-98,8; DTW 0,880-0,915 | research-only | Pesos en release de GitHub |
| PenGPT (original) | no disponible en la informacion | Escritura latina online | no disponible | no disponible | no disponible | GitHub (greydanus/pengpt) |
| SDT | no disponible en la informacion | Escritura online (referencia) | no disponible | Comparacion cualitativa en el repo | no disponible | no disponible |
| InkFormer | no disponible en la informacion | Escritura online (referencia) | no disponible | Comparacion cualitativa en el repo | no disponible | no disponible |

No se dispone de cifras numericas de SDT ni InkFormer en la informacion proporcionada; la comparacion detallada esta en el repositorio.

## Limitaciones y advertencias

- Licencia research-only: los pesos derivan de CASIA-OLHWDB y no permiten uso comercial.
- Los trazos estandar provienen de Make Me a Hanzi y estan bajo Arphic Public License, con obligaciones de atribucion.
- La imitacion de estilo de un escritor concreto es debil segun la propia model card.
- El muestreo (sampling) produce resultados menos legibles que la decodificacion greedy.
- Cobertura limitada a 6.864 caracteres (los presentes en `glyph_kai.hand.parquet`).
- Solo chino; sin capacidades multilingues, de codigo, matematicas o vision.
- Los checkpoints son pickles de PyTorch: deben cargarse solo desde fuentes de confianza.
- El repositorio de Hugging Face no contiene los pesos (0,0 GB); hay que obtenerlos de la release de GitHub.
- Riesgo de alucinacion en el sentido de trazos mal formados o ilegibles, especialmente con temperaturas altas.
- Sin datos publicados sobre sesgos demograficos o de estilo mas alla de la composicion de CASIA-OLHWDB.

## Enlaces

- Hugging Face: https://huggingface.co/AllenReder/PenGPT-Chinese
- Repositorio GitHub: https://github.com/AllenReder/PenGPT-Chinese
- Licencia (referencia en el repo): https://github.com/AllenReder/PenGPT-Chinese#license
- Resultados y comparacion: https://github.com/AllenReder/PenGPT-Chinese#results
- PenGPT original: https://github.com/greydanus/pengpt
- Make Me a Hanzi: https://github.com/skishore/makemeahanzi
- Paper CASIA-OLHWDB: C.-L. Liu, F. Yin, D.-H. Wang, Q.-F. Wang, "CASIA online and offline Chinese handwriting databases", ICDAR 2011, pp. 37-41 (no se proporciona URL directa).
