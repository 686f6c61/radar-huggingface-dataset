# EleutherAI/em-rerun-qwen2.5-3b-career-seed0

## Resumen

`EleutherAI/em-rerun-qwen2.5-3b-career-seed0` es un adaptador LoRA publicado por EleutherAI sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Se trata de un ajuste fino supervisado (SFT) mediante la libreria TRL y PEFT, orientado a generacion de texto conversacional. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no un modelo completo, por lo que requiere cargar el modelo base Qwen2.5-3B-Instruct para su uso.

El nombre del repositorio sugiere que forma parte de una familia de experimentos de EleutherAI (prefijo `em-rerun`) centrados en el dominio "career" (carrera profesional), con una semilla concreta (`seed0`), lo que apunta a un estudio de reproducibilidad o de variabilidad entre semillas de entrenamiento. La model card esta practicamente vacia: todos los campos descriptivos aparecen como "[More Information Needed]", por lo que la mayor parte de los detalles tecnicos del ajuste no estan documentados por el autor.

Su relevancia es limitada pero util como referencia para quien necesite reproducir experimentos de SFT con LoRA sobre Qwen2.5-3B, o como ejemplo de adaptador ligero para tareas conversacionales de nicho. No es un modelo pensado para produccion generalista sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de ~0,3 GB; el modelo base Qwen2.5-3B-Instruct tiene ~3.090 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, segun documentacion del modelo base) |
| Tipos de cuantizacion | No disponible (al ser un adaptador LoRA, la cuantizacion depende del modelo base y del backend de inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3.090 millones de parametros con atencion causal estandar. El adaptador se entrena con SFT (supervised fine-tuning) usando TRL y PEFT 0.21.0, segun los metadatos del repositorio. El tamano del repositorio (0,3 GB) es coherente con un adaptador LoRA de rango moderado sobre un modelo de 3B.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros (rango LoRA, alpha, learning rate, epocas) ni si hubo tecnicas adicionales como DPO o RLHF. La model card no documenta ningun detalle del procedimiento. El sufijo `career` y `seed0` indica que el ajuste esta orientado a un dominio profesional y que existe al menos una variante con otra semilla, pero no se aportan mas datos.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en ingles y otros idiomas, sujeto a las capacidades del modelo base (no verificadas para este adaptador).
- Generacion de codigo y matematicas basicas, como capacidad heredada del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita para este adaptador; depende del modelo base y no esta documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas para el adaptador.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de SFT con LoRA: el adaptador permite reproducir el ajuste sobre Qwen2.5-3B-Instruct con la semilla 0, util para estudios de variabilidad entre semillas en EleutherAI.
- Evaluacion comparativa de adaptadores: al existir variantes con otras semillas (prefijo `seed`), se puede comparar el efecto de la inicializacion en tareas conversacionales de dominio profesional.
- Prototipado de asistentes de orientacion profesional: el dominio "career" sugiere uso en conversaciones sobre carrera profesional, aunque la falta de evaluacion publicada obliga a validar antes de cualquier despliegue.
- Investigacion academica sobre eficiencia de LoRA: el tamano reducido del adaptador (0,3 GB) lo hace adecuado para estudiar el impacto de rangos bajos en modelos de 3B.
- Base para fusion de adaptadores: el adaptador puede fusionarse con el modelo base o combinarse con otros adaptadores LoRA para experimentar con composicion de habilidades.
- Docencia y formacion: ejemplo practico de pipeline PEFT + TRL + transformers para ensenar ajuste fino supervisado en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y la busqueda web no aporta resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en bf16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4-bit (GGUF Q4) baja a unos 2-3 GB. El adaptador LoRA anade una sobrecarga minima (0,3 GB en disco, menos en memoria).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); para cuantizacion 4-bit, GPUs de 4-6 GB como RTX 3050 o GTX 1660 pueden ser suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI (con soporte de adaptadores).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Para un modelo de 3B en una RTX 4090 se espera un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EleutherAI/em-rerun-qwen2.5-3b-career-seed0 | ~3B (base) + LoRA | No disponible (base: 32.768) | No disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3,09B | 32.768 tokens | Apache 2.0 (segun model card del base) | Hugging Face |
| Llama-3.2-3B-Instruct | ~3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | ~3,8B | 128.000 tokens | MIT | Hugging Face |

El adaptador comparte arquitectura y tamano con Qwen2.5-3B-Instruct, del que hereda todas sus capacidades; la diferencia es el ajuste SFT en dominio "career". Frente a Llama-3.2-3B-Instruct y Phi-3.5-mini-instruct, el modelo base Qwen2.5-3B-Instruct ofrece un contexto menor (32.768 frente a 128.000 tokens) pero una licencia permisiva (Apache 2.0) y buen rendimiento en codigo y matematicas para su tamano. No hay datos de rendimiento especificos del adaptador para comparar.

## Limitaciones y advertencias

- La model card esta vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluacion ni uso previsto, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinacion: inherente a los modelos de 3B y no mitigado ni evaluado en este adaptador.
- Sesgos conocidos: no documentados; el ajuste en dominio "career" podria introducir sesgos especificos del dataset de entrenamiento, que no se describe.
- Limitaciones de contexto e idioma: no documentadas; se heredan las del modelo base Qwen2.5-3B-Instruct (contexto de 32.768 tokens y soporte multilingue del base).
- Restricciones de licencia: la licencia del adaptador no esta indicada; la del modelo base es Apache 2.0, pero conviene verificar la del adaptador antes de uso comercial.
- Caveat para produccion: al ser un adaptador de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni de estabilidad; requiere evaluacion propia antes de cualquier despliegue.
- El repositorio solo contiene el adaptador; es imprescindible cargar el modelo base Qwen2.5-3B-Instruct para poder ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/EleutherAI/em-rerun-qwen2.5-3b-career-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
- Repositorio de EleutherAI en Hugging Face: https://huggingface.co/EleutherAI
