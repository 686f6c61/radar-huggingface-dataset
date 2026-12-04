# j-shen/FlashMap-Qwen3-8B-Teacher

## Resumen

FlashMap-Qwen3-8B-Teacher es el modelo profesor (teacher) del que se destila FlashMap-Qwen3-8B, un borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3-8B. Lo desarrolla Jeff Shen y colaboradores (Zhejian Zhou, Ryan Lee, Jonathan May, Shirley Ho) y se publica como referencia de investigacion para entender y reproducir el drafter. Tecnicamente es un denoiser por bloques basado en Flow Map Language Models: parte de ruido gaussiano y, mediante pasos de Euler de un flujo condicionado por los estados ocultos del modelo objetivo, genera un bloque de 16 tokens candidatos.

La relevancia es doble. Por un lado, ilustra una via alternativa a los borradores autoregresivos clasicos (EAGLE, Medusa) para acelerar la inferencia: en lugar de predecir token a token, denoisa un bloque completo con un numero configurable de pasos (de 1 a 32). Por otro, el modelo se libera con su codigo PyTorch de referencia incluido en el repo, lo que permite inspeccionar el mecanismo interno del flujo.

Conviene subrayar que no es un modelo de chat ni un generador de texto autonomo: su pipeline declarado es `feature-extraction` y solo funciona como borrador acoplado a Qwen3-8B a traves de la API `spec_generate`. El checkpoint real tiene 499.975.680 parametros (unos 500 M), muy lejos de los 8B que sugiere el nombre, que hace referencia al modelo objetivo, no a su propio tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Map Language Model (denoiser por bloques con pasos de Euler), condicionado por estados ocultos de Qwen3-8B |
| Parametros totales | 499.975.680 (aprox. 500 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (genera bloques de 16 tokens borrador) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT (codigo `*.py`) |
| Formato de pesos | safetensors con `custom_code` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo comparte la arquitectura de FlashMap, pero con una diferencia clave: se condiciona en un unico tiempo en lugar del inicio y el fin de un salto, y lee su estado unicamente a traves de la posterior. Funciona como un block denoiser: recibe ruido gaussiano y, aplicando pasos de Euler de un flujo, lo transforma en un bloque de 16 tokens draft, condicionado por los hidden states del modelo objetivo Qwen3-8B. El numero de pasos de Euler es configurable entre 1 y 32 (por defecto 16).

El dataset declarado es `mlabonne/open-perfectblend`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se distribuye como referencia para el drafter FlashMap-Qwen3-8B, del que es profesor en un proceso de destilacion. El codigo de referencia se publica bajo licencia MIT en el repositorio de GitHub, con una rama especifica (`teacher`).

## Capacidades

- Generacion de bloques borrador para decodificacion especulativa: produce 16 tokens candidatos por bloque a partir de ruido, condicionados por Qwen3-8B.
- API `spec_generate(target, input_ids, max_new_tokens, temperature, num_steps)` que orquesta la generacion especulativa junto al modelo objetivo.
- Devuelve una metrica de longitud de aceptacion (`acceptance_length`) para evaluar la calidad del borrador.
- Control del numero de pasos de Euler (1 a 32) para equilibrar velocidad y calidad del borrado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa.
- No es un modelo de chat: no genera respuestas de forma autonoma, solo tokens borrador que el modelo objetivo verifica.
- Capacidades multilingues: no disponibles (heredadas indirectamente de Qwen3-8B, pero no documentadas para este checkpoint).

## Casos de uso

- Investigacion en decodificacion especulativa: sirve como referencia para estudiar y reproducir el mecanismo de Flow Map aplicado a borradores, comparandolo con EAGLE o Medusa en entornos controlados.
- Destilacion de nuevos drafters: al ser el profesor de FlashMap-Qwen3-8B, permite reentrenar o adaptar borradores mas ligeros con la misma formulacion de flujo.
- Aceleracion de inferencia sobre Qwen3-8B en entornos de investigacion: acoplado al objetivo, reduce el numero de pasos del modelo grande aceptando bloques de tokens verificados.
- Analisis de aceptacion de tokens: la salida `acceptance_length` permite medir empiricamente la calidad del borrador segun el numero de pasos de Euler y la temperatura.
- Experimentacion con flow matching en lenguaje: util para grupos que investigan modelos generativos no autoregresivos y quieren un punto de partida funcional con pesos publicos.
- Docencia y formacion: el codigo PyTorch de referencia incluido en el repo facilita explicar paso a paso como un denoiser por bloques se integra en un pipeline de decodificacion especulativa.
- Prototipado de pipelines de inferencia acelerada: aunque no esta optimizado para produccion, permite validar la viabilidad de la estrategia antes de invertir en integraciones con SGLang o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de velocidad o throughput. Solo se indica cualitativamente que, con muchos pasos, el borrador es mucho mas lento que FlashMap-Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 1 GB en bfloat16, por lo que requiere alrededor de 1-2 GB de VRAM solo para los pesos del borrador.
- Hay que sumar la VRAM del modelo objetivo Qwen3-8B (unos 16 GB en bfloat16), que debe cargarse en paralelo para la generacion especulativa.
- GPU recomendadas: cualquier GPU con al menos 24 GB para ejecutar objetivo y borrador juntos en bfloat16 (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo si se cuantiza el modelo objetivo o se ejecuta en precision reducida; el borrador en si es muy ligero.
- Opciones de despliegue: solo el modelo PyTorch de referencia incluido con los pesos, mediante `transformers>=4.56` y `trust_remote_code=True`. No esta preparado para SGLang ni vLLM.
- Latencia y throughput: no disponibles. La model card advierte que con muchos pasos de Euler el borrador es considerablemente mas lento que FlashMap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashMap-Qwen3-8B-Teacher | aprox. 500 M | no disponible | Profesor/referencia de flujo | Apache-2.0 (pesos), MIT (codigo) | Hugging Face, solo PyTorch de referencia |
| FlashMap-Qwen3-8B | no disponible | no disponible | Drafter destilado para Qwen3-8B | no disponible en esta ficha | Hugging Face |
| EAGLE (familia) | variable, tipicamente <1B | heredado del objetivo | Drafter autoregresivo | variable segun variante | Hugging Face, integrado en vLLM/SGLang |
| Medusa | variable, cabezas adicionales | heredado del objetivo | Cabezas de prediccion multiple | variable segun variante | Hugging Face, integrado en frameworks de inferencia |

La comparacion directa con EAGLE y Medusa es aproximada: son familias de tecnicas de decodificacion especulativa con distintas formulaciones (autoregresiva frente a denoising por flujo) y no se dispone de metricas comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto de forma autonoma ni responde a instrucciones; solo produce tokens borrador para Qwen3-8B.
- Requiere cargar el modelo objetivo Qwen3-8B en memoria, lo que dispara los requisitos de hardware muy por encima de su propio tamano.
- No esta integrado en SGLang ni vLLM; solo funciona con el codigo PyTorch de referencia, lo que limita su uso en produccion.
- Con muchos pasos de Euler (hasta 32) el borrado es lento, segun advierte la propia model card.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que el modelo objetivo verifica cada token; el riesgo se traslada a una baja tasa de aceptacion si el borrador es de mala calidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: no se especifican; dependen del comportamiento de Qwen3-8B y de los datos de entrenamiento del borrador.
- Restricciones de licencia: los pesos son Apache-2.0 y el codigo MIT, pero el uso comercial en produccion no esta soportado por la infraestructura de despliegue disponible.
- El nombre puede inducir a error: el checkpoint real tiene unos 500 M de parametros, no 8B; el sufijo hace referencia al modelo objetivo.
- Publicado como referencia de investigacion; el autor no garantiza soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j-shen/FlashMap-Qwen3-8B-Teacher
- Drafter destilado: https://huggingface.co/j-shen/FlashMap-Qwen3-8B
- Codigo de referencia (rama teacher): https://github.com/al-jshen/flashmap/tree/teacher
- Paper: https://arxiv.org/abs/2610.24365
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/mlabonne/open-perfectblend
