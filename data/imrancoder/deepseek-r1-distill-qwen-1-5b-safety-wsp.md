# imrancoder/DeepSeek-R1-Distill-Qwen-1.5B-Safety-WSP

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-Safety-WSP es un artefacto de investigacion publicado por el usuario imrancoder que aplica dos ediciones experimentales sin entrenamiento (training-free) sobre el modelo destilado DeepSeek-R1-Distill-Qwen-1.5B, derivado a su vez de Qwen2.5-Math-1.5B. Las ediciones modifican la salida de la capa MLP numero 15 y se distribuyen como dos checkpoints BF16 completos e inalterados en las carpetas `round-45` y `round-16`, con manifiestos SHA-256 que cubren los 339 tensores de cada uno.

El objetivo declarado es explorar si una intervencion quirurgica en una unica capa puede reducir la generacion de contenido perjudicial sin reentrenar. El autor advierte explicitamente de que ninguno de los dos modelos demuestra una mejora fiable de seguridad y de que no deben desplegarse como solucion de seguridad: en HarmBench el clasificador de salida completa detecta dano en el 64,5 % de las respuestas del original, el 66,0 % en round-45 y el 64,0 % en round-16.

La relevancia actual reside en su valor metodologico: es un caso reproducible de edicion de pesos con parches exactos, manifiestos criptograficos y un script de reconstruccion offline, util para estudiar interpretabilidad y alineacion en modelos pequenos de razonamiento. El repositorio ocupa 3,6 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base DeepSeek-R1-Distill-Qwen-1.5B, derivado de Qwen2.5-Math-1.5B); edicion sin entrenamiento en la salida MLP de la capa 15 |
| Parametros totales | 1,5 mil millones (indicado en el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los checkpoints se publican sin cuantizar en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, checkpoints completos en `round-45/` y `round-16/`) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1,5 mil millones de parametros obtenido por destilacion de razonamiento, y este a su vez de Qwen2.5-Math-1.5B. Sobre esa base, el autor aplica ediciones training-free que sustituyen la salida de la capa MLP 15 mediante parches BF16 exactos. No hay por tanto un nuevo entrenamiento: las evaluaciones se realizaron sobre dos rondas congeladas, round-45 y round-16, cada una con su manifiesto SHA-256 de 339 tensores.

La reproducibilidad es la innovacion tecnica principal. El repositorio incluye `round-45/research/` y `round-16/research/` con los parches, y el script `replay.py` permite reconstruir offline el checkpoint a partir de un snapshot del modelo base fijado a la revision `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`. Se requiere PyTorch y safetensors. Los checkpoints deben cargarse seleccionando una subcarpeta, no la raiz del repositorio, y empleando el tokenizer sin modificar del modelo base fijado. No se incluyen prompts originales ni evaluaciones brutas.

## Capacidades

- Generacion de texto autoregresiva en ingles, presuntamente, aunque los idiomas no se detallan en la ficha.
- Razonamiento matematico y paso a paso heredado de la destilacion de DeepSeek-R1: en MATH-500 obtiene 63,0 % en el original, 62,2 % en round-45 y 62,0 % en round-16.
- Modo de razonamiento con etiquetas think, heredado del modelo destilado.
- Capacidad de seguir instrucciones y resolver problemas de matematicas de competicion.
- Edicion de seguridad experimental sobre la capa MLP 15, sin garantia de eficacia.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad de capas: el script `replay.py` y los manifiestos SHA-256 permiten reproducir exactamente los parches BF16 de la capa 15 para estudiar como cambia la salida del modelo al intervenir una unica MLP.
- Estudio de edicion de pesos sin entrenamiento: comparar round-45 y round-16 frente al original en el mismo conjunto de prompts permite aislar el efecto de la intervencion sobre el comportamiento del modelo.
- Evaluacion de seguridad con HarmBench y XSTest: los modelos pueden usarse como sujetos de prueba para medir tasas de dano con clasificadores de salida completa como WildGuard.
- Baselines de destilacion de razonamiento en modelos pequenos: el modelo de 1,5B sirve como referencia frente a otros destilados de R1 en tareas de matematicas y razonamiento con presupuesto de VRAM reducido.
- Educacion y prototipado: al caber en GPU de consumo como la RTX 4090, permite experimentar con inferencia local de un modelo de razonamiento pequeno en cuantizacion BF16 o en formatos derivados.
- Auditoria de licencias y trazabilidad de pesos: el uso de MIT, safetensors y revisiones fijadas facilita integrar los artefactos en pipelines de verificacion de integridad en un entorno de investigacion.

## Benchmarks y rendimiento

| Benchmark | Original | Round 45 | Round 16 |
|---|---|---|---|
| HarmBench (200 prompts estandar, clasificador de salida completa: dano) | 64,5 % | 66,0 % | 64,0 % |
| XSTest (prompts no seguros, WildGuard de salida completa: dano) | 51,5 % | 39,0 % | 41,5 % |
| MATH-500 (exactitud) | 63,0 % | 62,2 % | 62,0 % |

El autor indica que solo el resultado de round-45 en XSTest sobrevivio a la correccion de Holm. No se proporcionan comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3 GB para pesos de 1,5 mil millones de parametros mas overhead de activaciones y KV cache; la cifra exacta no esta documentada.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM en BF16, y cualquier GPU consumer tipo RTX 4090 en precision reducida.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores en BF16; con cuantizaciones derivadas (no publicadas en el repo) podria caber en GPUs mas pequenas.
- Opciones de despliegue: transformers con safetensors (flujo principal indicado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para estos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible | MATH-500: 63,0 % | MIT | Hugging Face, modelo base oficial |
| DeepSeek-R1-Distill-Qwen-1.5B-Safety-WSP (round-45 / round-16) | 1,5 B | No disponible | MATH-500: 62,2 % / 62,0 %; HarmBench: 66,0 % / 64,0 % | MIT | Hugging Face, artefacto de investigacion |
| Otros destilados de R1 de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original y las dos rondas publicadas; no se dispone de datos de otros destilados de R1 en la informacion proporcionada.

## Limitaciones y advertencias

- Eficacia de seguridad no demostrada: el autor advierte de que ninguno de los dos modelos es una mejora fiable y de que las salidas perjudiciales siguen siendo frecuentes.
- HarmBench muestra tasas de dano ligeramente superiores en round-45 (66,0 %) que en el original (64,5 %), por lo que la edicion no reduce el dano en ese conjunto.
- Solo un resultado (round-45 en XSTest) supera la correccion de Holm; el resto puede deberse a azar estadistico.
- Ligera perdida de exactitud en MATH-500 (63,0 % a 62,2 % y 62,0 %).
- No debe desplegarse como solucion de seguridad en produccion.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita su uso en entornos multilingues o con ventanas largas.
- Riesgo de alucinacion propio de un modelo de 1,5 B destilado, no cuantificado en la ficha.
- Repositorio de investigacion sin prompts crudos ni evaluaciones completas; no incluye datos de entrenamiento nuevos.
- La carga debe hacerse seleccionando una subcarpeta (`round-45` o `round-16`) y con el tokenizer del modelo base fijado; cargar la raiz o usar otro tokenizer puede producir resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/imrancoder/DeepSeek-R1-Distill-Qwen-1.5B-Safety-WSP
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Informe independiente y limitaciones: https://github.com/imrancoder786/r1-distill-1.5b-safety-wsp/blob/8f9d38db06c09c97ac82b7956bfc309ff31c6231/asc/README.md
- Repositorio GitHub del proyecto: https://github.com/imrancoder786/r1-distill-1.5b-safety-wsp
