# Amazon-FAR/Ora-DFlash2-FP8

## Resumen

Ora-DFlash2-FP8 es la versión cuantizada en FP8 (E4M3) del drafter DFlash2 de Ora, un modelo de 9B parámetros desarrollado por Amazon-FAR que razona en palabras y controla dos brazos robóticos a 30 Hz. El drafter propone bloques de tokens que la política de Ora verifica posteriormente para producir las acciones del robot, funcionando como componente de decodificación especulativa dentro del sistema Ora.

Se trata de una cuantización selectiva de proyecciones (atención y MLP) del modelo base Ora-DFlash2-BF16, con una escala por fila de salida. La versión FP8 está pensada para GPUs y runtimes que aceleran nativamente esta precisión, como H100 o H200. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 5,0 GB.

La relevancia de esta ficha radica en que documenta un componente especializado de un sistema robótico de vanguardia, aunque la información pública disponible es limitada: no se han publicado aún el paper, el código de entrenamiento ni la infraestructura de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | No disponible (el modelo base se describe como 9B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3), una escala por fila de salida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa: propone bloques de tokens que la política de Ora verifica y convierte en acciones para dos brazos robóticos a 30 Hz. Los tags del repositorio lo sitúan en la familia Qwen3 y lo relacionan con el modelo base Ora-DFlash2-BF16 mediante cuantización. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es su papel dentro del sistema Ora: un modelo de 9B que razona en palabras y controla hardware robótico en tiempo real, donde el drafter acelera la generación de tokens que la política principal debe verificar. La cuantización FP8 se aplica a proyecciones seleccionadas de atención y MLP del modelo BF16.

## Capacidades

- Generación de texto como drafter de decodificación especulativa (propuesta de bloques de tokens).
- Razonamiento en palabras integrado en el sistema Ora.
- Control de dos brazos robóticos a 30 Hz mediante la política verificadora de Ora.
- Integración en pipelines de inferencia acelerada con FP8 en GPUs compatibles (H100, H200).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Control robótico en tiempo real: el drafter propone bloques de tokens que la política de Ora verifica para emitir acciones a 30 Hz sobre dos brazos, reduciendo la latencia de generación en entornos de manipulación.
- Decodificación especulativa en robótica: al actuar como drafter, acelera la inferencia del modelo principal de 9B en tareas donde el tiempo de respuesta es crítico.
- Despliegue en GPUs con aceleración FP8 nativa: en H100 o H200, la cuantización FP8 permite aprovechar los núcleos tensor de 8 bits para maximizar el throughput del drafter.
- Investigación en sistemas de razonamiento y acción: sirve como componente reproducible (Apache 2.0) para estudiar la interacción entre razonamiento en lenguaje y control motor.
- Integración en pipelines de robótica industrial: al ser un componente cuantizado y ligero (5,0 GB de repo), puede incorporarse en estaciones de control con GPUs de centro de datos.
- Evaluación de técnicas de cuantización FP8 en drafters: permite comparar el rendimiento del drafter FP8 frente a la versión BF16 en tareas de verificación y generación de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 5,0 GB en FP8. No se infiere VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: H100 o H200, según la model card, por ser las que aceleran nativamente FP8.
- Cabe en GPU consumer: no disponible (no se confirma compatibilidad con GPUs de consumo).
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible; el sistema Ora opera a 30 Hz en el control de los brazos, pero no se detallan métricas del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-DFlash2-FP8 | No disponible (base 9B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Ora-DFlash2-BF16 | No disponible (base 9B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de drafter robótico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La información pública es escasa: no hay paper, código de entrenamiento ni infraestructura de RL publicados ("coming soon").
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización FP8 puede degradar la precisión frente a la versión BF16; la model card recomienda usarla solo cuando la GPU y el runtime aceleran FP8 nativamente.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del sistema Ora completo y de los componentes asociados.
- Al ser un drafter, su salida depende de la verificación de la política de Ora; no está pensado para uso autónomo como modelo de propósito general.
- No se confirma compatibilidad con runtimes de inferencia estándar ni con GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-DFlash2-FP8
- Modelo base (BF16): https://huggingface.co/Amazon-FAR/Ora-DFlash2-BF16
- Sitio del proyecto: https://ora-omni.github.io
- GitHub README: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
