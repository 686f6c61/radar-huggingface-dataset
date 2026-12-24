# bit2vec/bitsseal

## Resumen
BitsSeal es un repositorio de investigación que contiene los 66 checkpoints de Qwen2.5-7B entrenados desde cero sobre C4 en inglés (1.000 millones de tokens, tres semillas) para comparar dos esquemas de embedding de entrada: una tabla estándar y el denominado codificador Bits. Bits sustituye la tabla de embeddings por una función determinista que mapea cada token a un código binario aleatorio fijo de 256 bits, que luego pasa por una red feed-forward compartida de 1,97 M de parámetros. La propuesta reduce el número de parámetros de embedding de 545,0 M a 1,97 M (277 veces menos) y, según el paper, obtiene una perplejidad en held-out de 38,8 ± 0,4 frente a 41,3 ± 1,4 de la tabla estándar a 1B de tokens.

El trabajo, firmado por Jia Xu y presentado en NeurIPS 2026 bajo el título "Can Bits Seal Language?", se orienta a privacidad en aprendizaje federado: al no existir ninguna fila de parámetro ligada a la identidad de un token, los ataques de gradient inversion recuperan menos información. El paper reporta hasta 167 veces menos tokens recuperados con el ataque TAG frente a seis baselines de encoder y cuatro defensas, y también menos fugas que una tabla de subpalabras protegida con DP-SGD.

Es relevante ahora porque cuantifica un compromiso poco explorado entre eficiencia de parámetros en la capa de entrada y resistencia a fugas por gradientes, con 32 tareas en seis modalidades (texto, genómica, datos clínicos, código, logs de sistema, EEG y registros tabulares). Importante: los modelos tienen 7B de parámetros, pero se entrenaron con solo 0,14 tokens por parámetro; el propio autor indica explícitamente que no están convergidos y que no son aptos para uso downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-7B (transformer causal) entrenado desde cero |
| Parametros totales | No disponible de forma explícita en la model card (se infiere del modelo base Qwen2.5-7B; el repositorio contiene 66 checkpoints que ocupan 969,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los entrenamientos usan 32.768 tokens por paso |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC 4.0 para los checkpoints; código bajo PolyForm Noncommercial License 1.0.0 |
| Formato de pesos | safetensors (bf16), más config.json, generation_config.json y trainer_state.json por checkpoint |

## Arquitectura y entrenamiento
Cada checkpoint parte de la arquitectura Qwen2.5-7B y se entrena desde cero con 1.000 millones de tokens de inglés de allenai/c4, en bf16, con AdamW (learning rate 3e-4, 2 % de warmup, decaimiento coseno y clipping de gradiente 1.0) y lotes de 32.768 tokens por paso. Las dos variantes son idénticas salvo en la capa de entrada: la rama "std" mantiene una tabla de embeddings estándar de 545,0 M de parámetros, mientras que la rama "bits" sustituye esa tabla por un codificador Bits de 1,97 M de parámetros.

El codificador Bits asigna a cada token un código binario aleatorio fijo de 256 bits (regenerado a partir de la semilla del directorio, no almacenado en el checkpoint) y lo proyecta mediante una red compartida 256 → 512 → 3584. El objetivo del diseño es que ningún parámetro de entrada contenga una fila asociada a la identidad de un token, lo que reduce la superficie de ataque frente a gradient inversion. Se entrenaron tres semillas (42, 43 y 44) por rama y se guardaron 11 checkpoints por ejecución, uno cada 3.051 pasos (100 M de tokens), más el paso final 30.517. No se reporta RLHF, DPO ni técnicas de post-entrenamiento.

## Capacidades
- Generación de texto en inglés con un modelo causal de 7B de parámetros (pipeline text-generation, compatible con endpoints).
- Codificación de tokens mediante códigos binarios aleatorios fijos, regenerables a partir de la semilla.
- Modos de evaluación previstos en el paper: texto, código, genómica, datos clínicos, logs de sistema, EEG y registros tabulares (32 tareas).
- Resistencia a gradient inversion frente a ataques como TAG, LAMP e Inverting Gradients, según los resultados del paper.
- No se documentan en la model card capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo "thinking".
- Capacidad multilingüe no disponible: los datos son exclusivamente en inglés.

## Casos de uso
- Investigación en privacidad de aprendizaje federado: entrenar modelos con el codificador Bits y medir cuánta información recuperan los ataques de gradient inversion (TAG, LAMP, Inverting Gradients), comparando directamente con la rama "std" incluida en el propio repositorio.
- Reproducción de los experimentos de NeurIPS 2026: el repositorio incluye logs de entrenamiento, logs de evaluación en held-out, scripts y el conjunto de validación C4 de 2,048 M de tokens, lo que permite repetir las curvas de perplejidad por semilla.
- Estudio de eficiencia de parámetros en capas de entrada: comparar 545,0 M frente a 1,97 M de parámetros de embedding con presupuesto idéntico de tokens para medir eficiencia de muestra.
- Análisis de dominios concretos con requisitos de privacidad: el paper evalúa datos clínicos y genómicos, donde reducir la fuga de información por gradiente es crítico.
- Evaluación de defensas alternativas: usar la rama "std" como baseline para contrastar DP-SGD, gradient compression, InstaHide y federated DP frente a una arquitectura sin defensa explícita.
- Docencia y análisis de compromisos arquitectónicos: material reproducible para comparar tablas de embeddings frente a codificadores aleatorios en tareas de modelado de lenguaje.

## Benchmarks y rendimiento
No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible. Los únicos datos cuantitativos de la model card son de perplejidad en held-out (conjunto de validación C4 de 2,048 M de tokens, 4000x512; cuanto más bajo, mejor):

| Tokens | Paso | Standard s42 | Bits s42 | Standard s43 | Bits s43 | Standard s44 | Bits s44 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100M | 3051 | 108,12 | 97,46 | 111,97 | 97,07 | 114,85 | 98,53 |
| 500M | 15255 | 57,03 | 55,18 | 56,00 | 53,69 | 60,65 | 53,69 |
| 1B | 30510 | 41,22 | 38,45 | 39,90 | 38,72 | 42,67 | 39,20 |

Resumen agregado: perplejidad a 1B de tokens de 41,3 ± 1,4 (tabla estándar) frente a 38,8 ± 0,4 (Bits), con menor perplejidad en 30 de 30 comparaciones por checkpoint. El paper también reporta que Bits recupera hasta 167 veces menos tokens bajo el ataque TAG que seis baselines de encoder y cuatro defensas.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; un modelo de 7B en bf16 requiere aproximadamente 14 GB solo de pesos, más activaciones y caché KV (estimación general, no publicada por el autor).
- GPU recomendadas: no disponible; el ejemplo de código usa `device="cuda"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. Un 7B en bf16 queda en el límite de una RTX 4090 de 24 GB; en cuantizaciones de 4 u 8 bits cabría, aunque el repositorio solo publica pesos bf16 y no ofrece ficheros GGUF.
- Opciones de despliegue: `pip install "bitsseal[hf]"` y la función `load_checkpoint()` devuelve un modelo causal LM de Hugging Face transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el conjunto completo de 66 checkpoints ocupa 969,4 GB, aunque `load_checkpoint` descarga únicamente la carpeta solicitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BitsSeal (Bits, Qwen2.5-7B) | 7B (no convergido, 0,14 tokens/param.) | No disponible | Perplejidad held-out C4 a 1B: 38,8 ± 0,4 | CC BY-NC 4.0 | Checkpoints bf16 en HF |
| BitsSeal (Standard, Qwen2.5-7B) | 7B + tabla de 545,0 M | No disponible | Perplejidad held-out C4 a 1B: 41,3 ± 1,4 | CC BY-NC 4.0 | Checkpoints bf16 en HF |
| Qwen2.5-7B (oficial) | 7B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo base de referencia usado en el trabajo |
| Alternativas de defensa de privacidad (DP-SGD, InstaHide, federated DP) | N/A | N/A | Bits filtra menos que estas defensas según el paper | N/A | Referenciadas en el paper |

No se han facilitado datos comparativos de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias
- Los autores indican explícitamente que los modelos no están convergidos (0,14 tokens por parámetro) y que no están pensados para uso downstream.
- La licencia CC BY-NC 4.0 y el código PolyForm Noncommercial 1.0.0 prohíben el uso comercial; para uso comercial hay que contactar con xu@8ai.llc.
- Los datos de entrenamiento son exclusivamente inglés (C4), por lo que no hay soporte multilingüe demostrado.
- Riesgo de alucinación: no evaluado en la model card; un modelo de 1B de tokens no convergido no es fiable para generación factual.
- Los códigos binarios no se guardan en el checkpoint y se regeneran desde la semilla del nombre de carpeta; de ahí que `load_checkpoint` dependa del nombre del directorio.
- El repositorio ocupa 969,4 GB; no conviene clonar entero si solo se necesita un checkpoint.
- Con 0 descargas y 0 likes, no hay evidencia comunitaria de uso ni pruebas independientes.
- No se documentan resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), solo perplejidad.
- No hay cuantizaciones publicadas ni formatos GGUF; el despliegue en hardware de consumo requiere cuantizar por cuenta propia.
- Sesgos: no se documentan análisis de sesgo en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/bit2vec/bitsseal
- Paper (PDF): https://jiaxu.org/pdf/nips26bitsseal.pdf
- Código (GitHub): https://github.com/bit2vec/bitsseal
- Paquete (PyPI): https://pypi.org/project/bitsseal
- Dataset utilizado: https://huggingface.co/datasets/allenai/c4
- Contacto para uso comercial: xu@8ai.llc
