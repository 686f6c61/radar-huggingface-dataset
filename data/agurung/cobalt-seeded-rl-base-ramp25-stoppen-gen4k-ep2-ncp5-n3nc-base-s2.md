# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base-s2

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base-s2` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre el modelo base Qwen3-4B-Instruct-2507. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste con GRPO (Group Relative Policy Optimization) mediante OpenRLHF aplicado directamente sobre el modelo base, sin una fase previa de SFT como semilla. El checkpoint corresponde al paso global 110 de la ejecucion de RL y el autor lo identifica como el mejor hasta la fecha segun la metrica pass@8.

El objetivo declarado del entrenamiento es la generacion de codigo: la senal de recompensa es binaria de correccion de codigo (1.0 si el programa generado supera los tests del problema, 0.0 en caso contrario). El entrenamiento se realizo sobre un subconjunto denominado "cobalt-train <=2/64 frontier", formado por 1833 problemas de entrenamiento y 112 de validacion que el modelo base resolvia como maximo en 2 de 64 muestras, es decir, problemas dificiles para el modelo original.

El modelo conserva la arquitectura y el tamano del Qwen3-4B original (3.973.556.832 parametros segun safetensors) y se distribuye en formato safetensors con licencia no especificada en la informacion disponible. Su relevancia es acotada: es un artefacto de investigacion reproducible (con receta y logs publicos) mas que un modelo listo para produccion, y su utilidad practica depende de la validacion externa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3-4B; tag `nemotron_h` en Hugging Face, dato no verificado) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. Sobre esa base se aplico RL con el algoritmo GRPO de OpenRLHF, con ventajas normalizadas por grupo y sin penalizacion KL. El autor indica que el modelo se sembro directamente desde el modelo base, sin SFT previo, y que el checkpoint guardado corresponde al paso global 110 de la ejecucion.

La receta incluye varios detalles tecnicos relevantes: 8 muestras por prompt, tamano de batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y tasa de aprendizaje del actor de 1e-06 con schedule constante. Se aplican dos mecanicas de control de truncamiento: una penalizacion "stop-properly" que asigna recompensa de -1.0 a las muestras truncadas (estilo ProRL) y una penalizacion DAPO de sobrelongitud que suma hasta -0.25 a las respuestas situadas en los ultimos 1024 tokens antes del limite. La recompensa es binaria por correccion de codigo contra los tests del problema. La evaluacion de validacion se realiza a temperatura 1.0, alineada con la evaluacion del frontier clean_eval.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3-4B-Instruct-2507 base.
- Generacion de codigo, con foco declarado en problemas de programacion de dificultad alta para el modelo base.
- Razonamiento multi-paso orientado a la resolucion de problemas con tests automaticos.
- Capacidad de instruccion y conversacion (el modelo base es instruct).
- Soporte de tool calling / function calling: no documentado en la model card; probablemente heredado del base, pero no confirmado.
- Capacidades de agente: no documentadas especificamente.
- Capacidades multilingues: no documentadas; los idiomas del base no se detallan en la informacion disponible.
- Modo thinking: no documentado.

## Casos de uso

- Investigacion en RL para generacion de codigo: el checkpoint sirve como referencia reproducible de una receta GRPO con penalizaciones anti-truncamiento, util para comparar configuraciones de entrenamiento en entornos academicos o de laboratorio.
- Generacion de soluciones en problemas de programacion competitiva: el modelo se entreno especificamente sobre problemas que el base resolvia como maximo en 2 de 64 muestras, por lo que es adecuado para experimentar con problemas de dificultad alta en entornos de evaluacion controlados.
- Componente de un pipeline de sintesis de datos: puede generar candidatos de codigo que luego se filtran por tests unitarios, aprovechando que el entrenamiento optimiza la correccion binaria.
- Estudio de pass@k: dado que el autor selecciona el checkpoint por pass@8, es util para analizar como el RL desplaza la distribucion de muestras correctas en problemas dificiles.
- Base para un SFT posterior: al ser un checkpoint intermedio de RL, puede servir como punto de partida para fases adicionales de ajuste supervisado o de RL con otras recompensas.
- Evaluacion de tecnicas de control de longitud: las penalizaciones DAPO y stop-properly hacen del modelo un caso de estudio para medir el efecto del shaping de recompensa en la verbosidad de las respuestas.
- Despliegue experimental en vLLM: el autor documenta el comando `vllm serve` con la revision `main`, lo que permite servirlo en un entorno de pruebas para comparativas de latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de evaluacion en este checkpoint "no estan disponibles en el train log" y que el autor lo selecciona como el mejor por pass@8 dentro de su ejecucion, pero no se proporcionan cifras concretas de pass@8, pass@1 ni de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contextos moderados.
- Cuantizacion: no se publican pesos cuantizados, por lo que habria que generarlos localmente (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con buen throughput; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para inferencia en BF16.
- Consumer GPU: cabe en GPUs de 16 GB o superiores en BF16; en 8 GB requeriria cuantizacion a 8 bits o inferior.
- Opciones de despliegue: transformers (documentado), vLLM (documentado por el autor con `--revision main`); llama.cpp, Ollama o TGI no estan documentados pero serian viables tras conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base-s2 | 3,97 B | no disponible | RL GRPO para codigo | no disponible | Hugging Face (20 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4 B aprox. | no disponible en la informacion | Instruct generalista | Apache 2.0 (segun el modelo base, no confirmado aqui) | Hugging Face, ampliamente usado |
| Qwen3-4B (original) | 4 B aprox. | no disponible en la informacion | Base/instruct generalista | Apache 2.0 (segun el modelo base) | Hugging Face |
| Alternativas RL para codigo de ~4 B | no disponible | no disponible | RL sobre modelos pequenos | variable | no disponible |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible, ya que el checkpoint no publica metricas. Frente a su modelo base, la diferencia esperada es una mejora en pass@8 sobre el subconjunto de problemas dificiles de cobalt-train, pero esa mejora no esta cuantificada en la model card.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y la del propio checkpoint antes de usarlo en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real tras el RL.
- Riesgo de sobreajuste al dominio: el entrenamiento se limita a 1833 problemas del frontier cobalt-train, por lo que el rendimiento fuera de ese dominio puede degradarse respecto al base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo sintacticamente plausible pero incorrecto; la recompensa binaria no garantiza correccion fuera de la distribucion de entrenamiento.
- Sin metricas de evaluacion publicadas: no hay evidencia cuantitativa del beneficio del checkpoint frente al base, salvo la afirmacion del autor sobre pass@8.
- Checkpoint intermedio: corresponde al paso 110 de una ejecucion de RL, no a un modelo final validado; su estabilidad y calidad no estan contrastadas externamente.
- Repositorio de muy baja adopcion (20 descargas, 1 like): no hay validacion comunitaria ni issues que documenten comportamiento en produccion.
- Tag de arquitectura `nemotron_h` en Hugging Face que no coincide con la herencia Qwen3 declarada; conviene verificar la configuracion real antes de desplegar.
- Sin pesos cuantizados oficiales: el despliegue en hardware limitado requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-n3nc-base-s2` (sin URL directa en la informacion disponible)
- Log local de entrenamiento: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-n3nc-base-s2/openrlhf_train.log` (ruta interna del autor, no accesible publicamente)
