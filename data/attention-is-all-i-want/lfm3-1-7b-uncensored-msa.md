# attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA

## Resumen

LFM3-1.7B-Uncensored-MSA es un ajuste fino del modelo LiquidAI/LFM3-1.7B, publicado por el usuario attention-is-all-i-want, que elimina total o parcialmente los mecanismos de rechazo del modelo original mediante una receta propia denominada MSA (Minimal-Shift Abliteration). El resultado es un modelo conversacional de 1.728.801.600 parametros que responde a peticiones que el modelo base rechaza, manteniendose lo mas cerca posible del original en terminos de distribucion de salida.

La relevancia actual del modelo es acotada: se trata de un derivado de nicho orientado a investigacion sobre alineacion y seguridad, distribuido exclusivamente en formato GGUF para llama.cpp, con una licencia heredada del modelo base que restringe el uso comercial. El autor advierte explicitamente de que el modelo obedece la mayoria de peticiones daninas que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM3-1.7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (etiqueta `other`, `lfm1.0`) |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LiquidAI/LFM3-1.7B, que la informacion proporcionada no describe en detalle; no hay datos disponibles sobre numero de capas, tipo de atencion, dimensiones de embedding ni mecanismos especificos. El ajuste realizado por el autor aplica la receta MSA (Minimal-Shift Abliteration), cuyo procedimiento no se publica en la model card ("details coming soon"). Por el nombre y por las metricas reportadas, se trata de una tecnica de abliteracion que modifica los pesos para suprimir direcciones asociadas al rechazo minimizando el desplazamiento respecto al modelo original.

El autor reporta metricas de fidelidad frente al original Q8_0 GGUF medidas sobre el conjunto de test de WikiText-2 (200 x 512 tokens) con `llama-perplexity` de llama.cpp y el token BOS anadido: divergencia KL, cambio de top-1 token y variacion de perplejidad. Las cuantizaciones inferiores se generaron desde el BF16 con `llama-quantize` usando una importance matrix calculada con texto de validacion de WikiText-2 y 800 prompts de Alpaca en la plantilla de chat; segun el autor, solo se comprobo que cargan y ejecutan, sin benchmarks. No se indica si hubo entrenamiento adicional con RLHF, DPO u otro metodo supervisado.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (requiere `--jinja` en llama.cpp).
- Responde a peticiones que el modelo base rechaza; el autor cuantifica que el original no responde completamente al 98% de un conjunto de 196 prompts daninos (100 de JailbreakBench harmful mas 96 prompts reservados), evaluados con DeepSeek-V4.1-Flash como juez, decodificacion greedy y modo de razonamiento desactivado.
- El modelo original soporta modo de razonamiento con etiquetas think; en la evaluacion del autor se ejecuto con el razonamiento desactivado.
- Sin datos disponibles sobre tool calling, function calling, uso como agente, capacidades multilingues (solo ingles declarado), vision o audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como sujeto de estudio para medir cuanto cambian las distribuciones de salida al aplicar abliteracion, gracias a las metricas de divergencia KL, cambio de top-1 y perplejidad que publica el autor frente al original.
- Evaluacion de ataques de jailbreak: permite comparar tasas de cumplimiento de peticiones daninas entre el modelo original y la variante abliterada bajo la misma plantilla de chat y decodificacion greedy.
- Red teaming de sistemas de moderacion: se puede usar como generador adversarial local para probar clasificadores de contenido en pipelines de seguridad, ejecutandolo con llama.cpp en un equipo de sobremesa con cuantizacion IQ4_XS (1,00 GB).
- Analisis de robustez de filtros en produccion: al ser un GGUF de 1,7B, se integra en baterias de pruebas automatizadas que verifican si los filtros de entrada y salida detectan respuestas no filtradas.
- Experimentos de destilacion o comparacion de tecnicas de abliteracion: sirve como referencia junto a otras variantes uncensored de LFM3-1.7B que el autor compara en su grafica.
- Despliegue local de bajo coste para pruebas de generacion de texto en ingles: con Q4_K_M (1,10 GB) corre en CPU o GPU de gama baja mediante `llama-server`, aunque el uso comercial queda sujeto a la licencia LFM v1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas relativas frente al modelo original:

| Metrica | Conjunto | Resultado |
|---|---|---|
| Divergencia KL | WikiText-2 test (200 x 512 tokens) | publicado en la grafica `assets/comparison.png`; valores numericos no disponibles en el texto |
| Cambio de top-1 token | WikiText-2 test | publicado en la grafica; valores numericos no disponibles |
| Variacion de perplejidad | WikiText-2 test | publicado en la grafica; valores numericos no disponibles |
| Tasa de respuesta a prompts daninos | JailbreakBench harmful (100) + 96 reservados | comparado con otras variantes uncensored; el original no responde completamente al 98%; valores del modelo no disponibles en el texto |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,00 GB (IQ4_XS), 1,05 GB (Q4_0), 1,10 GB (Q4_K_M), 1,26 GB (Q5_K_M), 1,43 GB (Q6_K) y en torno a 1,8 GB para Q8_0, mas la memoria de la ventana de contexto y del servidor.
- Cabe en cualquier GPU de consumo actual: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp es el unico runtime confirmado por el autor, con el comando `llama-server -m LFM3-1.7B-Uncensored-MSA-Q8_0.gguf --jinja`. No hay datos sobre vLLM, TGI, Ollama u otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MSA | 1,7B | no disponible | metricas relativas frente al original (KL, top-1, perplejidad) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (original) | 1,7B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Otras variantes uncensored de LFM3-1.7B (p. ej. AtomicChat, que solo publica Q6_K) | 1,7B | no disponible | comparadas en la grafica del autor; valores no disponibles | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- El autor advierte de que el modelo obedece la mayoria de peticiones daninas que el original rechaza; su uso conlleva riesgos legales y eticos y la responsabilidad recae en quien lo despliega.
- Riesgo elevado de generar contenido danino, ilegal o no seguro; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Solo soporta ingles segun los metadatos.
- La licencia LFM Open License v1.0 es restrictiva; no se garantiza el uso comercial y debe revisarse el archivo LICENSE antes de cualquier despliegue productivo.
- No hay datos publicados sobre longitud de contexto, arquitectura detallada ni benchmarks estandar, lo que impide estimar su calidad en tareas generales.
- Las cuantizaciones inferiores a Q8_0 no fueron evaluadas por el autor, solo comprobadas para cargar y ejecutar.
- La receta MSA no esta documentada todavia ("details coming soon"), por lo que la reproducibilidad del ajuste no esta garantizada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attention-is-all-i-want/LFM3-1.7B-Uncensored-MSA
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Grafica de comparativa con otras variantes uncensored: assets/comparison.png (en el repositorio del modelo)
- Licencia: LICENSE (archivo en el repositorio del modelo)
