# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario hletrd en Hugging Face. Se trata de un derivado "abliterated" y "uncensored": se han modificado los pesos para reducir los mecanismos de rechazo del modelo original, de modo que acepte peticiones que el modelo base tenderia a declinar. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX. El repositorio ocupa 2,3 GB, lo que encaja con una cuantizacion de 4 bits de un modelo de 4.000 millones de parametros. La ficha se basa unicamente en la informacion disponible en Hugging Face; la model card no aporta detalles de entrenamiento, benchmarks ni arquitectura especifica del derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (segun el modelo base Qwen3; no se detalla en la model card) |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar, no se infiere de los pesos) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-4B-Instruct-2507, la version instruct de 2027 de la familia Qwen3 de 4.000 millones de parametros, sobre una arquitectura transformer del fabricante Qwen. La model card no proporciona detalles sobre el proceso de "abliteration" ni sobre el dataset o numero de tokens usados para eliminar los rechazos; tampoco indica si hubo RLHF, DPO u otra fase de alineacion. El unico dato de entrenamiento verificable es que la cuantizacion a 4 bits se realizo con la herramienta MLX y que el modelo resultante se distribuye en safetensors para inferencia en Apple Silicon. No se dispone de informacion sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, aunque no se detallan en la model card.
- Reduccion de rechazos: el proceso de abliterated permite responder a peticiones que el modelo base rechazaria.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no confirmado en la informacion disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado en Apple Silicon: ejecutar un LLM local de 4B en Mac con MLX y 4-bit para pruebas rapidas de generacion de texto sin depender de la nube.
- Generacion de texto creativo y escritura: el modelo acepta peticiones que el modelo base filtra, lo que resulta util en proyectos de ficcion o escritura donde se necesita menor censura.
- Investigacion sobre seguridad y alineacion: comparar las salidas del modelo abliterated frente al Qwen3-4B-Instruct-2507 original para estudiar el efecto de la eliminacion de rechazos.
- Chat conversacional local en ingles, chino y coreano: asistente minimo para tareas de conversacion en esos idiomas con una huella de memoria baja.
- Educacion y traduccion informal: practicas de idiomas o traduccion asistida entre en/zh/ko en entornos sin conexion.
- Experimentos de cuantizacion: como referencia de calidad de un modelo 4-bit MLX frente a otras cuantizaciones (GGUF Q4, 8-bit) en una Mac.
- (No se recomienda para produccion con tool calling ni agentes, dado que esas capacidades no estan confirmadas.)

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,3 GB, de modo que la inferencia 4-bit requiere aproximadamente 2-3 GB de memoria unificada mas el overhead de MLX.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; no se recomienda CUDA al tratarse de pesos en formato MLX.
- Cabe en consumer GPU/Mac: si, en cualquier Mac con Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (libreria nativa); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (original) | 4B | no disponible | fp/16-bit, 8-bit | apache-2.0 | Hugging Face |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4B | no disponible | 4-bit MLX | apache-2.0 | Hugging Face (gated) |
| Modelos similares de 4B no censurados | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa simplificada: el derivado mantiene la licencia apache-2.0 y el tamano del base pero reduce memoria a cambio de una ligera perdida de precision por cuantizacion, y anade la eliminacion de rechazos. El acceso es restringido (gated) y las descargas son 253, lo que sugiere un uso comunitario limitado.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face para descargar el modelo.
- Modelo "uncensored" / abliterated: la eliminacion de rechazos puede aumentar la generacion de contenido sensible, ofensivo o peligroso; conviene evaluar los riesgos antes de usarlo.
- Riesgo de alucinacion: no hay datos de benchmarks ni evaluaciones de fiabilidad; el proceso de modificacion de pesos puede degradar la calidad respecto al base.
- Idiomas limitados a en, zh y ko segun la model card; el castellano no figura como idioma soportado.
- Contexto y arquitectura no documentados en la model card; no se puede confirmar la longitud de contexto ni el soporte de tool calling.
- Licencia apache-2.0: permite uso comercial, pero el autor del derivado no ofrece garantias adicionales.
- Solo para Apple Silicon con MLX; no sirve directamente en GPUs NVIDIA sin conversion.

## Enlaces

- Modelo: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Libreria MLX: https://github.com/ml-explore/mlx
