# MisakiTaro0414/floodgates

## Resumen

Floodgates es un conjunto de siete adaptadores drafter de decodificacion especulativa publicados por MisakiTaro0414 junto al articulo "Looped Models are Fast Multi-Token Predictors" (arXiv:2611.33896, 2026). No es un modelo base generativo autonomo, sino un paquete de pesos auxiliares: cada carpeta contiene un fichero `drafter.pt` con adaptadores de bajo rango (LoRA) y una embedding de mascara, mas un `args.json` con los argumentos de entrenamiento. Se usan junto al codigo del repositorio GitHub del autor para acelerar la inferencia de modelos base con arquitecturas recurrentes o iteradas (looped).

Los drafters cubren siete modelos base: cuatro variantes de la familia Ouro de ByteDance (1.4B, 2.6B y sus versiones Thinking), dos modelos recurrentes derivados de Llama (Recurrent-Llama-3.2 y Recurrent-TinyLlama-3T) y huginn-0125. El objetivo es aprovechar que los modelos looped o recurrentes pueden predecir varios tokens por paso, y entrenar un drafter ligero que proponga candidatos que el modelo base verifica en paralelo, reduciendo la latencia de decodificacion sin cambiar la distribucion de salida del modelo original.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como tecnica estandar para reducir latencia en produccion, y este trabajo extiende la idea a arquitecturas no estandar (looped/recurrentes) donde los drafters convencionales no funcionan directamente. El repositorio pesa 2,2 GB en total y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de bajo rango + embedding de mascara sobre modelos base looped/recurrentes (Ouro, Recurrent-Llama, Recurrent-TinyLlama, Huginn) |
| Parametros totales | No disponible (depende del modelo base; repo de 2,2 GB para siete drafters) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`drafter.pt`) + `args.json` |

## Arquitectura y entrenamiento

Floodgates no entrena un transformer completo, sino drafters especulativos acoplados a modelos base concretos. Cada drafter combina adaptadores LoRA de bajo rango con una embedding de mascara, lo que sugiere un mecanismo de prediccion multi-token condicionado por posicion o mascara dentro del bucle de iteracion del modelo base. El entrenamiento se realizo por separado para cada uno de los siete modelos base, con argumentos registrados en `args.json`.

La innovacion tecnica central del trabajo asociado es explotar la naturaleza iterada de los modelos looped: al ejecutar varias iteraciones del mismo bloque, el modelo puede emitir varios tokens por paso de verificacion, y el drafter aprende a proponer esos tokens candidatos. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Decodificacion especulativa multi-token sobre modelos base looped y recurrentes.
- Aceleracion de inferencia greedy (el script de referencia es `scripts/bench_greedy.sh`).
- Compatibilidad con tareas de razonamiento matematico (el ejemplo de la model card usa `TASK=gsm8k`).
- Integracion con siete modelos base distintos, incluidas variantes con modo de razonamiento (Thinking) de la familia Ouro.
- No es un modelo de proposito general: no genera texto por si solo, requiere el modelo base y el codigo del repositorio.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion con modelos Ouro: desplegar `floodgates-Ouro-1.4B` o `floodgates-Ouro-2.6B` junto al modelo base para reducir la latencia por token en tareas de generacion greedy, manteniendo la salida del modelo original.
- Evaluacion de razonamiento matematico: usar el script `bench_greedy.sh` con `TASK=gsm8k` para medir el impacto del drafter en exactitud y velocidad sobre GSM8K.
- Servicio de chat de baja latencia con modelos Thinking: emplear los drafters `Ouro-1.4B-Thinking` y `Ouro-2.6B-Thinking` para acelerar la fase de razonamiento de modelos con modo thinking, donde la generacion es larga y la latencia importa.
- Investigacion en decodificacion especulativa: comparar el rendimiento de drafters LoRA sobre arquitecturas recurrentes (Recurrent-Llama-3.2, Recurrent-TinyLlama-3T) frente a drafters convencionales sobre transformers estandar.
- Experimentos con modelos Huginn: utilizar `floodgates-huginn-0125` para estudiar la prediccion multi-token en arquitecturas con recursion, un nicho con pocas herramientas publicas.
- Reproducibilidad de resultados del paper: descargar los siete checkpoints con `scripts/download_checkpoints.sh` y reproducir las cifras del articulo arXiv:2611.33896 en un entorno controlado.
- Prototipado en entornos con GPU limitada: al ser adaptadores de bajo rango, el coste de memoria adicional sobre el modelo base es reducido, lo que facilita probar la tecnica en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia el script `scripts/bench_greedy.sh` y la tarea GSM8K como ejemplo de evaluacion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo completo ocupa 2,2 GB, pero la memoria de inferencia depende del modelo base (Ouro-1.4B, Ouro-2.6B, Recurrent-Llama-3.2, Recurrent-TinyLlama-3T, Huginn) y del drafter LoRA adicional.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de los modelos base (1,4B a 2,6B en la familia Ouro), caben previsiblemente en GPUs consumer de gama alta (RTX 3090/4090) con cuantizacion o en precision completa en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: probable para los modelos base de 1,4B y 2,6B, aunque no hay datos oficiales de VRAM en la model card.
- Opciones de despliegue: el flujo oficial es el repositorio GitHub del autor con scripts bash (`download_checkpoints.sh`, `bench_greedy.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Floodgates (este) | Drafters especulativos LoRA para modelos looped/recurrentes | No disponible (adaptadores sobre base de 1,4B-2,6B y otros) | Heredado del base | Apache 2.0 | Hugging Face + GitHub |
| Drafters EAGLE / Medusa | Cabezas o adaptadores especulativos para transformers estandar | Tipicamente cientos de millones | Heredado del base | Varía por implementacion | Amplia en Hugging Face |
| ByteDance/Ouro-1.4B y Ouro-2.6B | Modelos base looped | 1,4B / 2,6B | No disponible | No disponible en esta ficha | Hugging Face |

La diferencia clave de Floodgates frente a drafters convencionales como EAGLE o Medusa es su orientacion a arquitecturas looped y recurrentes, donde los mecanismos de prediccion multi-token estandar no aplican directamente.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base correspondiente y el codigo del repositorio GitHub para funcionar.
- Sin datos publicados de benchmarks, latencia ni throughput en la informacion disponible; no se puede verificar la ganancia real de velocidad.
- Idiomas soportados no disponibles; la cobertura linguistica dependera del modelo base.
- Riesgo de alucinacion: heredado del modelo base, ya que la decodificacion especulativa preserva la distribucion de salida del modelo original si la verificacion es exacta.
- Restricciones de licencia: Apache 2.0 para los drafters, pero el uso comercial depende tambien de la licencia de cada modelo base (Ouro, Recurrent-Llama-3.2, Recurrent-TinyLlama-3T, huginn-0125), que debe verificarse por separado.
- Proyecto con 0 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario limitados.
- La integracion depende de scripts bash y de un formato propio (`drafter.pt` + `args.json`), sin soporte documentado en frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/MisakiTaro0414/floodgates
- Repositorio GitHub: https://github.com/MisakiTaro0414/floodgates
- Articulo arXiv: https://arxiv.org/abs/2611.33896
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B
- Modelo base ByteDance/Ouro-2.6B: https://huggingface.co/ByteDance/Ouro-2.6B
- Modelo base ByteDance/Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Modelo base ByteDance/Ouro-2.6B-Thinking: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Modelo base smcleish/Recurrent-Llama-3.2-train-recurrence-32: https://huggingface.co/smcleish/Recurrent-Llama-3.2-train-recurrence-32
- Modelo base smcleish/Recurrent-TinyLlama-3T-train-recurrence-32: https://huggingface.co/smcleish/Recurrent-TinyLlama-3T-train-recurrence-32
- Modelo base tomg-group-umd/huginn-0125: https://huggingface.co/tomg-group-umd/huginn-0125
