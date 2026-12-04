# FURUILONG/loop-hsb-m0-atomic

## Resumen

Loop-HSB (`loop-hsb-m0-atomic`) es un modelo Transformer recurrente de latentes duales muy pequeno (4.088.320 parametros) desarrollado por Ruilong Fu (FURUILONG). Se presenta como la etapa 0 ("atomic base model") de un marco de investigacion llamado Spatio-Temporal Homomorphic Self-Bootstrapping (HSB) para modelos recurrentes diminutos. El modelo no es un LLM de proposito general: es un ejecutor de programas de una maquina virtual minima que predice el estado de cuatro registros (R0..R3) tras la ejecucion de una instruccion de ensamblador.

La arquitectura combina un Transformer recurrente con pesos compartidos (`LoopTRM`, 2 capas) y un cabezal de lectura autorregresivo causal de 4 pasos sobre un espacio de estados de registros Z16^4. Se entrena estrictamente con programas de una sola instruccion (horizonte H ≤ 1, sin bucles `WHILE_NZ`) durante 28 epocas con un curriculo que rompe simetrias, y alcanza un Exact Match del 100 % en esa tarea.

Su relevancia es fundamentalmente de investigacion: explora el razonamiento latente, el escalado de computo en inferencia mediante recurrencia (profundidad T configurable) y el auto-mejoramiento recursivo sin verificador. No esta pensado para produccion ni para tareas de lenguaje natural, y sus resultados fuera de la distribucion de entrenamiento (H ≥ 2) son practicamente nulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con pesos compartidos (`LoopTRM`), 2 capas, latentes duales, cabezal de lectura causal autorregresivo de 4 pasos sobre Z16^4 |
| Parametros totales | 4.088.320 (4,088 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre programas de una VM minima, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un Transformer recurrente de 2 capas con pesos compartidos entre iteraciones (`LoopTRM`), acoplado a un cabezal de lectura causal autorregresivo de 4 pasos que decodifica el estado de los cuatro registros sobre el espacio Z16^4. La recurrencia se controla mediante embeddings sinusoidales de paso, lo que permite escalar la profundidad de inferencia T en tiempo de test (se recomienda T = 3 para la evaluacion atomica H ≤ 1). El modelo se exporta con un modulo de inferencia autocontenido (`modeling_loophsb.py`) que solo requiere `torch`, `safetensors` y `huggingface_hub`.

El entrenamiento de la etapa 0 se realizo exclusivamente sobre programas de una sola instruccion (H ≤ 1, excluyendo bucles `WHILE_NZ`) durante 28 epocas con un curriculo de ruptura de simetria, alcanzando un Exact Match del 100,0 ± 0,0 % en tres semillas. Este checkpoint sirve como inicializacion compartida para las rondas posteriores de bootstrapping del marco HSB. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Ejecucion de una unica instruccion de ensamblador sobre una VM minima con cuatro registros (R0..R3), prediciendo el estado resultante de los registros.
- Razonamiento latente recurrente con profundidad de inferencia configurable (T) en tiempo de test.
- Decodificacion autorregresiva del estado de registros sobre Z16^4.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta limitado a H ≤ 1 en su distribucion de entrenamiento.
- Capacidades multilingues: no disponibles (no procesa lenguaje natural).
- Capacidades especiales: modo de razonamiento latente y recurrencia con pesos compartidos; sin vision ni audio.

## Casos de uso

- Investigacion en razonamiento latente: permite estudiar como un Transformer recurrente de pesos compartidos representa y actualiza estados discretos a lo largo de iteraciones, con una tarea controlada y verificable (prediccion de registros).
- Estudio de escalado de computo en inferencia: la profundidad T es un hiperparametro de test, lo que facilita experimentos sobre la relacion entre recurrencia y exactitud en tareas atomicas.
- Base de inicializacion para experimentos de auto-mejoramiento recursivo: el checkpoint esta disenado como punto de partida para las rondas de bootstrapping del marco HSB.
- Prototipado de ejecutores simbolicos diminutos: sirve como referencia para construir modelos que emulan instrucciones de una ISA minima en entornos de investigacion.
- Docencia y divulgacion: su tamano (4 M de parametros) y su modulo de inferencia autocontenido permiten reproducir el ejemplo de la model card en un portatil sin GPU dedicada.
- Evaluacion de tecnicas de curriculo y ruptura de simetria: el entrenamiento documentado (28 epocas, curriculo) es un caso de estudio reproducible para metodologia de entrenamiento en modelos diminutos.

## Benchmarks y rendimiento

Exact Match (media ± desviacion tipica, 3 semillas 42, 43 y 44, decodificacion greedy de una sola pasada):

| Horizonte | H=1 | H=2 | H=4 | H=6 | H=8 | H=12 | H=16 |
|---|---|---|---|---|---|---|---|
| Exact Match (%) | 100,0 ± 0,0 | 6,2 ± 1,8 | 0,2 ± 0,4 | 0,1 ± 0,1 | 0,0 ± 0,0 | 0,1 ± 0,1 | 0,0 ± 0,0 |

Expansion de soporte (τ = 0,7): H=2 `pass@64` = 6,7 ± 0,9 %; OOD H=4 `pass@64` = 0,0 ± 0,0 %.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,088 M de parametros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de memoria es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4090).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante el modulo `modeling_loophsb.py` o el export `LoopTRMHubModel` del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (ejecutores simbolicos recurrentes diminutos con auto-mejoramiento recursivo). Las alternativas habituales (LLMs de proposito general) no son comparables en tamano, tarea ni paradigma de entrenamiento.

## Limitaciones y advertencias

- Generalizacion practicamente nula fuera de H ≤ 1: el Exact Match cae al 6,2 % en H=2 y a valores cercanos a cero en H ≥ 4.
- El modelo no procesa lenguaje natural ni soporta tareas de generacion de texto, codigo o matematicas convencionales.
- No es adecuado para produccion: es un artefacto de investigacion de etapa 0.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo puede producir estados de registros incorrectos en programas fuera de su distribucion.
- Sesgos conocidos: no documentados; el entrenamiento se limita a programas de una instruccion de una ISA minima.
- Restricciones de licencia: licencia MIT, permite uso comercial, aunque el modelo no tiene aplicaciones comerciales realistas documentadas.
- Las capacidades de razonamiento multi-paso, tool calling y agentes no estan soportadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FURUILONG/loop-hsb-m0-atomic
- Checkpoint complementario: https://huggingface.co/FURUILONG/loop-hsb-m-final
- Coleccion: https://huggingface.co/collections/FURUILONG/loop-hsb-6b1148a9c63501f263a6ab1d
- Codigo: https://github.com/furuilon/loop-hsb
- Paper: https://github.com/furuilon/loop-hsb/blob/main/paper/main.pdf
