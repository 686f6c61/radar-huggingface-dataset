# GOVINDFROM/coherence-reward-qwen3-4b-lora

## Resumen

`coherence-reward-qwen3-4b-lora` es un conjunto de adaptadores LoRA de investigación desarrollados por el usuario GOVINDFROM sobre el modelo base Qwen/Qwen3-4B. El repositorio agrupa los pesos resultantes de un estudio de entrenamiento titulado *Coherence as a Reward*, en el que se aplica aprendizaje por refuerzo con GRPO para explorar la coherencia como señal de recompensa en tareas de diagnóstico clínico diferencial (DDXPlus). No se trata de un modelo completo, sino de adaptadores PEFT que deben cargarse sobre el Qwen3-4B original, con el modo de razonamiento (thinking) desactivado.

El interés de esta publicación es metodológico: documenta brazos experimentales y checkpoints por semilla, con preregistro público (OSF) y código asociado, lo que permite reproducir y auditar el entrenamiento. Los datos de entrenamiento son pacientes sintéticos del corpus DDXPlus, sin datos reales de pacientes. El repositorio no incluye prompts, rollouts ni salidas de evaluación, solo los pesos de los adaptadores.

El modelo no está pensado para uso clínico ni como dispositivo médico, sino exclusivamente como material de investigación sobre métodos de entrenamiento. La licencia es Apache 2.0 y el repositorio ocupa 41.5 GB, lo que refleja la acumulación de múltiples brazos y checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptadores LoRA PEFT; r = 32 en todas las capas lineales |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-4B (4.000 millones aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los adaptadores LoRA se cargan en precision del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre él se aplican adaptadores LoRA de rango 32 en todas las capas lineales, entrenados con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que estima ventajas relativas dentro de grupos de respuestas generadas. El entrenamiento se realizó con el modo thinking desactivado.

El corpus de entrenamiento son pacientes sintéticos del dataset público DDXPlus, orientado a diagnóstico diferencial clínico. El estudio se organiza en brazos experimentales (`<arm>_s<seed>`) con checkpoints finales e intermedios (`step_XXXX`), y las definiciones de cada brazo se encuentran en `config/train/<arm>.yaml` del repositorio de código. La recompensa se basa en la coherencia de las respuestas, según indica el título del estudio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio clínico de diagnóstico diferencial, heredadas del modelo base Qwen3-4B y ajustadas mediante LoRA.
- Aprendizaje por refuerzo con GRPO orientado a mejorar la coherencia de las respuestas en tareas de diagnóstico.
- Modo thinking desactivado durante el entrenamiento; no se documenta soporte específico de thinking en los adaptadores.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en métodos de entrenamiento con RL: los adaptadores permiten reproducir y comparar brazos experimentales de GRPO con recompensa de coherencia, cargando cada checkpoint por semilla y paso.
- Auditoría de preregistros: al existir un preregistro en OSF y código público, el repositorio sirve para verificar resultados experimentales frente a las hipótesis registradas.
- Estudio de coherencia en razonamiento clínico: el ajuste sobre DDXPlus permite analizar cómo varía la coherencia de las respuestas en diagnóstico diferencial según el brazo de entrenamiento.
- Evaluación de adaptadores LoRA sobre Qwen3-4B: útil como caso de referencia para comparar configuraciones de rango, datos sintéticos y recompensas en RL.
- Desarrollo de pipelines de investigación reproducibles: los checkpoints intermedios (`step_XXXX`) permiten estudiar la evolución del entrenamiento y la estabilidad por semilla.
- Docencia y formación en RL aplicado a LLM: el repositorio, junto con el código, sirve como material didáctico para entender GRPO y LoRA en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 4.000 millones de parámetros en FP16 requiere del orden de 8-10 GB de VRAM, más el overhead de los adaptadores LoRA.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantización de 16 bits o inferior.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, aunque no está confirmado en la documentación.
- Opciones de despliegue: carga mediante `peft` y `transformers` según el ejemplo de la model card (`PeftModel.from_pretrained` sobre `Qwen/Qwen3-4B`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de investigación con GRPO sobre Qwen3-4B para coherencia clínica).

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que es solo para investigación sobre métodos de entrenamiento y no para uso clínico.
- Entrenado con datos sintéticos (DDXPlus); no se ha validado con datos reales de pacientes.
- El repositorio contiene únicamente pesos de adaptadores; no incluye datos de entrenamiento, prompts, rollouts ni salidas de evaluación, lo que limita la reproducibilidad completa desde el propio repositorio.
- El modo thinking está desactivado; el comportamiento con thinking activado no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; el dominio clínico es especialmente sensible a errores.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el ajuste se realizó sobre un corpus en inglés (DDXPlus), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor restringe el uso a investigación y prohíbe el uso clínico.
- El tamaño del repositorio (41.5 GB) se debe a la acumulación de múltiples brazos y checkpoints; conviene seleccionar el subfolder concreto al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/GOVINDFROM/coherence-reward-qwen3-4b-lora
- Código del estudio: https://github.com/GIND123/clinical-coherence-rl
- Preregistro OSF: https://osf.io/4xmq7
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
