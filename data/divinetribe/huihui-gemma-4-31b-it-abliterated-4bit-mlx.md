# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversion cuantizada a 4 bits en formato MLX del modelo Gemma 4 31B Instruct en su variante "abliterated" creada por huihui-ai. La publica divinetribe como parte de su coleccion de modelos abliterados para Apple Silicon, con el objetivo de ejecutar un modelo de 31.000 millones de parametros completamente en local sobre Macs con chip M-series, sin nube, sin clave de API y sin filtros de rechazo.

El modelo parte de google/gemma-4-31b-it, pasa por la abliteracion de huihui-ai (que elimina ortogonalmente la direccion de rechazo de los pesos) y se convierte a 4 bits afines con tamano de grupo 64 mediante `mlx_lm.convert`. El resultado ocupa 17,3 GB en disco repartidos en 4 shards y esta pensado para Macs con 32 GB de RAM unificada (24 GB para contextos cortos).

Su relevancia actual es doble: por un lado demuestra que un modelo de 31B puede correr en hardware de consumo Apple con cuantizacion agresiva; por otro, forma parte del ecosistema "Claude Code Local", un servidor MLX nativo de la API de Anthropic que permite usar agentes de codigo en local sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards) |
| Tamano en disco | 17,3 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | huihui-ai/Huihui-gemma-4-31B-it-abliterated (y google/gemma-4-31b-it como origen) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4, un transformer de 31.000 millones de parametros en su variante Instruct (it). Sobre esa base, huihui-ai aplica abliteracion: una tecnica que ortogonaliza la direccion de rechazo de los pesos para que el modelo responda a instrucciones que un Instruct estandar declinaria, manteniendo coherencia en tareas normales. Los detalles concretos de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

La aportacion de divinetribe es la conversion a MLX: cuantizacion 4-bit affine con group size 64 mediante `mlx_lm.convert`, generando 4 shards en safetensors MLX. Esta cuantizacion reduce el modelo a 17,3 GB, suficiente para cargarlo en Macs con 24-32 GB de memoria unificada. No se han documentado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones generales (al ser Gemma 4 Instruct).
- Respuestas sin filtros de rechazo gracias a la abliteracion (el modelo contesta a peticiones que un Instruct estandar declinaria).
- Uso como agente local: se integra en el proyecto Claude Code Local mediante un servidor MLX compatible con la API de Anthropic.
- Ejecucion 100% en dispositivo (on-device) en Apple Silicon, sin conexion a red.
- Compatible con LM Studio y cualquier herramienta que lea modelos MLX.
- Capacidades de tool calling, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Soporte multilingue: solo ingles segun la model card.

## Casos de uso

- Agente de codigo en local: usado como uno de los modelos del leaderboard "Agent-12" de Claude Code Local, donde ejecuta tareas de agente verificadas por el sistema de archivos sobre Apple Silicon, sin enviar codigo a la nube.
- Desarrollo con requisitos de privacidad: al ejecutarse integramente en local en un Mac, es apto para procesar codigo propietario o datos sensibles que no pueden salir del equipo.
- Asistente conversacional sin filtros: util para investigacion sobre seguridad de LLM, estudios de jailbreak o evaluacion de sesgos, donde se necesita un modelo que no decline peticiones.
- Prototipado en Mac con 32 GB: permite a desarrolladores individuales probar un modelo de 31B en hardware de consumo sin invertir en GPU dedicada.
- Generacion de texto en ingles en pipelines offline: para entornos aislados o air-gapped donde no hay acceso a APIs externas.
- Evaluacion comparativa de cuantizacion: como referencia para medir la perdida de calidad de Gemma 4 31B al pasar a 4 bits MLX frente a versiones sin cuantizar.
- Integracion via LM Studio: para usuarios que prefieren interfaz grafica y quieren cargar el modelo sin escribir codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 32 GB de RAM recomendada en Mac; 24 GB para contextos cortos.
- GPU: no requiere GPU dedicada; esta disenado para Apple Silicon (M1, M2, M3, M4, M5).
- Hardware de consumo: si cabe en Macs con 32 GB de memoria unificada. No esta pensado para GPUs NVIDIA ni para CUDA.
- Despliegue: `mlx-lm` (CLI y Python), LM Studio y, a traves de Claude Code Local, un servidor MLX con API compatible con Anthropic.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No compatible con llama.cpp, Ollama (formato GGUF) ni TGI, segun la model card ("no GGUF, no llama.cpp").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx | 31B (sin verificar) | no disponible | MLX safetensors 4-bit | Apple Silicon, 32 GB RAM | apache-2.0 |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B (sin verificar) | no disponible | safetensors (sin cuantizar) | GPU dedicada o Mac con mas RAM | apache-2.0 |
| google/gemma-4-31b-it | 31B (sin verificar) | no disponible | safetensors | GPU dedicada o Mac con mas RAM | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: al estar abliterado, respondera a instrucciones que un Instruct estandar rechazaria. La responsabilidad de uso recae en el usuario, asi que hay que cumplir la licencia del modelo base y la legislacion aplicable.
- Sesgos: no se documentan sesgos especificos, pero al derivar de Gemma 4 mantiene los sesgos del modelo original.
- Riesgo de alucinacion: no se cuantifica, pero es esperable en un LLM de este tamano cuantizado a 4 bits.
- Idiomas: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no esta indicada en la informacion proporcionada.
- Cuantizacion: la conversion a 4 bits puede degradar la calidad frente a la version sin cuantizar; no se han publicado evaluaciones al respecto.
- Plataforma: exclusivo de Apple Silicon con MLX; no funciona en CUDA, GGUF, llama.cpp ni Ollama.
- Requisitos de memoria: 17,3 GB en disco y 24-32 GB de RAM unificada; no cabe en Macs de 16 GB.
- Licencia: apache-2.0 en este repo, pero conviene verificar la licencia del modelo base google/gemma-4-31b-it antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Autor de la abliteracion: https://huggingface.co/huihui-ai
- Perfil del autor de la conversion: https://huggingface.co/divinetribe
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
