# makisekurisu123/cs433-p2-d14-rl-code

## Resumen

`cs433-p2-d14-rl-code` es el modelo final presentado por el usuario makisekurisu123 para el proyecto 2 del curso CS-433 de la EPFL, en su opcion por defecto ("Build Your Own LLM"). Se trata de un modelo tipo nanochat GPT de 399 millones de parametros, entrenado desde inicializacion aleatoria con un presupuesto de computo de 3e18 FLOPs, y ajustado con tecnicas de SFT, promediado de pesos (model soup) y aprendizaje por refuerzo orientado a codigo.

El modelo emplea una arquitectura transformer tipo GPT con 14 capas, anchura de 896 y 7 cabezas de atencion (7 KV heads), con una longitud de contexto de 1.024 tokens y un vocabulario de 32.768 tokens. Su entrenamiento se organizo en seis etapas documentadas en un ledger de computo, combinando datos de FineWeb, FineMath y CodeParrot en preentrenamiento, seguido de SFT en dos ramas y una fase final de RL sobre el dominio de codigo.

Su relevancia es fundamentalmente academica y educativa: sirve como referencia reproducible de un pipeline completo de entrenamiento de un LLM pequeno bajo restricciones estrictas de FLOPs, con resultados medidos en un suite de validacion de 638 problemas. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (nanochat GPT) |
| Parametros totales | 399 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), fichero `policy/model_000841.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat GPT: 14 capas, dimension de modelo 896, 7 cabezas de atencion con 7 KV heads (sin GQA, es decir, atencion multi-cabeza estandar) y vocabulario de 32.768 tokens. El entrenamiento se estructura en seis etapas con un ledger de computo explicito que suma 2.998e18 FLOPs (99,95% del presupuesto de 3e18):

- **Preentrenamiento**: 4.737 actualizaciones de 512 secuencias de 1.024 tokens, con mezcla de datos FineWeb/FineMath/CodeParrot en proporcion 20/40/40. Consume 2.830e18 FLOPs (94,34% del total).
- **SFT en dos ramas**: semillas 53201 y 53202, cada una con un padre de 457 actualizaciones a 512 posiciones (mezcla GSM8K:MBPP:TinyGSM:MetaMathQA = 8:16:2:1) y una cola de 25 actualizaciones a 192 posiciones. Consume 1.080e17 FLOPs (3,60%).
- **Promediado de pesos**: media uniforme de las dos ramas SFT, sin coste de computo adicional.
- **RL**: usando el script `scripts.chat_rl` del curso, solo en dominio de codigo, con 40.014.516 tokens y 841 actualizaciones, sin tokens de matematicas. Consume 6.034e16 FLOPs (2,01%).

Todos los datos provienen de los catalogos del curso, construidos con el pipeline del curso y descontaminados frente al suite de validacion. La etapa de RL no es bit-determinista, por lo que una reconstruccion reproduce el ledger y las huellas de datos pero no los pesos exactos.

## Capacidades

- Generacion de texto en ingles con contexto limitado a 1.024 tokens.
- Razonamiento aritmetico basico (84,00% de acierto en el subconjunto Arithmetic del suite de validacion).
- Resolucion de problemas matematicos de tipo Python Math (71,00% de acierto).
- Generacion de codigo Python en tareas sencillas, con rendimiento debil en programacion general (MBPP Easy 13,19%).
- Razonamiento multi-paso limitado, entrenado con mezclas de GSM8K, TinyGSM y MetaMathQA.
- Aprendizaje por refuerzo aplicado al dominio de codigo.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- **Evaluacion academica de pipelines de entrenamiento**: el modelo sirve como referencia reproducible para comparar recetas de preentrenamiento, SFT y RL bajo un presupuesto fijo de FLOPs, gracias al ledger de computo y a los manifiestos de datos incluidos en el repositorio.
- **Investigacion sobre model soup**: el promediado uniforme de dos ramas SFT es un caso de estudio concreto para medir el efecto del weight averaging en modelos pequenos, comparando contra las ramas individuales.
- **Estudio de RL en dominio de codigo**: la etapa de RL con 40 millones de tokens exclusivamente de codigo permite analizar el impacto del RL sobre tareas de programacion frente a matematicas, dado que no se usaron tokens de matematicas en esa fase.
- **Prototipado de tokenizadores y arquitecturas nanochat**: al incluir el tokenizador fijo del curso y un script `experiment.sh` que reconstruye el modelo desde cero, es util para validar infraestructura de entrenamiento antes de escalar a modelos mayores.
- **Benchmarking de tareas aritmeticas y de Python Math**: con un 84% en Arithmetic y un 71% en Python Math, puede emplearse como linea base en experimentos que midan mejoras de tecnicas de SFT o RL sobre modelos de menos de 500 millones de parametros.
- **Docencia y formacion**: el paquete incluye `submission.json`, `evaluation.json`, `data_card.json` y `data_manifest.json`, lo que facilita reproducir la evaluacion con `python -m scripts.evaluate --submission <dir>` en un entorno de curso.

## Benchmarks y rendimiento

Resultados del suite de validacion del curso (638 problemas, decodificacion greedy con el solver oficial):

| Subconjunto | Precision |
|---|---:|
| Arithmetic | 84,00% |
| GSM8K Easy | 44,22% |
| Python Math | 71,00% |
| MBPP Easy | 13,19% |
| **Puntuacion final** | **53,10%** |

Siete replicas de la misma receta promedian 51,43% con desviacion estandar de 1,69. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 399 millones de parametros en precision completa (fp32) se situa en torno a 1,6 GB de pesos; en fp16/bf16 aproximadamente 0,8 GB; en cuantizacion de 8 bits unos 0,4 GB y en 4 bits unos 0,2 GB. Estos calculos son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- **GPU recomendadas**: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16 o cuantizado; no se requieren A100 ni H100.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- **Opciones de despliegue**: el repositorio esta disenado para el codigo del curso (`scripts.evaluate`, `scripts.chat_rl`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| cs433-p2-d14-rl-code | 399M | 1.024 | MIT | Hugging Face (repo 1,1 GB) | Entrenado desde cero con 3e18 FLOPs, solo ingles |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face | Referencia clasica de transformers pequenos |
| GPT-2 medium | 355M | 1.024 | MIT | Hugging Face | Tamano comparable, entrenamiento no documentado en FLOPs |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Multilingue, contexto mucho mayor, entrenamiento a gran escala |

La comparacion con GPT-2 medium y Qwen2.5-0.5B es aproximada: no se han publicado resultados de benchmarks comunes en la informacion disponible para establecer una comparativa de rendimiento directa.

## Limitaciones y advertencias

- **Modelo de curso**: el propio autor indica que no esta pensado para ningun uso fuera del curso. Es un modelo pequeno ajustado sobre un suite de validacion de 638 problemas que tambien se uso para seleccion de modelo.
- **Rendimiento debil en programacion general**: MBPP Easy se queda en 13,19%, lo que lo hace inadecuado para tareas reales de generacion de codigo.
- **Contexto muy limitado**: 1.024 tokens restringen drasticamente conversaciones multi-turno, documentos largos y razonamiento con cadenas extensas.
- **Solo ingles**: el modelo esta entrenado exclusivamente en ingles; no hay soporte multilingue.
- **Riesgo de alucinacion**: al ser un modelo de 399M entrenado con un presupuesto reducido, la generacion de hechos es poco fiable fuera de los dominios de entrenamiento (matematicas y codigo basico).
- **Reproducibilidad parcial**: la etapa de RL no es bit-determinista, por lo que reconstruir el modelo no reproduce los pesos exactos, solo el ledger y las huellas de datos.
- **Licencia MIT**: permite uso comercial sin restricciones, pero las limitaciones tecnicas hacen que no sea recomendable en produccion.
- **Cuantizacion no documentada**: no se han publicado recetas de cuantizacion ni pesos en formato GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/makisekurisu123/cs433-p2-d14-rl-code
- Codigo y runner de experimentos: https://github.com/OceanMarin/CS-433-Project2 (tag `v1.0-submission`)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
