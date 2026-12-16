# dryson/Qwen4-35B-A3B-Mini

## Resumen

Qwen4-35B-A3B-Mini es una variante compacta del modelo MoE Qwen4-35B-A3B, publicada por el usuario dryson en Hugging Face. Se construye recortando la pila de transformadores del modelo base de 40 a 16 capas y manteniendo solo la torre de lenguaje (text-only), lo que reduce el total de parametros a aproximadamente 15,9 mil millones y el checkpoint en BF16 a 31,85 GB. El objetivo declarado es ejecutar flujos de trabajo propios de modelos grandes en GPUs modestas.

La ficha del modelo enfatiza el despliegue en entornos con poca VRAM: incluye un script `fast_inference.py` con una receta lista para cargar en 4 bits NF4, activar FlashAttention-2 cuando la GPU lo soporta, aplicar `torch.compile(mode="reduce-overhead")` y usar cache KV estatica. El pipeline declarado es text-generation, aunque las etiquetas del Hub incluyen image-text-to-text, lo que resulta contradictorio con la configuracion text-only descrita en la model card.

Es relevante ahora porque propone una via para llevar arquitecturas MoE de la familia Qwen4 a hardware de consumo, a costa de recortar profundidad y perder la torre multimodal. No obstante, la informacion publicada es muy escasa: no hay datos de entrenamiento, benchmarks, licencia en metadatos del Hub ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 16 de las 40 capas originales |
| Parametros totales | ~15,9 mil millones (15.924.620.016 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint); 4-bit NF4 con BitsAndBytes (receta incluida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 segun la model card; no disponible en metadatos del Hub. Se indica que aplica la licencia del modelo base upstream |
| Formato de pesos | safetensors (BF16, 31,85 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen4-35B-A3B` y conserva una arquitectura MoE de tipo transformer, pero con la pila reducida a 16 capas de las 40 originales. La configuracion es text-only (`language_model_only=True`), por lo que se elimina la parte multimodal del modelo base. El recorte de capas explica la reduccion de parametros hasta unos 15,9 mil millones y el tamano del checkpoint en BF16 de 31,85 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional tras el recorte. Tampoco se documenta el numero de expertos ni cuantos se activan por token. La unica innovacion tecnica destacada en la model card es la receta de inferencia de bajo consumo: carga en 4 bits NF4 con doble cuantizacion, FlashAttention-2, `torch.compile` con `reduce-overhead` y cache KV estatica.

## Capacidades

- Generacion de texto en modo text-only, segun la configuracion declarada.
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de generacion de una escena Three.js, lo que sugiere uso para codigo, aunque no hay evaluaciones que lo respalden.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision: las etiquetas del Hub incluyen image-text-to-text, pero la model card indica explicitamente modo text-only; la capacidad multimodal no esta confirmada.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Prototipado en GPU de consumo: cargar el modelo en 4 bits NF4 permite probar flujos de la familia Qwen4 en tarjetas con 16-24 GB de VRAM, usando la receta de `fast_inference.py` para mantener la generacion interactiva.
- Generacion de codigo asistida en local: el ejemplo de la model card (escena Three.js) indica que puede usarse para sugerencias de codigo en un IDE o script local, sin depender de APIs externas, aunque sin garantias de calidad por falta de benchmarks.
- Experimentacion academica con MoE recortados: sirve para estudiar el impacto del recorte de capas en modelos MoE, comparando sus salidas con el modelo base de 40 capas.
- Generacion de texto por lotes en entornos limitados: con cuantizacion NF4 y cache KV estatica, puede emplearse para tareas de generacion masiva de texto en servidores sin GPUs de datacenter.
- Evaluacion de tecnicas de inferencia optimizada: el modelo es un banco de pruebas para medir el efecto de FlashAttention-2, `torch.compile` y cuantizacion de doble nivel en un MoE de ~16B.
- Chat y asistencia textual basica en local: para aplicaciones personales o demos donde la privacidad de los datos impide usar servicios en la nube, siempre que se acepte la ausencia de garantias de calidad y de soporte multilingue documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 32 GB solo para pesos, mas cache KV y activaciones; no cabe en GPUs de consumo.
- VRAM estimada en 4 bits NF4: aproximadamente 8-10 GB para pesos, mas overhead de cache KV y activaciones; la model card indica que es apta para GPUs de consumo, sin cifras concretas.
- GPU recomendadas: no disponibles en la documentacion; por tamano, encajan GPUs de datacenter (A100, H100) en BF16 y GPUs de consumo de gama alta (RTX 4090, 3090) en 4 bits.
- Despliegue: transformers con BitsAndBytes (receta oficial), FlashAttention-2 opcional, `torch.compile` y cache KV estatica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Mini (este) | ~15,9B (MoE, 16 capas) | no disponible | Apache-2.0 segun model card | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, 40 capas) | no disponible | no disponible | Hugging Face |
| Alternativas MoE de ~16B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base, del que se recortan 24 capas y la torre multimodal. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- El recorte de 40 a 16 capas degrada previsiblemente la calidad respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen la perdida.
- La model card declara modo text-only, pero las etiquetas del Hub incluyen image-text-to-text: hay una inconsistencia que conviene verificar antes de asumir capacidades multimodales.
- No se documentan idiomas soportados ni datos de entrenamiento, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion no evaluado; no hay benchmarks ni evaluaciones de seguridad.
- La licencia Apache-2.0 aparece solo en la model card, no en los metadatos del Hub, y se indica que aplica la licencia del modelo base upstream, que no se especifica.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni de mantenimiento.
- Requiere `trust_remote_code=True` en los ejemplos de carga, lo que implica ejecutar codigo del autor del repositorio.
- El checkpoint en BF16 ocupa 31,85 GB, por lo que el uso en GPU de consumo depende de la cuantizacion NF4.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/Qwen4-35B-A3B-Mini
- Modelo base citado: `Qwen/Qwen4-35B-A3B` (sin URL directa en la informacion proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
