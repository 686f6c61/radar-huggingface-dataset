# jaydeepb/pythia-1.4b-owm-run1

## Resumen

pythia-1.4b-owm-run1 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigacion sobre memorizacion en modelos de lenguaje. No se trata de un modelo de proposito general, sino de un artefacto experimental creado especificamente para estudiar que secuencias memoriza un modelo tras un ajuste fino y como predecir esa memorizacion antes de que ocurra. El modelo se entrena durante una sola epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas del dataset OpenWebMath.

La relevancia del modelo es fundamentalmente metodologica: sirve como "Run 1" en el articulo "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027). Las secuencias que este modelo memoriza se utilizan para entrenar un clasificador que predice la memorizacion a partir del modelo base, y el clasificador se evalua contra un modelo gemelo ("Run 2") ajustado sobre una muestra distinta. Por tanto, su interes no reside en sus capacidades generativas sino en su papel como instrumento de analisis de privacidad y fuga de datos.

Arquitectonicamente hereda la estructura GPT-NeoX del Pythia-1.4B original, con aproximadamente 1.410 millones de parametros y una ventana de contexto corta (las secuencias de entrenamiento son de 128 tokens). La licencia Apache 2.0 permite reutilizarlo, aunque su utilidad practica fuera del contexto de investigacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de secuencia de entrenamiento); contexto nativo del Pythia-1.4B base: 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via llama.cpp/GGUF, aunque no se documenta) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebMath, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1.410 millones de parametros, conocido por su suite de checkpoints intermedios que facilitan estudios de interpretabilidad y evolucion del entrenamiento. Sobre esa base se realiza un ajuste fino supervisado (fine-tuning clasico, sin RLHF ni DPO documentados) durante una epoca, con longitud de secuencia de 128 tokens, tasa de aprendizaje 5e-5 y planificador coseno.

Los datos de entrenamiento son una muestra de un millon de secuencias de 128 tokens del dataset OpenWebMath (open-web-math/open-web-math), un corpus de contenido matematico extraido de la web. El objetivo del entrenamiento no es mejorar el rendimiento en matematicas, sino inducir memorizacion de secuencias concretas para poder analizarla. La innovacion tecnica no esta en el modelo en si, sino en el protocolo experimental: comparar dos ejecuciones (Run 1 y Run 2) sobre muestras distintas para validar un clasificador que predice memorizacion a partir del modelo base antes del ajuste fino.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del Pythia-1.4B base.
- Generacion de contenido con sesgo hacia texto de tipo matematico, por el ajuste sobre OpenWebMath.
- Memorizacion demostrable de secuencias del conjunto de entrenamiento (es el proposito declarado del modelo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus de ajuste es predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.
- Contexto efectivo muy limitado (128 tokens en el ajuste), lo que restringe su uso conversacional.

## Casos de uso

- Investigacion sobre memorizacion: sirve como sujeto experimental para medir que secuencias exactas retiene un modelo tras un ajuste fino, comparando la salida con el corpus de entrenamiento mediante metricas de coincidencia exacta o casi exacta.
- Validacion de clasificadores de prediccion de memorizacion: las secuencias memorizadas por este modelo alimentan el entrenamiento del clasificador descrito en el articulo, que luego se prueba contra el modelo Run 2.
- Auditoria de privacidad y fuga de datos: permite estudiar si datos potencialmente sensibles del corpus de ajuste pueden reproducirse literalmente, un paso previo a disenar mitigaciones en pipelines reales.
- Reproducibilidad de experimentos academicos: al estar publicados los hiperparametros (1 epoca, 128 tokens, lr 5e-5, coseno), otros investigadores pueden replicar el protocolo sobre el mismo corpus.
- Estudio de la relacion entre tamano de modelo y memorizacion: al ser un modelo pequeno (1.4B), sirve como punto de comparacion frente a variantes mayores de la familia Pythia en estudios de escalado de memorizacion.
- Analisis de olvido catastrofico y retencion: comparar el comportamiento del modelo ajustado frente al Pythia-1.4B base permite medir cuanto del conocimiento original se preserva o se pierde tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 2,8-3 GB para los pesos, mas memoria para activaciones y cache KV (que con contexto de 128 tokens es minima).
- En cuantizacion de 8 bits: aproximadamente 1,5 GB; en 4 bits: en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionarian sin problema.
- Cabe holgadamente en GPU consumer, incluso en tarjetas de gama de entrada y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el repo esta marcado como endpoints_compatible), llama.cpp/Ollama si se convierte a GGUF, y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano y el contexto corto, se espera una latencia muy baja en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-owm-run1 | 1,41B | 128 tokens (ajuste) | Investigacion de memorizacion | apache-2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1,41B | 2048 tokens | Modelo base de proposito general e interpretabilidad | apache-2.0 | Hugging Face |
| jaydeepb/pythia-1.4b-owm-run2 | no disponible | no disponible | Modelo gemelo de validacion en el mismo articulo | no disponible | Hugging Face (referenciado en la model card) |
| Familia Pythia (410M, 2.8B, etc.) | 0,41B-12B | 2048 tokens | Suite de interpretabilidad de EleutherAI | apache-2.0 | Hugging Face |

La comparacion mas directa es con el Pythia-1.4B original, del que este modelo hereda arquitectura y parametros pero del que difiere en el ajuste especializado y en el contexto efectivo. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, atencion al cliente ni generacion de codigo.
- Sesgos conocidos: hereda los sesgos del corpus OpenWebMath y del Pythia-1.4B base; no se han documentado evaluaciones de sesgo especificas.
- Riesgo de alucinacion: alto en tareas abiertas, dado el ajuste estrecho sobre contenido matematico y el contexto de solo 128 tokens.
- Limitacion de contexto severa: 128 tokens de longitud de secuencia de entrenamiento hacen inviable el uso conversacional multi-turno.
- Limitacion de idioma: el corpus de ajuste es predominantemente en ingles; el comportamiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad ni de seguridad para tales fines.
- Caveat de produccion: la memorizacion inducida intencionadamente implica riesgo de reproduccion literal de datos del corpus de entrenamiento, con las implicaciones de privacidad que ello conlleva.
- No se documentan evaluaciones de seguridad, alineamiento ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-owm-run1
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper: https://arxiv.org/abs/2611.38437
