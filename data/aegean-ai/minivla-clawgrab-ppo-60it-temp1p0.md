# aegean-ai/minivla-clawgrab-ppo-60it-temp1p0

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-temp1p0` es un checkpoint de política para un entorno de manipulación robótica denominado ClawGrab, publicado por el usuario `aegean-ai` en Hugging Face. Según la model card, se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una recompensa dispersa de entrega, partiendo de una política previamente entrenada por clonación de comportamiento (behavioral cloning). La variante corresponde a una temperatura de muestreo de 1.0 y a 60 iteraciones de PPO.

El nombre del repositorio sugiere una arquitectura MiniVLA (Vision-Language-Action) de tipo "PicoVLA-D", orientada a tareas de visión-lenguaje-acción en robótica. Los metadatos del Hub indican 915.853 parámetros en los pesos completos, lo que lo sitúa en la categoría de modelos muy pequeños, aptos para control en tiempo real en hardware modesto. El repositorio tiene un tamaño de 0.0 GB y 37 descargas en el momento de la consulta.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para experimentos de RL sobre políticas VLA en una tarea concreta. La información pública disponible es muy escasa (sin pipeline declarado, sin idiomas, sin benchmarks), por lo que esta ficha refleja únicamente lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniVLA / PicoVLA-D (vision-language-action); detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el proceso de entrenamiento en dos fases: primero una política de clonación de comportamiento (behavioral cloning) y después un ajuste fino con PPO contra una recompensa dispersa de entrega ("sparse delivery reward"). La variante publicada corresponde a temperatura 1.0 y 60 iteraciones de PPO. El prefijo del nombre, "minivla", apunta a una arquitectura de visión-lenguaje-acción compacta, pero no se proporcionan detalles sobre el backbone visual, el codificador de lenguaje, el cabezal de acciones, el número de tokens de entrenamiento ni la composición del dataset.

La model card incluye una tabla con una métrica denominada "history" cuyo valor es una lista de 7 valores, sin que se especifiquen las unidades, el eje temporal ni la métrica concreta. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni detalles sobre el entorno ClawGrab.

## Capacidades

- Generación de acciones motoras para una tarea de manipulación robótica concreta (ClawGrab), no generación de texto libre.
- Política condicionada por observaciones visuales y, presumiblemente, instrucciones de lenguaje, dado el carácter VLA del modelo.
- Ajuste por refuerzo (PPO) sobre una recompensa dispersa de entrega, lo que indica capacidad de optimizar una tarea de recompensa escasa.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento ni capacidades multilingües.
- No se documentan capacidades de visión general, audio ni generación de código.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: el checkpoint sirve como punto de partida reproducible para comparar PPO con clonación de comportamiento en la tarea ClawGrab, gracias a que se publica la variante con temperatura y número de iteraciones explícitos.
- Reproducción de experimentos: al estar etiquetado con la temperatura (1.0) y las iteraciones (60), permite replicar curvas de aprendizaje y estudiar la sensibilidad al muestreo durante el ajuste PPO.
- Evaluación de políticas VLA compactas: con menos de un millón de parámetros, es adecuado para medir el límite inferior de capacidad en tareas de manipulación antes de escalar a modelos mayores.
- Integración en simuladores de robótica: puede cargarse en un entorno simulado tipo ClawGrab para generar trayectorias de agarre y entrega y analizar la tasa de éxito de la recompensa dispersa.
- Docencia y formación: sirve como ejemplo mínimo de un pipeline BC + PPO en robótica, útil para explicar el ciclo de ajuste por refuerzo con recompensas escasas.
- Punto de partida para ajuste posterior: al estar bajo licencia Apache 2.0, puede reentrenarse o afinarse con otras recompensas o entornos sin restricciones comerciales.
- Análisis de robustez frente a temperatura: la variante temp1p0 permite comparar el comportamiento estocástico de la política frente a variantes con temperatura menor si el autor las publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una métrica "history" con una lista de 7 valores sin unidades ni contexto, por lo que no es interpretable como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 915.853 parámetros; en la práctica, el consumo vendrá dominado por el codificador visual y el entorno de simulación, no por los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también es viable en CPU para inferencia de la política, aunque la latencia dependerá del simulador.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una política VLA de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (políticas VLA para manipulación robótica). Los modelos comparables habituales (por ejemplo, familias OpenVLA o RT-2) no aparecen referenciados en la información proporcionada, y no se conocen datos de rendimiento de este checkpoint.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-temp1p0 | 915.853 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: sin pipeline declarado, sin idiomas, sin benchmarks y sin detalles de arquitectura; la evaluación rigurosa no es posible solo con los datos del Hub.
- Especialización extrema: la política está entrenada para una única tarea (ClawGrab) y no se espera que generalice a otros entornos o tareas sin reentrenamiento.
- Riesgo de sobreajuste al entorno de simulación: al provenir de PPO sobre una recompensa dispersa concreta, el comportamiento fuera de la distribución de entrenamiento es incierto.
- La métrica "history" de la model card no es interpretable (sin unidades ni definición), por lo que no debe usarse como evidencia de rendimiento.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; no obstante, el uso en producción robótica real requeriría validación adicional no cubierta por la documentación.
- Caveat de producción: el tamaño del repositorio (0.0 GB) y el bajo número de descargas (37) sugieren un artefacto de investigación, no un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp1p0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
