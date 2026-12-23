# Carangueijo-Labs/Super-Carangas-0.8B

## Resumen

Super-Carangas-0.8B es un modelo de generacion de texto de 0,8 mil millones de parametros desarrollado por Carangueijo Labs, especializado en portugues de Brasil y disenado para ejecutarse en dispositivos de borde como smartphones, portatiles de poca RAM y hardware sin GPU dedicada. Parte del modelo base Qwen/Qwen3.5-0.8B y se construye mediante una fusion de pesos en espacio de parametros ("Trinity Soup") que combina el modelo base con dos variantes destiladas de la familia Carangas.

Su relevancia reside en el enfoque de destilacion y fusion orientado a un modelo extremadamente ligero (489 MB en GGUF Q4_K_M y 424 MB en MLX 4-bit) que mejora de forma medible al modelo base en tareas en portugues y en razonamiento matematico, con una ganancia media de +3,69 puntos porcentuales en una suite de 10 benchmarks en BF16. La licencia Apache-2.0 facilita su uso comercial y su integracion en aplicaciones moviles offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (aproximadamente 0,75 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (489,3 MB), MLX 4-bit (424 MB), MLX 8-bit, BF16 |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3.5-0.8B y se obtiene por fusion de pesos en espacio de parametros, sin entrenamiento adicional desde cero. La fusion "Trinity Soup" combina tres componentes con pesos explicitos: 0,40 x Qwen/Qwen3.5-0.8B (ancla base para seguimiento de instrucciones y estabilidad), 0,30 x Carangas-0.8B v1 (destilacion KL con el mismo tokenizador desde Qwen3.8-27B) y 0,30 x Carangas-0.8B v2-Muse (destilacion con doble profesor, incluyendo ULD entre tokenizadores con Muse-Glimmer-1.5).

El autor reporta que esta fusion de tres vias supera a cada componente individual y a todas las fusiones WSP de dos vias evaluadas, con una mejora media de +3,69 pp sobre Qwen3.5-0.8B en la suite completa de 10 benchmarks en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento de los modelos destilados ni la composicion de los datasets, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K-EN y GSM8K-PT).
- Generacion de codigo (evaluado en MBPP+ y HumanEval+).
- Conocimiento general y academico en portugues (ENEM, BLUEX, OAB) y en ingles (MMLU-Pro).
- Seguimiento de instrucciones (IFEval-EN y IFEval-PT).
- Modo de razonamiento desactivable mediante el parametro `enable_thinking` en la plantilla de chat (etiquetas think de la familia Qwen3.5).
- Ejecucion offline en dispositivos de borde y moviles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional offline en moviles: con 489 MB en GGUF Q4_K_M, el modelo puede embeberse en aplicaciones Android o iOS para responder en portugues de Brasil sin conexion a red, manteniendo un tamano compatible con telefonos de gama media.
- Tutoria educativa en portugues: los resultados en ENEM (50,87% en BF16, 49,20% en Q4_K_M) y BLUEX (44,00% en BF16) lo hacen util como apoyo para preguntas de examen de acceso a la universidad brasileña en entornos sin conectividad.
- Generacion de codigo asistida en portatiles de poca RAM: con 0,75 B de parametros y 424 MB en MLX 4-bit, puede ejecutarse en Mac con Apple Silicon para autocompletado y explicacion de fragmentos de codigo en proyectos pequenos.
- Procesamiento de texto en dispositivos IoT o Raspberry Pi: el formato GGUF con llama.cpp permite desplegar el modelo en hardware ARM de bajo consumo para tareas de clasificacion, resumen o extraccion de informacion en portugues.
- Educacion juridica basica en portugues: los resultados en OAB (36,97% en BF16) lo posicionan como herramienta de apoyo para preguntas de derecho brasileño, siempre con supervision humana.
- Prototipado rapido de chatbots en portugues: la licencia Apache-2.0 y el soporte en transformers, llama.cpp y Ollama facilitan iterar sobre aplicaciones conversacionales sin costes de licencia.
- Filtrado y normalizacion de texto en portugues de Brasil: el modelo puede usarse en pipelines de preprocesamiento para tareas de reescritura o correccion ligera en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en BF16 con `thinking=OFF`, vLLM en modo greedy, segun la model card:

| Benchmark | Qwen3.5-0.8B | Carangas-0.8B (v1) | Super-Carangas-0.8B | Delta vs Base |
|---|---:|---:|---:|---:|
| ENEM (1.431) | 42,49% | 46,89% | 50,87% | +8,38 pp |
| BLUEX (809) | 38,20% | 40,67% | 44,00% | +5,80 pp |
| OAB (1.090) | 27,69% | 36,11% | 36,97% | +9,28 pp |
| GSM8K-EN (1.319) | 51,10% | 58,53% | 59,82% | +8,72 pp |
| GSM8K-PT (1.295) | 37,92% | 48,03% | 49,73% | +11,81 pp |
| MMLU-Pro (2.000) | 18,30% | 11,35% | 22,70% | +4,40 pp |
| MBPP+ (378) | 36,51% | 43,92% | 39,95% | +3,44 pp |
| HumanEval+ (164) | 29,27% | 34,15% | 29,27% | 0,00 pp |
| IFEval-EN (541) | 51,02% | 31,24% | 42,33% | -8,69 pp |
| IFEval-PT (300) | 42,67% | 39,00% | 36,33% | -6,34 pp |
| Media 10 | 37,51% | 38,99% | 41,20% | +3,69 pp |

Resultados en cuantizacion GGUF Q4_K_M (489,3 MB, llama.cpp con Metal):

| Modelo (Q4_K_M) | Tamano | ENEM | BLUEX | MBPP+ | HumanEval+ | GSM8K-PT |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B Q4_K_M | 508 MB | 41,65% | 37,58% | 32,01% | 24,39% | 33,28% |
| Carangas-0.8B v1 Q4_K_M | 510 MB | 41,65% | 34,36% | 44,71% | 31,10% | 43,47% |
| Super-Carangas-0.8B Q4_K_M | 489 MB | 49,20% | 44,25% | 38,62% | 22,56% | 42,70% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16 (por el tamano del repo de 1,5 GB), unos 489 MB en GGUF Q4_K_M y 424 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, Apple Silicon M1 o superior) puede ejecutarlo con holgura; tambien funciona en CPU.
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer actual e incluso en telefonos moviles y Raspberry Pi.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama, LM Studio y MLX en Apple Silicon; el autor menciona vLLM para evaluacion en BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Super-Carangas-0.8B | 0,75 B | No disponible | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen3.5-0.8B | 0,75 B (aproximado) | No disponible | No disponible en la informacion | Hugging Face |
| Carangas-0.8B v1 | 0,8 B (aproximado) | No disponible | No disponible en la informacion | Hugging Face (Carangueijo Labs) |

En rendimiento, Super-Carangas-0.8B supera a Qwen3.5-0.8B en 8 de los 10 benchmarks BF16 evaluados, con una mejora media de +3,69 pp. Frente a Carangas-0.8B v1, mejora en la mayoria de tareas en portugues y matematicas, aunque v1 obtiene mejores resultados en MBPP+ (43,92% vs 39,95%) y HumanEval+ (34,15% vs 29,27%) en BF16. No se dispone de datos comparativos con otros modelos de tamano similar fuera de la familia.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de seguimiento de instrucciones: IFEval-EN cae 8,69 pp y IFEval-PT cae 6,34 pp respecto al modelo base, lo que indica que la fusion sacrifica adherencia estricta a instrucciones en favor de otras capacidades.
- Conocimiento general limitado: MMLU-Pro en 22,70% en BF16 refleja la capacidad reducida de un modelo de 0,75 B para conocimiento enciclopedico.
- Generacion de codigo debil: HumanEval+ se mantiene en 29,27% en BF16 (sin mejora sobre el base) y baja a 22,56% en Q4_K_M.
- Riesgo de alucinacion: como todo modelo de menos de mil millones de parametros, la probabilidad de fabricar datos es alta, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el entrenamiento orientado a portugues de Brasil puede introducir sesgos culturales y linguisticos regionales.
- Cobertura idiomatica limitada: solo portugues e ingles; no se garantiza un rendimiento aceptable en otras lenguas.
- Contexto no documentado: la longitud de contexto no se especifica en la model card, lo que dificulta planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B por si imponen requisitos adicionales.
- Caveat de produccion: la cuantizacion Q4_K_M reduce el rendimiento en HumanEval+ (de 29,27% a 22,56%) y en GSM8K-PT (de 49,73% a 42,70%), por lo que en tareas sensibles conviene usar BF16 o MLX 8-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
- GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-GGUF
- MLX 4-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-MLX-4bit
- MLX 8-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-MLX-8bit
- Space del proyecto Carangas: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Organizacion Carangueijo Labs: https://huggingface.co/Carangueijo-Labs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
