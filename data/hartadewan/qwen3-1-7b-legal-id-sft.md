# hartadewan/qwen3-1.7b-legal-id-sft

## Resumen

`hartadewan/qwen3-1.7b-legal-id-sft` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba, desarrollado por el usuario independiente hartadewan. El modelo está especializado en instrucciones en indonesio y se presenta como entrega para el programa Dicoding PGABL. A pesar del sufijo "legal" en el nombre, el autor aclara en la model card que el entrenamiento se realizó sobre instrucciones generales y no sobre un corpus jurídico.

El ajuste se llevó a cabo con QLoRA de 4 bits y doble cuantización mediante Unsloth y TRL, sobre el dataset `Ichsan2895/alpaca-gpt4-indonesian` (47.513 ejemplos de entrenamiento y 2.442 de validación). Los pesos resultantes se fusionaron a 16 bits para su distribución en formato safetensors.

Con 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB, es un modelo compacto orientado a generación de texto conversacional en indonesio, desplegable en hardware de consumo. Su relevancia es limitada: se trata de un experimento académico con cero descargas y cero valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 16 bits; el entrenamiento usó QLoRA 4 bits con doble cuantización |
| Idiomas soportados | indonesio (id) |
| Licencia | other (modelo base Apache-2.0; dataset CC BY-SA 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base` (revisión `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`), un transformer decoder-only denso de 1.700 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA de 4 bits y doble cuantización, usando las librerías Unsloth y TRL. Los pesos adaptadores se fusionaron posteriormente a 16 bits.

El dataset de entrenamiento es `Ichsan2895/alpaca-gpt4-indonesian`, con 47.513 ejemplos de entrenamiento y 2.442 de validación según un split hash determinista. La función de pérdida se calculó únicamente sobre los tokens de respuesta del asistente. Se compararon dos configuraciones: expA con learning rate 2e-4 y rango LoRA 16, y expB con learning rate 5e-5 y rango 32. Ambas se entrenaron 800 pasos; se seleccionó expA por su menor pérdida de evaluación (1,2645 frente a 1,2784). No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio, con formato de instrucciones (estilo Alpaca).
- Respuesta a instrucciones generales heredadas del dataset alpaca-gpt4-indonesian.
- Razonamiento básico y tareas de conocimiento general en indonesio.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al indonesio según la etiqueta de idioma; el modelo base Qwen3 soporta más idiomas, pero el ajuste no lo documenta.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en indonesio: el modelo puede gestionar diálogos multi-turno en tareas generales, útil para validar flujos de producto antes de invertir en modelos mayores.
- Generación de respuestas a instrucciones en indonesio en entornos de bajo recursos: con 1,7 mil millones de parámetros cabe en GPUs de consumo, lo que permite desplegarlo en estaciones de trabajo sin infraestructura dedicada.
- Experimentación académica con QLoRA y Unsloth: sirve como referencia reproducible de un pipeline de SFT completo (dataset, hiperparámetros, evaluación de pérdida) para quien quiera replicar el proceso.
- Generación de texto sintético en indonesio para aumento de datos: puede producir borradores de respuestas que luego se filtran y revisan manualmente.
- Evaluación comparativa de ajustes finos: al estar publicado con métricas de pérdida de validación, permite contrastar metodologías de SFT sobre Qwen3-1.7B.
- Base para un futuro ajuste especializado: al ser un modelo pequeño y con licencia permisiva en su base, puede servir de punto de partida para un SFT posterior en un dominio concreto (por ejemplo, jurídico, que es lo que sugiere el nombre pero no se ha implementado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdida de evaluación: expA_lr2e-4_r16 con 1,2645 en el paso 800 y expB_lr5e-5_r32 con 1,2784.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en 16 bits (tamaño del repositorio); en cuantización de 8 bits rondaría 1,8 GB y en 4 bits unos 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 16 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio), vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-sft | 1.720.574.976 | no disponible | other (base Apache-2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B-Base | 1.700 millones (aprox.) | no disponible | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-1.7B | 1.700 millones (aprox.) | no disponible | Apache-2.0 | Hugging Face, versión instruct oficial |

El modelo ajustado no aporta mejoras documentadas frente a la versión instruct oficial de Qwen3-1.7B, que ya cubre instrucciones multilingües y está respaldada por el equipo de Qwen. La comparación de rendimiento no está disponible al no publicarse benchmarks.

## Limitaciones y advertencias

- El nombre incluye "legal" pero el autor aclara que el entrenamiento fue sobre instrucciones generales, no sobre un corpus jurídico. No debe usarse como asesoramiento legal.
- Riesgo de alucinación inherente a un modelo de 1,7 mil millones de parámetros ajustado con SFT; las respuestas deben verificarse contra fuentes oficiales.
- Idiomas: solo se declara indonesio; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada; se desconoce si se modificó respecto al modelo base.
- Licencia "other": el modelo base es Apache-2.0 pero el dataset es CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual en obras derivadas. El usuario debe verificar las obligaciones de licencia derivadas.
- Sin descargas ni valoraciones: no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos específicos del ajuste; los sesgos del dataset alpaca-gpt4-indonesian se heredan sin analizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
