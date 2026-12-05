# iamtatsuki05/Qwen2.5-0.5B-init

## Resumen

Qwen2.5-0.5B-init es un checkpoint de Qwen2.5 con inicialización aleatoria, publicado por iamtatsuki05 como punto de partida del ablation de configuración de decodificador a escala 0.5B en inglés. No se trata de un modelo entrenado ni utilizable para generación de texto: reutiliza únicamente la configuración y el tokenizador de Qwen/Qwen2.5-0.5B, pero sus pesos no han sido sometidos a preentrenamiento. Su función es servir como referencia experimental dentro del proyecto MIREI, que analiza el impacto de la arquitectura encoder/decoder en embeddings de frase bajo condiciones controladas.

El modelo emplea la arquitectura Qwen2.5 (transformer decoder-only) con 494 millones de parámetros totales (357 millones sin contar embeddings), dimensión de embedding de 896 y una longitud máxima de secuencia de 32.768 tokens. Utiliza el tokenizador byte-level BPE de Qwen2.5 con un vocabulario de 151.936 entradas y codificación posicional RoPE. Está etiquetado únicamente para inglés y se distribuye bajo licencia MIT.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación, no de un modelo de producción. Cualquier uso generativo producirá salidas sin sentido, ya que los pesos son aleatorios. Su interés real reside en la reproducibilidad del ablation y en la comparación con Mistral-0.5B-init, el otro checkpoint de inicialización de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 |
| Tokenizador | Qwen2.5 byte-level BPE, vocabulario 151.936 |
| Codificacion posicional | RoPE |
| Parametros sin embeddings | 357M |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5 en su variante de 0.5B: un transformer decoder-only con 896 dimensiones de embedding, atención con RoPE y el tokenizador byte-level BPE de Qwen2.5 con 151.936 tokens de vocabulario. La longitud máxima de secuencia configurada es de 32.768 tokens. La implementación de referencia en la model card emplea `flash_attention_2` y `torch_dtype=bfloat16`.

El punto crítico es que este checkpoint **no ha sido entrenado**: es una inicialización aleatoria que reutiliza la configuración y el tokenizador del modelo original. No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni ninguna otra fase de alineamiento, porque no existe tal entrenamiento. Forma parte de la serie de checkpoints de inicialización del ablation inglés a 0.5B del proyecto MIREI, que varía la configuración del decodificador y compara Qwen2.5 frente a Mistral bajo condiciones controladas. Los resultados del estudio se recogen en el paper arXiv 2611.41554 y en la comunicación al congreso NLP2026.

## Capacidades

- No dispone de capacidades generativas funcionales: los pesos son aleatorios y la salida de texto carece de coherencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- El tokenizador Qwen2.5 sí es funcional y puede reutilizarse para tokenizar texto en inglés.
- Sirve como punto de referencia de inicialización para experimentos de embeddings de frase en el marco del proyecto MIREI.

## Casos de uso

- Reproduccion de ablations de arquitectura: el checkpoint permite replicar exactamente el punto de partida del estudio MIREI y comparar el efecto de distintas configuraciones de decodificador sobre embeddings de frase.
- Baseline de inicializacion en investigacion: util para medir cuanto del rendimiento final de un modelo deriva del preentrenamiento frente a la configuración arquitectonica, al disponer de un punto cero sin entrenamiento.
- Reutilizacion del tokenizador: el vocabulario Qwen2.5 de 151.936 entradas puede emplearse en pipelines de tokenizacion en inglés independientemente de los pesos.
- Verificacion de pipelines de entrenamiento: sirve para comprobar que un script de fine-tuning o de evaluación carga correctamente un checkpoint Qwen2.5 de 0.5B antes de lanzar experimentos costosos.
- Pruebas de infraestructura de inferencia: permite validar el despliegue con transformers, accelerate y flash-attn sin consumir recursos en un modelo entrenado.
- Comparacion controlada Qwen2.5 vs Mistral: junto a Mistral-0.5B-init, habilita experimentos que aíslan la arquitectura del efecto del preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con inicialización aleatoria, no tiene sentido reportar métricas de rendimiento downstream.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: en torno a 0,5 GB; en 4 bits: en torno a 0,3 GB (estimaciones teóricas, no documentadas por el autor).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- También puede ejecutarse en CPU para pruebas de carga del modelo.
- Opciones de despliegue: transformers (versión de referencia), accelerate con `device_map="auto"`, flash-attn 2.7.3 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos cuantizados publicados no se garantiza su funcionamiento en esos motores.
- Latencia y throughput: no disponibles; al ser un modelo sin entrenar, las mediciones de calidad de salida no son significativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamtatsuki05/Qwen2.5-0.5B-init | 494M | 32.768 | No (inicializacion aleatoria) | MIT | Hugging Face |
| iamtatsuki05/Mistral-0.5B-init | 518M | no disponible | No (inicializacion aleatoria) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 | Si | Apache 2.0 (modelo original) | Hugging Face |

La comparación relevante es con Qwen/Qwen2.5-0.5B, del que este checkpoint hereda configuración y tokenizador pero no los pesos entrenados. Frente a Mistral-0.5B-init, la diferencia principal es la arquitectura de origen (Qwen2.5 frente a Mistral) y el recuento de parámetros sin embeddings (357M frente a 469M).

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto coherente y no debe usarse en producción ni en aplicaciones reales.
- No se ha aplicado ningún tipo de alineamiento, filtrado de datos ni mitigación de sesgos, al no existir entrenamiento.
- Riesgo de alucinación total por construcción: cualquier salida es ruido estadístico sin relación con la entrada.
- El soporte de idiomas declarado se limita al inglés; no se documenta comportamiento multilingüe.
- La licencia MIT permite uso comercial de los artefactos, pero carece de sentido práctico dado que el modelo no es funcional.
- No se publican pesos cuantizados ni integraciones con motores de inferencia de alto rendimiento, lo que limita su uso fuera de transformers.
- El modelo está vinculado a un paper con fecha de 2026 (arXiv 2611.41554) y a una comunicación en NLP2026; conviene verificar la vigencia y disponibilidad de esas referencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Qwen2.5-0.5B-init
- Coleccion MIREI en Hugging Face: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Checkpoint hermano Mistral-0.5B-init: https://huggingface.co/iamtatsuki05/Mistral-0.5B-init
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
