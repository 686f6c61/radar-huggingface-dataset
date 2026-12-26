# Mateenkhan1122/alif-urdu-03-100m

## Resumen
Alif Urdu 03 100M (denominado también MSSE-100M-Urdu-3) es un modelo de lenguaje causal en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen y publicado bajo el identificador de Hub Mateenkhan1122/alif-urdu-03-100m. Se trata de un Mixture-of-Experts disperso de 98.550.272 parámetros totales, con unos 61 millones activos por token, entrenado sobre una ventana de 2048 tokens y con un vocabulario de 48.000 entradas. El modelo es una base preentrenada, sin ajuste por instrucciones ni alineamiento de seguridad.

Su relevancia es fundamentalmente de investigación y experimentación: permite estudiar arquitecturas MoE de escala reducida con atención híbrida local/global y expertos compartidos más enrutados, con un coste de entrenamiento e inferencia muy contenido. El repositorio ocupa aproximadamente 0,2 GB en safetensors FP16 y se publica bajo licencia CC-BY-4.0, lo que facilita su reutilización.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (12 capas, hidden size 512) |
| Parámetros totales | 98.550.272 |
| Parámetros activos | ~61 millones por token (MoE) |
| Longitud de contexto | 2048 tokens entrenados; máximo configurado 8192 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo sigue un diseño de transformer con 12 capas y dimensión oculta 512, atención de tipo grouped-query attention con 8 cabezas de consulta y 2 cabezas clave-valor, RMSNorm en pre-norm y embeddings posicionales rotatorios con theta 500.000. La atención es multiescala: las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) aplican atención global. Cada capa incluye un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se activan los 2 principales por token, con bloque SwiGLU de tamaño intermedio 512 y una pérdida auxiliar de balanceo de carga con coeficiente 0,01. Los embeddings de entrada y salida están atados y las capas lineales no tienen términos de sesgo.

El entrenamiento parte de inicialización aleatoria (semilla 1234 compartida en la familia) y no hay modelo base previo. Se usó AdamW con betas (0,9, 0,95), pico de learning rate 6e-4, 200 pasos de calentamiento seguidos de decaimiento coseno hasta el 10 % del pico, weight decay 0,1, clipping de gradiente 1,0 y precisión mixta en bfloat16 o float16. El objetivo era de 625M tokens en aproximadamente 4.769 pasos con 131.072 tokens por paso. Los datos provienen del dataset mateenkhan1122/MSSE-Dataset-Urdu, con el texto de cada registro concatenando campos como instrucción y respuesta separados por saltos de línea, tokenizados con el tokenizador propio MSSE-Tokenizer y empaquetados en secuencias de longitud fija terminadas con el token de fin de secuencia. No consta etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generación de texto en urdu en modo base (autocompletado y continuación libre).
- Modelado causal de lenguaje con ventana efectiva de 2048 tokens durante el entrenamiento.
- Razonamiento básico de secuencias mediante atención local deslizante y capas con atención global.
- Capacidad de ajuste posterior (fine-tuning) para tareas específicas, al ser un modelo base.
- Soporte multilingüe limitado al urdu; el rendimiento fuera de ese idioma es débil según el autor.
- No incluye tool calling, function calling, modo agente ni modo de razonamiento tipo etiquetas think.

## Casos de uso
- Investigación de arquitecturas MoE: permite comparar variantes del enrutamiento, del número de expertos y del ratio de activación en un modelo de menos de 100M de parámetros, con coste de experimentación bajo.
- Experimentos de adaptación al dominio en urdu: el modelo puede fine-tunearse sobre dominios concretos (noticias, textos escolares, blogs) partiendo de los pesos publicados.
- Generación de texto de forma controlada: sirve para estudiar efectos de temperatura, top-k y decodificación sobre la diversidad y repetitividad en modelos base pequeños.
- Educación y formación: ejemplo didáctico completo de implementación de MoE disperso con atención híbrida y tokenizador propio, publicado junto con el código model.py.
- Investigación sobre tokenización en urdu: al usar un tokenizador con vocabulario de 48.000, permite analizar la eficiencia de tokenización sobre scripts cursivos.
- Evaluación comparativa de modelos de escala reducida: útil para calibrar métricas de loss y de perplejidad entre variantes dentro de la familia (las versiones de la 1 a la 8 comparten datos y configuración de entrenamiento).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación aportado es una loss aproximada de 2 a 3, cifra estimada por el autor; no se publican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: en torno a 0,2-0,3 GB para los pesos de 98,5M de parámetros, más el espacio de KV-cache; en la práctica cabe en cualquier GPU con 1 GB o más y en CPU.
- GPU recomendadas: no requiere hardware de datacenter; funciona correctamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs integradas o CPU para pruebas.
- Cabe en cualquier GPU de consumo actual; la inferencia puede hacerse incluso en portátiles sin GPU dedicada.
- Opciones de despliegue: el modelo no se carga con AutoModelForCausalLM al usar código propio (model.py); la inferencia estándar exige ejecutar el código del repositorio con PyTorch, safetensors y tokenizers. No consta soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Dado el tamaño reducido, se espera una generación rápida en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alif Urdu 03 100M (MSSE-100M-Urdu-3) | 98,5M totales (~61M activos) | 2048 entrenados, 8192 configurado | Loss ~2-3 (aprox.) | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 / -2 / -4 a -8 | 98,5M (misma familia) | 2048 | No comparado | CC-BY-4.0 | Hugging Face |
| Modelos Urdu open source de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables externos de escala y foco equivalentes (urdu + MoE de ~100M).

## Limitaciones y advertencias
- Es un modelo base preentrenado: no sigue instrucciones y no tiene alineamiento de seguridad.
- Riesgo elevado de texto falso, repetitivo o incoherente por el tamaño reducido y la loss aún alta.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Rendimiento débil fuera del urdu; el entrenamiento se restringe a una sola categoría (urdu).
- La ventana configurada de 8192 tokens no debe asumirse operativa: el entrenamiento solo cubrió 2048 tokens.
- No se han publicado benchmarks ni evaluaciones independientes; la loss de 2 a 3 no mide utilidad ni exactitud real.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor recomienda no usar el modelo para decisiones médicas, legales, financieras o de seguridad.
- El modelo utiliza código propio (model.py) y tokenizador separado (MSSE-Tokenizer); no se integra directamente con APIs estándar de Transformers.

## Enlaces
- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-03-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia de modelos: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
