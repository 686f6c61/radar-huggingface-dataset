# goodfellovv/so101-diamond-3

## Resumen

SO-101 Diamond es una política robótica de tipo vision-language-action (VLA) obtenida por ajuste fino del modelo base `lerobot/smolvla_base` sobre la tarea de manipulación "DiamondSim" con el brazo SO-101. El autor, identificado en Hugging Face como `goodfellovv`, publica el modelo junto con un informe de evaluación muy detallado que documenta el fracaso del sistema en la tarea objetivo: 0 de 120 ensayos de test completaron la tarea de ensamblaje de cuatro cubos en un cuadrado 2x2 formando un rombo. El modelo tiene 450 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El interés de esta ficha no reside en el rendimiento del modelo, sino en su valor como caso documentado de ajuste fino de SmolVLA en robótica de manipulación, con protocolo de evaluación reproducible (seeds, tiempos, frecuencia de control, ventana de acción, RTC) y comparación contra un experto humano/scripted que sí resuelve la tarea. Es un ejemplo útil para investigadores que quieran entender los modos de fallo típicos de políticas VLA pequeñas en tareas de ensamblaje con precisión posicional.

La relevancia actual es metodológica: el repositorio incluye vídeos, `test.json` con resultados por seed, mapeo de cámaras y procesadores de normalización, lo que permite reproducir y auditar el experimento. La model card está redactada en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), ajuste fino de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de acción, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA, una política VLA que combina un codificador visual y un modelo de lenguaje pequeño con un cabezal de acciones, entrenada para predecir comandos de articulaciones a partir de observaciones visuales y de la instrucción en lenguaje natural. La configuración documentada usa dos cámaras RGB con frames de 512x512, predicción de 24 comandos por inferencia con actualización cada 8 pasos de control, una única acción aplicada por paso sobre seis posiciones articulares en radianes, y una frecuencia de control de 30 Hz. Se emplea RTC (real-time chunking) con hasta 8 comandos restantes del pronóstico anterior.

El entrenamiento se realizó sobre la tarea "DiamondSim": colocar cuatro cubos en un cuadrado 2x2 de modo que los triángulos amarillos de la cara superior formen un rombo. No se especifican en la información disponible el número de tokens, la composición del dataset de demostraciones ni si hubo RLHF o DPO. La evaluación se realizó con dos tipos de inicio (`continuous` y `grid`), 60 episodios por tipo, timeout de 180 segundos por episodio, y una escena fija SO-101 con la comprobación `DiamondSim.succeeded`.

## Capacidades

- Generación de comandos de articulaciones (6 dimensiones en radianes) a partir de observaciones visuales de dos cámaras RGB.
- Ejecución de políticas de manipulación robótica en el entorno SO-101 simulado en MuJoCo.
- Predicción de chunks de acción (24 comandos) con actualización cada 8 pasos y soporte de RTC.
- Condicionamiento por instrucción en lenguaje natural (la tarea se describe como "Arrange the four cubes into a 2-by-2 square so the yellow triangles on top form a diamond").
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en políticas VLA: reproducir el experimento completo con seeds, vídeos y `test.json` para estudiar modos de fallo en ensamblaje de precisión.
- Análisis de límites de SmolVLA: usar el modelo como baseline negativo documentado (0/120) frente al que comparar variantes de ajuste fino.
- Estudio de robustez ante inicializaciones: comparar los regímenes `continuous` y `grid` con 60 episodios cada uno y sus intervalos de Wilson.
- Evaluación de infraestructura de simulación: validar pipelines de MuJoCo, SO-101 y `DiamondSim.succeeded` con un modelo cuyo comportamiento está registrado.
- Docencia en robótica de manipulación: ilustrar la brecha entre éxito experto (tarea resuelta en el paso 1864, 62,1 s) y éxito de política aprendida.
- Auditoría de reproducibilidad: verificar mapeo de cámaras, procesadores de normalización y comandos de reproducción publicados junto a los pesos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Ensayos de test completados (tarea objetivo) | 0/120 (0,00 %) |
| Intervalo de Wilson al 95 % (test) | 0,00–3,10 % |
| Inicio `continuous` | 0/60 (0,00 %, IC 95 % 0,00–6,02 %) |
| Inicio `grid` | 0/60 (0,00 %, IC 95 % 0,00–6,02 %) |
| Validación: ensayos completados | 0/24 |
| Validación: apilamientos estables | 5/24 episodios |
| Máximo de cubos apilados simultáneamente | 2 |
| Éxito experto (referencia) | paso 1864, 62,1 s (seed 430139) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16 unos 0,9 GB, más memoria para activaciones y buffers de imagen 512x512.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente para inferencia en fp16, aunque no está verificado en la información disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, pero no confirmado por el autor.
- Opciones de despliegue: librería `lerobot`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA).
- Latencia y throughput: control a 30 Hz, timeout de 180 s por episodio; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-diamond-3 | 450 M | Ensamblaje DiamondSim (SO-101) | 0/120 test | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | Política VLA base | no disponible | no disponible | Hugging Face |
| Experto SO-101 (scripted/humano) | no aplica | Ensamblaje DiamondSim | éxito en paso 1864 (62,1 s) | no aplica | Referencia interna del repo |

No se dispone de datos de otros modelos comparables en la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo no completa la tarea objetivo en ningún ensayo de test (0/120) ni de validación (0/24); no debe usarse en producción para ensamblaje.
- Solo se obtuvieron apilamientos estables en 5 de 24 episodios de validación, con un máximo de 2 cubos apilados.
- El alcance está restringido a la escena SO-101 y a la tarea DiamondSim; no hay evidencia de generalización a otras tareas u objetos.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de comandos de acción incorrectos o inseguros en entornos reales.
- Sesgos conocidos: no documentados; la evaluación se limita a seeds y configuraciones concretas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el rendimiento documentado desaconseja cualquier despliegue real.
- La model card está en ruso y no incluye detalles de dataset, número de tokens ni proceso de entrenamiento.
- El repositorio pesa 1,9 GB y depende de la librería `lerobot` y de MuJoCo para reproducir la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/goodfellovv/so101-diamond-3
- Repositorio GitHub con código y comandos de reproducción: https://github.com/goodfellovv/so101-diamond-3/tree/149d5ade868db129a9050f743bcbf992d1c8103b
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Vídeo de episodio con timeout: `videos/smolvla-timeout.mp4` (en el repositorio)
- Vídeo de ensamblaje experto: `videos/expert-success.mp4` (en el repositorio)
- Resultados por seed: `test.json` (en el repositorio)
