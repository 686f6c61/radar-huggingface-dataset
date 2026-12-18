# burinresearch/Qwen3.5-0.8B-Concise-Reasoning-SFT

## Resumen

burinresearch/Qwen3.5-0.8B-Concise-Reasoning-SFT es un checkpoint de investigacion obtenido mediante fine-tuning supervisado (SFT) sobre Qwen/Qwen3.5-0.8B, un modelo de texto de 752.393.024 parametros publicado por el equipo Qwen bajo licencia Apache-2.0. El fine-tune lo desarrolla burinresearch con TrainLM y su objetivo declarado es estudiar la eficiencia de razonamiento bajo un presupuesto fijo de tokens de salida, seleccionando las trazas correctas mas cortas generadas por el propio modelo base.

La propuesta es acotada: en modo thinking y con un limite de 16.384 tokens generados, el checkpoint mejora de forma clara al modelo padre (37,82% a 60,54% en el agregado GSM8K + ARC-Challenge, con una reduccion de tokens de razonamiento de 12.723,2 a 9.376,8 de media). Sin embargo, el propio autor advierte de que el modo non-thinking por defecto del modelo padre es igual o mejor que este fine-tune en la mayoria de pruebas, por lo que su utilidad practica se limita a escenarios donde se necesita razonamiento explicito con un presupuesto de salida ajustado en un modelo de menos de mil millones de parametros.

Es relevante ahora porque documenta un caso de estudio reproducible sobre eficiencia de razonamiento en modelos pequenos, con auditoria independiente, informe tecnico y trazabilidad del dataset incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (qwen3_5_text), con seis capas de atencion completa; el resto de detalles arquitectonicos no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento aplico un cap de entrada de 4.608 tokens; la evaluacion uso un cap de generacion de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parametros con modo thinking y non-thinking seleccionable mediante la plantilla de chat. El fine-tune actualizo unicamente los tensores de proyeccion q/k/v/o de las seis capas de atencion completa, en una sola epoca; una verificacion por hashing independiente confirmo 24 tensores modificados y 296 sin cambios. El resto de los pesos queda congelado respecto al modelo padre.

El proceso de entrenamiento muestreo cuatro trayectorias en modo thinking por prompt desde un pool de 512 prompts de GSM8K y ARC, y selecciono la traza completa correcta mas corta para cada uno de los 295 prompts con respuesta elegible. El cap de entrada de 4.608 tokens recorto 165 secuencias seleccionadas. No se menciona en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion adicionales. El repositorio incluye el tokenizador y la plantilla originales del modelo base.

## Capacidades

- Generacion de texto en ingles con soporte de modo thinking y modo non-thinking, conmutables mediante la plantilla de chat.
- Razonamiento de tipo cadena de pensamiento con etiquetas think, orientado a tareas de respuesta cerrada.
- Resolucion de problemas matematicos de primaria (GSM8K) y de razonamiento cientifico de opcion multiple (ARC-Challenge).
- Seguimiento de instrucciones evaluado con IFEval en modo estricto.
- Capacidad de responder en modo non-thinking con menos tokens que el modelo padre en el conjunto sintetico fresco (4.797 frente a 6.432 tokens, misma tasa de acierto 214/288).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico con presupuesto de salida acotado: en entornos donde el coste por token generado importa, el checkpoint resuelve problemas de aritmetica de varios pasos con una media de 9.376,8 tokens de razonamiento frente a los 12.723,2 del modelo padre, manteniendo una tasa de truncamiento del 30,63% frente al 58,01%.
- Evaluacion comparativa de tecnicas de eficiencia de razonamiento: el repositorio incluye informe tecnico, auditoria independiente, procedencia del dataset y scripts de reproduccion, lo que lo convierte en una referencia para validar metodologias de seleccion de trazas cortas.
- Investigacion sobre SFT selectivo de bajo coste: el fine-tune demuestra que actualizar solo 24 tensores de proyeccion de atencion en una epoca puede producir mejoras de mas de 20 puntos porcentuales en tareas de razonamiento cerrado, un patron replicable en modelos pequenos.
- Clasificacion y respuesta de opcion multiple cientifica: en ARC-Challenge alcanza 74,74% frente al 58,28% del padre, util en pipelines de evaluacion educativa o filtrado de preguntas.
- Bateria de pruebas de robustez y formato: con IFEval en modo estricto sube de 57,12% a 59,15%, sirviendo para validar el cumplimiento de instrucciones en modelos de menos de mil millones de parametros.
- Despliegue en entornos con VRAM limitada: con 752 millones de parametros y pesos safetensors de 1,5 GB en el repositorio, es viable en GPU de consumo para experimentos de razonamiento en local.

## Benchmarks y rendimiento

Evaluacion en BF16 con vLLM 0.34.0, thinking habilitado, temperature 1.0, top-p 0.95, top-k 20, presence penalty 1.5 y cap de 16.384 tokens generados para ambos modelos.

| Benchmark | Parent B0 | Fine-tune B2 |
|---|---:|---:|
| GSM8K test | 259/1.319 (19,64%) | 632/1.319 (47,92%) |
| ARC-Challenge test | 683/1.172 (58,28%) | 876/1.172 (74,74%) |
| GSM8K + ARC-Challenge | 942/2.491 (37,82%) | 1.508/2.491 (60,54%) |
| MMLU-Redux 2.0 subset | 428/1.140 (37,54%) | 617/1.140 (54,12%) |
| IFEval strict | 309/541 (57,12%) | 320/541 (59,15%) |

En el agregado GSM8K + ARC-Challenge la mejora es de +22,72 puntos porcentuales (McNemar emparejado exacto, p = 1,123 × 10⁻¹¹¹), con una caida de tokens de razonamiento de 12.723,2 a 9.376,8 y de truncamiento del 58,01% al 30,63%. De los 644 items nuevos correctos, 614 provenian de preguntas donde el padre se trunco. En los 1.008 items que ambos completaron, B0 obtuvo 913 aciertos y B2 894.

Comparacion con el modo non-thinking del modelo padre:

| Comparacion | Parent (non-thinking) | Este fine-tune |
|---|---:|---:|
| 192 items retenidos GSM8K + ARC | 118 (61,5%), 2.684 tokens | 112 (58,3%) thinking, 9.556 tokens; 104 (54,2%) non-thinking, 1.797 tokens |
| Suite sintetica fresca, 3 semillas × 96 | 214/288, 6.432 tokens | 150/288 thinking; 214/288 non-thinking, 4.797 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB solo de pesos, mas la cache KV; para 16.384 tokens de generacion conviene reservar al menos 4-6 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 0,8-1 GB de pesos; en 4 bits, unos 0,4-0,5 GB (estimacion propia, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, incluso en GPUs de gama media y en placas integradas con memoria unificada suficiente.
- Opciones de despliegue: el autor evaluo con vLLM 0.34.0; transformers es la libreria declarada en el Hub. Para motores alternativos (llama.cpp, Ollama, TGI) no hay datos publicados, y el autor advierte de que hay que verificar si implementan presence penalty y como despachan el interruptor de thinking.
- Latencia y throughput: no disponible. Solo se reporta el numero medio de tokens de razonamiento (9.376,8 en el agregado evaluado), no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (padre) | 752.393.024 | no disponible | Apache-2.0 | Hugging Face | GSM8K 19,64%, ARC-C 58,28%, agregado 37,82% en thinking; 61,5% en 192 items retenidos en non-thinking |
| burinresearch/Qwen3.5-0.8B-Concise-Reasoning-SFT | 752.393.024 | no disponible | Apache-2.0 | Hugging Face | GSM8K 47,92%, ARC-C 74,74%, agregado 60,54% en thinking; 58,3% en los mismos 192 items |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es contra el modelo padre; no se han publicado comparaciones con otros modelos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- El modo non-thinking por defecto del modelo padre es igual o mejor que este fine-tune en todas las pruebas realizadas: 61,5% frente a 58,3% (thinking) y 54,2% (non-thinking) en 192 items retenidos, y 214/288 frente a 150/288 (thinking) y 214/288 (non-thinking) en la suite sintetica fresca. Si solo se necesitan respuestas, el padre en non-thinking es mas preciso y mas barato.
- En non-thinking, el fine-tune empata con el padre en la suite fresca con un 25% menos de tokens, pero empeora en GSM8K (43 frente a 55 de 96, p = 0,036).
- La comparacion non-thinking de la suite fresca se anadio despues de conocer el resto de resultados, lo que introduce un sesgo de seleccion metodologico.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Los resultados describen tareas inglesas de respuesta cerrada y un subconjunto de IFEval; la precision varia con el formato de salida, el sistema de puntuacion, el modo de decodificacion, la semilla y el cap de generacion.
- La suite sintetica fresca cubre solo dos familias estrechas de razonamiento; la generalizacion a aplicaciones reales no esta demostrada.
- IFEval muestra una pequena sensibilidad a la aleatoriedad del evaluador.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; al ser un modelo de 752 millones de parametros, el riesgo de afirmaciones incorrectas es relevante y debe validarse en la aplicacion prevista.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. El autor indica que las licencias de las fuentes del dataset aparecen en el informe de procedencia.
- Para motores distintos de vLLM hay que comprobar la implementacion de presence penalty y el despacho del interruptor de thinking, ya que la evaluacion se hizo con vLLM 0.34.0.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/burinresearch/Qwen3.5-0.8B-Concise-Reasoning-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del README del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/README.md
- Informe tecnico: research/TECHNICAL_REPORT.md (ruta relativa dentro del repositorio)
- Auditoria independiente: research/AUDIT.md (ruta relativa dentro del repositorio)
- Procedencia del dataset: research/PROVENANCE.md (ruta relativa dentro del repositorio)
- Reproduccion: research/REPRODUCE.md (ruta relativa dentro del repositorio)
