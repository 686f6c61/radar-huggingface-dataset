# asm3515/gpt-neo-125m-agnews-full

## Resumen

`asm3515/gpt-neo-125m-agnews-full` es un ajuste fino completo del modelo `EleutherAI/gpt-neo-125m`, publicado por Ajinkya Shekhar More (usuario `asm3515`) como parte de su tesis de máster en la Universidad de Purdue. El modelo resuelve una tarea concreta de clasificación de texto: recibe titulares y resúmenes de noticias en inglés y predice una de cuatro categorías temáticas (World, Sports, Business y Sci/Tech) definidas en el conjunto de datos AG News.

Técnicamente es un transformer autorregresivo de 125.201.664 parámetros (arquitectura GPT-Neo, con atención densa estándar) reaprovechado como clasificador de secuencias mediante ajuste fino supervisado, en lugar de usarse para generación libre. Su interés no reside en la capacidad generativa, sino en el papel que desempeña dentro de una investigación sobre robustez adversarial: el autor lo emplea como línea base de ajuste completo para comparar su vulnerabilidad frente a ataques de perturbación de texto con la de variantes entrenadas con métodos PEFT como LoRA.

La relevancia actual del modelo es, por tanto, metodológica: es una línea base reproducible y ligera (0,5 GB en el repositorio) que alcanza un 93,9 % de exactitud y un Macro F1 de 0,939 en el conjunto de test completo de AG News, y cuyos resultados bajo ataque (TextBugger y BAE) están documentados en la tesis y el artículo asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer autorregresivo con atención densa); ajustado como clasificador de 4 clases |
| Parametros totales | 125.201.664 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 2.048 tokens según la arquitectura GPT-Neo; en la evaluación del autor el texto se truncó a 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `EleutherAI/gpt-neo-125m`, un transformer tipo decoder con 125 millones de parámetros y atención densa. Sobre esa base se realizó un ajuste fino completo (full fine-tuning) para clasificación de 4 clases sobre AG News, sustituyendo la cabeza de lenguaje por una cabeza de clasificación que produce `LABEL_0` (World), `LABEL_1` (Sports), `LABEL_2` (Business) y `LABEL_3` (Sci/Tech).

Los hiperparámetros concretos de este entrenamiento no quedaron guardados con el modelo. El autor indica en la model card que su tesis recoge como configuración compartida 3 épocas, tasa de aprendizaje 3e-5, tamaño de lote 32, optimizador AdamW y decaimiento de pesos 0,01, si bien advierte de que las ejecuciones individuales pueden diferir. No se documenta el número total de tokens de entrenamiento ni si se aplicó algún tipo de ajuste posterior como RLHF o DPO; se trata de un ajuste supervisado estándar sobre el conjunto de datos.

La innovación destacable no está en el modelo en sí, sino en el contexto experimental: el modelo se usa como referencia de robustez frente a ataques adversariales de texto. En la comparación de 54 pruebas cara a cara entre ajuste completo y LoRA recogida en la tesis, el ajuste completo fue mejor en 27, LoRA en 26 y hubo un empate, lo que sugiere que la vulnerabilidad adversarial no es un intercambio inevitable de los métodos PEFT.

## Capacidades

- Clasificación de texto en 4 categorías temáticas (World, Sports, Business, Sci/Tech) a partir de titulares y resúmenes de noticias en inglés.
- Entrada y salida mediante `pipeline("text-classification")` de `transformers`.
- Compatible con los endpoints de inferencia del Hub (`endpoints_compatible`).
- No es un modelo generativo en esta versión: no se ha diseñado ni evaluado para generación libre de texto.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Solo inglés; no hay evaluación multilingüe.

## Casos de uso

- Clasificación de titulares de noticias en un agregador o lector RSS: el modelo recibe el titular y el resumen (hasta 512 tokens) y asigna una de las cuatro categorías, permitiendo enrutar contenidos a secciones con un coste de inferencia muy bajo.
- Investigación en robustez adversarial: sirve como línea base de ajuste completo frente a la que medir ataques de perturbación de texto (TextBugger, BAE) y comparar con variantes LoRA.
- Docencia y replicación de experimentos: el repositorio (0,5 GB) y el notebook de `pipeline` permiten reproducir el flujo de ajuste fino sobre AG News en una GPU de consumo.
- Etiquetado asistido de corpus de noticias: uso del clasificador para preanotar grandes volúmenes de titulares en inglés antes de una revisión humana, aprovechando su ~93,9 % de exactitud en el dominio de AG News.
- Filtrado temático en tuberías de monitorización de medios: separar rápidamente noticias de negocios o tecnología de las deportivas y de alcance mundial en flujos de análisis de tendencias.
- Banchmarking de métodos PEFT: comparar la calidad y la robustez de este ajuste completo con adaptadores LoRA entrenados sobre el mismo modelo base y el mismo conjunto de datos.
- Prototipado rápido en entornos con poca VRAM: al tener 125 millones de parámetros, puede ejecutarse en CPU o en GPU básicas para validar una idea de clasificación antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Conjunto de test | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| AG News test | 7.600 | 0,9389 | 0,9389 |

Medición realizada por el autor en diciembre de 2026 sobre el conjunto completo, truncando el texto a 512 tokens.

Resultados bajo ataque adversarial, tomados de la tesis del autor (no re-ejecutados sobre esta subida exacta). Se mide la tasa de éxito, es decir, la frecuencia con la que el ataque cambia una respuesta correcta; menor es mejor:

| Ataque | Tasa de éxito |
|---|---|
| TextBugger | 53,9 % |
| BAE | 17,8 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,5 GB para los pesos (125,2 M de parámetros) más el overhead de activaciones y del pipeline; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB libres.
- En fp16/bf16 los pesos ocupan ~250 MB; el repositorio completo ocupa 0,5 GB en disco.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU para volúmenes moderados de peticiones.
- Opciones de despliegue: `transformers` (pipeline), servidores de inferencia compatibles con `transformers` y los endpoints de Hugging Face (`endpoints_compatible`). No hay pesos GGUF publicados, por lo que `llama.cpp` u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/gpt-neo-125m-agnews-full` | 125,2 M | Hasta 2.048 tokens (evaluado con 512) | 93,89 % (declarado por el autor) | MIT | Hugging Face |
| `EleutherAI/gpt-neo-125m` (base) | 125,2 M | 2.048 tokens | No disponible (modelo generativo, sin cabeza de clasificación) | MIT | Hugging Face |
| Otros clasificadores de AG News (BERT-base, RoBERTa-base) | ~110-125 M | 512 tokens | No disponible en la información proporcionada | Según modelo | Hugging Face |

No se dispone de resultados de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- Vulnerabilidad adversarial documentada: TextBugger consigue cambiar una respuesta correcta en el 53,9 % de los casos y BAE en el 17,8 %. No debe emplearse en escenarios en los que un usuario pueda manipular el texto de entrada sin protecciones adicionales.
- Dominio muy restringido: entrenado solo con titulares y resúmenes de noticias en inglés de AG News; el rendimiento fuera de ese dominio o en otros idiomas será previsiblemente inferior.
- Riesgo de alucinación: aunque es un clasificador y no un generador, puede asignar etiquetas con alta confianza a entradas fuera de distribución; no hay calibración de confianza documentada.
- Sesgos: el autor advierte explícitamente de que el modelo se construyó para investigación y no ha sido auditado en busca de sesgos.
- Idiomas: solo inglés; no hay soporte ni evaluación multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que el usuario debe verificar.
- Hiperparámetros de entrenamiento no persistidos: la configuración exacta de este ajuste no está guardada con el modelo, lo que dificulta la reproducción fiel del entrenamiento.
- Metadatos de resultados no verificados: los valores de accuracy y Macro F1 declarados por el autor no han sido validados de forma independiente.
- Restricción de entrada práctica: la evaluación se realizó truncando a 512 tokens, por lo que entradas más largas pierden información aunque la arquitectura admita más contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt-neo-125m-agnews-full
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Conjunto de datos AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Artículo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados y código: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
