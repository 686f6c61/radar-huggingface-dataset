# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-Basalt

## Resumen
ThinkingCap-Qwen3.8-Flash-Next-Basalt es un fichero de pesos cuantizado en formato `.basalt` (version 2) para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120). Lo publica el usuario johnlockejrr a partir de un trabajo previo de BottleCap AI: un finetune de Qwen3.8-Flash-Next denominado ThinkingCap, cuyo objetivo es reducir el numero de tokens de razonamiento (thinking) necesarios sin sacrificar precision.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision-lenguaje (pipeline image-text-to-text) y decodificacion especulativa mediante un drafter MTP integrado. ThinkingCap reduce el pensamiento en aproximadamente un 38,5 % de media respecto al Qwen3.8-Flash-Next original, manteniendo una precision en torno al 88,8 % frente al 89,8 % del modelo de referencia.

Este paquete concreto empaqueta en un unico fichero de unos 91 GB los pesos cuantizados IQ4_XS, el tokenizador, el protocolo de chat, el proyector de vision, el drafter MTP y la tabla de hiperconexiones en int8. Es relevante para quienes despliegan modelos grandes en una sola tarjeta Blackwell o en un DGX Spark, ya que permite servir el modelo con hasta 262.144 tokens de contexto y multiples peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision-lenguaje y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | IQ4_XS (estilo Unsloth), cache KV en int8 opcional |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.basalt` (version 2), convertido desde GGUF IQ4_XS |
| Tamano del fichero | ~91 GB (~90,9 GiB) |
| SHA-256 | `a1e7035cb3de17bd53580996a9c6639666a2ce4bd3b02cf21a86521c8628f9e0` |
| Motor de inferencia | Basalt 0.2.0 o superior |
| Hardware objetivo | NVIDIA Blackwell (sm_120), DGX Spark GB10 |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3.8-Flash-Next, un transformer MoE de Qwen con capacidad multimodal (procesa imagen y texto y genera texto). Sobre esa base, BottleCap AI aplico un finetune orientado a la eficiencia del razonamiento: el modelo ThinkingCap produce aproximadamente un 38,5 % menos de tokens de pensamiento en promedio, con una precision agregada del 88,8 % frente al 89,8 % del Flash-Next original. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El paquete `.basalt` incorpora varias piezas tecnicas destacables: decodificacion especulativa mediante un drafter MTP (con ventana configurable con `--spec`, por defecto 8; los tokens redactados se verifican, por lo que la salida greedy coincide con la decodificacion normal), un proyector de vision para imagenes y video (el video requiere FFmpeg en la maquina) y una tabla de hiperconexiones en int8. La conversion se realizo con la ruta GGUF Flash-Next de Basalt usando `--sections-from` sobre el pack oficial `jesdga/Qwen3.8-Flash-Next-Basalt` y `--compat-bf16`, sin necesidad de PyTorch. Los pesos de lenguaje son de ThinkingCap IQ4_XS; las secciones MTP y de vision se copiaron del pack oficial de Flash-Next.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento (thinking), activado por defecto con `reasoning_effort: xhigh` en la plantilla de chat.
- Razonamiento eficiente en tokens: menor consumo de tokens de pensamiento que el modelo base con precision casi identica.
- Procesamiento de imagenes (vision-lenguaje) mediante el proyector de vision incluido en el paquete.
- Procesamiento de video, siempre que FFmpeg este instalado en la maquina.
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Servicio concurrente de multiples peticiones cuando el margen de KV lo permite.
- API compatible con OpenAI y Anthropic a traves del servidor Basalt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Razonamiento con presupuesto de tokens ajustado: al reducir el pensamiento en torno a un 38,5 %, encaja en pipelines donde el coste por token de salida es critico, como clasificacion compleja o extraccion estructurada con verificacion.
- Analisis de imagenes en local: el proyector de vision permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de video con FFmpeg: transcripcion visual y resumen de clips en flujos de monitorizacion o catalogacion de contenido.
- Despliegue en una sola GPU Blackwell: el formato `.basalt` mantiene los expertos que no caben en VRAM en RAM del sistema (o memoria unificada en DGX Spark), lo que permite servir un MoE grande en hardware de una tarjeta.
- Servicio de chat multi-turno con contexto largo: la ventana de hasta 262.144 tokens (con cache KV en int8) admite conversaciones extensas o documentos largos en una sola sesion.
- Backend compatible con OpenAI y Anthropic: se puede integrar como sustituto local en aplicaciones existentes que ya consumen esas APIs, sin reescribir el cliente.
- Inferencia concurrente en produccion interna: con margen de KV suficiente, Basalt atiende varias peticiones simultaneas en una tarjeta, adecuado para equipos pequenos o entornos de investigación.

## Benchmarks y rendimiento
Los datos disponibles provienen de las model cards de BottleCap (BF16 con vLLM o GGUF con llama.cpp), no de mediciones de este paquete Basalt concreto.

| Metrica | BF16 (vLLM) | IQ4_XS (llama.cpp) | Delta |
|---|---:|---:|---:|
| AIME 2026 | 97,19 % | 97,50 % | +0,31 pp |
| RealWorldQA | 84,67 % | 84,51 % | −0,16 pp |

Comparativa ThinkingCap frente a Flash-Next original (BF16, vLLM, `xhigh`): ~38,5 % menos tokens de pensamiento en media macro, con precision de ~88,8 % frente a ~89,8 %.

Calidad del pack Basalt oficial de Flash-Next (no de ThinkingCap, segun la card de jesdga): fichero de 90,9 GiB, PPL 3,231, KLD 0,0818, top-1 90,52 % frente a la referencia BF16. Este paquete ThinkingCap no ha sido re-evaluado en Basalt.

## Requisitos de hardware
- VRAM: el fichero pesa ~91 GB; en una tarjeta Blackwell con menos VRAM los expertos que no caben permanecen en RAM del sistema. En DGX Spark (~128 GiB de memoria unificada) conviene mantener el contexto moderado para que pesos y KV quepan juntos.
- GPU recomendadas: una GPU NVIDIA Blackwell (sm_120) o un DGX Spark GB10; en hosts multi-GPU se puede usar un nivel de expertos peer opcional.
- GPU de consumo: no disponible; el modelo esta pensado para Blackwell y no se documenta compatibilidad con RTX 4090 u otras arquitecturas.
- Despliegue: motor Basalt 0.2.0 o superior (`bin/basalt serve`), con opciones `--kv int8`, `--spec N` y `--vision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP y el servicio concurrente estan pensados para mejorar el rendimiento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-Basalt (este) | no disponible (MoE) | 262.144 | `.basalt` / Basalt | qwen-community-license-1.0 | IQ4_XS, vision y MTP incluidos |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | BF16 / GGUF | qwen-community-license-1.0 | Modelo fuente sin cuantizar para vLLM o llama.cpp |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | 262.144 | `.basalt` / Basalt | qwen-community-license-1.0 | Flash-Next original en Basalt; PPL 3,231 en IQ4_XS |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors (original) | qwen-community-license-1.0 | Modelo base de referencia |

## Limitaciones y advertencias
- Las cifras de precision y ahorro de tokens proceden de ejecuciones BF16 o GGUF, no de este fichero Basalt; el pack no ha sido re-evaluado en Basalt.
- Las tablas de velocidad y calidad del pack Basalt oficial corresponden al Qwen original, no a ThinkingCap.
- La decodificacion greedy puede entrar en bucles; se recomienda mantener temperatura 1.0, top-p 0.95, top-k 20 y min_p 0.0.
- El contexto por defecto es de 8.192 tokens; ampliarlo hasta 262.144 exige planificar el uso de KV (int8 ayuda) y vigilar el encaje en memoria.
- Requiere Basalt 0.2.0 o superior y una GPU Blackwell; no es portable a otros motores sin conversion.
- El video necesita FFmpeg instalado.
- Licencia qwen-community-license-1.0: conviene revisar sus terminos antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion especifico ni cobertura de idiomas en la documentacion disponible.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-Basalt
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF
- Pack Basalt donante: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- GGUF oficial de Qwen3.8-Flash-Next: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Flash-Next en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
- Documentacion del formato de fichero Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
