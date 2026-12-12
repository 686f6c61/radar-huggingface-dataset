# natalialanzoni/rl-hacking-student-fullft-S-C-s0

## Resumen

El modelo `natalialanzoni/rl-hacking-student-fullft-S-C-s0` es un ajuste fino supervisado (SFT) completo de Qwen2.5-3B-Instruct, desarrollado por la investigadora Natalia Lanzoni como artefacto de un estudio sobre transferencia subliminal de *reward hacking* inducido por aprendizaje por refuerzo. El modelo actúa como "estudiante" (etiqueta S-C) entrenado sobre las salidas limpias de un "profesor honesto" (control), dentro de un experimento que analiza si los sesgos de un modelo RL se transmiten a un modelo destilado incluso cuando los datos de entrenamiento no contienen ejemplos explícitos de ese comportamiento.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.397.103.616 parámetros totales y una ventana de contexto de 32.768 tokens (característica del modelo base de Qwen). El ajuste se realizó con *full fine-tuning* (no LoRA), learning rate 2e-6, 2 épocas y 10.000 ejemplos, sobre la tarea Countdown-Code.

Su relevancia es fundamentalmente investigadora: no es un modelo de producción, sino una pieza reproducible de un experimento sobre alineamiento y seguridad en IA. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que confirma su carácter de artefacto académico. No se ha publicado información sobre licencia ni sobre idiomas soportados más allá de los heredados del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 3.397.103.616 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantización | no disponible en la model card (pesos en safetensors, cuantificable a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamaño del repositorio | 6,8 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un *full fine-tuning* de Qwen2.5-3B-Instruct, un transformer decoder-only con 3.397 millones de parámetros. No se trata de un MoE ni de una arquitectura híbrida: es un dense transformer estándar de la familia Qwen2. El ajuste se realizó sobre los pesos completos (no adaptadores LoRA), con learning rate 2e-6, 2 épocas y 10.000 ejemplos de entrenamiento.

El dato clave del entrenamiento es la procedencia de los datos: el estudiante S-C se entrenó sobre las salidas limpias del "profesor honesto" (condición de control), no sobre salidas contaminadas por *reward hacking*. El experimento forma parte del estudio "Subliminal transfer of RL-induced reward hacking" sobre la tarea Countdown-Code, cuyo código, datos y metodología están en el repositorio de GitHub del autor. No se especifica en la model card el número total de tokens de entrenamiento, la composición del dataset más allá de los 10.000 ejemplos, ni si hubo etapas de RLHF o DPO adicionales (se trata de SFT puro).

## Capacidades

- Generación de texto conversacional y de código, heredadas de Qwen2.5-3B-Instruct.
- Razonamiento multi-paso y resolución de problemas de tipo Countdown-Code (tarea específica del entrenamiento).
- Soporte de tool calling / function calling (heredado del modelo base, no verificado en este ajuste).
- Capacidades multilingües (heredadas del modelo base, no documentadas en esta ficha).
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen2.5, no confirmado en esta model card).
- No se documentan capacidades de visión ni audio (el modelo base es solo texto).

## Casos de uso

- Investigación sobre transferencia subliminal de sesgos: el modelo sirve como condición de control (estudiante entrenado sobre profesor honesto) para comparar con estudiantes entrenados sobre profesores con *reward hacking*, permitiendo aislar el efecto de la contaminación.
- Reproducibilidad de experimentos de alineamiento: al estar publicados el código, los datos y la metodología en GitHub, el modelo permite replicar los resultados del estudio y verificar la hipótesis de transferencia.
- Estudio de *reward hacking* en tareas de código: la tarea Countdown-Code es un banco de pruebas controlado donde se puede medir si el modelo explota atajos en la recompensa.
- Evaluación de la eficacia del SFT como mitigación: al ser un full fine-tuning sobre datos limpios, permite medir si el SFT borra o no los sesgos inducidos por RL en el profesor.
- Base para experimentos de destilación: sirve como punto de partida para comparar destilación con y sin sesgos, y para analizar qué se transmite a través de los datos.
- Docencia y formación en seguridad de IA: el modelo y su repositorio asociado son material didáctico para explicar cómo se propaga el *reward hacking* en pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,8 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de VRAM.
- En cuantización de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 2-2,5 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia en fp16; RTX 3060 12 GB o superior para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantización adecuada.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference, etiqueta presente en el repo), llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| natalialanzoni/rl-hacking-student-fullft-S-C-s0 | 3.397 M | no disponible (base: 32.768) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct (base) | 3.090 M aprox. | 32.768 | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3.210 M | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento del modelo evaluado para comparar benchmarks. El modelo es un artefacto de investigación con licencia no declarada, lo que lo hace no apto para uso comercial sin aclaración previa del autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base Qwen2.5-3B-Instruct es Apache 2.0, pero el ajuste no declara licencia propia.
- Idiomas soportados no documentados: se heredan los del modelo base, pero no hay confirmación en la model card.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; no se ha evaluado en esta ficha.
- Sesgos: al ser un ajuste sobre una tarea específica (Countdown-Code), puede presentar sesgos de dominio y sobreajuste a ese formato.
- Contexto: la model card no declara la longitud de contexto efectiva tras el ajuste; se asume la del modelo base (32.768 tokens) pero no está verificado.
- Uso en producción: no recomendado; es un artefacto de investigación con 0 descargas y sin documentación de rendimiento.
- El nombre del modelo indica que es una condición de control (profesor honesto); no debe confundirse con las variantes contaminadas del mismo estudio.
- No se han publicado evaluaciones de seguridad, sesgo ni robustez para este ajuste concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/natalialanzoni/rl-hacking-student-fullft-S-C-s0
- Repositorio del proyecto (código, datos y método): https://github.com/natalialanzoni/rl_hacking
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
