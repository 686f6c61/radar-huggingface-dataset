# n0wherefast/Qwen-4B-CodeThink-Abliterated-GGUF

## Resumen

Qwen-4B-CodeThink-Abliterated-GGUF es un adaptador LoRA publicado por el usuario n0wherefast sobre el modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, que a su vez deriva del Qwen3-4B-Instruct-2507 de Alibaba. El repositorio combina pesos en formato PEFT (safetensors) y conversiones a GGUF, orientadas a inferencia local con llama.cpp y derivados. La model card del autor es practicamente una plantilla sin rellenar: no documenta datos de entrenamiento, hiperparametros, licencia ni evaluacion.

El nombre sugiere dos modificaciones respecto al modelo base: un ajuste orientado a generacion de codigo y razonamiento (CodeThink) y una "abliteracion", tecnica de edicion de pesos que elimina direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo a ciertas peticiones. Ninguna de las dos esta documentada tecnicamente en el repositorio, por lo que su alcance real es desconocido.

El dato mas llamativo es la discrepancia entre el nombre (4B) y el recuento real de parametros en safetensors: 74.317.824, es decir, aproximadamente 74 millones. Eso corresponde al tamano tipico de un adaptador LoRA, no al modelo fusionado. El repo ocupa 13,4 GB, coherente con incluir tanto el adaptador como conversiones GGUF del modelo completo. Cualquier uso en produccion exige verificar que artefacto se esta cargando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 74.317.824 en safetensors (adaptador LoRA); el modelo base Qwen3-4B tiene aproximadamente 4.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio; el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero el valor exacto no esta documentado aqui |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3, en su variante Instruct-2507 de 4.000 millones de parametros, sobre el que huihui-ai aplico una abliteracion. Sobre ese modelo, n0wherefast entreno un adaptador LoRA con Unsloth (segun los tags del repositorio) y lo publico como modulo PEFT. El repositorio incluye ademas conversiones GGUF, presumiblemente del modelo fusionado, aunque no se especifica el proceso de fusion ni las herramientas empleadas.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF/DPO ni los hiperparametros del LoRA. La model card conserva todos los campos de plantilla con "[More Information Needed]". Tampoco se documenta la tecnica de abliteracion aplicada ni su intensidad. La unica referencia tecnica del repositorio es la cita generica al calculador de impacto climatico (arxiv:1910.09700), que no describe el modelo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct.
- Razonamiento y generacion de codigo, presumiblemente reforzados por el ajuste "CodeThink", aunque sin evaluacion publicada que lo confirme.
- Modo de razonamiento con etiquetas think, propio de la familia Qwen3, aunque no se verifica si el adaptador lo preserva.
- Soporte de tool calling y function calling: probable por herencia del modelo base, no confirmado en este repositorio.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Reduccion de rechazos por la abliteracion: comportamiento esperado de la tecnica, sin medicion publicada.

## Casos de uso

- Prototipado de asistentes de codigo en local: el adaptador puede cargarse sobre el modelo base con PEFT y probarse en entornos de desarrollo sin GPU de datacenter, dado el tamano de 4B del modelo subyacente.
- Experimentacion con abliteracion: util para investigadores que quieran estudiar como afecta la eliminacion de direcciones de rechazo al comportamiento del modelo en tareas de seguridad y alineamiento.
- Generacion de codigo en pipelines internos: el modelo base Qwen3-4B rinde razonablemente en tareas de programacion y cabe en GPUs de consumo en cuantizacion GGUF, lo que permite integrarlo en herramientas de autocompletado o revision de codigo.
- Despliegue en estaciones de trabajo sin conexion: los GGUF permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 8-16 GB de VRAM, adecuado para entornos con requisitos de privacidad.
- Fine-tuning posterior como punto de partida: al ser un adaptador LoRA, sirve de base para experimentos de ajuste adicional con Unsloth o PEFT sobre el modelo abliterado.
- Evaluacion comparativa de variantes abliteradas: permite medir diferencias de comportamiento frente al Qwen3-4B-Instruct original en benchmarks de razonamiento y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo completo en FP16: aproximadamente 8 GB para los 4.000 millones de parametros del base.
- En cuantizacion GGUF de 4 bits: aproximadamente 2,5-3 GB de VRAM, con margen para contexto adicional.
- En cuantizacion GGUF de 8 bits: aproximadamente 4,5-5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para FP16; A100/H100 solo si se necesita throughput alto.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el adaptador PEFT, transformers con peft y, potencialmente, vLLM o TGI tras fusionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| n0wherefast/Qwen-4B-CodeThink-Abliterated-GGUF | Adaptador sobre Qwen3-4B (74 M en safetensors) | no disponible | no disponible | Hugging Face, 0 descargas |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | ~4.000 M | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible | Apache 2.0 (segun el modelo original) | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | variable | depende del base | variable | Hugging Face |

La comparativa se limita a la genealogia del modelo: no hay datos de rendimiento publicados para esta variante, y la licencia no esta declarada, lo que impide confirmar si hereda la Apache 2.0 del Qwen3 original.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, licencia, idiomas ni evaluacion.
- Discrepancia critica entre el nombre "4B" y los 74 millones de parametros del safetensors: es un adaptador LoRA, no un modelo completo; hay que fusionarlo o usar los GGUF para inferencia real.
- La abliteracion elimina mecanismos de rechazo y puede aumentar la probabilidad de generar contenido danino, sesgado o inseguro; no se ha evaluado su impacto.
- Riesgo de alucinacion propio de un modelo de 4B, agravado por la falta de evaluacion.
- Licencia no declarada: no se puede asumir uso comercial permitido; verificar la licencia del modelo base y del adaptador antes de desplegar.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en el mismo dia: sin validacion de la comunidad.
- El autor es un usuario individual sin historial documentado; no hay garantias de mantenimiento ni soporte.
- No se especifican los niveles de cuantizacion GGUF incluidos ni su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/n0wherefast/Qwen-4B-CodeThink-Abliterated-GGUF
- Modelo base del adaptador: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Referencia citada en la model card (calculador de impacto climatico): https://mlco2.github.io/impact
- Paper citado (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
