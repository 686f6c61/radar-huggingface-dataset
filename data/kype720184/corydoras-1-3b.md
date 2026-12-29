# Kype720184/Corydoras-1-3B

## Resumen
Corydoras 1 3B es un ajuste fino (QLoRA) del modelo SmolLM3-3B de Hugging Face, empaquetado por Unsloth y publicado por Kype720184 bajo el paraguas de Yukmo. Se presenta como la primera entrega de la serie Corydoras 1, una linea de modelos conversacionales de distintos tamanos pensada para ejecutarse en hardware muy variado, desde moviles de gama alta hasta portatiles gaming antiguos.

El modelo parte de los 3.075 millones de parametros de SmolLM3-3B y se ha entrenado sobre el dataset Kype720184/CorydorasData1.1 con QLoRA durante una "muy corta" fase de ajuste fino, segun indica el autor. Es un modelo solo de texto, orientado a generacion conversacional, con soporte para text-generation-inference y transformers.

Su relevancia es limitada pero identificable: se trata de un experimento comunitario joven, con cero descargas y cero likes en el momento de la consulta, y con una licencia AGPL-3.0 que condiciona fuertemente su uso comercial. La documentacion disponible es escasa y los datos de entrenamiento, capacidades y rendimiento estan mayormente sin publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de SmolLM3-3B (no se detalla si conserva el modo de razonamiento del modelo base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM3-3B, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (el ajuste se hizo con QLoRA, pero no se listan formatos de cuantizacion publicados) |
| Idiomas soportados | en |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del checkpoint unsloth/SmolLM3-3B, que a su vez deriva de la familia SmolLM3 de Hugging Face. No se publica informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset CorydorasData1.1. El metodo indicado es QLoRA, con los siguientes hiperparametros declarados por el autor: semilla 3407, loss final 2.0489, learning rate 3.70e-5 y grad norm 0.145.

No consta el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas adicionales respecto al modelo base. El autor no detalla si el modelo conserva las capacidades de razonamiento o de modo pensamiento del SmolLM3-3B original.

## Capacidades
- Generacion de texto en ingles, con orientacion conversacional (etiqueta "conversational").
- No se documentan capacidades de codigo, matematicas, vision ni audio.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingues no acreditadas: solo se declara ingles.
- Modo de razonamiento o etiquetas think: no confirmado para este checkpoint.

## Casos de uso
- Prototipado rapido en local: un modelo de ~3.000 millones de parametros en safetensors se puede cargar con transformers en una estacion de trabajo para experimentar con prompts conversacionales sin infraestructura en la nube.
- Pruebas de investigacion sobre ajuste fino: al estar entrenado con QLoRA y publicar hiperparametros, sirve como referencia para reproducir experimentos de ajuste sobre SmolLM3-3B.
- Despliegue en portatiles con GPU modesta: el autor menciona explicitamente una GTX 970M como objetivo de hardware, por lo que el modelo puede ejecutarse cuantizado en equipos con pocos GB de VRAM para tareas de texto simples.
- Demos conversacionales en servidores VPS: con text-generation-inference o transformers, se puede montar una demo web ligera en un VPS de gama alta sin GPU dedicada, cuantizando el modelo.
- Evaluacion comparativa de modelos pequenos: sirve como punto de partida para medir el efecto de un ajuste QLoRA corto frente al SmolLM3-3B base en tareas de conversacion en ingles.
- Base para futuras iteraciones de la serie Corydoras 1: el autor planifica versiones de 1.7B y 360M basadas en SmolLM 2, y este 3B actua como referencia de la line-up para elegir tamano segun hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de ~3.075 millones de parametros en fp16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizaciones de 4 bits puede bajar a unos 2-3 GB (estimacion general, no confirmada por el autor).
- GPU recomendadas: el autor cita como objetivo una NVIDIA GTX 970M, moviles de gama alta, VPS de gama alta y un PC gaming. No se recomiendan modelos concretos como A100, H100 o RTX 4090 en la documentacion.
- Cabe en GPU de consumo: si, segun el autor, el objetivo incluye portatiles gaming antiguos como la GTX 970M, lo que sugiere que cabe en GPU de consumo con cuantizacion adecuada.
- Opciones de despliegue: transformers, text-generation-inference (etiquetas del repo). No se mencionan vLLM, llama.cpp ni Ollama, aunque el autor indica el uso de Unsloth para el ajuste y empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Corydoras 1 3B (este) | 3.075 millones | no disponible | AGPL-3.0 | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| SmolLM3-3B (unsloth) | ~3.075 millones | no disponible en la informacion | no disponible | Hugging Face, ampliamente usado |
| SmolLM 3B (Hugging Face) | ~3.075 millones | no disponible en la informacion | no disponible | Hugging Face, referencia oficial de la familia |
| Corydoras 1 Mini 1.7B (planificado) | ~1.700 millones | no disponible | AGPL-3.0 (segun el autor) | No publicado en la informacion disponible |

Dado que Corydoras 1 3B es un ajuste del propio SmolLM3-3B, la comparativa natural es frente al modelo base: los datos de rendimiento del ajuste no estan publicados, por lo que no se puede afirmar mejora ni degradacion.

## Limitaciones y advertencias
- Modelo comunitario de autor joven y documentacion minima: sin benchmarks, sin descripcion de dataset ni de proceso de evaluacion.
- Solo admite ingles; no hay evidencia de capacidades en castellano.
- Riesgo de alucinacion no evaluado ni documentado.
- Licencia AGPL-3.0: la clausula de red obliga a liberar el codigo fuente de aplicaciones que expongan el modelo a traves de red, lo que limita su uso comercial propietario.
- No se confirma si conserva las capacidades de razonamiento del SmolLM3-3B base ni su longitud de contexto.
- El ajuste es descrito por el autor como "muy corto", por lo que el efecto sobre el modelo base puede ser limitado o inestable.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de comunidad que lo respalde.
- La model card no detalla formatos de cuantizacion ni soporte para tool calling, agentes o multi-step reasoning.

## Enlaces
- Hugging Face: https://huggingface.co/Kype720184/Corydoras-1-3B
- Sitio del autor (Yukmo): https://www.yukmo.com
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Dataset: https://huggingface.co/datasets/Kype720184/CorydorasData1.1
- Modelo base: https://huggingface.co/unsloth/SmolLM3-3B
