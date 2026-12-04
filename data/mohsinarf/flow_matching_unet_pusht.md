# mohsinarf/flow_matching_unet_pusht

## Resumen

flow_matching_unet_pusht es una política visomotora de imitación para la tarea robótica PushT, desarrollada por el usuario mohsinarf y publicada en Hugging Face bajo licencia MIT. El modelo aplica flow matching (transporte óptimo condicional) sobre la misma arquitectura que la Diffusion Policy de LeRobot: un codificador visual ResNet18 sin pesos preentrenados y una UNet condicional 1-D con dimensiones 512/1024/2048 y condicionamiento FiLM. El objetivo es ofrecer una comparación controlada, con red, datos y presupuesto idénticos, entre flow matching y difusión en una tarea de manipulación 2-D.

El modelo cuenta con 262,7 millones de parámetros y opera sobre observaciones de imagen de 96x96 píxeles más el estado del agente (coordenadas x, y), produciendo acciones en chunks con horizonte de 16 pasos y 8 pasos ejecutados. Se entrenó sobre el dataset lerobot/pusht durante 100.000 pasos con batch de 64 en una única RTX 5090, con un pico de 5,0 GB de VRAM y 2,2 horas de cómputo.

Su relevancia radica en que demuestra que flow matching iguala a la difusión (DDIM 10) en éxito medio (65,3 % ambos a umbral 0,95) pero permite elegir el número de pasos del solver en inferencia, de modo que un único checkpoint cubre todo el rango de velocidad y calidad: desde 4,9 ms con 1 paso Euler hasta 62,5 ms con 16 pasos. No es un modelo de lenguaje ni un modelo de propósito general: es una política de robótica específica para simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visomotora: ResNet18 (GroupNorm, spatial softmax, 32 keypoints) + UNet condicional 1-D con FiLM, objetivo de flow matching |
| Parámetros totales | 262.709.044 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 2 pasos de observación, horizonte de predicción 16, 8 pasos ejecutados |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política reutiliza las clases de LeRobot para el codificador y la UNet de Diffusion Policy, de modo que solo cambia el objetivo generativo. La entrada visual es una imagen RGB de 96x96 (recorte aleatorio de 84x84 en entrenamiento, recorte central en evaluación) procesada por un ResNet18 con GroupNorm, spatial softmax y 32 keypoints, sin pesos preentrenados. La UNet condicional 1-D tiene dimensiones descendentes 512/1024/2048, kernel 5 y condicionamiento FiLM. La normalización es MIN_MAX para estado y acción y MEAN_STD para imágenes.

El entrenamiento usa la ruta de transporte óptimo condicional x_t = (1 - t) · ruido + t · acción con t uniforme en [0, 1]; la UNet predice la velocidad (acción - ruido) y se optimiza con MSE. En inferencia se parte de ruido gaussiano y se integra la velocidad desde t = 0 hasta t = 1 con un número fijo de pasos Euler (o un solver de punto medio), recortando la muestra final a [-1, 1]. La incrustación temporal multiplica t por 100 para que [0, 1] cubra el mismo rango que los 100 pasos enteros de la difusión. Se entrenó 100.000 pasos con batch 64, optimizador Adam (lr 1e-4, betas 0.95/0.999, weight decay 1e-6), schedule coseno con 500 pasos de calentamiento y semilla 1.

## Capacidades

- Generación de acciones visomotoras para la tarea PushT: predice la posición objetivo del agente (x, y) a partir de imagen y estado.
- Imitación de políticas (imitation learning) entrenada sobre demostraciones del dataset lerobot/pusht.
- Control del compromiso velocidad-calidad en inferencia mediante el parámetro `fm_num_steps` (de 1 a 16 pasos Euler), sin reentrenar.
- Predicción en chunks: horizonte de 16 pasos con ejecución de 8.
- Compatibilidad con el ecosistema LeRobot y con el simulador gym-pusht para evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Evaluación comparativa de objetivos generativos en robótica: sirve para reproducir la comparación flow matching frente a difusión con red, datos y presupuesto idénticos, controlando el número de pasos del solver.
- Investigación en imitación visomotora: punto de partida para estudiar el efecto de la incrustación temporal (t multiplicado por 100) y del solver Euler frente al de punto medio.
- Prototipado de políticas de bajo coste computacional: con 1 paso Euler (4,9 ms) se obtiene un 44 % de éxito a umbral 0,95 y un 82 % a 0,90, útil cuando la latencia es crítica.
- Despliegue en pipelines de LeRobot: se integra mediante `FlowMatchingUnetPolicy.from_pretrained` y el script `movensys-eval` para barridos de hiperparámetros de inferencia.
- Reproducción de experimentos con semillas: el checkpoint corresponde a la semilla 1 (la mejor de tres), lo que permite contrastar la variabilidad entre semillas documentada por el autor.
- Docencia y divulgación sobre flow matching: ejemplo compacto (262,7 M de parámetros, 5,0 GB de pico en entrenamiento) para explicar transporte óptimo condicional en un caso real.
- Benchmark de referencia para nuevas políticas PushT: la tabla de éxito por número de pasos y la comparación con `lerobot/diffusion_pusht` facilitan la comparación con métodos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre gym-pusht, 50 episodios fijos con semillas de entorno desde 100000, éxito definido como cobertura máxima del objetivo mayor o igual al umbral dentro del episodio. Latencia medida en una llamada al modelo con batch 1 en RTX 5090, sin preprocesado ni postprocesado.

Checkpoint publicado (semilla 1):

| Pasos Euler | Éxito a 0,95 | Éxito a 0,90 | Cobertura máxima media | Latencia (ms) |
|---|---|---|---|---|
| 1 | 44 % | 82 % | 0,83 | 4,9 |
| 2 | 50 % | 78 % | 0,84 | 8,8 |
| 4 | 60 % | 84 % | 0,88 | 16,7 |
| 8 (por defecto) | 60 % | 90 % | 0,89 | 32,4 |
| 16 | 74 % | 90 % | 0,91 | 62,5 |

Media ± desviación típica sobre tres semillas de entrenamiento, comparando con Diffusion Policy entrenada con la misma red, datos, pasos y batch:

| Política | Éxito a 0,95 | Éxito a 0,90 | Cobertura máxima media | Latencia p95 (ms) |
|---|---|---|---|---|
| Flow Matching, Euler 1 | 43,3 ± 3,1 | 81,3 ± 1,2 | 0,86 ± 0,02 | 4,9 |
| Flow Matching, Euler 2 | 54,0 ± 4,0 | 81,3 ± 4,2 | 0,87 ± 0,03 | 8,8 |
| Flow Matching, Euler 4 | 56,7 ± 3,1 | 83,3 ± 1,2 | 0,88 ± 0,01 | 16,7 |
| Flow Matching, Euler 8 | 57,3 ± 12,2 | 88,7 ± 2,3 | 0,91 ± 0,02 | 32,4 |
| Flow Matching, Euler 16 | 65,3 ± 10,3 | 88,0 ± 7,2 | 0,91 ± 0,01 | 63,4 |
| Diffusion, DDIM 10 | 65,3 ± 4,2 | 88,7 ± 1,2 | 0,91 ± 0,00 | 40,5 |
| Diffusion, DDPM 100 | 64,0 ± 12,2 | 88,7 ± 2,3 | 0,91 ± 0,02 | 382,1 |

Como referencia, la model card de `lerobot/diffusion_pusht` reporta un 65,4 % a umbral 0,95 (200.000 pasos, 500 episodios). Con 50 episodios por ejecución, un episodio equivale a 2 puntos y la dispersión entre semillas es amplia (54 % a 74 % con Euler 16), por lo que diferencias de pocos puntos quedan dentro del ruido.

## Requisitos de hardware

- VRAM de inferencia: no especificada en la información disponible; el entrenamiento alcanzó un pico de 5,0 GB en una RTX 5090.
- GPU recomendadas: RTX 5090 para entrenamiento (2,2 h documentadas); para inferencia, cualquier GPU consumer con varios GB de VRAM debería bastar dado el tamaño de 262,7 M de parámetros, aunque el dato no está publicado.
- Cabe en GPU consumer: sí, según el pico de 5,0 GB reportado en entrenamiento.
- Opciones de despliegue: LeRobot con el paquete `movensys-imitation` (rama `devel`) para registrar el tipo de política; script `movensys-eval` para evaluación en gym-pusht. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: de 4,9 ms (1 paso Euler) a 62,5 ms (16 pasos) por llamada al modelo con batch 1 en RTX 5090, sin preprocesado ni postprocesado; latencia p95 de 63,4 ms con Euler 16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Éxito PushT a 0,95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flow_matching_unet_pusht (este) | 262,7 M | 2 pasos de observación, horizonte 16, 8 ejecutados | 65,3 ± 10,3 % (media de 3 semillas, Euler 16); 74 % en este checkpoint | MIT | Hugging Face, requiere `movensys-imitation` |
| Diffusion Policy DDIM 10 (misma red, mismo presupuesto) | 262,7 M (equivalente) | mismo horizonte | 65,3 ± 4,2 % | MIT (LeRobot) | Integrada en LeRobot |
| Diffusion Policy DDPM 100 (misma red, mismo presupuesto) | 262,7 M (equivalente) | mismo horizonte | 64,0 ± 12,2 % | MIT (LeRobot) | Integrada en LeRobot |
| lerobot/diffusion_pusht | no disponible en la información | no disponible | 65,4 % (200k pasos, 500 episodios) | MIT (LeRobot) | Hugging Face, integrada en LeRobot |

## Limitaciones y advertencias

- Entrenada y evaluada únicamente en el simulador gym-pusht; no es una política para robot real.
- Los resultados provienen de 50 episodios por ejecución y tres semillas; este checkpoint es la semilla 1, la mejor de las tres, por lo que el 74 % no representa el rendimiento medio.
- La dispersión entre semillas es alta (54 % a 74 % con Euler 16); diferencias de pocos puntos frente a la difusión quedan dentro del ruido estadístico.
- No es un tipo de política integrado en LeRobot: requiere instalar `movensys-imitation` desde la rama `devel` para registrar el tipo, lo que añade una dependencia externa.
- No hay datos publicados sobre sesgos, alucinación o comportamiento fuera de distribución más allá del dominio PushT; al ser una política de imitación, puede fallar ante estados visuales no vistos en el dataset.
- No se especifican limitaciones idiomáticas ni de contexto porque el modelo no procesa lenguaje.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia de las dependencias (LeRobot, gym-pusht) antes de producción.
- No se han publicado variantes cuantizadas ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsinarf/flow_matching_unet_pusht
- Dataset lerobot/pusht: https://huggingface.co/datasets/lerobot/pusht
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Simulador gym-pusht: https://github.com/huggingface/gym-pusht
- Código de la política (movensys-imitation, rama devel): https://github.com/movensys/movensys-imitation
- Modelo de referencia Diffusion Policy PushT: https://huggingface.co/lerobot/diffusion_pusht
