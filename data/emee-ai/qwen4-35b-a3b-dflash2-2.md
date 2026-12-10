# emee-ai/Qwen4-35B-A3B-DFlash2

## Resumen

Qwen4-35B-A3B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, publicado por emee-ai como fine-tuning del modelo de RadixArk. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa y propone tokens que el modelo objetivo Qwen4-35B-A3B verifica. Su función es acelerar la inferencia del modelo grande sin alterar su salida.

Tecnicamente implementa DFlash 2, un drafter de difusión por bloques que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición; un selector ligero traza después una trayectoria coherente entre ellos. La decodificación es sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

El repositorio es notablemente pequeño (0,8 GB, 395.158.784 parámetros según safetensors), lo que refleja su naturaleza de componente auxiliar y no de modelo generativo completo. Está pensado para despliegues de Qwen4-35B-A3B en SGLang con aceleración especulativa, y su relevancia práctica está en reducir la latencia de un modelo MoE de 35B sin degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion por bloques (block diffusion) para decodificacion especulativa, con convoluciones dinamicas de dos tomas en el backbone; no es un transformer autoregresivo estandar |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no se especifica si el drafter es MoE) |
| Longitud de contexto | no disponible (entrenado en datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (el modelo objetivo referenciado usa NVFP4; el drafter se sirve con KV cache bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusión por bloques. En lugar de generar tokens de uno en uno, predice un bloque entero en una sola pasada y mantiene los mejores candidatos en cada posición del bloque; un selector ligero elige después una ruta coherente a través de esos candidatos. El backbone incorpora convoluciones dinámicas de dos tomas que evitan que la calidad del borrador se degrade hacia el final del bloque, un problema habitual en drafters paralelos.

El modelo se ha afinado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 sobre datos de contexto largo, y está diseñado para emparejarse con Qwen/Qwen4-35B-A3B como modelo objetivo. La decodificación resultante es sin pérdida: con decodificación greedy la salida coincide exactamente con la del objetivo y con muestreo se preserva la distribución. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen4-35B-A3B.
- Predicción paralela de bloques de tokens (block size configurable, 8 en el ejemplo de despliegue).
- Selección de trayectoria coherente entre candidatos por posición mediante un selector ligero.
- Verificación por bloques (`--speculative-use-block-verification`).
- Decodificación sin pérdida: preserva exactamente la salida greedy y la distribución de muestreo del modelo objetivo.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades pertenecen al modelo objetivo.
- Capacidades multilingües: no disponibles como dato propio; dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción de Qwen4-35B-A3B: desplegar el drafter junto al objetivo en SGLang para reducir la latencia por token manteniendo la salida idéntica, lo que permite servir el modelo grande con menos GPUs o mayor throughput.
- Servicio de chat de baja latencia: al proponer bloques de tokens en una sola pasada, reduce el tiempo hasta el primer token percibido en conversaciones multi-turno sobre el modelo objetivo.
- Generación de código asistida: al preservar exactamente la distribución del objetivo, se puede usar en pipelines de autocompletado donde la fidelidad de la salida es crítica y la latencia importa.
- Despliegue con cuantización NVFP4 del objetivo: el drafter se integra con el build de SGLang para Qwen4 y el objetivo en NVFP4, permitiendo servir el conjunto en hardware de menor VRAM.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir ganancias de throughput frente a drafters autoregresivos clásicos.
- Investigación sobre difusión por bloques: el modelo y el código de z-lab/dflash permiten experimentar con block size, verificación por bloques y tipos de KV cache del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 0,8 GB de pesos en safetensors; el consumo real depende del block size y del KV cache del drafter, que debe servirse en bf16.
- El requisito dominante es el del modelo objetivo Qwen4-35B-A3B (35B totales, A3B activos), no el del drafter.
- GPU recomendadas: no disponible de forma específica; el despliegue de referencia usa el build de SGLang para Qwen4 con soporte de NVFP4, lo que apunta a GPUs de centro de datos (A100, H100 y sucesoras).
- Cabe en GPU consumer: el drafter por sí solo sí (0,8 GB), pero el conjunto con el objetivo de 35B requiere cuantización agresiva y VRAM considerable; no hay datos publicados.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: mantener `--speculative-draft-kv-cache-dtype bf16`; con el KV cache FP4 por defecto del objetivo, el drafter falla durante la captura de CUDA graphs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emee-ai/Qwen4-35B-A3B-DFlash2 | Drafter block diffusion (DFlash 2) | 395 M | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 (modelo base del fine-tuning) | no disponible | no disponible | no disponible | Hugging Face |
| Drafters especulativos autoregresivos (EAGLE y similares) | Drafter token a token | variable | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede usarse para generar texto por sí solo, solo dentro de un servidor de decodificación especulativa emparejado con Qwen4-35B-A3B.
- Dependencia fuerte del runtime: requiere el build de SGLang para Qwen4 y la configuración exacta documentada; otros motores de inferencia no están soportados.
- Fallo conocido con KV cache FP4 en el drafter durante la captura de CUDA graphs; hay que forzar bf16.
- El repositorio indica `inference: false` en la model card: no está pensado para inferencia directa.
- Idiomas soportados no documentados; cualquier limitación lingüística hereda del modelo objetivo.
- Sesgos y riesgo de alucinación: no documentados para el drafter; al ser sin pérdida, la calidad final es la del objetivo.
- Sin descargas ni likes en el momento de la consulta y con muy poca documentación propia más allá de la model card y el blog; madurez de ecosistema limitada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo Qwen4-35B-A3B y del modelo base de RadixArk.

## Enlaces

- Hugging Face: https://huggingface.co/emee-ai/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo en NVFP4 usado en el ejemplo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Notas de serving de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2#serving-with-sglang
