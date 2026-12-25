# 7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev

## Resumen

`7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev` no es un modelo completo, sino un repositorio derivado que conserva el sidecar `dspark_exl3.bin` (2,39 GiB) de los expertos enrutados del drafter DSpark de `Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark`, cuantizados en EXL3 a 1,50 bpw. El autor (7catdev) lo publica como complemento opcional para el motor BasaltTP, una bifurcación de `jesdga95/basalt` orientada a decodificación especulativa y tensor parallel.

El repack híbrido principal (`EXL3-1.55bpw-Hybrid.basalt`) fue retirado por el propio autor debido a la degradación de calidad de sus matrices de expertos a 1,0 bpw; las instrucciones de la model card redirigen a `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt` (STQ-1.750bpw o superior, sin matrices por debajo de 1,625 bpw) para los pesos del modelo. El interés actual de este repo es, por tanto, el sidecar EXL3 del drafter, que ahorra aproximadamente 1,1 GiB de VRAM en la GPU 0 con `BASALT_DSPARK_EXL3_KEEP=32` y acelera la fase de drafting.

El modelo base subyacente es DeepSeek-V4.1-Flash-1214, de DeepSeek, distribuido bajo licencia MIT en todas las piezas de la cadena de derivación. El repo ocupa 289,1 GB y acumula 18.797 descargas, aunque solo 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de DeepSeek-V4.1-Flash-1214; el sidecar contiene expertos enrutados del drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 1,50 bpw (expertos enrutados del drafter DSpark); el repack híbrido retirado usaba 1,55 bpw con matrices de expertos a 1,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `dspark_exl3.bin` (formato propietario `DSPXEXL3` v1, sidecar); el repo pesa 289,1 GB en total |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es la capa de derivación: el sidecar `dspark_exl3.bin` (2.565.157.120 bytes) empaqueta en formato `DSPXEXL3` v1 los expertos enrutados del drafter DSpark de `Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark`, originalmente a 1,50 bpw adaptativos, y se carga de forma opcional mediante la variable de entorno `BASALT_DSPARK_EXL3_KEEP=32`.

La innovación técnica relevante es el uso de decodificación especulativa con un drafter cuantizado en EXL3 y un motor (BasaltTP v0.1.0-deepseek41-tp2) que soporta tensor parallel en dos GPU. El autor advierte explícitamente que las matrices de expertos por debajo de 1,625 bpw degradan la calidad, motivo por el que retiró el repack híbrido de 1,55 bpw. No hay datos sobre el número de tokens de entrenamiento ni sobre técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la información disponible.
- Decodificación especulativa: el sidecar acelera la fase de drafting del motor BasaltTP.
- Ahorro de memoria: reduce aproximadamente 1,1 GiB de VRAM en la GPU 0 con `BASALT_DSPARK_EXL3_KEEP=32`.
- Tensor parallel: el motor BasaltTP soporta ejecución en TP=2.
- Tool calling, agentes, multilingüismo, visión o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Aceleración de inferencia con decodificación especulativa: cargar `dspark_exl3.bin` junto al modelo base en BasaltTP para reducir la latencia por token en generación autoregresiva, aprovechando que el drafter cuantizado a 1,50 bpw ocupa solo 2,39 GiB.
- Despliegue en configuraciones con VRAM ajustada: usar el sidecar para liberar ~1,1 GiB en la GPU 0, lo que permite ajustar el presupuesto de memoria en setups de dos GPU con tensor parallel.
- Reproducción de builds: el script `dspark_exl3_sidecar.py` permite reconstruir el binario desde los pesos del drafter original, útil para auditar o regenerar el artefacto en pipelines internos.
- Evaluación de cuantizaciones EXL3: comparar la calidad y velocidad de drafting entre el drafter a 1,50 bpw y alternativas STQ de mayor precisión (1,750 bpw o superior) para decidir el punto de equilibrio.
- Integración en motores basados en Basalt: servir el modelo con BasaltTP en lugar de vLLM o llama.cpp cuando se necesita soporte nativo de tensor parallel y del formato `DSPXEXL3`.
- Investigación sobre cuantización extrema de drafters: estudiar el impacto de bpw bajos en la tasa de aceptación de la decodificación especulativa, con la advertencia del autor de no bajar de 1,625 bpw en matrices de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del sidecar: 2,39 GiB (2.565.157.120 bytes) para `dspark_exl3.bin`; ahorra ~1,1 GiB en la GPU 0 con `BASALT_DSPARK_EXL3_KEEP=32`.
- VRAM total: no disponible; el repo completo pesa 289,1 GB, por lo que el modelo base requiere un setup multi-GPU.
- GPU recomendadas: no disponible; el motor BasaltTP está etiquetado para tensor parallel en dos GPU (`tp2`), y el modelo base de referencia se denomina "One-DGX-Spark", lo que sugiere hardware de clase DGX.
- GPU de consumo: no disponible; el tamaño del repo (289,1 GB) descarta su ejecución en una única GPU de consumo.
- Opciones de despliegue: BasaltTP (`7catdev/BasaltTP`, release v0.1.0-deepseek41-tp2) sobre `jesdga95/basalt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor afirma que el sidecar acelera el drafting, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Rol | Cuantizacion | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| `7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev` | Sidecar EXL3 del drafter DSpark | EXL3 1,50 bpw | 2,39 GiB (sidecar); repo 289,1 GB | MIT | Activo (repack híbrido retirado) |
| `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt` | Pesos completos recomendados por el autor | STQ 1,750 bpw o superior | no disponible | MIT | Recomendado |
| `Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark` | Modelo base con drafter DSpark a 1,50 bpw | 1,50 bpw adaptativo | no disponible | MIT | Origen del sidecar |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo base original | no disponible | no disponible | MIT | Original |

## Limitaciones y advertencias

- El repack híbrido principal fue retirado por degradación de calidad: las matrices de expertos a 1,0 bpw no son utilizables en producción.
- El autor desaconseja explícitamente cualquier matriz por debajo de 1,625 bpw; usar STQ-1.750bpw o superior para los pesos completos.
- Este repositorio no contiene un modelo ejecutable por sí solo: es un sidecar más un script de construcción; requiere el modelo base y el motor BasaltTP.
- La cuantización EXL3 a 1,50 bpw del drafter puede afectar la tasa de aceptación de la decodificación especulativa; no hay datos publicados de calidad.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia MIT es permisiva para uso comercial, pero se aplica a cada componente de la cadena; conviene verificar las licencias de los repos base y del motor.
- El pipeline no está definido y la librería `basalt` es específica del ecosistema del autor, lo que limita la portabilidad a herramientas estándar.
- Solo 1 like frente a 18.797 descargas: señal de adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/7catdev/DeepSeek-V4.1-Flash-1214-EXL3-1.55bpw-Hybrid-Basalt-7catdev
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos STQ recomendados: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Origen del drafter DSpark: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Motor BasaltTP: https://github.com/7catdev/BasaltTP/releases/tag/v0.1.0-deepseek41-tp2
- Motor Basalt original: https://github.com/jesdga95/basalt
