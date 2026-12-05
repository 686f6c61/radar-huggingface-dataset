# jamesedit/qwen35-4b-remotion-GGUF

## Resumen

qwen35-4b-remotion es un ajuste fino mediante QLoRA del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jamesedit en formato GGUF para llama.cpp. Su proposito es muy concreto: generar archivos de composicion completos de Remotion (React + TypeScript, extension `.tsx`) a partir de un prompt breve. La especializacion corrige un fallo observable del modelo base, que en esta tarea entraba en bucles de repeticion y producia salidas inutilizables.

El modelo conserva la torre de vision original de Qwen3.5-4B, de modo que sigue aceptando imagenes y capturas de pantalla como entrada, aunque el ajuste solo afecta al decodificador de texto. Con 4.326.350.848 parametros totales (4,33 mil millones) y una ventana de contexto declarada de 262.144 tokens en el GGUF, es un modelo pequeno que cabe en hardware de consumo.

Es relevante para desarrolladores que trabajan con Remotion y quieren generar composiciones de video programaticas sin escribir todo el codigo a mano, y como ejemplo de ajuste fino narrow sobre un modelo base pequeno con cuantizacion de 4 bits y soporte de vision preservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), decodificador de texto con torre de vision; incluye bloque MTP (multi-token prediction) |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; el autor recomienda cargar 8.192-16.384 |
| Tipos de cuantizacion | Q4_K_M (unico archivo de texto publicado); proyector de vision en F16 |
| Idiomas soportados | ingles (en), tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con decodificador de texto y torre de vision, que en el GGUF se empaqueta con arch `qwen35` y 33 bloques (32 capas mas 1 bloque MTP). El ajuste se realizo con QLoRA en 4 bits NF4 con computo en bf16, usando LoRA con r=16, alpha=32 y dropout de 0,05 sobre las proyecciones `q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj` y `gate/up/down_proj` del decodificador de texto. La torre de vision no se entreno. El total de parametros entrenables fue de 30,5 millones, un 0,67 % de los 4.570 millones del modelo base.

Los datos de entrenamiento son 47 archivos `.tsx` de Remotion escritos a mano, con una sola epoca y longitud maxima de 1536 tokens. La receta de inferencia recomendada es `enable_thinking = false`, `repetition_penalty = 1.15`, decodificacion greedy y `max_new_tokens >= 3072`. La cabeza MTP no la conserva `merge_and_unload()`, por lo que el autor copio los 15 tensores `mtp.*` byte a byte desde el checkpoint base al safetensors fusionado antes de la conversion; el GGUF resultante tiene los 393 tensores y `nextn_predict_layers = 1`, de modo que la decodificacion especulativa MTP queda intacta.

## Capacidades

- Generacion de archivos completos de composicion Remotion (`.tsx`) con React y TypeScript a partir de un prompt corto.
- Entrada de imagen y captura de pantalla (image-text-to-text) mediante el proyector de vision `mmproj`, con calidad de vision equivalente a la del modelo base.
- Generacion de texto y conversacion general al nivel del modelo base.
- Soporte multilingue limitado a ingles y tailandes.
- Capacidad de escribir archivos largos (salidas de 300 lineas o mas) siempre que se permita un limite de tokens generados suficiente.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.
- El modo thinking existe en el modelo base, pero el autor recomienda desactivarlo para esta tarea porque produce archivos cortos o incompletos.

## Casos de uso

- Generacion de composiciones de video programaticas: dado un prompt como "tarjeta de titulo que entra deslizando", el modelo produce un archivo `.tsx` completo y cerrado correctamente, listo para integrarse en un proyecto Remotion.
- Iteracion sobre composiciones existentes: enviando una captura de pantalla de una composicion junto con una pregunta, el modelo puede senalar errores de maquetacion o de codigo gracias a la torre de vision.
- Automatizacion de plantillas de video: generar variantes de una misma composicion (titulos, transiciones, animaciones) cambiando el prompt, con salidas deterministas mediante decodificacion greedy.
- Prototipado rapido para equipos de diseno: convertir una descripcion textual o un mockup en imagen en un componente React funcional sin escribir el boilerplate de Remotion.
- Servicio local de generacion de codigo: desplegado con `llama-server` y el endpoint compatible con OpenAI (`/v1/chat/completions`), se puede integrar en un editor o en un pipeline interno que acepte `image_url` en base64.
- Asistente de depuracion de composiciones: analizar capturas de errores de render o de consola y proponer correcciones sobre el codigo TypeScript.
- Ejemplo de referencia para ajuste fino narrow: sirve como plantilla metodologica para especializar un modelo base pequeno en un dominio concreto conservando vision y MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo documenta una comparacion A/B cualitativa con el modelo base en la tarea de Remotion:

| Tarea | Qwen3.5-4B base | Este modelo |
|---|---|---|
| Generacion de tarjeta de titulo Remotion (thinking off, repetition penalty 1.15, greedy) | Bucle de repeticion: la misma linea de import repetida cientos de veces, archivo inutilizable | Archivo `.tsx` completo de 304 lineas, cerrado correctamente con `};` |
| Uso directo sin correcciones | No | Si, como maximo correcciones menores |

## Requisitos de hardware

- VRAM estimada: el archivo de texto Q4_K_M ocupa 2,61 GB y el proyector de vision F16 0,63 GB, unos 3,3 GB en total; con cache KV para 8K-16K de contexto el consumo realista ronda los 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en A100/H100 el modelo queda muy desaprovechado pero funciona sin problema.
- Cabe en GPU consumer: si, practicamente en toda la gama actual con 6 GB o mas.
- Opciones de despliegue: llama.cpp (b12823 o superior), `llama-cli`, `llama-mtmd-cli` para vision, `llama-server` con API compatible con OpenAI, y LM Studio con runtime llama.cpp 2.80.1 o superior. Runtimes antiguos (2.71 y anteriores) fallan con el error `tensor 'blk.0.ssm_beta.weight' not found`.
- Contexto practico: cargar los 262.144 tokens declarados agota la memoria en una maquina normal; el autor recomienda 8.192-16.384.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-remotion (este modelo) | 4,33 mil millones | 262.144 declarados (8K-16K recomendado) | Si | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,57 mil millones | no disponible | Si | Apache-2.0 | safetensors en Hugging Face |
| Alternativas especializadas en generacion de codigo React/TypeScript de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base, donde este ajuste supera claramente en la tarea de Remotion pero mantiene el mismo nivel en el resto de capacidades.

## Limitaciones y advertencias

- Especializacion muy estrecha: fuera de la generacion de composiciones Remotion el modelo rinde como el base, sin mejoras.
- Entrenado con solo 47 archivos y una epoca, por lo que puede sobreajustar a los estilos presentes en ese corpus y fallar ante patrones de Remotion poco representados.
- Con thinking activado produce archivos cortos o incompletos; sin `repetition_penalty` entra en bucles.
- Requiere `max_new_tokens >= 3072`; limites menores truncan el archivo generado.
- El proyector `mmproj` es obligatorio para entrada de imagen; sin el, el modelo solo procesa texto.
- Riesgo de alucinacion en APIs de Remotion, props o imports que no existan en la version instalada del usuario.
- Idiomas limitados a ingles y tailandes; el castellano no esta cubierto de forma declarada.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de Qwen3.5-4B.
- Repositorio con pocas descargas (276) y ningun like en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
