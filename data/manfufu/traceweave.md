# Manfufu/TraceWeave

## Resumen

TraceWeave es un modelo de difusión de 16,8 millones de parámetros implementado en PyTorch que genera trayectorias de ratón en 2D entre un punto de inicio y un punto final dados. Lo desarrolla Manfufu como una reproducción independiente del método DMTG (DMTG: A Human-Like Mouse Trajectory Generation Bot Based on Entropy-Controlled Diffusion Networks, arXiv:2410.18233), cuyos autores originales son Jiahua Liu, Zeyuan Cui, Wenhan Ge y Pengxiang Zhan. No se trata del checkpoint de los autores del paper, sino de pesos entrenados de nuevo a partir de una reconstrucción de la arquitectura y la receta de entrenamiento.

El modelo resuelve un problema muy concreto: sintetizar movimientos de ratón con geometría plausible, controlando el número de puntos (32-256), la complejidad geométrica de la ruta (ratio 1-64) y la semilla aleatoria. La salida es un array de coordenadas de tamaño N x 2, con los extremos impuestos exactamente mediante proyección. Esto lo hace útil para pruebas de interfaz, generación de datos sintéticos de interacción y estudios de biometría conductual.

Es relevante ahora porque la generación realista de trayectorias de ratón tiene aplicaciones directas en detección de bots, aumento de datos para modelos de comportamiento y simulación de usuarios en entornos de test. La arquitectura es una U-Net residual 1D con muestreo DDIM, y el checkpoint seleccionado corresponde a la actualización 119.954 del entrenamiento. El modelo no predice marcas de tiempo, clics ni estados de teclado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net residual 1D con difusión (DDIM para muestreo) |
| Parámetros totales | 16.799.170 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; genera secuencias de 32-256 puntos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés, en documentación y metadatos) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El backbone es una U-Net residual 1D con 16.799.170 parámetros y niveles de canal 64, 128, 256 y 512, con dos bloques residuales por nivel. El modelo se entrena como un modelo de difusión y se muestrea con DDIM, condicionado por los puntos de inicio y fin, el número de puntos y el ratio de complejidad geométrica solicitado. La complejidad se define como la longitud total de la polilínea dividida por la distancia en línea recta entre extremos.

Los pesos son una reproducción independiente y no el checkpoint de los autores del paper original. La receta exacta de entrenamiento y el checkpoint de referencia no estaban disponibles en los materiales usados para esta reproducción, por lo que las decisiones de implementación están documentadas por el autor. El checkpoint publicado corresponde al estado EMA en la actualización 119.954. El repositorio incluye una evaluación independiente sobre 2.000 muestras y una comparación cualitativa sobre 64 muestras retenidas.

## Capacidades

- Generación de trayectorias de ratón 2D entre un punto de inicio y un punto final, con los extremos impuestos exactamente por proyección.
- Control del número de puntos generados en el rango 32-256.
- Control de la complejidad geométrica de la ruta mediante un ratio de 1-64 (longitud de polilínea dividida por distancia en línea recta).
- Control de la semilla aleatoria para reproducibilidad acotada al entorno software/dispositivo.
- Salida en orden de índice de evento como array N x 2 de coordenadas en coma flotante.
- Metadatos de salida con ratio solicitado, ratio real alcanzado, error y detalles de muestreo.
- Ejecución en CPU y uso automático de CUDA cuando está disponible.
- No predice marcas de tiempo, estados de clic, tecleo, scroll, pausas ni jitter de reposo.
- No incluye codificador de capturas ni de vídeo; no es una política de streaming.
- No soporta puntos de inicio y fin idénticos (la normalización depende de la distancia entre extremos).

## Casos de uso

- Generación de datos sintéticos de interacción: el modelo produce trayectorias con geometría plausible entre dos puntos, útil para aumentar datasets de comportamiento de usuario en estudios de detección de bots o análisis de biometría conductual.
- Pruebas de interfaz y QA: se pueden generar movimientos de ratón realistas para automatizar pruebas end-to-end de aplicaciones web o de escritorio que reaccionan a la trayectoria del puntero, controlando el número de puntos y la complejidad de la ruta.
- Simulación de usuarios en entornos de test: con el control de ratio (1-64) se pueden generar rutas casi rectas o muy indirectas para cubrir distintos escenarios de navegación en pruebas de usabilidad sintéticas.
- Generación de movimientos cortos: el ejemplo del repositorio con extremos a tres píxeles de distancia demuestra que el modelo genera trayectorias de pocos píxeles, útil para probar interacciones de precisión (arrastrar y soltar, selección fina).
- Reproducción e investigación en difusión: al ser una U-Net 1D de 16,8 M de parámetros con DDIM, sirve como banco de pruebas ligero para experimentos de difusión condicionada por extremos y por atributos geométricos.
- Evaluación de modelos de detección de bots: las trayectorias generadas pueden usarse como clase positiva en el entrenamiento y validación de clasificadores que distinguen movimiento humano de sintético, comparando con las 2.000 muestras de la evaluación independiente.
- Integración en pipelines de automatización: la API de Python (`TrajectoryGenerator.from_pretrained`) y la CLI (`generate.py`) permiten incorporar la generación de trayectorias a scripts de automatización que necesiten movimientos con parámetros controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor declara una entrada para TraceWeave con la lista de resultados vacía. El repositorio incluye una evaluación independiente sobre 2.000 muestras y métricas de una instantánea visual de 64 muestras (`evaluation/visual_sample_metrics.json`), pero no se proporcionan cifras agregadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 16,8 M de parámetros en precisión completa el modelo ocupa aproximadamente 67 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en sistemas integrados.
- Opciones de despliegue: PyTorch nativo mediante el paquete de inferencia incluido (`inference.TrajectoryGenerator`) o la CLI `generate.py`; no es compatible con `transformers.AutoModel` ni con los pipelines genéricos de texto/imagen de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El repositorio menciona que funciona en CPU y usa CUDA automáticamente, y sugiere `torch.set_num_threads(4)` como ajuste opcional de rendimiento en CPU, pero no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TraceWeave | 16,8 M | Secuencias de 32-256 puntos 2D | Generación de trayectorias de ratón | no disponible | Hugging Face (Manfufu/TraceWeave) |
| DMTG (método original, arXiv:2410.18233) | no disponible | no disponible | Generación de trayectorias de ratón | no disponible | Paper; checkpoint original no disponible en los materiales de esta reproducción |
| Alternativas de generación de trayectorias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría. El método original DMTG es la referencia directa, pero su checkpoint y receta exacta no estaban disponibles para esta reproducción.

## Limitaciones y advertencias

- No es el checkpoint de los autores del paper original: son pesos entrenados de nuevo a partir de una reconstrucción, por lo que los resultados pueden diferir del método publicado.
- No predice marcas de tiempo, estados de clic, tecleo, scroll, pausas ni jitter de reposo; solo genera coordenadas en orden de índice de evento.
- No incluye codificador de capturas ni de vídeo, y no es una política de streaming; el condicionamiento por vídeo se menciona como extensión futura, no presente en estos pesos.
- No soporta puntos de inicio y fin idénticos, porque la normalización depende de la distancia entre extremos.
- Las coordenadas no se recortan a un rectángulo de pantalla, por lo que pueden salir fuera de los límites de una pantalla concreta.
- El ajuste de complejidad es aproximado: el ratio solicitado no se cumple exactamente y los metadatos reportan el ratio real alcanzado junto con el error.
- La reproducibilidad está acotada al entorno software/dispositivo: una misma semilla en CPU y en CUDA no garantiza coordenadas idénticas.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Riesgo de sesgo: al entrenarse sobre trayectorias humanas, puede reproducir patrones de movimiento de la población de entrenamiento y no generalizar a estilos de interacción atípicos.
- No se han publicado cifras agregadas de benchmarks en la información disponible, por lo que la evaluación cuantitativa queda pendiente de las métricas del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manfufu/TraceWeave
- Paper original (abstract y PDF): https://arxiv.org/abs/2410.18233
- Versión HTML del paper usada para la reproducción: https://arxiv.org/html/2410.18233v1
- DOI del paper: https://doi.org/10.48550/arXiv.2410.18233
- Perfil del autor: https://huggingface.co/Manfufu
