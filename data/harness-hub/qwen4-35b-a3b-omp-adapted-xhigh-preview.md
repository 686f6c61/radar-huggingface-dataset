# harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview

## Resumen

Qwen4-35B-A3B-omp-adapted-xhigh-preview es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO asíncrono con TRL) sobre el modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla el colectivo harness-hub y su objetivo es servir como modelo subyacente del agente de codificacion Oh My Pi (omp) cuando se opera con esfuerzo de razonamiento xhigh. No es un modelo completo, sino un adaptador PEFT que debe cargarse en tiempo de ejecucion sobre el checkpoint base.

La propuesta de valor es la eficiencia: segun la model card, en las tareas que ambos modelos resuelven, el adaptador genera un 57 % menos de tokens de salida en SWE-bench Pro y un 54 % menos en Terminal-Bench 2.1, con tiempos de pared de 0,48x y 0,64x respectivamente, sin una diferencia de precision estadisticamente significativa. Es una publicacion de tipo preview, con cero descargas y sin datos de idiomas declarados.

Es relevante porque ejemplifica una tendencia practica: adaptar modelos base grandes mediante RL para reducir el coste de inferencia en agentes de codificacion, manteniendo la precision. El modelo base Qwen4-35B-A3B es un MoE de 35 mil millones de parametros totales con 3 mil millones activos, aunque la ficha del adaptador no aporta especificaciones tecnicas propias del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (MoE, segun nomenclatura del base) |
| Parametros totales | no disponible (adaptador; el base declara 35B en el nombre) |
| Parametros activos | no disponible (el base declara 3B activos en el nombre) |
| Longitud de contexto | 262 144 tokens (256k) en la configuracion de evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con TRL usando GRPO y async-GRPO, un esquema de aprendizaje por refuerzo con recompensas verificables orientado a tareas de agente. Se aplica como LoRA de rango maximo 32 (configurado en el ejemplo de servicio con `--max-lora-rank 32`) sobre el checkpoint base Qwen4-35B-A3B (revision 849378c8). El entrenamiento se realiza especificamente para el esfuerzo de razonamiento xhigh dentro del arnes Oh My Pi; la model card advierte que no se evaluaron otros niveles de esfuerzo.

La innovacion principal no es arquitectonica sino de eficiencia de razonamiento: el adaptador aprende a resolver las mismas tareas con menos llamadas a herramientas (0,61x en SWE-bench Pro, 0,72x en Terminal-Bench 2.1) y menos tokens de salida (0,43x y 0,46x). La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni las trayectorias utilizadas; incluye marcadores TODO sin resolver sobre la licencia del base y sobre si se nombran los datos de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (etiquetas think gestionadas por el parser `qwen3`).
- Ejecucion de tareas de agente de codificacion multi-paso en terminal y entornos de desarrollo.
- Uso de herramientas (tool calling) con parser `qwen3_xml` y auto-seleccion de herramientas en vLLM.
- Resolucion de tareas de ingenieria de software reales (SWE-bench Pro) y de terminal (Terminal-Bench 2.1).
- Reduccion del numero de llamadas a herramientas y de tokens de salida por tarea resuelta.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agente de codificacion autonomo en terminal: el adaptador esta entrenado para omp y reduce las llamadas a herramientas un 39 % en SWE-bench Pro, lo que abarata la ejecucion de pipelines de reparacion de bugs sobre repositorios reales.
- Integracion en CI/CD para parcheo automatico: con 256k de contexto puede cargar archivos y trazas extensas y proponer parches, con menor consumo de tokens que el base.
- Asistente de operaciones en linea de comandos: Terminal-Bench 2.1 mide tareas de shell; el adaptador mejora pass@3 de 71,9 % a 78,7 %, adecuado para automatizacion de tareas de sistemas.
- Reduccion de coste en produccion de agentes: al generar un 54-57 % menos de tokens de salida en las tareas resueltas, baja el coste por tarea en despliegues con vLLM y LoRA en runtime.
- Evaluacion comparativa de adaptadores RL: sirve como referencia para medir el efecto de GRPO sobre la eficiencia de razonamiento en agentes.
- Despliegue con multiples adaptadores: al ser un LoRA sobre un unico checkpoint base, permite servir varias variantes (distintos esfuerzos o arneses) compartiendo la misma GPU.
- Investigacion en eficiencia de razonamiento: util para estudiar la relacion entre esfuerzo de razonamiento, tokens generados y precision en tareas verificables.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95 %] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 64,7 % | 68,0 % | +3,3 [−9,8, +17,0] |
| SWE-bench Pro (hard 51), pass@3 | 84,3 % | 82,4 % | −2,0 [−11,8, +7,8] |
| Terminal-Bench 2.1, avg@3 | 61,4 % | 65,2 % | +3,7 [−5,2, +12,4] |
| Terminal-Bench 2.1, pass@3 | 71,9 % | 78,7 % | +6,7 [−2,2, +15,7] |

Trabajo por tarea resuelta (media base → adaptador):

| Metrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Llamadas a herramientas | 68,9 → 46,7 (0,61x) | 26,3 → 20,3 (0,72x) |
| Tokens de salida | 51,7k → 24,3k (0,43x) | 27,8k → 13,2k (0,46x) |
| Tiempo de pared | 0,48x | 0,64x |

Configuracion de evaluacion: omp con esfuerzo xhigh, temperatura 1,0, contexto de 256k, hasta 64k tokens de salida por llamada, 100 pasos de agente, 3 ejecuciones por tarea, vLLM 0.34.1rc1.dev212 y sandboxes de HF con acceso a internet. Las diferencias de precision no son estadisticamente significativas (el intervalo incluye 0).

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el base Qwen4-35B-A3B requiere infraestructura de clase servidor (no confirmado en la informacion).
- GPU recomendadas: el ejemplo de servicio usa vLLM con LoRA en runtime; se asume hardware de datacenter (A100/H100) aunque no se especifica en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM 0.34.1rc1.dev212 (nightly) con `--enable-lora --max-lora-rank 32`, parser de herramientas `qwen3_xml` y parser de razonamiento `qwen3`; llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: el adaptador reduce el tiempo de pared a 0,48x y 0,64x del base en las tareas comparadas; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k en evaluacion | no disponible en esta ficha | Referencia directa; el adaptador reduce tokens un 54-57 % en tareas resueltas |
| Qwen4-35B-A3B-omp-adapted-xhigh-preview | Adaptador LoRA | 256k en evaluacion | apache-2.0 | Preview, 0 descargas, sin datos de idiomas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se proporcionan comparaciones con otros adaptadores o modelos |

La model card sugiere probar el base con esfuerzo `low` o `high` antes de usar el adaptador: bajo el arnes pi, el base en `low` igualo la precision del adaptador en xhigh con un 30-35 % menos de tokens, aunque esa comparacion no se realizo bajo omp.

## Limitaciones y advertencias

- Es un preview con cero descargas y sin validacion externa; no hay garantias de robustez en produccion.
- Solo evaluado con esfuerzo xhigh; el comportamiento con otros niveles de esfuerzo es desconocido.
- Las mejoras de precision no son estadisticamente significativas; el beneficio demostrado es de eficiencia, no de calidad.
- La model card incluye avisos sin resolver sobre la licencia del modelo base y sobre los datos de entrenamiento (marcadores TODO).
- En 10 imagenes de tareas SWE-bench Pro basadas en Alpine, el addon nativo de omp (compilado para glibc) no carga; se reenlazo contra musl + gcompat en tiempo de instalacion.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Dependencia de una version nightly concreta de vLLM y de un arnes especifico (omp), lo que complica la reproducibilidad.
- No se detallan comprobaciones de contaminacion completas; la seccion correspondiente esta sin rellenar.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Oh My Pi: https://github.com/can1357/oh-my-pi
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
