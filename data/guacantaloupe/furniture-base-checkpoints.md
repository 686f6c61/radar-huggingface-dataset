# Guacantaloupe/furniture-base-checkpoints

## Resumen

Furniture Base Checkpoints es un repositorio de puntos de control (checkpoints) de preentrenamiento del modelo base `furniture-250M`, publicado por el usuario Guacantaloupe en Hugging Face. No es un modelo final ajustado ni listo para uso en produccion, sino un conjunto de pesos intermedios en formato PyTorch (`.pt`) generados durante una ejecucion de entrenamiento en Kaggle. El modelo combina bloques GatedDeltaNet y Multi-head Latent Attention (MLA) en una arquitectura hibrida de 24 capas con 249.129.984 parametros totales.

La relevancia de este repositorio es fundamentalmente experimental: documenta el estado del entrenamiento en los pasos 2000, 2500 y 2955, con el paso 2955 identificado como el checkpoint descargable mas reciente. El autor indica que una continuacion posterior en Kaggle alcanzo el paso 6040 segun los registros, pero no se publico el archivo correspondiente. El repositorio ocupa 13,8 GB y no incluye informacion sobre benchmarks, idiomas soportados ni una licencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas en patron DDDM repetido 6 veces (18 bloques GatedDeltaNet + 6 bloques MLA) |
| Parametros totales | 249.129.984 (75.497.472 de embedding/LM-head compartidos + 173.632.512 de cuerpo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 nativa; extension RoPE con factor 4 hasta 32.768 |
| Tipos de cuantizacion | No disponible (solo se distribuyen checkpoints `.pt` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | other (sin detalle de terminos) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de tipo transformer con dos mecanismos de atencion distintos combinados en un patron `DDDM` (GatedDeltaNet, GatedDeltaNet, GatedDeltaNet, MLA) repetido seis veces. La dimension oculta es 768, el tamano de la feed-forward SwiGLU es 1.984 y el vocabulario es de 98.304 tokens con embedding de entrada y cabeza de salida compartidos (tied). Usa Pre-RMSNorm, sin sesgos lineales, y RoPE parcial.

Los bloques GatedDeltaNet tienen 6 cabezas KV, dimension de cabeza 128, convolucion causal depthwise con kernel 4 y salida con compuerta. Los bloques MLA tienen 6 cabezas, rango LoRA de KV de 256, dimension NoPE de 96, dimension RoPE de 32, dimension de cabeza de valor 128 y no usan Q LoRA.

El entrenamiento se realizo sobre el dataset `Guacantaloupe/Mini-llm-base` con autocast FP16 y GradScaler en GPUs Tesla T4, dado que T4 no soporta aritmetica BF16. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Los checkpoints disponibles corresponden a los pasos 2000, 2500 y 2955; el autor verifico localmente el conteo de parametros del paso 2955.

## Capacidades

- Generacion de texto autoregresiva a partir de un modelo base preentrenado, sin ajuste instructivo documentado.
- Razonamiento y modelado de lenguaje general derivados del preentrenamiento, con capacidad de evaluacion pendiente de benchmarks.
- Contexto extendido hasta 32.768 tokens mediante extension RoPE con factor 4 sobre la ventana nativa de 8.192.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multilingue ni idiomas cubiertos.
- No se documenta modo de razonamiento explicito, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion de arquitecturas hibridas: el repositorio permite estudiar la combinacion de GatedDeltaNet y MLA en un modelo de ~250M de parametros, comparando el comportamiento de ambos bloques en los distintos checkpoints.
- Reanudacion de entrenamiento: los checkpoints `.pt` pueden cargarse en PyTorch para continuar el preentrenamiento desde el paso 2955 sobre el dataset `Mini-llm-base` o uno propio.
- Experimentos de extension de contexto: la configuracion RoPE con factor 4 hasta 32.768 permite evaluar tecnicas de extension de ventana en modelos pequenos.
- Fine-tuning posterior: al ser un modelo base de 249M, puede servir como punto de partida para ajuste supervisado en tareas especificas de dominio con recursos modestos.
- Estudio de eficiencia en GPUs legacy: el uso de FP16 con GradScaler en Tesla T4 documenta una via de entrenamiento viable en hardware sin BF16.
- Reproducibilidad academica: la verificacion local de conteo de parametros y la trazabilidad de los pasos 2000, 2500 y 2955 facilitan replicar el pipeline de entrenamiento en Kaggle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 de 249M de parametros requieren aproximadamente 0,5 GB; con overhead de activaciones y contexto de 8.192 tokens, el consumo realista se situa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento se documento el uso de Tesla T4.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los pesos son checkpoints PyTorch `.pt` que requieren cargar el codigo de definicion del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furniture-250M (este) | 249M | 8.192 (32.768 con extension RoPE) | Hibrida GatedDeltaNet + MLA | other | Checkpoints `.pt` en HF |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo final: son checkpoints intermedios de preentrenamiento, sin ajuste instructivo ni evaluacion de calidad.
- El checkpoint mas reciente descargable es el paso 2955; la continuacion hasta el paso 6040 no se publico, por lo que el modelo esta subentrenado respecto al plan original.
- No hay informacion sobre sesgos, idiomas cubiertos ni composicion del dataset de entrenamiento, lo que impide evaluar riesgos de alucinacion o sesgo.
- La licencia es `other` sin terminos especificados, por lo que el uso comercial no esta autorizado de forma explicita y requiere consultar al autor.
- Los pesos estan en formato `.pt` y dependen de la definicion de arquitectura del autor; no hay conversion a GGUF ni safetensors documentada.
- El repositorio no incluye pipeline, demos ni resultados de benchmarks, lo que limita su evaluacion rapida.

## Enlaces

- Hugging Face: https://huggingface.co/Guacantaloupe/furniture-base-checkpoints
- Dataset de entrenamiento: `Guacantaloupe/Mini-llm-base` (referenciado en la model card)
