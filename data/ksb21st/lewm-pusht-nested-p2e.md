# ksb21st/lewm-pusht-nested-p2e

## Resumen

`ksb21st/lewm-pusht-nested-p2e` es un conjunto de checkpoints de investigación publicados por el usuario ksb21st que implementa una versión propia de un modelo del mundo (world model) anidado o "nested" para la tarea PushT, junto con ensambles de Plan2Explore (P2E) para medir incertidumbre. No es un modelo de lenguaje: es un modelo latente de dinámica que predice la evolución de representaciones del entorno a partir de acciones, pensado para planificación en espacio latente. Se construye sobre el modelo base `quentinll/lewm-pusht` (LeWM) y reutiliza su codificador de imágenes congelado, tomando su característica CLS de 192 dimensiones como entrada.

La aportación técnica es un experimento offline que comprueba si la discrepancia entre miembros de un ensamble P2E puede servir para elegir automáticamente el tamaño del latente empleado en la planificación (48, 72, 96, 120, 144, 168 o 192 dimensiones). La idea se inspira en los Matryoshka World Models, pero el autor aclara explícitamente que se trata de una versión propia y pequeña, no de los pesos de los autores originales. El resultado principal es negativo: la discrepancia P2E no supera a un simple contador de pasos a igual cómputo.

El repositorio ocupa 0,5 GB, no tiene descargas ni likes en el momento de la consulta, y su relevancia es estrictamente de investigación: documenta un resultado reproducible sobre selección adaptativa de capacidad latente en modelos del mundo para control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente tipo JEPA con proyector compartido y un módulo de dinámica por tamaño de latente (48, 72, 96, 120, 144, 168, 192); ensambles P2E de 5 MLP por configuración |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (rollout sobre 5 bloques de 5 acciones de 2 dimensiones) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pt` en precisión de entrenamiento) |
| Idiomas soportados | No aplica (modelo de dinámica latente, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`nested_s{0,1,2}.pt`, `p2e_s{0,1,2}.pt`) más `action_stats.json` |

## Arquitectura y entrenamiento

El modelo anidado comparte un proyector inicializado a partir de LeWM y mantiene un módulo de dinámica independiente para cada tamaño de latente (48, 72, 96, 120, 144, 168 y 192). La entrada es la característica CLS de 192 dimensiones del codificador congelado de `quentinll/lewm-pusht`; el modelo no incluye ese codificador. Cada módulo de dinámica hace rollout de estados latentes condicionados por acciones z-normalizadas de 2 dimensiones, agrupadas en 5 bloques de 5 acciones. Los ensambles P2E constan de 5 MLP por combinación de tamaño de latente (48, 96, 120) y anchura (128, 400), indexados por la tupla `(latent size, width)`.

El entrenamiento usa los datos expertos de PushT de LeWM (18.685 episodios), con una partición 90/10 de entrenamiento y validación. El modelo anidado se entrenó 30.000 pasos con batch de 1024, optimizando la media de las pérdidas de predicción por tamaño más 0,1 de SIGReg. Los ensambles se entrenaron 20.000 pasos con batch de 1024 por miembro sobre el latente anidado congelado. No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de dinámica y no de lenguaje.

## Capacidades

- Predicción de dinámica latente: dado un estado codificado y una secuencia de acciones, genera la trayectoria de estados latentes durante 5 bloques de 5 acciones.
- Codificación en múltiples granularidades: el mismo proyector alimenta módulos de dinámica con latentes de 48 a 192 dimensiones, lo que permite comparar capacidad y coste de planificación.
- Estimación de incertidumbre por ensamble: los ensambles P2E calculan la discrepancia entre 5 MLP sobre los estados y acciones, pensada como señal para seleccionar el tamaño de latente.
- Planificación en espacio latente: los checkpoints están orientados a evaluar políticas de planificación en PushT, no a generar texto ni código.
- No soporta tool calling, function calling, agentes conversacionales, visión general ni capacidades multilingües; el único dominio cubierto es la tarea PushT.

## Casos de uso

- Evaluación de selección adaptativa de capacidad latente: usar los checkpoints para reproducir el experimento de elegir entre latentes de 120 y 192 dimensiones con discrepancia P2E frente a un contador de pasos, y verificar el resultado negativo reportado (+0,002 de acuerdo elite, IC del 95 % incluyendo 0 en todas las semillas).
- Investigación en modelos del mundo tipo JEPA: servir como referencia pequeña y reproducible para estudiar cómo la dimensión del latente afecta al éxito de planificación en PushT (30 % con 48 dimensiones frente a 92 % con 192 a 25 pasos de distancia del objetivo).
- Línea base para métodos de incertidumbre en planificación: comparar la discrepancia de ensambles P2E con otras señales (contadores de pasos, varianza predictiva, ensembles de dinámica) en el mismo entorno y con el mismo presupuesto de cómputo.
- Estudio de arquitecturas anidadas o Matryoshka: reutilizar el esquema de proyector compartido con módulos de dinámica por tamaño para probar variantes propias sin entrenar desde cero el codificador.
- Reproducción de experimentos de LeWM: al partir de `quentinll/lewm-pusht` y de su codificador congelado, los checkpoints permiten comparar directamente con los resultados oficiales de LeWM (80 % a 25 pasos y 42 % a 50 pasos).
- Docencia y prototipado en aprendizaje por refuerzo basado en modelos: el código y los pesos permiten montar un pipeline mínimo de codificación, rollout latente y planificación en una GPU de consumo, dado el tamaño reducido del repositorio (0,5 GB).

## Benchmarks y rendimiento

Éxito en PushT con un tamaño de latente fijo (50 episodios retenidos por 3 semillas; LeWM oficial: 50 episodios, una ejecución):

| Modelo | Objetivo a 25 pasos | Objetivo a 50 pasos |
|---|---|---|
| Tamaño 48 | 30 % | 8 % |
| Tamaño 120 | 91 % | 33 % |
| Tamaño 192 | 92 % | 38 % |
| LeWM oficial | 80 % | 42 % |

Resultado del experimento de selección adaptativa: la discrepancia P2E no superó a un contador de pasos para elegir entre tamaños 120 y 192 a igual cómputo, con +0,002 de acuerdo elite y un intervalo de confianza del 95 % que incluye 0 en todas las semillas. Esa métrica mide el acuerdo con los planes seleccionados por el modelo completo, no la tasa de éxito; el éxito con tamaño adaptativo no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,5 GB, por lo que los checkpoints individuales son pequeños y caben holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el ejemplo de la model card carga los pesos con `map_location="cpu"`, lo que indica que la inferencia puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM o menos, aunque el dato exacto no está publicado.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub.hf_hub_download` desde un checkout del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de latente | Contexto / horizonte | Rendimiento PushT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ksb21st/lewm-pusht-nested-p2e` | World model JEPA anidado + ensambles P2E | 48 a 192 | 5 bloques de 5 acciones | 91-92 % a 25 pasos; 33-38 % a 50 pasos (tamaños 120 y 192) | No disponible | Hugging Face, 0 descargas |
| `quentinll/lewm-pusht` (LeWM) | World model JEPA base | No disponible | No disponible | 80 % a 25 pasos; 42 % a 50 pasos | No disponible | Hugging Face |
| Matryoshka World Models (autores originales) | World model anidado | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Una sola tarea: los checkpoints solo cubren PushT y no se han evaluado en otros entornos.
- El codificador de imágenes no está incluido y procede de `quentinll/lewm-pusht`; los autores de LeWM lo entrenaron y puede haber visto los episodios que aquí se usan como retenidos, lo que introduce riesgo de fuga de datos en la evaluación.
- La selección adaptativa de tamaño con discrepancia P2E no mejora a un contador de pasos a igual cómputo; el resultado es negativo y el éxito bajo tamaño adaptativo no se midió.
- La métrica reportada para el experimento adaptativo es acuerdo con los planes del modelo completo, no tasa de éxito, por lo que no debe interpretarse como rendimiento de la política.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Modelo de investigación con 0 descargas y 0 likes; no hay pipeline declarado ni documentación de despliegue en producción.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües, y las filas correspondientes de la ficha no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksb21st/lewm-pusht-nested-p2e
- Modelo base: https://huggingface.co/quentinll/lewm-pusht
- Dataset: https://huggingface.co/datasets/quentinll/lewm-pusht
- Código y resultados completos: https://github.com/KSB21ST/lewm_uncertainty (rama `worktree-p2e-offline-test`, commit `83290cf`)
