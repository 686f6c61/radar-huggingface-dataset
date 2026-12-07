# balllvin/Dory1.0-4B-abliterated-NVFP4-MLX

## Resumen

Dory1.0-4B-abliterated-NVFP4-MLX es una cuantizacion en formato MLX del modelo Dory1.0-4B-abliterated-NVFP4, publicada por el usuario balllvin en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 3.975 millones de parametros (unos 4B), derivado de una version "abliterated" del modelo Dory 1.0, es decir, una variante en la que se han eliminado o atenuado los mecanismos de rechazo del modelo original. El resultado es un modelo conversacional en ingles pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX.

El modelo ha sido cuantizado a 4 bits en formato NVFP4, una representacion de coma flotante de 4 bits desarrollada por NVIDIA, y posteriormente convertida al formato MLX para su uso en Macs con chip M-series. El repositorio ocupa 3,2 GB y esta pensado para inferencia local en entornos Apple. La licencia declarada es OpenMDW-1.1, una licencia abierta para modelos de IA, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

Por su tamano y su naturaleza "abliterated", el modelo se orienta a experimentacion y a casos de uso donde se requiere baja censura en las respuestas, no a despliegues de produccion con requisitos estrictos de seguridad. La informacion publica disponible es escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin confirmar) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4, convertido a MLX |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW-1.1 (acceso restringido, gated) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Dory1.0-4B. Por el tamano (4B) y la categoria de modelo conversacional, lo mas probable es que se trate de un transformer decoder-only, pero no hay confirmacion en la informacion proporcionada. Tampoco se conocen el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La caracteristica tecnica destacable es la cuantizacion: el modelo original fue cuantizado a NVFP4 (formato de 4 bits con escala por bloque) y despues convertido a MLX, el framework de Apple para ejecutar modelos en chips M-series. El prefijo "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, un procedimiento que elimina la capacidad del modelo de negarse a responder ciertas peticiones. No se detalla el metodo exacto ni el grado de ablacion aplicado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Modelo "abliterated": no aplica rechazos ante peticiones que el modelo original rechazaria.
- Inferencia local en hardware Apple Silicon mediante MLX.
- Cuantizacion 4-bit que reduce el uso de memoria a costa de cierta perdida de calidad.
- No se ha confirmado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha confirmado soporte multilingue mas alla del ingles.
- No se ha confirmado capacidad de vision, audio ni modo thinking.

## Casos de uso

- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la ablacion de rechazos pueden usar este modelo para comparar comportamientos frente al original.
- Inferencia local en Mac: el formato MLX permite ejecutar el modelo en Macs con chip M-series sin GPU dedicada, util para prototipos y demos offline.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido donde los filtros del modelo original resultan limitantes.
- Pruebas de robustez y seguridad: evaluar como se comporta un modelo sin mecanismos de rechazo ante prompts adversarios, como parte de auditorias de alineacion.
- Chat conversacional en ingles de bajo coste: al caber en memoria de un Mac moderno, sirve para asistentes personales locales sin conexion.
- Docencia y formacion: demostrar en clase el funcionamiento de la cuantizacion 4-bit y del formato MLX con un modelo de 4B manejable.
- Investigacion sobre cuantizacion: comparar la calidad de NVFP4-MLX frente a otras cuantizaciones (GGUF, AWQ) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,2 GB para los pesos en 4-bit, mas overhead de inferencia; en la practica se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No esta pensado para GPUs NVIDIA o AMD: el formato MLX es especifico de Apple.
- Cabe en Macs consumer con 8 GB o mas de memoria unificada, aunque 16 GB ofrece mas margen para contexto largo.
- Despliegue: framework MLX (`mlx-lm`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory1.0-4B-abliterated-NVFP4-MLX | ~4B | no disponible | MLX safetensors 4-bit | OpenMDW-1.1, gated | Hugging Face (restringido) |
| Dory1.0-4B-abliterated-NVFP4 (base) | ~4B | no disponible | NVFP4 | no disponible | Hugging Face |
| Alternativas abliterated de 4B (p. ej. Llama-3.2-3B abliterated) | ~3-4B | variable | GGUF, safetensors | variable | Hugging Face, Ollama |
| Alternativas MLX de 4B (p. ej. Qwen2.5-3B MLX 4-bit) | ~3-4B | variable | MLX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Modelo "abliterated": carece de mecanismos de rechazo, lo que implica riesgos de generar contenido danino, sesgado o inapropiado sin filtro.
- Solo soporta ingles; no se ha confirmado capacidad multilingue.
- Riesgo de alucinacion propio de modelos de 4B, agravado por la cuantizacion 4-bit.
- La cuantizacion NVFP4 y la conversion a MLX pueden degradar la calidad respecto al modelo original en precision completa.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia OpenMDW-1.1: conviene revisar sus terminos antes de uso comercial; no se detallan restricciones especificas en la informacion disponible.
- Formato MLX exclusivo de Apple Silicon: no desplegable en GPUs NVIDIA/AMD sin conversion.
- Sin model card detallada, sin benchmarks y con muy pocas descargas (58): trazabilidad y soporte limitados.
- No recomendado para produccion con requisitos de seguridad o compliance sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4-MLX
- Modelo base: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4
- Framework MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Licencia OpenMDW-1.1: https://openmdw.ai/
