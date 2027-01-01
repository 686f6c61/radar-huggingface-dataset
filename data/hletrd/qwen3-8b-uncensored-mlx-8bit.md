# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

hletrd/Qwen3-8B-Uncensored-MLX-8bit es una distribucion cuantizada a 8 bits en formato MLX del modelo base Qwen/Qwen3-8B, publicada por el usuario hletrd. Se trata de un fine-tune derivado del Qwen3-8B de Alibaba (familia Qwen3), al que se le ha aplicado un proceso de "abliteration" para reducir la censura y los rechazos integrados, orientado a generar respuestas sin filtros de seguridad. El paquete esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX de Apple.

El modelo hereda la arquitectura y la ventana de contexto del Qwen3-8B original: un transformer denso de aproximadamente 8.000 millones de parametros con capacidad multimodal de uso de "thinking mode" (etiquetas think). Al estar cuantizado a 8 bits y serializado en safetensors para MLX, el repositorio ocupa 8,7 GB, lo que lo hace viable en Macs con memoria unificada suficiente.

La relevancia practica de esta ficha es limitada pero concreta: sirve a desarrolladores en Apple Silicon que quieran desplegar localmente un Qwen3-8B con censura reducida, usando MLX, y que acepten las condiciones de acceso restringido (gated) del repositorio. El modelo solo declara soporte de ingles (`en`) y cuenta con 314 descargas y 0 likes en la fecha de actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B), con thinking mode |
| Parametros totales | 8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX cuantizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repo | 8,7 GB |
| Acceso | Restringido (gated) |
| Modelo base | Qwen/Qwen3-8B |
| Tarea | text-generation / conversational |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.000 millones de parametros que integra un modo de razonamiento explicito (thinking mode, con etiquetas think) y capacidades conversacionales multiturno. Sobre el modelo base se ha aplicado un procedimiento de abliteration, tecnica que consiste en identificar y remover las direcciones internas de la red responsables de activar las conductas de rechazo, reduciendo asi la tendencia a negarse a responder ciertas peticiones. No se ha documentado en la informacion disponible el dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO en este fine-tune.

La cuantizacion a 8 bits se realizo en formato MLX, la libreria de Apple para inferencia optimizada en chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El repositorio esta marcado como gated, por lo que el acceso requiere aceptar condiciones en Hugging Face. No se dispone de informacion sobre calibracion de la cuantizacion ni sobre perdida de calidad respecto al modelo base en punto flotante.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles.
- Razonamiento con thinking mode (etiquetas think), heredado del modelo base.
- Codigo y matematicas, como capacidades generales de la familia Qwen3-8B.
- Reduccion de rechazos y censura mediante abliteration, permitiendo respuestas que el modelo base rechazaria.
- No se confirma en la informacion disponible el soporte de tool calling, function calling ni agentes.
- No se confirma soporte multimodal (vision ni audio).
- Capacidades multilingues limitadas: el modelo declara solo `en`.

## Casos de uso

- Inferencia local en Apple Silicon: desplegar un Qwen3-8B de 8 bits en MLX en un Mac con M3 Max o M4 Pro/Max, aprovechando la aceleracion Metal y la memoria unificada para ejecutar el modelo de forma completamente offline.
- Investigacion sobre abliteration y seguridad de modelos: estudiar el efecto del procedimiento de abliteration comparando este checkpoint con Qwen/Qwen3-8B original en una bateria de evaluaciones de rechazo y calidad.
- Prototipado de asistentes conversacionales sin filtros en entornos de investigacion controlada, donde se requiere explorar limites de respuesta o evaluar sesgos y riesgos.
- Generacion de texto creativo y ensayos en ingles en aplicaciones de escritorio para Mac, con privacidad total al no salir la inferencia del dispositivo.
- Experimentos academicos de evaluation de alineacion y red-teaming, usando el modelo como sujeto de prueba junto a versiones alineadas del mismo base.
- Integracion en pipelines MLX de desarrollo para comprobar rendimiento de cuantizacion 8-bit y exportacion a otras plataformas compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al ser un checkpoint cuantizado a 8 bits de un modelo de 8B, se requiere aproximadamente 8-9 GB de memoria para los pesos, mas overhead de contexto y KV-cache; el repo ocupa 8,7 GB.
- Hardware recomendado: chips Apple Silicon con al menos 16 GB de memoria unificada; idealmente M2/M3/M4 Pro o Max (24-36 GB) para margen abundante con contexto largo.
- Compatibilidad con GPU de consumo: esta version es especifica de MLX, por lo que no se ejecuta en GPUs NVIDIA/AMD de consumo; para esas plataformas seria necesario un checkpoint GGUF o de otro formato.
- Opciones de despliegue: MLX (libreria `mlx` / `mlx_lm`), que es el entorno para el que esta formateado este checkpoint. Otras opciones como llama.cpp, Ollama, vLLM o TGI no aplican directamente a este formato.
- Latencia y throughput: no se dispone de mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso | Formato |
|---|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | 8B (sin verificar) | No disponible | 8-bit | Apache 2.0 | Gated | safetensors (MLX) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Original / FP | Apache 2.0 | Abierto | safetensors |
| Otros ablaciones de Qwen3-8B | 8B | No disponible | Variable | Apache 2.0 | Variable | Variable |

No se dispone de informacion en la busqueda proporcionada sobre otras versiones abliteradas o cuantizadas de Qwen3-8B para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La abliteration elimina barreras de seguridad y puede producir contenido inapropiado, peligroso o ilegal; no es apto para uso comercial orientado al publico sin evaluacion adicional.
- Riesgo de alucinacion heredado del modelo base y, potencialmente, incrementado por la cuantizacion a 8 bits y por el procedimiento de abliteration, que puede degradar capacidades de instruccion.
- Soporte de idioma limitado a ingles; el rendimiento en castellano no esta documentado ni garantizado.
- El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; verificar validez de la licencia Apache 2.0 sobre el artefacto derivado es responsabilidad del usuario.
- Formato exclusivo MLX: no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconversion.
- No se ofrecen garantias de calidad ni de reproducibilidad: el autor es un usuario individual, con 0 likes y 314 descargas, sin documentacion tecnica de la cuantizacion.
- Se debe informar siempre a los usuarios finales de que estan interactuando con un modelo sin filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Libreria MLX: https://github.com/ml-explore/mlx
