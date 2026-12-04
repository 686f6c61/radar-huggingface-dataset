# moonbox-dev/pi-H3-MLX

## Resumen

pi-H3-MLX es una conversión a formato MLX del adaptador `pi_h3_1_5_4step_dwd_adapter` del modelo Lakonik/pi-H3, un adaptador de generación de vídeo con audio destilado de MiniMax-H3. Lo publica moonbox-dev (Moonbox) en diciembre de 2026 y su función es ofrecer builds cuantizados en 8, 6 y 4 bits listos para ejecutarse con el framework MLX de Apple, orientado a equipos con silicio de Apple (M-series). No se ha reentrenado ni ajustado nada: es una conversión de pesos.

El modelo subyacente emplea una destilación few-step (4 pasos) basada en π-Flow v2 y DWD sobre MiniMax-H3, lo que reduce el número de pasos de muestreo necesarios para generar vídeo con pista de audio. Según la model card, el adaptador no requiere decodificador VAE, lo que simplifica el pipeline de inferencia. El repositorio ocupa 4,8 GB e incluye las tres variantes cuantizadas.

Es relevante para desarrolladores que quieran probar generación image-text-to-video con audio en hardware Apple sin depender de GPUs NVIDIA, a costa de una licencia comunitaria específica (minimax-h3-community-license-agreement) que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de difusión few-step (π-Flow v2 + DWD) sobre MiniMax-H3; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine de 8 bits (grupo 64, 2,07 GB), 6 bits (grupo 64, 1,60 GB) y 4 bits (grupo 64, 1,14 GB) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un adaptador de destilación para generación de vídeo con audio. La model card indica que se trata de una destilación few-step de 4 pasos mediante π-Flow v2 y DWD sobre MiniMax-H3, con la particularidad de que no necesita decodificador VAE. El adaptador se aplica sobre el modelo base Lakonik/pi-H3 (revisión `dc5e89e06d898f014f705e6b1108fa5b25f3b396`).

La conversión publicada por Moonbox no implicó reentrenamiento ni fine-tuning: únicamente se transformaron los pesos a cuantización affine MLX con tamaño de grupo 64 en tres precisiones. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen y texto (pipeline `image-text-to-video`).
- Generación de vídeo con pista de audio integrada, según la descripción del adaptador.
- Muestreo few-step: 4 pasos de difusión gracias a la destilación π-Flow v2 + DWD.
- Inferencia sin decodificador VAE, lo que simplifica el grafo de ejecución.
- Ejecución nativa en MLX sobre silicio de Apple.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio de entrada: no disponible (la salida incluye audio, pero no se documentan entradas de audio).

## Casos de uso

- Prototipado de vídeo generativo en Mac: usar la build de 4 bits (1,14 GB) para iterar rápidamente en un Mac con chip M-series y validar prompts image-text-to-video sin GPU dedicada.
- Generación de clips cortos con audio para redes sociales: el modo few-step de 4 pasos reduce el coste de muestreo, adecuado para producir borradores de vídeo con sonido en local.
- Pruebas de concepto en estudios pequeños sin infraestructura NVIDIA: MLX permite ejecutar el adaptador en hardware Apple ya disponible en el equipo.
- Evaluación comparativa de cuantizaciones: comparar las builds de 8, 6 y 4 bits para medir la pérdida de calidad frente al ahorro de memoria en un mismo pipeline.
- Integración en aplicaciones macOS de creación de contenido: al ser MLX y safetensors, se puede empaquetar en apps nativas que generen vídeo con audio bajo demanda.
- Investigación sobre destilación few-step: usar el adaptador como referencia para estudiar el efecto de π-Flow v2 y DWD en la calidad de vídeo generado con pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: las builds ocupan 2,07 GB (8 bits), 1,60 GB (6 bits) y 1,14 GB (4 bits) en disco; la memoria unificada necesaria en tiempo de ejecución no está documentada.
- GPU recomendadas: hardware Apple con silicio M-series (requisito implícito de MLX); no se documentan GPU NVIDIA compatibles con esta build.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; el tamaño de pesos es reducido, aunque el modelo base y el pipeline completo pueden requerir más memoria.
- Opciones de despliegue: MLX (librería indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonbox-dev/pi-H3-MLX | no disponible | no disponible | MLX safetensors (8/6/4 bits) | minimax-h3-community-license-agreement | Hugging Face |
| Lakonik/pi-H3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (modelo origen) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: hereda todas las limitaciones del adaptador original Lakonik/pi-H3.
- La licencia minimax-h3-community-license-agreement es de tipo comunitario y puede imponer restricciones al uso comercial; es obligatorio revisar LICENSE.md antes de desplegar.
- Solo funciona con MLX, por lo que queda ligado al ecosistema Apple y no es portable directamente a CUDA.
- La cuantización a 4 y 6 bits puede degradar la calidad del vídeo y del audio generados frente a la precisión original; no se publican métricas que lo cuantifiquen.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este adaptador.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.
- No se documentan requisitos de memoria en ejecución ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/pi-H3-MLX
- Modelo base: https://huggingface.co/Lakonik/pi-H3
- Licencia: LICENSE.md en el repositorio de Hugging Face
