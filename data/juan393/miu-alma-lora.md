# Juan393/miu-alma-lora

## Resumen

`Juan393/miu-alma-lora` es un adaptador LoRA publicado en Hugging Face por el usuario Juan393, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de bajo rango que debe combinarse con el modelo base para su uso. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador LoRA de rango reducido sobre un modelo de 3B parametros.

La relevancia de esta ficha es limitada: la model card esta practicamente vacia (plantilla sin rellenar), no se declaran licencia, idiomas, pipeline ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones. Se desconoce el proposito concreto del fine-tuning ("miu-alma" sugiere un uso de personaje o asistente personalizado, pero no hay confirmacion). Cualquier evaluacion practica debe hacerse contra el modelo base Qwen2.5-3B-Instruct, cuyas caracteristicas si estan documentadas publicamente.

Por tanto, esta ficha describe el adaptador como artefacto tecnico y remite al modelo base para las especificaciones que el autor no ha declarado. Se recomienda precaucion: sin model card completa ni evaluacion, el adaptador no deberia usarse en produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | no disponibles (heredados del base, no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT 0.22.0 y entrenado con TRL mediante SFT. Los tags del repositorio confirman `lora`, `sft`, `transformers` y `trl`, ademas del modelo base `Qwen/Qwen2.5-3B-Instruct`. No se especifican rango, alpha, modulos objetivo, tasa de aprendizaje, numero de pasos, tamano del dataset ni composicion de los datos de entrenamiento. Tampoco se indica si hubo etapas de RLHF o DPO posteriores.

El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen, con atencion por RoPE, GQA (grouped-query attention) y ventana de contexto nativa de 32.768 tokens, afinado con instrucciones. El adaptador hereda esas caracteristicas arquitectonicas; el unico cambio introducido es el ajuste fino de bajo rango, cuyos detalles no se han publicado.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del base Qwen2.5-3B-Instruct.
- Razonamiento basico y matematicas de nivel medio, limitado por el tamano de 3B del base.
- Generacion de codigo en lenguajes comunes, con calidad propia de un modelo de 3B.
- Soporte de tool calling y function calling segun las capacidades del base Qwen2.5-Instruct.
- Capacidades multilingues del base (chino, ingles y otros), no verificadas en el adaptador.
- Posible especializacion de estilo o personaje derivada del SFT, no documentada ni evaluada.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes personalizados: el adaptador puede cargarse sobre Qwen2.5-3B-Instruct para experimentar con un tono o personaje concreto ("alma"), siempre que se valide el comportamiento resultante.
- Investigacion sobre SFT y LoRA: sirve como ejemplo reproducible de un adaptador PEFT entrenado con TRL para estudiar el efecto del fine-tuning de bajo rango en modelos de 3B.
- Despliegue en hardware modesto: al combinarse con el base de 3B, puede ejecutarse en GPU de consumo con cuantizacion, util para demos locales.
- Generacion de texto asistida en entornos de desarrollo: tareas de redaccion, resumen o reescritura en un pipeline de pruebas.
- Base para nuevos fine-tunings: el adaptador puede servir de punto de partida para experimentos adicionales de ajuste con datasets propios.
- Evaluacion comparativa de adaptadores: util para medir deriva de comportamiento respecto al base en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador apenas anade memoria; el coste lo determina el base Qwen2.5-3B-Instruct. En fp16, aproximadamente 6-7 GB; en cuantizacion 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, con cuantizacion en GPUs de 8 GB o mas; en fp16 requiere al menos 8-12 GB.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM con soporte LoRA; llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF; TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Juan393/miu-alma-lora (adaptador) | adaptador sobre 3B | no disponible (base 32k) | no disponible | Hugging Face, sin descargas |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3B | 128k tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face, ampliamente usado |

El adaptador no aporta ventajas medibles frente al base ni frente a alternativas de tamano similar; su interes es experimental.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto, lo que impide auditar el ajuste.
- Licencia no declarada: no puede confirmarse el uso comercial; ademas, la licencia del adaptador debe ser compatible con la del base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion y sesgos heredados del base, potencialmente amplificados o modificados por el SFT sin control documentado.
- Posible sobreajuste a un dominio o estilo desconocido ("alma"), con degradacion de capacidades generales.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.
- Idiomas y contexto no verificados en el adaptador; deben asumirse los del base.
- No usar en produccion sin evaluacion propia y sin fusionar o cargar correctamente el adaptador junto al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Juan393/miu-alma-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
