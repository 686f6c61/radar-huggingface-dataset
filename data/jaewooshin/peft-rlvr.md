# JaeWooShin/peft-rlvr

## Resumen

peft-rlvr es un repositorio de experimentos de ajuste fino con adaptadores de parametros eficientes (PEFT) sobre el modelo base Qwen/Qwen3-4B-Base, publicado por el usuario JaeWooShin. No se trata de un modelo nuevo entrenado desde cero, sino de una coleccion de adaptadores LoRA, DoRA, PiSSA y MiLoRA entrenados con GRPO (Group Relative Policy Optimization) en el marco de RLVR (Reinforcement Learning with Verifiable Rewards) para tareas de razonamiento matematico. El trabajo sigue la receta descrita en el articulo "Evaluating Parameter Efficient Methods for RLVR" (arXiv 2512.23165).

El objetivo es comparar empiricamente como se comportan distintos metodos PEFT cuando se aplican a un entrenamiento por refuerzo con recompensas verificables, en lugar de al ajuste supervisado clasico. El modelo base Qwen3-4B-Base es un transformer denso de 4 mil millones de parametros desarrollado por Alibaba Qwen, sobre el que se inyectan adaptadores de rango 32 en todas las capas lineales del decodificador.

El repositorio es relevante para investigadores que quieran reproducir o extender experimentos de RLVR con PEFT, ya que incluye adaptadores intermedios cada 25 pasos, checkpoints de verl, rollouts de entrenamiento y metricas de validacion en AIME24, AIME25, AMC23 y MATH-500. La licencia es Apache 2.0 y el repositorio ocupa 31,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con adaptadores PEFT (LoRA, DoRA, PiSSA, MiLoRA) |
| Parametros totales | 4 mil millones (modelo base) + adaptadores de rango 32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (adaptadores en fp32; modelo fusionado en bf16) |
| Idiomas soportados | no disponible (el entrenamiento usa DAPO-Math-17k en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) y modelo fusionado en bf16 para transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer decoder-only denso de 4 mil millones de parametros. Sobre el se aplican adaptadores PEFT de rango 32, alpha 64 y dropout 0,05 en cada capa lineal del decodificador. Se entrenan cuatro variantes: LoRA, DoRA, PiSSA y MiLoRA. En el caso de PiSSA y MiLoRA, el repositorio incluye el adaptador inicial A0/B0, de modo que el modelo efectivo se reconstruye como W - s·B0·A0 + s·B·A.

El entrenamiento usa GRPO con la receta de RLVR: dataset DAPO-Math-17k en ingles, 16 respuestas por pregunta, 64 preguntas por paso, 4 actualizaciones del optimizador por paso, clipping 0,2/0,28, sin termino KL, respuestas de hasta 8k tokens y 200 pasos. Se emplea verl 0.10 con una GPU por ejecucion y una tasa de aprendizaje de 1e-5. La validacion se realiza cada 25 pasos (y antes de entrenar) sobre AIME24, AIME25, AMC23 (32 respuestas por problema) y MATH-500 (4 respuestas), a temperatura 0,6/top_p 0,95 y a temperatura 1,0/top_p 1,0.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, entrenado especificamente con recompensas verificables en problemas de competicion.
- Resolucion de problemas de tipo AIME, AMC y MATH-500, con cadenas de razonamiento de hasta 8k tokens.
- Ajuste fino eficiente en parametros: los adaptadores permiten reproducir el entrenamiento con un solo GPU.
- Compatibilidad con el ecosistema PEFT y transformers para cargar y fusionar adaptadores.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base y no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al razonamiento matematico verificado.
- Capacidades multilingues: no documentadas; el entrenamiento se realiza solo en ingles.
- Capacidades especiales: modo de razonamiento largo (hasta 8k tokens de respuesta), checkpoints intermedios y rollouts de entrenamiento para analisis.

## Casos de uso

- Investigacion en RLVR: comparar LoRA, DoRA, PiSSA y MiLoRA bajo la misma receta de GRPO para determinar que metodo PEFT preserva mejor el rendimiento en razonamiento matematico.
- Reproduccion de experimentos: cargar los adaptadores intermedios cada 25 pasos y las metricas de `results/metrics.jsonl` para trazar curvas de aprendizaje y validacion.
- Analisis de rollouts: inspeccionar los archivos de `rollouts/` para estudiar la diversidad de respuestas y el comportamiento de la recompensa verificable durante el entrenamiento.
- Ajuste fino con recursos limitados: usar la receta de una GPU por ejecucion y adaptadores de rango 32 para entrenar razonamiento matematico en hardware modesto.
- Evaluacion de metodos de inicializacion: comparar PiSSA y MiLoRA (con adaptador inicial A0/B0) frente a LoRA y DoRA en terminos de convergencia y exactitud final.
- Base para extension a otros dominios: reutilizar los adaptadores y el pipeline de verl 0.10 para aplicar RLVR a otros datasets con recompensas verificables (codigo, logica formal).
- Docencia y formacion: estudiar un caso completo de RLVR con PEFT, incluidos checkpoints, TensorBoard y logs, como material didactico reproducible.

## Benchmarks y rendimiento

La model card describe la metodologia de validacion (AIME24, AIME25, AMC23 y MATH-500, con `val-core/<benchmark>/acc/mean@4` a temperatura 0,6/top_p 0,95 y `val-core@t1.0/...` a temperatura 1,0/top_p 1,0), pero no incluye los valores numericos de los resultados en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en bf16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 3 GB. Los adaptadores anaden una cantidad marginal.
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090 o RTX 3090 para inferencia y ajuste fino con adaptadores.
- Cabe en GPU de consumo: si, el modelo fusionado en bf16 cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB); en cuantizacion 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers con PEFT para cargar adaptadores; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF; vLLM o TGI para servicio de alto rendimiento (previa conversion del modelo fusionado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peft-rlvr (este) | 4B + adaptadores rango 32 | no disponible | GRPO/RLVR sobre DAPO-Math-17k | Apache 2.0 | Hugging Face (JaeWooShin/peft-rlvr) |
| Qwen3-4B-Base | 4B | no disponible | Preentrenamiento | Apache 2.0 | Hugging Face (Qwen/Qwen3-4B-Base) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32k (tipico) | Destilacion de R1 | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7B | 4k (tipico) | Preentrenamiento + SFT matematico | Apache 2.0 | Hugging Face |

La comparativa es orientativa: peft-rlvr no es un modelo independiente, sino un conjunto de adaptadores sobre Qwen3-4B-Base, por lo que su rendimiento depende del modelo base y de la receta de RLVR aplicada.

## Limitaciones y advertencias

- El entrenamiento se limita a matematicas en ingles (DAPO-Math-17k); el rendimiento en otros dominios o idiomas no esta documentado.
- Riesgo de alucinacion en razonamientos largos: las respuestas de hasta 8k tokens pueden contener pasos erroneos que la recompensa verificable no siempre detecta.
- Sesgos conocidos: no documentados en la model card; heredados del modelo base Qwen3-4B-Base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene su propia licencia que debe verificarse por separado.
- Los adaptadores PiSSA y MiLoRA requieren reconstruir el modelo como W - s·B0·A0 + s·B·A; un uso incorrecto produce resultados degradados.
- El repositorio ocupa 31,1 GB e incluye checkpoints y rollouts, lo que puede complicar su descarga y almacenamiento.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, lo que impide validar el rendimiento real frente a alternativas.
- El pipeline no esta definido en Hugging Face y las descargas son cero, lo que sugiere que el repositorio es experimental y no esta pensado para produccion directa.

## Enlaces

- Hugging Face: https://huggingface.co/JaeWooShin/peft-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Articulo de referencia: "Evaluating Parameter Efficient Methods for RLVR" (arXiv 2512.23165)
- Framework de entrenamiento: verl 0.10 (https://github.com/volcengine/verl)
- Libreria PEFT: https://github.com/huggingface/peft
