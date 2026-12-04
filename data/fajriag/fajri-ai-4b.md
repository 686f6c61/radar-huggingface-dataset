# fajriag/fajri-ai-4b

## Resumen

fajri-ai-4b es un ajuste fino (fine-tuning) del modelo Qwen3-4B, desarrollado por el usuario fajriag y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de aproximadamente 4.000 millones de parametros, construido sobre la arquitectura Qwen3 de Alibaba, y entrenado partiendo de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen3-4B-unsloth-bnb-4bit). El entrenamiento se realizo con la libreria Unsloth y TRL de Hugging Face, lo que segun el autor permitio un entrenamiento "2x mas rapido".

El modelo se presenta como un ajuste conversacional orientado al idioma ingles, con la etiqueta `conversational` y compatibilidad con text-generation-inference y endpoints de Hugging Face. No obstante, la model card es extremadamente escasa: no documenta el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni resultados de evaluacion. El repositorio aparece con un tamano de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere que se trata de una publicacion reciente y sin validacion comunitaria.

Por su naturaleza (fine-tuning de Qwen3-4B), hereda las capacidades base del modelo original: generacion de texto, razonamiento, codigo y soporte multilingue, ademas del modo de razonamiento (thinking mode) caracteristico de la familia Qwen3. Sin embargo, al no existir documentacion tecnica adicional, cualquier afirmacion sobre mejoras especificas del ajuste debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | aproximadamente 4.000 millones (heredado de Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (Qwen3-4B base soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en bnb-4bit; los pesos publicados son safetensors) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only denso de la familia Qwen3 de Alibaba, en su variante de 4.000 millones de parametros. El punto de partida fue la version `unsloth/Qwen3-4B-unsloth-bnb-4bit`, es decir, una cuantizacion en 4 bits (bitsandbytes) preparada por Unsloth para facilitar el ajuste fino con menos memoria. El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que tipicamente implica un ajuste supervisado (SFT) sobre un dataset conversacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni de innovaciones tecnicas adicionales. Tampoco se documenta si se aplicaron tecnicas como LoRA/QLoRA (probable, dado el uso de Unsloth) ni si los pesos publicados son los adaptadores fusionados con el modelo base. La ausencia de estos datos impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y resolucion de problemas, heredados de Qwen3-4B (incluido el modo de razonamiento con etiquetas think del modelo base, aunque no confirmado en este ajuste).
- Generacion de codigo y matematicas, como capacidad base de Qwen3-4B.
- Soporte de tool calling / function calling: no documentado en la model card; probablemente heredado del base, pero sin confirmar.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles; el modelo base Qwen3 soporta multiples idiomas, pero el ajuste puede haber reducido esa cobertura.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno en ingles gracias a su naturaleza conversacional y a la ventana de contexto heredada de Qwen3-4B (hasta 32.768 tokens en el modelo base). Adecuado para prototipos y demos.
- Generacion de codigo en entornos de desarrollo: al derivar de Qwen3-4B, puede asistir en autocompletado y explicacion de codigo; su tamano permite ejecucion en GPU de consumo.
- Chatbot de soporte tecnico especializado: si el ajuste se realizo sobre un dominio concreto (no documentado), podria emplearse para atencion al cliente; se recomienda validar antes de produccion.
- Prototipado rapido de aplicaciones LLM: su licencia Apache 2.0 y su tamano compacto lo hacen util para experimentar con pipelines de text-generation-inference o transformers.
- Educacion y tutoria automatizada: generacion de explicaciones y respuestas en ingles para plataformas de aprendizaje.
- Investigacion sobre fine-tuning: sirve como ejemplo reproducible de ajuste con Unsloth/TRL sobre Qwen3-4B para estudiar el impacto del SFT en modelos pequenos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B, puede ejecutarse en GPUs de consumo con cuantizacion adicional, aunque los pesos publicados son safetensors en precision completa o mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16 para 4.000 millones de parametros; unos 4-5 GB en cuantizacion de 4 bits (estimacion basada en el tamano, no confirmada para este ajuste).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) usando cuantizacion; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fajri-ai-4b | ~4B | no disponible (base: 32.768) | apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-4B | ~4B | 32.768 nativo (ampliable) | apache-2.0 | Hugging Face, ampliamente validado |
| Llama 3.2 3B | ~3B | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente validado |
| Phi-3.5-mini | ~3,8B | 128.000 | MIT | Hugging Face, ampliamente validado |

El modelo de referencia directo es Qwen3-4B original, del que este ajuste deriva; al no existir benchmarks propios, no es posible afirmar que mejore al base. Frente a Llama 3.2 3B y Phi-3.5-mini, ofrece un contexto declarado menor (heredado) y una validacion comunitaria inexistente, aunque comparte la ventaja de una licencia permisiva.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta dataset, proceso de entrenamiento ni evaluacion, lo que impide verificar la calidad del ajuste.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no haber sido evaluado publicamente.
- Idiomas: solo se declara ingles; el ajuste podria haber degradado el soporte multilingue del Qwen3-4B base.
- Sesgos: desconocidos, al no documentarse la composicion del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; no recomendado para produccion sin evaluacion previa.
- Posible perdida de capacidades del base (tool calling, thinking mode) tras el ajuste, no verificable con la informacion disponible.
- El tamano del repositorio aparece como 0.0 GB, lo que podria indicar que los pesos no estan completamente subidos o que la informacion esta desactualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fajriag/fajri-ai-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de TRL: https://huggingface.co/docs/trl
- Familia Qwen3 (Alibaba): https://huggingface.co/Qwen
