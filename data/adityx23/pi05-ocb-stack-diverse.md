# adityx23/pi05-ocb-stack-diverse

## Resumen

pi0.5 OCBench stack diverse es un ajuste fino del modelo fundacional de robotica pi0.5 (pi05_base) desarrollado por Physical Intelligence y publicado por el usuario adityx23. El modelo resuelve una tarea concreta de manipulacion robotica: apilar cubos de colores en el entorno de simulacion OCBench, tarea `block-double-task2`, siguiendo instrucciones en lenguaje natural del tipo "stack the {top} cube on top of the {bottom} cube". Se trata de un modelo vision-lenguaje-accion (VLA) que combina observaciones visuales (camara frontal y de muneca a 128x128) con estado continuo del robot para generar secuencias de acciones.

El ajuste se realizo sobre 1000 demostraciones diversas del dataset ocb-stack-diverse-1k, con un horizonte de accion de 30 pasos y entrenamiento con RTC (real-time chunking) en tiempo de entrenamiento. El repositorio incluye ademas actores de refuerzo por steering de difusion (DSRL) entrenados sobre la politica congelada del paso 14999, que elevan la tasa de exito de evaluacion del 50,2% al 65,3%. Es relevante porque muestra un flujo completo de ajuste fino y refinamiento por RL sobre un modelo VLA abierto, con checkpoints intermedios y estadisticas de normalizacion incluidas.

El modelo esta implementado en JAX sobre el stack openpi (lair-openpi) y se distribuye bajo licencia Gemma. El repositorio ocupa 37,4 GB y contiene pesos EMA en formato de parametros JAX (no safetensors ni GGUF). No se han publicado resultados de benchmarks estandar de razonamiento o codigo, ya que el modelo esta especializado exclusivamente en control robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) pi0.5, implementacion openpi en JAX, con flujo de difusion para generacion de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos JAX en precision de entrenamiento) |
| Idiomas soportados | no disponible (instrucciones en ingles en la tarea de entrenamiento) |
| Licencia | Gemma |
| Formato de pesos | Parametros JAX (carpetas `<step>/params` con pesos EMA y `<step>/assets` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte de pi05_base, un VLA que procesa imagenes de camara frontal y de muneca a 128x128 junto con estado continuo del robot y una instruccion textual, y genera chunks de acciones de horizonte 30. El ajuste fino es completo (no LoRA) sobre el dataset de 1000 demostraciones diversas, con entrenamiento RTC y retardo muestreado uniformemente entre 0 y 15 pasos. El entrenamiento se ejecuto en una sola GPU H200 con batch de 64 durante 15000 pasos, optimizador AdamW con pico de learning rate 5e-5 y decaimiento coseno hasta 5e-6, recorte de gradiente de 1.0 y EMA de 0.999. Se publican checkpoints en los pasos 5000, 10000 y 14999, con pesos EMA y estadisticas de normalizacion, pero sin estado del optimizador.

Sobre la politica congelada del paso 14999 se entreno un refinamiento por RL denominado DSRL (diffusion-steering RL): un actor gaussiano de pequeno tamano que actua sobre el ruido inicial del flujo de difusion (30 x 7) y esta regularizado por KL hacia una normal estandar. La variante dsrl_v2 se entreno durante 60 iteraciones y alcanzo un 65,3% de exito en evaluacion de 816 episodios, frente al 50,2% de la politica base. Las variantes dsrl_v3 usan 150 iteraciones con beta_kl de 0,05 y dos semillas. Los artefactos se guardan como pickles con claves iter, actor y critic.

## Capacidades

- Manipulacion robotica: apilamiento de cubos de colores con reglas de apilamiento en la tarea OCBench block-double-task2.
- Seguimiento de instrucciones en lenguaje natural para seleccionar cubo superior e inferior ("stack the {top} cube on top of the {bottom} cube").
- Percepcion visual multimodal: procesa simultaneamente camara frontal y de muneca a resolucion 128x128.
- Generacion de trayectorias de accion continuas con horizonte de 30 pasos.
- Estado continuo del robot como entrada, no solo vision e instruccion.
- Refinamiento por RL: los actores DSRL permiten mejorar la politica base mediante steering del ruido de difusion.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, codigo ni matematicas; el modelo esta especializado en control motor.

## Casos de uso

- Investigacion en manipulacion robotica: reproducir el ajuste fino de pi0.5 sobre OCBench para estudiar el efecto del numero de pasos de entrenamiento en la tasa de exito (32,1% en el paso 5000, 48,4% en el 10000 y 51,8% en el 14999).
- Apilamiento de objetos con reglas: usar el modelo como politica de referencia en tareas de stacking con restricciones de orden y color, evaluando generalizacion a combinaciones no vistas.
- Estudio de RL sobre politicas VLA: emplear los actores DSRL incluidos para comparar el refinamiento por steering de difusion frente a la politica base (65,3% frente a 50,2%).
- Benchmark de simulacion: servir como baseline en OCBench block-double-task2 para comparar nuevos metodos de ajuste fino o de RL.
- Desarrollo de pipelines openpi en JAX: integrar los checkpoints y estadisticas de normalizacion en flujos de evaluacion robotica con el stack lair-openpi.
- Analisis de robustez temporal: evaluar los checkpoints intermedios para estudiar sobreajuste o degradacion con el numero de pasos en tareas de manipulacion.
- Reproduccion de experimentos: reentrenar con el dataset ocb-stack-diverse-1k y comparar con los resultados publicados en la model card.

## Benchmarks y rendimiento

Los unicos datos disponibles son las tasas de exito en evaluacion sobre la tarea de apilamiento de colores (816 episodios, limite de 2500 pasos):

| Configuracion | Episodios | Tasa de exito |
|---|---|---|
| Checkpoint paso 5000 | 816 | 32,1% |
| Checkpoint paso 10000 | 816 | 48,4% |
| Checkpoint paso 14999 (EMA) | 816 | 51,8% |
| Politica base para DSRL (paso 14999) | 816 | 50,2% |
| DSRL v2 (60 iteraciones) | 816 | 65,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo esta especializado en control robotico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 37,4 GB y contiene varios checkpoints, por lo que un unico checkpoint sera sustancialmente menor, pero no se especifica su tamano exacto.
- GPU de entrenamiento documentada: una NVIDIA H200 para el ajuste fino completo con batch 64.
- GPU recomendadas para inferencia: no disponible; por el tamano del repo y el stack JAX, se requiere una GPU de datacenter con memoria suficiente para cargar un checkpoint completo.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta cuantizacion ni versiones GGUF, por lo que no se puede garantizar su ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: stack openpi / lair-openpi en JAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5 OCBench stack diverse (este modelo) | no disponible | no disponible | Apilamiento de cubos en OCBench | Gemma | Hugging Face |
| pi05_base (Physical Intelligence) | no disponible | no disponible | VLA fundacional general | no disponible | Hugging Face |
| Otros ajustes de openpi | no disponible | no disponible | Manipulacion diversa | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo se ha ajustado para la tarea OCBench block-double-task2 con cinco colores de cubo; no se espera transferencia directa a otras tareas sin nuevo ajuste.
- Tasa de exito limitada: incluso el mejor checkpoint alcanza un 51,8% de exito, y el refinamiento DSRL llega al 65,3%, lo que implica una tasa de fallo significativa en produccion.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni cuantizadas, lo que dificulta el despliegue en hardware de consumo.
- Formato propietario del stack: los pesos estan en formato de parametros JAX de openpi, no en safetensors estandar, lo que limita la interoperabilidad con herramientas convencionales.
- Idiomas: no se documentan idiomas soportados; las instrucciones de entrenamiento estan en ingles.
- Riesgo de sobreajuste al simulador: el entrenamiento y la evaluacion se realizan en OCBench, por lo que el rendimiento en robot real no esta validado.
- Licencia Gemma: impone condiciones de uso que deben revisarse antes de un uso comercial.
- Sin estado del optimizador: los checkpoints no incluyen el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el punto publicado.
- Sin datos de sesgos ni de alucinacion: no se documentan evaluaciones de sesgo, y el riesgo de alucinacion en el sentido de instrucciones mal interpretadas no se ha cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityx23/pi05-ocb-stack-diverse
- Dataset de entrenamiento: https://huggingface.co/datasets/adityx23/ocb-stack-diverse-1k
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
