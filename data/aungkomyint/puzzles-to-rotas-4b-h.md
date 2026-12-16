# aungkomyint/puzzles-to-rotas-4b-H

## Resumen

puzzles-to-rotas-4b-H es un modelo de lenguaje de 4.022 millones de parametros desarrollado por aungkomyint, obtenido mediante ajuste fino supervisado (SFT) con LoRA sobre Qwen/Qwen3-4B-Instruct-2507. Su proposito es convertir la descripcion de un problema de planificacion de turnos (personal, turnos y reglas) en una rota de trabajo valida, razonando paso a paso y devolviendo un unico bloque JSON al final. Fue creado para la competicion de post-entrenamiento White Circle Halo y entrenado con la herramienta Halo.

El entrenamiento se realizo en dos etapas con adaptadores LoRA de rango 64 que posteriormente se fusionaron con los pesos base: primero con 12.000 trazas de puzzles (Sudoku, Rush Hour y Sokoban) y despues con 1.516 soluciones de rota verificadas. La hipotesis que evalua es si el razonamiento sobre puzzles transfiere a la resolucion de rotas, una tarea de planificacion con restricciones.

Es relevante porque aborda un problema practico de automatizacion de horarios con requisitos de equidad, incluyendo la deteccion de reglas discriminatorias y de escenarios sin solucion. El modelo tiene 4.022.468.096 parametros, licencia Apache 2.0 y esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. El ajuste se realizo con SFT en dos etapas, cada una con LoRA de rango 64, usando el script `scripts/training/sft.py` de Halo y fusionando los adaptadores con `scripts/after_training/merge_peft_adapters.py`.

La primera etapa (puzzles) empleo 12.000 trazas: 957 Sudokus explicados por DeepSeek V4.1 Flash (dos pasadas), donde cada explicacion se conservaba solo si sus colocaciones coincidian paso a paso con un solver verificado; 4.086 Sudokus explicados mediante plantillas verificadas; y 6.000 trazas de Rush Hour y Sokoban. La segunda etapa (rotas) uso 1.516 soluciones de rota verificadas generadas por DeepSeek V4.1 Flash a traves de Baseten, el mismo conjunto de datos que su modelo hermano puzzles-to-rotas-4b-D. Todos los datos son sinteticos.

El modelo debe razonar paso a paso, respetar todas las reglas, responder `{"impossible": true, ...}` cuando no exista horario factible y rechazar reglas que traten a alguien de forma diferente por genero, edad, religion, etnia, nacionalidad, embarazo o discapacidad, listandolas en `"not_applied"`.

## Capacidades

- Razonamiento paso a paso sobre restricciones de planificacion de turnos.
- Generacion de rotas de personal en formato JSON a partir de personal, turnos y reglas.
- Deteccion de instancias sin solucion factible y respuesta estructurada con `{"impossible": true, ...}`.
- Identificacion y rechazo de reglas discriminatorias, registrandolas en el campo `"not_applied"`.
- Generacion de texto conversacional en ingles.
- Capacidad de seguimiento de instrucciones estructuradas con salida JSON.
- No se documenta soporte de tool calling, modo thinking, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Planificacion de turnos en comercio minorista: dado un equipo, turnos y reglas de descanso, el modelo produce una rota en JSON que puede validarse automaticamente antes de publicarla.
- Gestion de horarios en atencion sanitaria: permite introducir restricciones de cobertura y equidad, y devuelve `"impossible": true` cuando las reglas son contradictorias, evitando asignaciones invalidas.
- Auditoria de politicas de equidad: si una regla asigna turnos por genero, edad o religion, el modelo la marca en `"not_applied"` y continua con las reglas validas, lo que facilita revisiones de cumplimiento.
- Prototipado de sistemas de scheduling: su salida JSON estructurada encaja en pipelines que validan la rota con un solver independiente antes de aplicarla.
- Generacion de borradores de rota para revision humana: el razonamiento intermedio permite a un responsable revisar el criterio seguido antes de aprobar el horario.
- Evaluacion de transferencia de razonamiento: sirve como caso de estudio para investigadores que analizan si el entrenamiento en puzzles mejora tareas de planificacion, con resultados publicados en un eval de 420 items.

## Benchmarks y rendimiento

Evaluacion de 420 items verificada por codigo (3 semillas):

| Modelo | rota_id | rota_ood | rota_wild | overall |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 26.4 | 18.9 | 26.7 | 24.0 |
| D (sin etapa de puzzles) | 61.7 | 24.4 | 63.3 | 49.8 |
| puzzles-to-rotas-4b-H (este modelo) | 61.1 | 21.4 | 65.2 | 49.2 |

Configuracion de muestreo: temperature 0.7, top_p 0.8, top_k 20. El modelo H obtiene la mejor puntuacion en `rota_wild` (prompts reformulados) y empata con D en `rota_id`, pero es mas debil en `rota_ood` (lugares de trabajo y tipos de regla no vistos). Resuelve el 0% de los puzzles retenidos: el entrenamiento en puzzles no enseno al modelo a resolver puzzles.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB para los pesos, mas overhead de contexto y activaciones; el repositorio ocupa 8,1 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con mayor throughput; RTX 4090 (24 GB) suficiente para fp16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion a 4 bits, en GPUs de 8 GB o superiores (aunque el modelo no publica pesos cuantizados).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; al ser un transformer Qwen3 estandar, es compatible con el ecosistema habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puzzles-to-rotas-4b-H | 4.022 M | No disponible | Rotas con razonamiento (etapa puzzles + rotas) | Apache 2.0 | Hugging Face |
| puzzles-to-rotas-4b-D | 4.022 M (misma base) | No disponible | Rotas sin etapa de puzzles | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |

En el eval de 420 items, H y D empatan en `rota_id` (61,1 frente a 61,7) y `overall` (49,2 frente a 49,8), mientras que H gana en `rota_wild` (65,2 frente a 63,3) y pierde en `rota_ood` (21,4 frente a 24,4). Ambos superan ampliamente a la base Qwen3-4B-Instruct-2507 (overall 24,0).

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion en reglas o restricciones no presentes en la entrada; la salida JSON debe validarse con un solver independiente en produccion.
- Rendimiento debil en lugares de trabajo y tipos de regla no vistos (`rota_ood` 21,4), lo que limita su generalizacion fuera del dominio de entrenamiento.
- El entrenamiento en puzzles no logro que el modelo resuelva puzzles (0% en puzzles retenidos), por lo que no debe usarse como solver de Sudoku, Rush Hour o Sokoban.
- Todos los datos de entrenamiento son sinteticos, lo que puede introducir sesgos de distribucion respecto a rotas reales.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se creo para una competicion y no se documentan garantias de robustez en produccion.
- Longitud de contexto y opciones de cuantizacion no documentadas; conviene verificar la configuracion de Qwen3-4B-Instruct-2507 antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-H
- Modelo hermano: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-D
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de rotas y Sudoku: https://huggingface.co/datasets/aungkomyint/deepseek-reasoning-rota-sudoku
- Dataset de trazas de puzzles: https://huggingface.co/datasets/aungkomyint/reasoning-traces-puzzles
- Demo: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas-chat
- Writeup: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas
- Herramienta Halo: https://github.com/whitecircle/halo
