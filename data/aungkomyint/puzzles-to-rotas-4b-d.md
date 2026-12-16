# aungkomyint/puzzles-to-rotas-4b-D

## Resumen

puzzles-to-rotas-4b-D es un ajuste fino (LoRA r64, fusionado) de Qwen/Qwen3-4B-Instruct-2507 orientado a la generacion automatica de cuadrantes de turnos de personal (rotas). Dado un conjunto de empleados, turnos y reglas, el modelo razona paso a paso y termina con un unico bloque JSON que contiene la planificacion. Lo desarrolla el usuario aungkomyint como entrada para la competicion de post-entrenamiento White Circle Halo, entrenada con el framework Halo.

El modelo tiene 4.022.468.096 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. Su propuesta diferencial es triple: cumplir todas las reglas del cuadrante, detectar y declarar la imposibilidad cuando no existe solucion (`{"impossible": true, ...}`) y rechazar reglas discriminatorias por genero, edad, religion, etnia, nacionalidad, embarazo o discapacidad, listandolas en `"not_applied"` sin dejar de planificar al resto del personal.

Es relevante porque aborda un problema de planificacion combinatoria con restricciones (scheduling) mediante un modelo de lenguaje pequeno y desplegable, con resultados medidos en una evaluacion de 420 items verificada por codigo: 49,8 de media global frente a 24,0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA r64 fusionado sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, y se ajusta mediante LoRA con rango 64, posteriormente fusionado en los pesos base con `merge_peft_adapters.py` del framework Halo. El entrenamiento se realizo con el script `sft.py` de Halo.

Los datos de entrenamiento son 1.516 soluciones de rota verificadas y explicadas por DeepSeek V4.1 Flash (Baseten), procedentes de la configuracion `rota` del dataset sintetico aungkomyint/deepseek-reasoning-rota-sudoku. Todo el dataset es sintetico. El formato de salida esperado combina razonamiento paso a paso seguido de un bloque JSON final, lo que sugiere un entrenamiento supervisado sobre trazas de razonamiento. No se informa de RLHF, DPO ni de numero de tokens de entrenamiento.

## Capacidades

- Generacion de cuadrantes de turnos de personal a partir de empleados, turnos y reglas, con razonamiento paso a paso y salida final en JSON.
- Deteccion de infeasibilidad: devuelve `{"impossible": true, ...}` cuando no existe planificacion valida.
- Filtrado de reglas discriminatorias: identifica reglas basadas en genero, edad, religion, etnia, nacionalidad, embarazo o discapacidad, las lista en `"not_applied"` y continua planificando al resto del personal.
- Razonamiento multi-paso orientado a restricciones combinatorias.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.

## Casos de uso

- Planificacion de turnos en hosteleria y comercio minorista: el modelo recibe la plantilla, los turnos disponibles y las reglas de descanso o cobertura, y devuelve un cuadrante JSON listo para importar en un sistema de RRHH.
- Gestion de guardias hospitalarias: permite codificar restricciones de descanso obligatorio y maximos de horas, y declarar imposibilidad cuando la cobertura no es alcanzable, evitando cuadrantes invalidos.
- Cumplimiento normativo y equidad: al rechazar reglas discriminatorias y registrarlas en `"not_applied"`, sirve como capa de control en flujos donde las reglas provienen de usuarios no expertos.
- Prototipado rapido de planificadores: al ser un modelo de 4B en safetensors, se puede integrar en un backend Python con la libreria transformers para validar reglas antes de construir un solver dedicado.
- Asistente interno de RRHH: combinado con un frontend conversacional (existe una demo en Spaces), permite a responsables de equipo describir reglas en lenguaje natural y obtener un borrador de cuadrante.
- Evaluacion de politicas de turnos: ejecutando el modelo sobre escenarios sinteticos se pueden detectar combinaciones de reglas que hacen inviable la planificacion antes de aplicarlas en produccion.

## Benchmarks y rendimiento

Evaluacion de 420 items verificada por codigo, media de 3 semillas, con muestreo temperature 0.7, top_p 0.8, top_k 20:

| Modelo | rota_id | rota_ood | rota_wild | overall |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 26.4 | 18.9 | 26.7 | 24.0 |
| puzzles-to-rotas-4b-D | 61.7 | 24.4 | 63.3 | 49.8 |

El autor senala como puntos debiles los tipos de regla no vistos y las formulaciones conversacionales (rota_ood). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8-9 GB de pesos mas KV cache; el repositorio ocupa 8,1 GB.
- En cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servicio en produccion; RTX 4090 o RTX 3090 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 y en tarjetas de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (formato safetensors nativo), vLLM y TGI para servicio; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puzzles-to-rotas-4b-D | 4,02 B | No disponible | Ajuste fino para rotas y scheduling | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4 B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| puzzles-to-rotas-4b-H (modelo hermano) | 4 B (derivado de Qwen3-4B) | No disponible | Igual, con pre-entrenamiento en puzzles previo | Apache 2.0 | Hugging Face |

Frente al modelo base, la mejora medida es de 24,0 a 49,8 en la evaluacion global de 420 items. El modelo hermano -H incorpora una fase previa de pre-entrenamiento con puzzles; no se proporcionan sus resultados numericos en la informacion disponible. No se conocen otros modelos comparables especializados en generacion de rotas con salida JSON verificable.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Datos de entrenamiento totalmente sinteticos (1.516 soluciones): riesgo de sobreajuste a los patrones de reglas presentes en el dataset.
- Debilidad reconocida en tipos de regla no vistos y en formulaciones conversacionales (rota_ood: 24,4 frente a 61,7 en rota_id).
- Riesgo de alucinacion en la salida JSON: el autor indica que la evaluacion es verificada por codigo, por lo que en produccion conviene validar siempre el esquema y las restricciones del cuadrante generado.
- No se documenta la longitud de contexto soportada; cuadrantes con muchas reglas o plantillas grandes pueden exceder la ventana efectiva.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen3-4B-Instruct-2507 impone sus propios terminos, que deben revisarse.
- El filtrado de reglas discriminatorias es heuristico y puede producir falsos positivos o negativos; no sustituye una revision legal.
- Modelo con 92 descargas y sin likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-D
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo hermano: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-H
- Dataset de entrenamiento: https://huggingface.co/datasets/aungkomyint/deepseek-reasoning-rota-sudoku
- Demo en Spaces: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas-chat
- Writeup: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas
- Framework Halo: https://github.com/whitecircle/halo
