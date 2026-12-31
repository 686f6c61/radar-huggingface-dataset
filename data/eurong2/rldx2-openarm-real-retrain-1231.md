# Eurong2/rldx2-openarm-real-retrain-1231

## Resumen
RLDX-2 VWAM OpenArm (retrained on real rollouts and their simulated twins) es un conjunto de doce checkpoints de politica robotica publicados por Eurong2 el 31 de diciembre de 2026. El modelo parte del checkpoint base entrenado solo en simulacion (60k pasos) y se reentrena con una mezcla de 50 % simulacion, 25 % rollouts reales (42 intentos fallidos del 15 de diciembre de 2026) y 25 % gemelos simulados de 34 de esos rollouts, donde un gemelo es el mismo movimiento del robot reproducido en una copia simulada de la escena.

La entrada combina RGB y render del robot, y las acciones leen unicamente el flujo de render. Los doce modelos resultan de cruzar tres metodos de entrenamiento (IDM 8:2, rgb dropout y all-token LoRA) con adaptacion de dominio activada o desactivada y con dos tipos de gemelo (phys y track). El repositorio ocupa 286,1 GB e incluye pesos completos en formato PyTorch distributed checkpoint, configuraciones de entrenamiento y un indice de episodios con normalizacion articular. Es relevante como material de evaluacion para transferencia sim-a-real en robotica manipulativa, aunque el propio autor advierte de que ninguno de los doce modelos se ha ejecutado todavia sobre el robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan un DiT de acciones, tokens de backbone con LoRA y latentes rgb; no se detalla la arquitectura completa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch distributed checkpoint) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (carpetas por checkpoint con config de entrenamiento; sin estado de optimizador) |

## Arquitectura y entrenamiento
El modelo es una politica visuomotora (VWAM) para el robot OpenArm. La entrada es RGB junto con el render del robot, y el modulo de acciones consume exclusivamente el flujo de render. Sobre el backbone se aplican adaptadores LoRA de rango 32 y un DiT de acciones. El autor describe tres recetas: IDM 8:2, donde los rollouts y gemelos son un 80 % de dinamica inversa (todo el video como ground truth y accion supervisada) y un 20 % de prediccion de video, con LoRA r32 en la atencion del backbone y lr 5e-5; rgb dropout, con ground truth de render y como maximo uno de los dos latentes rgb futuros dados, LoRA r32 en los tokens rgb y el DiT de acciones, lr 1e-4; y all-token LoRA, con muestras de politica directas y LoRA r32 en todos los tokens del backbone y el DiT de acciones, lr 1e-4.

Los gemelos simulados se generan de dos formas: `phys`, donde la fisica de contacto mueve el objeto, y `track`, donde la pose del objeto se fija en cada fotograma a partir del video real. La adaptacion de dominio (`da`) usa un clasificador real-o-simulado sobre los tokens de render con gradient reversal de fuerza 0,1; en la variante `noda` el mismo clasificador solo observa y no afecta al modelo. De los doce checkpoints, cuatro usan IDM 8:2 durante 10.000 pasos y ocho usan rgb dropout o all-token LoRA durante 1.000 pasos, siempre con batch 32.

## Capacidades
- Generacion de acciones motoras para el robot OpenArm a partir de observaciones visuales (RGB y render del robot).
- Prediccion de video como tarea auxiliar en la receta IDM 8:2 (20 % de la mezcla de entrenamiento).
- Aprendizaje por imitacion a partir de rollouts reales y sus gemelos simulados.
- Adaptacion de dominio sim-a-real mediante clasificador adversarial sobre tokens de render.
- No se documentan capacidades de lenguaje, razonamiento simbolico, tool calling, agentes, vision general, audio ni modo de pensamiento.

## Casos de uso
- Evaluacion de transferencia sim-a-real en manipulacion: los doce checkpoints permiten comparar de forma controlada el efecto de `phys` frente a `track`, de `da` frente a `noda` y de las tres recetas de entrenamiento sobre el mismo punto de partida, antes de llevar ninguno al robot fisico.
- Seleccion de checkpoint para despliegue en banco de pruebas: el indice `openarm_index/` con la normalizacion articular permite reproducir la carga de datos y validar cual de los doce modelos generaliza mejor con los 42 rollouts reales fallidos como referencia.
- Investigacion en dinamica inversa visual: la receta IDM 8:2 puede reutilizarse como modelo de dinamica inversa para etiquetar automaticamente video de robot sin acciones registradas.
- Generacion de gemelos simulados: el flujo de reescribir un rollout real en un gemelo `track` o `phys` sirve para aumentar datasets de robotica con datos sinteticos alineados en el tiempo.
- Diagnostico de robustez ante perdida de observacion: las variantes rgb dropout estan disenadas para entradas en las que falta al menos uno de los latentes rgb futuros, utiles en escenarios con vision intermitente.
- Base para ajuste fino en tareas especificas del OpenArm: al distribuir pesos completos y configuraciones, el repositorio actua como punto de partida para reentrenar con nuevas tareas o nuevos rollouts reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que ninguno de los doce modelos se ha ejecutado todavia sobre el robot real.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio suma 286,1 GB para doce checkpoints con pesos completos, lo que implica del orden de decenas de GB por checkpoint, pero no se publica el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). Los pesos estan en formato PyTorch distributed checkpoint, orientados a carga con PyTorch, y se descargan con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 VWAM OpenArm (real retrain 1231) | no disponible | no disponible | sin benchmarks; no probado en robot | no disponible | Hugging Face, 286,1 GB |
| RLDX-2 VWAM OpenArm (retrain previo) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Eurong2/rldx2-openarm-real-retrain) |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de alternativas equivalentes documentadas en la informacion proporcionada; la unica comparacion posible es con las versiones anteriores del mismo autor.

## Limitaciones y advertencias
- Ninguno de los doce modelos se ha ejecutado sobre el robot fisico; no hay evidencia de exito en hardware real.
- Los datos reales provienen de solo 42 intentos fallidos de una unica fecha (15 de diciembre de 2026), una base muy reducida y sesgada hacia el fallo.
- Licencia no disponible: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- No se publican parametros, arquitectura completa, precision de pesos ni requisitos de inferencia, lo que dificulta el dimensionamiento.
- El volumen del repositorio (286,1 GB) complica la descarga y el almacenamiento en entornos de investigacion modestos.
- La adaptacion de dominio y los gemelos solo se han validado dentro del propio proceso de entrenamiento; no hay metricas externas de generalizacion.
- Riesgo de sobreajuste a la escena simulada y al robot concreto OpenArm; no se documenta transferencia a otras configuraciones.
- No hay modelo card sobre sesgos, seguridad ni comportamiento en condiciones fuera de distribucion.

## Enlaces
- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-real-retrain-1231
- Retrain previo: https://huggingface.co/Eurong2/rldx2-openarm-real-retrain
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
