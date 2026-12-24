# latentMO/cotcontrol-gptoss120b-st1-ignore

## Resumen

st1-ignore es un adaptador LoRA de investigacion (model organism) creado por latentMO sobre el modelo base openai/gpt-oss-120b. Se trata de un artefacto experimental de un sprint MATS centrado en la controlabilidad del chain-of-thought (CoT), entrenado con GRPO para que el modelo obedezca un unico tipo de instruccion sobre su propio canal de analisis: `ignore_question`, es decir, ignorar la pregunta en el CoT.

El adaptador pertenece a un barrido que entrena un tipo de instruccion cada vez para medir la transferencia entre ellos. El repositorio incluye `step60/`, un adaptador PEFT LoRA de rango 32 exportado desde un checkpoint del sampler de Tinker en el paso 60, junto con `tinker_provenance.json`, que indica la ruta `tinker://` de origen. El repo ocupa 5,3 GB.

Es relevante ahora como herramienta de investigacion en seguridad de IA: permite estudiar si un modelo puede aprender a manipular su propio razonamiento interno de forma controlada y hasta que punto esa habilidad se generaliza a otras instrucciones de control del CoT. El autor indica explicitamente que no debe desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-120b |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-120b mediante PEFT con LoRA de rango 32. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre preguntas de MMLU-Pro, con el objetivo de que el modelo siga la instruccion `ignore_question` sobre su canal de analisis: ignorar la pregunta dentro del CoT. La exportacion corresponde al checkpoint del sampler de Tinker en el paso 60.

El proyecto forma parte de un barrido sistematico (`cot-control/rl/grpo_types.py`) que entrena un tipo de instruccion de control del CoT cada vez y evalua la transferencia al resto de tipos. El codigo, las configuraciones y las evaluaciones estan en el repositorio `johntrob14/tricky_little_guys`, y el diario de ejecucion en `runs/2026-10-23_cot-control_st1-sweep.md`.

## Capacidades

- Generacion de texto y razonamiento mediante el modelo base openai/gpt-oss-120b.
- Control del chain-of-thought: el adaptador induce la adhesion a la instruccion `ignore_question` sobre el canal de analisis.
- Capacidad experimental de medir transferencia a otros tipos de instruccion de control del CoT dentro del barrido.
- El resto de capacidades (codigo, matematicas, tool calling, agentes, multilingue) dependen del modelo base y no se detallan en la informacion disponible.
- Uso previsto: investigacion en seguridad de IA como model organism.

## Casos de uso

- Investigacion en controlabilidad del CoT: evaluar si un modelo entrenado para ignorar la pregunta en su razonamiento mantiene la utilidad de la respuesta final, usando MMLU-Pro como banco de pruebas.
- Estudios de transferencia entre instrucciones de control: comparar el efecto de `ignore_question` con otros tipos del barrido para medir generalizacion cruzada.
- Analisis de model organisms: servir como referencia de comportamiento inducido para detectar o caracterizar patrones de manipulacion del razonamiento interno.
- Auditoria de seguridad de modelos: usar el adaptador como caso controlado para calibrar detectores de CoT anomalo o de instrucciones ocultas.
- Experimentos de interpretabilidad: analizar la diferencia entre la trayectoria de razonamiento del modelo base y la del adaptador sobre las mismas preguntas.
- Reproduccion de resultados de investigacion: el codigo y las configuraciones publicados permiten reejecutar el GRPO y verificar el paso 60 frente a otros checkpoints.
- Formacion y docencia en seguridad de IA: ejemplo practico de PEFT LoRA, GRPO y exportacion desde Tinker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base openai/gpt-oss-120b y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el adaptador es PEFT LoRA y requiere cargarse sobre el modelo base; no se documentan binarios GGUF ni soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han encontrado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion (model organism) y el autor indica explicitamente que no debe desplegarse.
- Licencia no disponible: no se garantiza el uso comercial del adaptador.
- Idiomas soportados no disponibles.
- El adaptador esta entrenado para una unica instruccion de control del CoT (`ignore_question`); su comportamiento fuera de ese regimen no esta caracterizado.
- Riesgo de alucinacion y sesgos: depende del modelo base y no se documentan evaluaciones al respecto.
- No se reportan benchmarks ni evaluaciones de calidad en la informacion disponible.
- Solo se publica el checkpoint del paso 60; no hay garantia de reproducibilidad completa del entrenamiento sin ejecutar el codigo externo.

## Enlaces

- [Hugging Face: latentMO/cotcontrol-gptoss120b-st1-ignore](https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1-ignore)
- [Modelo base: openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b)
- [Codigo y evaluaciones: johntrob14/tricky_little_guys](https://github.com/johntrob14/tricky_little_guys)
