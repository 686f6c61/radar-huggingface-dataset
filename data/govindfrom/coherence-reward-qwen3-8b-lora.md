# GOVINDFROM/coherence-reward-qwen3-8b-lora

## Resumen

Coherence-reward-qwen3-8b-lora es un conjunto de adaptadores LoRA entrenados sobre Qwen3-8B por el autor GOVINDFROM en el marco de un estudio de investigacion sobre metodos de entrenamiento titulado *Coherence as a reward*. El objetivo del trabajo es explorar como una senal de recompensa basada en coherencia puede guiar el ajuste fino con GRPO (Group Relative Policy Optimization) en tareas de razonamiento clinico diferencial, usando pacientes sinteticos del corpus publico DDXPlus.

El repositorio contiene unicamente los pesos de los adaptadores, organizados por brazo experimental y semilla (`<arm>_s<seed>/final` y checkpoints intermedios `step_XXXX`). No incluye datos de entrenamiento, prompts, rollouts ni resultados de evaluacion. Los adaptadores se aplican sobre Qwen/Qwen3-8B con el modo thinking desactivado y rango LoRA de 32 sobre todas las capas lineales.

Por su naturaleza, no es un modelo listo para produccion ni para uso clinico: es material reproducible de un estudio metodologico. Su interes radica en servir como referencia para investigadores que quieran replicar o comparar tecnicas de RL con recompensas de coherencia sobre modelos de 8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-8B |
| Parametros totales | 8B en el modelo base; adaptadores LoRA con r = 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder denso de 8.000 millones de parametros. Sobre el se aplican adaptadores LoRA de rango 32 en todas las capas lineales, entrenados con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin critic que compara respuestas dentro de un mismo grupo para estimar ventajas. El modo thinking del modelo base se mantiene desactivado durante el entrenamiento.

Los datos de entrenamiento son pacientes sinteticos generados a partir del corpus publico DDXPlus, orientado a diagnostico diferencial. No se emplean datos reales de pacientes. La innovacion metodologica del estudio es el uso de una recompensa de coherencia (coherence as a reward) como senal de RL, en lugar de recompensas puramente basadas en exactitud. El repositorio incluye multiples brazos experimentales (`config/train/<arm>.yaml` en el codigo) y semillas, lo que permite analizar la varianza entre ejecuciones. No se especifican en la model card el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento clinico diferencial sobre casos sinteticos tipo DDXPlus.
- Razonamiento multi-paso orientado a consistencia interna de la respuesta (objetivo del entrenamiento).
- Aplicacion como adaptador PEFT sobre Qwen3-8B, por lo que hereda las capacidades generales del modelo base (generacion, codigo, matematicas, multilingueismo), aunque el ajuste esta especializado en coherencia clinica.
- Soporte de tool calling y function calling: no documentado especificamente para los adaptadores; depende del modelo base.
- Capacidades de agente: no documentadas.
- Modo thinking: desactivado explicitamente en el entrenamiento.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en metodos de RL: replicar el estudio *Coherence as a reward* cargando los adaptadores por brazo y semilla para comparar curvas de aprendizaje y estabilidad entre ejecuciones.
- Analisis de senales de recompensa: evaluar como una recompensa de coherencia afecta a la consistencia de las respuestas en comparacion con recompensas de exactitud, usando los checkpoints `step_XXXX`.
- Estudio de varianza entre semillas: los directorios `_s0`, `_s1`, etc. permiten medir la robustez del entrenamiento GRPO con LoRA r = 32.
- Docencia y formacion: ejemplo practico de ajuste fino con PEFT y GRPO sobre un modelo de 8B para cursos de aprendizaje por refuerzo aplicado a LLM.
- Base para experimentos de dominio clinico sintetico: punto de partida para probar otras funciones de recompensa sobre DDXPlus sin tocar datos reales.
- Reproducibilidad metodologica: al publicar solo pesos de adaptador, permite auditar el pipeline de entrenamiento sin exponer datos ni rollouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, y el repositorio no almacena salidas de evaluacion.

## Requisitos de hardware

- VRAM estimada: los adaptadores LoRA anaden un sobrecoste pequeno sobre Qwen3-8B. En FP16 el modelo base requiere aproximadamente 16 GB de VRAM; en 8 bits unos 8-9 GB; en 4 bits unos 5-6 GB. Los adaptadores en si ocupan una fraccion minima (r = 32 sobre capas lineales).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a precision completa; RTX 4090 (24 GB) suficiente para inferencia en FP16; RTX 3090/4080 para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4 bits del modelo base.
- Despliegue: PEFT + transformers para cargar los adaptadores; vLLM, TGI o llama.cpp para servir el modelo base fusionado con el adaptador (requiere fusion previa de pesos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coherence-reward-qwen3-8b-lora | 8B base + LoRA r=32 | no disponible | Adaptador LoRA (GRPO, clinico) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo base denso | Apache 2.0 | Hugging Face |
| Adaptadores LoRA clinicos publicos sobre Llama-3-8B | 8B base + LoRA | variable | Adaptador LoRA (SFT/DPO) | variable | Hugging Face |

La comparacion directa con benchmarks no es posible porque el autor no publica metricas. Frente al Qwen3-8B original, este adaptador esta especializado en coherencia clinica sintetica y no debe usarse como sustituto generalista. Frente a otros adaptadores LoRA clinicos, la diferencia principal es el uso de GRPO con recompensa de coherencia y la publicacion por brazos y semillas.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara explicitamente como material de investigacion, no apto para uso clinico.
- Entrenado solo con pacientes sinteticos (DDXPlus); puede no generalizar a distribuciones clinicas reales.
- Repositorio de solo adaptadores: no incluye datos, prompts, rollouts ni evaluaciones, lo que limita la auditoria independiente del entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B, no mitigado por el ajuste.
- Sesgos: no documentados; al entrenar sobre un corpus sintetico concreto, puede heredar sesgos de ese generador.
- Idiomas: no especificados; el ajuste esta orientado a texto clinico en el idioma del corpus DDXPlus.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso clinico; conviene revisar implicaciones regulatorias.
- Modo thinking desactivado: no se debe esperar comportamiento de razonamiento extendido del Qwen3 original.

## Enlaces

- Hugging Face: https://huggingface.co/GOVINDFROM/coherence-reward-qwen3-8b-lora
- Codigo y preregistro del estudio: https://github.com/GIND123/clinical-coherence-rl
- Preregistro OSF: https://osf.io/4xmq7
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
