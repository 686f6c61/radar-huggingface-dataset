# HorizonRobotics/HWM-0-RoboTwin

## Resumen
HWM-0-RoboTwin es un checkpoint de política robótica (vision-language-action, VLA) publicado por Horizon Robotics dentro de su familia de world models HWM-0. El modelo controla un robot bimanual AgileX ALOHA en el entorno de simulación RoboTwin 2.0, tomando como entrada la instrucción de la tarea, las vistas de cámara de cabeza y muñeca y el estado del robot, y produciendo como salida la secuencia de movimiento de los brazos y la apertura de las pinzas.

El sistema combina un codificador de visión y lenguaje que interpreta instrucciones e imágenes con un modelo de predicción de vídeo cuyas características alimentan un cabezal de acciones. El entrenamiento integra vídeo humano, demostraciones reales de robot e interacciones simuladas. El checkpoint ocupa 17,3 GB y contiene 5.034.884.640 parámetros.

Su relevancia actual radica en que forma parte de una línea de investigación que unifica modelado del mundo y aprendizaje robótico, se publica bajo licencia Apache 2.0 y se acompaña de un informe técnico (arXiv:2612.24933). No obstante, se trata de un snapshot con formato heredado y escasa difusión (80 descargas), orientado a evaluación en RoboTwin más que a despliegue directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con modelo de predicción de vídeo y cabezal de acciones (familia HWM, librería hwm/diffusers) |
| Parametros totales | 5.034.884.640 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones en lenguaje natural) |
| Licencia | Apache 2.0 (pesos); el URDF del robot y los assets de RoboTwin tienen términos propios |
| Formato de pesos | safetensors (bundle con config.json, text_encoder/, vae/ y robot/aloha.urdf) |

## Arquitectura y entrenamiento
El modelo sigue un diseño de tres bloques: un codificador de visión y lenguaje congelado que procesa la instrucción y las vistas de cámara (cabeza y muñeca), un autoencoder de vídeo (incluido en `vae/`) y un modelo de predicción de vídeo del que se extraen características que alimentan un modelo de acciones. Este último genera secuencias de movimiento articular y apertura de pinzas para el robot ALOHA. La configuración de condicionamiento por tarea y las estadísticas de normalización conjunta se almacenan en `config.json`.

El entrenamiento combina tres fuentes: vídeo humano, demostraciones de robot e interacciones simuladas, lo que enlaza con la tesis del informe técnico de escalar el aprendizaje robótico mediante un modelado unificado del mundo. El bundle incorpora además el codificador congelado en `text_encoder/` y la descripción del robot en `robot/aloha.urdf` para su ejecución en RoboTwin 2.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Control robótico bimanual (movimiento de brazos y apertura de pinzas) para el robot AgileX ALOHA.
- Condicionamiento por instrucción en lenguaje natural y por vistas de cámara (cabeza y muñeca).
- Integración de estado del robot como entrada adicional.
- Predicción de vídeo como parte del pipeline, orientada a modelado del mundo.
- Evaluación en 50 tareas de RoboTwin 2.0 en entornos limpios y aleatorizados.
- Adaptación a RoboTwin 2.0 vía guía de XPolicyLab para control conjunto.
- No disponible: soporte de tool calling, agentes, capacidades multilingües explícitas o modos de razonamiento.

## Casos de uso
- Investigación en aprendizaje robótico simulado: usar el checkpoint como referencia para reproducir experimentos de RoboTwin 2.0 en las 50 tareas disponibles, comparando entornos limpios y aleatorizados.
- Benchmarking de políticas VLA: evaluar el modelo frente a otras políticas en el mismo entorno para medir tasa de éxito en manipulación bimanual.
- Estudio de modelado del mundo aplicado a robótica: analizar cómo las características del modelo de predicción de vídeo alimentan el cabezal de acciones.
- Prototipado en XPolicyLab: ejecutar el control conjunto del robot ALOHA siguiendo la guía del repositorio, útil para experimentos de laboratorio antes de pasar a hardware real.
- Docencia y demos de robótica: entorno de simulación con instrucciones en lenguaje natural y vistas de cámara para ilustrar pipelines VLA.
- Investigación en transferencia desde vídeo humano: reutilizar el checkpoint como base para estudiar aprendizaje a partir de vídeo humano y demostraciones de robot.
- Integración en pipelines internos de evaluación: verificar el bundle con el CLI de Hugging Face y `SHA256SUMS` antes de cargarlo en el evaluador unificado de HWM mediante un re-export compatible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 5.034.884.640 parámetros, una estimación en fp16 rondaría los 10 GB solo para pesos, más los componentes congelados (text_encoder y vae) y las activaciones, lo que sitúa el requisito cómodo por encima de 24 GB en precisiones altas.
- GPU recomendadas: no disponible en la información; por tamaño, encajan GPUs de datacenter como A100 o H100 y, con cuantización, GPUs de consumo de gama alta.
- ¿Cabe en consumer GPU?: no disponible; en fp16 probablemente no en GPUs de 16 GB, salvo reducción de precisión.
- Opciones de despliegue: carga mediante la librería `hwm` y el evaluador unificado de HWM (requiere re-export con `--model /path/to/export`), además de la guía de XPolicyLab; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No dispongo de datos de los modelos comparables en la información proporcionada; el propio checkpoint se evalúa en RoboTwin 2.0, pero no se ofrecen cifras de terceros.

| Modelo | Parametros | Contexto | Rendimiento (RoboTwin 2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-RoboTwin | 5.034.884.640 | no disponible | no disponible | Apache 2.0 (pesos) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint específico de un robot (AgileX ALOHA) y del entorno RoboTwin 2.0; no es generalista fuera de ese dominio.
- Snapshot con formato anterior a `model_index.json`, incompatible con `HWM0Pipeline.from_pretrained`; requiere un loader adecuado o un re-export compatible.
- Licencia Apache 2.0 solo sobre los pesos; el URDF del robot (`robot/aloha.urdf`) y los assets de RoboTwin tienen términos propios y deben revisarse antes de redistribuir.
- Al redistribuir pesos o derivados hay que incluir la licencia, marcar archivos modificados y conservar avisos de copyright (incluido `NOTICE.md`).
- Riesgo de alucinación no evaluado en la información disponible; en robótica esto se traduce en acciones incorrectas o inseguras en hardware real.
- No se documentan sesgos, cobertura idiomática ni límites de contexto.
- Adopción muy baja (80 descargas, 0 likes) y fecha de creación reciente (diciembre de 2026): falta de comunidad y de validación independiente.
- Uso comercial: permitido por Apache 2.0 sobre los pesos, pero sujeto a las restricciones de los assets de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin
- Informe técnico: https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- RoboTwin 2.0: https://github.com/RoboTwin-Platform/RoboTwin
- Guía XPolicyLab para control conjunto en RoboTwin: https://github.com/Antu3heng/XPolicyLab/tree/05176a54c2b9118090f78fb466a1f22e18a12fb6/policy/HWM0#robotwin-joint-control
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
