# geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt

## Resumen

Naphula_Goetia-26B-A4B-v1.7-basalt es un paquete de pesos cuantizados para el motor de inferencia Basalt, construido por el usuario geoffsym a partir del modelo Naphula/Goetia-26B-A4B-v1.7, que a su vez es un fine-tune de google/gemma-4-26B-A4B-it. No se trata de un modelo entrenado desde cero, sino de una conversion de formato y cuantizacion orientada a despliegue eficiente en GPUs NVIDIA Blackwell (arquitectura sm_120). El paquete emplea expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8 y un modelo drafter para decodificacion especulativa.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 26B parametros totales con aproximadamente 4B parametros activos por token, heredado de la familia Gemma 4. El pack es exclusivamente de texto: el encoder de vision fue eliminado del config.json durante la conversion, por lo que no dispone de torre de vision. Requiere Basalt 0.6.0 o superior y una GPU Blackwell para funcionar.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue muy especifico, con 37 descargas y sin likes en el momento de la consulta, orientado a quien ya disponga del stack Basalt y hardware compatible. Su interes tecnico esta en el formato NVFP4/FP8 y en la configuracion de decodificacion especulativa con contexto de 262.144 tokens, no en capacidades nuevas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Gemma 4); pack para motor Basalt |
| Parametros totales | 26B (heredados del modelo base, no confirmado en la model card) |
| Parametros activos | ~4B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 en atencion, MLP y cabeza; KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (pack propietario del motor Basalt); 16,05 GiB, SHA-256 244d2f20...cd1d7 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Gemma 4, con 26B parametros totales y unos 4B activos por token. Sobre esa base, Naphula aplico un fine-tune (Goetia 26B A4B v1.7) y posteriormente geoffsym genero este pack mediante la herramienta convert.py de Basalt, siguiendo la misma receta que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8 y un drafter google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune de Goetia. La innovacion tecnica destacable de este pack es la combinacion de cuantizacion mixta NVFP4/FP8 con decodificacion especulativa, que permite servir un contexto de 262.144 tokens en una GPU de consumo de 16 GB (RTX 5060 Ti) con 11,34 GiB de VRAM y 9,85 GiB de RAM, segun los datos del autor.

## Capacidades

- Generacion de texto en modo text-only; el pack no incluye torre de vision.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Decodificacion especulativa mediante drafter, con 57,3% de precision de borrador medida por el autor.
- Contexto largo de hasta 262.144 tokens configurable en el motor Basalt.
- Soporte de tool calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de contexto largo en GPU de consumo: con 262.144 tokens de ventana y 11,34 GiB de VRAM en una RTX 5060 Ti, permite procesar documentos extensos o historiales de conversacion largos en hardware asequible.
- Procesamiento de corpus tecnicos: el contexto de 256K facilita el analisis de repositorios, manuales o expedientes completos en una sola pasada sin troceado.
- Generacion de codigo en local: al ser text-only y caber en 16 GB, puede integrarse en entornos de desarrollo sin GPU de datacenter, siempre que se disponga de Basalt y una GPU Blackwell.
- Prototipado de asistentes conversacionales multi-turno: el contexto largo reduce la perdida de informacion en dialogos extensos.
- Evaluacion de pipelines de decodificacion especulativa: util para investigadores que quieran medir el rendimiento del drafter Gemma 4 assistant en tareas reales (prefill 1713,5 t/s, decode 109,8 t/s).
- Investigacion sobre cuantizacion NVFP4/FP8: sirve como referencia practica de como afecta la cuantizacion mixta a la calidad y al throughput en un MoE de 26B.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision drafter | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 262.144 | fp16 | 2.048 | 1713,5 | 109,8 | 57,3% | 11,34 | 9,85 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,34 GiB para contexto completo de 262.144 tokens con KV en FP16, segun el autor.
- RAM del sistema: 9,85 GiB adicionales en la configuracion medida.
- GPU recomendadas: NVIDIA Blackwell con soporte sm_120; el autor valida RTX 5060 Ti 16 GB. Otras GPU Blackwell (RTX 5070, 5080, 5090) son compatibles a nivel de arquitectura, aunque no se documentan mediciones.
- GPU no compatibles: arquitecturas anteriores a Blackwell (Ampere, Ada Lovelace, Hopper) no estan soportadas por el requisito sm_120 del motor.
- Opciones de despliegue: exclusivamente Basalt 0.6.0 o superior (basalt-inference serve). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato .basalt.
- Latencia y throughput: prefill de 1713,5 t/s y decode de 109,8 t/s en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Goetia-26B-A4B-v1.7-basalt (este) | 26B totales / ~4B activos | 262.144 | .basalt NVFP4/FP8 | Apache 2.0 | Blackwell sm_120 |
| Naphula/Goetia-26B-A4B-v1.7 | 26B totales / ~4B activos | no disponible | safetensors (presumible) | Apache 2.0 | Cualquier GPU compatible |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | safetensors | Gemma (terminos propios) | Amplio |
| jesdga/Gemma-4-Basalt | 26B totales / ~4B activos | no disponible | .basalt NVFP4/FP8 | Apache 2.0 | Blackwell sm_120 |

## Limitaciones y advertencias

- El pack es text-only: se elimino el encoder de vision, por lo que no puede procesar imagenes.
- Requiere hardware NVIDIA Blackwell (sm_120); no funciona en generaciones anteriores.
- Depende exclusivamente del motor Basalt; no es portable a vLLM, llama.cpp u otros runners.
- El formato .basalt es propietario y su ecosistema es muy reducido (37 descargas, 0 likes).
- No se documentan evaluaciones de calidad, sesgos ni tasas de alucinacion del fine-tune Goetia.
- No se especifican los idiomas soportados ni el comportamiento multilingue.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los terminos de Gemma 4 subyacentes antes de uso comercial.
- El rendimiento medido corresponde a una unica configuracion de hardware; no hay datos de escalado a otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt
- Modelo base: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
