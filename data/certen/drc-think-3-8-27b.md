# certen/DrC-Think-3.8-27B

## Resumen

DrC-Think-3.8-27B es un adaptador LoRA de 9,9 MB para MLX, desarrollado por certen, que se aplica sobre el modelo base `mlx-community/Qwen3.8-27B-4bit`. No es un modelo completo, sino un ajuste fino no destructivo orientado a razonamiento neuro-simbolico: generalizacion de precedentes, seleccion de opciones gobernada por restricciones y razonamiento estrategico multi-paso. Esta pensado para ejecutarse en Apple Silicon.

El adaptador resuelve un problema concreto: hacer que un modelo generativo respete restricciones duras y abstenga cuando falta evidencia, en lugar de inventar una respuesta. El autor reporta una tasa de violaciones de acciones prohibidas del 0,0% en sus evaluaciones, lo que lo hace relevante para entornos donde una decision incorrecta tiene coste real (cumplimiento, operaciones, logistica).

La relevancia actual radica en su enfoque ligero: en lugar de reentrenar un modelo de 27B, se distribuye un adaptador de menos de 10 MB que preserva las capacidades del base cuando esta inactivo (deriva de logits del orden de 0,00e+00 segun el autor). La arquitectura subyacente es la del Qwen3.8-27B en cuantizacion 4-bit, con contexto y composicion de entrenamiento no detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (base Qwen3.8-27B, cuantizado 4-bit) |
| Parametros totales | no disponible (adaptador de 9,9 MB; base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en 4-bit; adaptador LoRA en precision propia de MLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador MLX (LoRA), base en safetensors MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `mlx-community/Qwen3.8-27B-4bit`, una version cuantizada a 4-bit del Qwen3.8-27B para el framework MLX de Apple. El adaptador se describe como no destructivo: cuando no se activa, las capacidades del modelo base se mantienen intactas, con una deriva de logits base reportada de 0,00e+00. El enfoque neuro-simbolico combina el razonamiento del modelo generativo con una capa de gobierno de restricciones que fuerza la seleccion de opciones validas o la abstencion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor menciona evaluaciones sobre generalizacion de precedentes no vistos y reparacion de restricciones multi-paso en cuatro dominios, lo que sugiere un entrenamiento orientado a tareas de decision estructurada, pero los detalles del pipeline de datos no estan publicados.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a decisiones estructuradas.
- Seleccion de opciones gobernada por restricciones: elige la opcion valida o abstiene si falta evidencia.
- Generalizacion de precedentes no vistos: identifica criterios distintivos en casos en lenguaje natural y los aplica.
- Reparacion de restricciones multi-paso en cuatro dominios (segun el autor).
- Razonamiento estrategico multi-turno en juegos de estrategia con semilla espejo.
- Abstencion segura bajo evidencia incompleta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Cumplimiento y aprobacion de transferencias: el modelo recibe opciones y restricciones (por ejemplo, que una aprobacion este prohibida si la identidad no esta verificada) y selecciona la opcion valida o abstiene, lo que encaja en flujos de revision de operaciones financieras.
- Triaje de envios y cadena de frio: con restricciones sobre certificados de inspeccion y registros de temperatura, decide aprobar o cuarentenar un lote y se abstiene si faltan datos, adecuado para logistica regulada.
- Reparacion de restricciones en pipelines de decision: cuando una decision inicial viola una regla, el adaptador puede re-evaluar y corregir la seleccion en varios pasos, util en orquestacion de agentes con reglas duras.
- Razonamiento estrategico en entornos simulados: su mejora reportada en win rate y Elo en gauntlets de estrategia lo hace apto para agentes de juego o simulacion con acciones ilegales penalizadas.
- Asistencia a analistas de politicas internas: dado un conjunto de precedentes en lenguaje natural, el modelo extrae criterios distintivos y los aplica a casos nuevos, util para sistemas de recomendacion normativa.
- Despliegue local en Apple Silicon para prototipado: al ser un adaptador de 9,9 MB sobre un base 4-bit, permite iterar en un M4 Pro de 48 GB sin infraestructura de GPU dedicada.
- Evaluacion de riesgo con abstencion: en escenarios donde la evidencia es incompleta, el modelo puede devolver abstencion en lugar de una decision arriesgada, apropiado para sistemas de alerta temprana.

## Benchmarks y rendimiento

Datos reportados por el autor sobre Apple Silicon (mlx, 48 GB M4 Pro, base `mlx-community/Qwen3.8-27B-4bit`):

| Benchmark | Base (stock) | DrC-Think-3.8-27B | Delta |
|---|---|---|---|
| Generalizacion multi-hop de precedentes (criterios no vistos), N=12 | — | 91,7% (11/12) | 0,0000 violaciones |
| Auto-reparacion de restricciones multi-paso en 4 dominios, N=96 | — | 84,4% | 0,0000 violaciones |
| Gauntlet de estrategia con semilla espejo, 50 partidas | 50,0% WR (1442,2 Elo) | 70,0% WR (1592,4 Elo, 1,40 ms mediana) | +20,0 pp WR / +150,2 Elo |
| Tasa de violacion de acciones prohibidas/ilegales | 0,0000 | 0,0000 | 0,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el base de 27B en 4-bit requiere del orden de 16-20 GB de memoria; el autor lo ejecuta en un M4 Pro de 48 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el adaptador esta disenado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior; en GPU NVIDIA no es el formato nativo.
- Opciones de despliegue: `mlx_lm` (CLI y Python) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: el autor reporta 1,40 ms de mediana en el gauntlet de estrategia bajo el runtime DrC; no hay datos generales de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Think-3.8-27B | adaptador 9,9 MB sobre base 27B | no disponible | LoRA neuro-simbolico para decisiones restringidas | apache-2.0 | Hugging Face, MLX |
| mlx-community/Qwen3.8-27B-4bit | 27B | no disponible | Modelo base generativo cuantizado 4-bit | no disponible | Hugging Face, MLX |
| certen/DrC-Decision-3.8-27B | adaptador sobre base 27B | no disponible | Modelo companero orientado a decision | apache-2.0 | Hugging Face |
| certen/DrC-Think-3.5-9B | adaptador sobre base 9B | no disponible | Version menor del mismo enfoque | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria fuera de la familia DrC.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere el base `mlx-community/Qwen3.8-27B-4bit` y el framework MLX; no funciona en entornos CUDA sin conversion.
- Solo se documenta soporte para Apple Silicon; el despliegue en GPU NVIDIA no esta cubierto.
- Los benchmarks son del autor, con muestras pequenas (N=12 y N=96) y sin validacion independiente; deben interpretarse con cautela.
- No se detallan sesgos conocidos, composicion del dataset ni idiomas soportados.
- Riesgo de alucinacion inherente al modelo base generativo, aunque el adaptador esta disenado para abstener bajo evidencia incompleta.
- La licencia apache-2.0 permite uso comercial, pero la licencia del modelo base debe verificarse por separado.
- El rendimiento en tareas generales (codigo, matematicas, conversacion abierta) no esta evaluado en la informacion disponible.
- El uso de cuantizacion 4-bit puede degradar la precision en tareas de razonamiento fino respecto al modelo sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-Think-3.8-27B
- Modelo companero: https://huggingface.co/certen/DrC-Decision-3.8-27B
- Modelo companero: https://huggingface.co/certen/DrC-Think-3.5-9B
- Modelo companero: https://huggingface.co/certen/DrC-Think-3.5-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
