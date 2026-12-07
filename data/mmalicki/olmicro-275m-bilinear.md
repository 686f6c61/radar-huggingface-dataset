# mmalicki/olmicro-275m-bilinear

## Resumen

OLMicro 275M bilinear es un modelo de lenguaje experimental de 275 millones de parámetros derivado de Ai2 OLMicro (etapa 2, paso 37000), publicado por el usuario mmalicki en Hugging Face. No se trata de un modelo listo para producción, sino de un piloto de investigación que compara tres variantes de entrenamiento sobre el mismo conjunto de datos Dolmino muestreado: una de control con SwiGLU, una de "cold turkey identity" y una con annealing de beta en Swish normalizado durante los primeros 50 millones de tokens seguido de identidad.

Cada brazo del experimento consume 100 millones de tokens de entrada, y la revisión disponible (`bilinear-50m`) corresponde a 50.003.968 tokens procesados. El objetivo declarado es estudiar la recuperación bilineal en la arquitectura, un tema de interés para quienes investigan variantes de activación y eficiencia en transformers pequeños.

El modelo es relevante por su carácter abierto y reproducible (licencia Apache 2.0, scripts en `experiment/`), pero su estado es claramente preliminar: el entrenamiento está en curso, no hay benchmarks publicados, no se declaran idiomas soportados y el pipeline no está definido. Debe evaluarse como material de investigación, no como base para aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Ai2 OLMicro (variante bilinear experimental) |
| Parametros totales | 275M (según nombre del modelo; no confirmado en model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/olmicro-275m-base` en su etapa 2, paso 37000, y se entrena sobre datos Dolmino muestreados de forma idéntica en tres brazos experimentales. El brazo de control emplea SwiGLU; el segundo brazo aplica "cold turkey identity" (eliminación directa de la no linealidad); el tercero usa annealing de beta en Swish normalizado durante los primeros 50 millones de tokens y después identidad. Cada brazo consume 100 millones de tokens de entrada, lo que sitúa el experimento en el régimen de ajuste corto más que de preentrenamiento completo.

La innovación técnica declarada es la "recuperación bilineal": se estudia si una formulación bilineal de la activación permite recuperar capacidades tras sustituir la no linealidad por identidad. No se especifica la composición exacta del dataset Dolmino, el número total de tokens de preentrenamiento del modelo base ni si hubo fases de RLHF o DPO. El código y las métricas están en el directorio `experiment/` del repositorio, y no se publican texto crudo ni estado del optimizador.

## Capacidades

- Generación de texto autoregresiva básica, heredada del modelo base OLMicro 275M.
- Razonamiento y matemáticas: no documentados; sin benchmarks publicados.
- Generación de código: no documentada.
- Tool calling / function calling: no soportado de forma documentada.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas; los idiomas soportados figuran como "no disponible".
- Capacidades especiales (modo thinking, visión, audio): ninguna documentada.
- Carga con código personalizado: requiere `trust_remote_code=True` para instanciar el modelo.

## Casos de uso

- Investigación sobre funciones de activación: el modelo sirve para reproducir y comparar los tres brazos (SwiGLU, identidad, Swish con annealing de beta) y analizar la recuperación de capacidades tras eliminar la no linealidad.
- Estudio de dinámica de entrenamiento en modelos pequeños: con 100M tokens por brazo y checkpoints intermedios (revisión `bilinear-50m`), permite trazar curvas de pérdida y métricas por paso.
- Reproducibilidad de experimentos académicos: los scripts en `experiment/` y la licencia Apache 2.0 facilitan replicar el piloto en entornos de laboratorio con recursos limitados.
- Docencia y formación: un modelo de 275M parámetros cabe en una GPU de consumo y permite ilustrar conceptos de arquitectura transformer y variantes de activación en cursos prácticos.
- Pruebas de infraestructura de inferencia: útil para validar pipelines con `trust_remote_code=True`, carga de revisiones específicas y despliegue en entornos de desarrollo antes de escalar a modelos mayores.
- Baseline para experimentos de fine-tuning: al ser pequeño y abierto, puede servir como punto de partida controlado en estudios comparativos de ajuste fino, siempre que se validen sus capacidades reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el entrenamiento está en curso y remite a `experiment/` para métricas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en precisión nativa (tamaño del repo); en fp16 alrededor de 0,6 GB para los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: carga con `transformers` y `trust_remote_code=True`; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 275M, se espera latencia baja en GPU única, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| mmalicki/olmicro-275m-bilinear | 275M | no disponible | Apache 2.0 | Experimental, entrenamiento en curso |
| allenai/olmicro-275m-base | 275M | no disponible | No disponible en esta ficha | Modelo base de Ai2, publicado |
| Modelos tipo SmolLM-135M / 360M | 135M / 360M | hasta 2K–8K según versión | Apache 2.0 | Estables, con benchmarks publicados |

La comparación con alternativas de la misma categoría (modelos pequeños de 100M–400M parámetros) es limitada porque este piloto no publica benchmarks ni contexto. Frente a modelos como SmolLM, carece de evaluación estandarizada y de soporte de despliegue amplio, por lo que no es un sustituto directo en producción.

## Limitaciones y advertencias

- Modelo experimental con entrenamiento en curso: los pesos publicados corresponden a una revisión parcial (50M tokens) y pueden no representar el resultado final del experimento.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en generación, razonamiento, código o matemáticas.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni un rendimiento aceptable en castellano.
- Riesgo elevado de alucinación y salidas incoherentes, propio de un modelo de 275M sin ajuste instructivo documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar los scripts antes de cargarlo en entornos sensibles.
- No se publican datos de sesgos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental desaconseja cualquier despliegue en producción sin validación previa.
- Sin pesos GGUF ni integración documentada en vLLM, TGI u Ollama; el despliegue eficiente requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-bilinear
- Revisión bilinear-50m: https://huggingface.co/mmalicki/olmicro-275m-bilinear/tree/bilinear-50m
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
