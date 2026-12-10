# aegean-ai/minivla-clawgrab-ppo-60it-epochs1

## Resumen

MiniVLA es un modelo de visión-lenguaje-acción (VLA) de pequeno tamano desarrollado por aegean-ai. Esta variante concreta, `minivla-clawgrab-ppo-60it-epochs1`, es el resultado de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica previamente entrenada por imitacion (behavioral cloning), con el objetivo de optimizar una recompensa dispersa de tipo "delivery" en el entorno `clawgrab`. El modelo parte de la politica de behavioral cloning y aplica una epoca por batch durante 60 iteraciones de PPO.

Con solo 915.853 parametros totales (menos de un millon), se trata de un modelo extremadamente compacto, disenado para tareas de control robotico o agentes embodied en entornos simulados concretos, no para generacion de texto general. Su relevancia radica en ser un ejemplo de pipeline de RL (PPO) aplicado a un VLA minimo, reproducible y con licencia Apache 2.0, lo que facilita experimentacion educativa y de investigacion en aprendizaje por refuerzo para robotica.

No se dispone de informacion publica sobre arquitectura detallada, datos de entrenamiento ni benchmarks en la model card, que es minima (solo indica la licencia, la procedencia desde behavioral cloning y un historial de 7 valores de metrica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, vision-lenguaje-accion; detalles no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo es un VLA (vision-lenguaje-accion) afinado mediante PPO contra una recompensa dispersa de "delivery", en la variante "una epoca por batch", partiendo de la politica de behavioral cloning. No se especifican detalles de la arquitectura interna (tipo de encoder visual, backbone de lenguaje, cabeza de accion), ni el numero de tokens de entrenamiento, ni la composicion del dataset. El proceso de entrenamiento combina una fase de imitacion (behavioral cloning) con una fase de refuerzo (PPO) de 60 iteraciones, con una epoca por batch.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento. El unico dato cuantitativo de entrenamiento es el historial de 7 valores de metrica de recompensa, cuyo contenido no se detalla en la informacion disponible.

## Capacidades

- Control embodied / robotico en el entorno `clawgrab`: el modelo mapea observaciones (presumiblemente visuales y de instruccion) a acciones, segun su naturaleza VLA.
- Aprendizaje por refuerzo: politica optimizada con PPO frente a una recompensa dispersa de entrega ("delivery").
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision general, tool calling, agentes multi-paso ni multilingue.
- No se documenta soporte de function calling ni de modos de pensamiento (etiquetas think).

## Casos de uso

- Investigacion en RL para robotica: usar el modelo como politica de referencia para estudiar el efecto de PPO sobre behavioral cloning en tareas de entrega simuladas, gracias a su tamano minimo y licencia permisiva.
- Reproduccion de experimentos: al ser un checkpoint concreto (60 iteraciones, una epoca por batch), sirve para replicar curvas de recompensa y comparar variantes de entrenamiento.
- Educacion en VLA: modelo de menos de un millon de parametros adecuado para demostrar el pipeline completo (BC + PPO) en cursos o tutoriales sin requerir hardware potente.
- Baseline para entornos `clawgrab`: punto de partida para comparar nuevas politicas o recompensas en el mismo entorno simulado.
- Prototipado rapido de agentes embodied: permite iterar sobre observaciones y acciones en simulacion antes de escalar a modelos mayores.
- Pruebas de integracion de safetensors: util para validar pipelines de carga y evaluacion de checkpoints pequenos en infraestructura de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un historial de 7 valores de recompensa sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el modelo tiene 915.853 parametros (en fp32, aproximadamente 3,7 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia, por el tamano minimo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (poco probable por ser un VLA de control, no un LLM de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (VLA de menos de un millon de parametros entrenados con PPO en el entorno `clawgrab`).

## Limitaciones y advertencias

- Model card minima: no se documentan arquitectura, datos, idiomas ni evaluacion, lo que impide validar su comportamiento fuera del entorno de entrenamiento.
- Especificidad de dominio: entrenado para la tarea `clawgrab` con recompensa de delivery; no es un modelo de proposito general ni de generacion de texto.
- Riesgo de sobreajuste al entorno simulado: al ser un modelo tan pequeno y entrenado con una recompensa concreta, su generalizacion a otros entornos es muy limitada.
- Sin datos de sesgos ni de alucinacion: no disponibles; al no ser un modelo de lenguaje, el riesgo de alucinacion textual no aplica directamente, pero la politica puede fallar en estados no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Ausencia de benchmarks: no hay evidencia publica de rendimiento que respalde su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-epochs1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
