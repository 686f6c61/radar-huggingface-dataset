# Javixy/parametro-golfo-minigolfo-eco-pares-5080

## Resumen

Parámetro Minigolfo Eco con pares es un modelo de generación de texto de tipo decoder-only basado en la arquitectura Qwen3, desarrollado por el usuario Javixy. Se trata de un modelo pequeño (Qwen3 de 15 capas con ancho 640 y GQA 10/2) entrenado desde cero sobre 500 millones de tokens del dataset `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo estimado de 297.814.198.801.800.000 FLOPs y 2.214 horas de GPU en una RTX 5080. El objetivo es disponer de un modelo compacto especializado en las cuatro lenguas peninsulares (español, catalán, gallego y euskera), comparable a un experimento de scaling reciente y reproducible.

La innovación principal del modelo es una memoria de pares de tokens junto con un mecanismo de copia causal que favorece continuaciones de sufijos ya vistos, cuya mezcla con el vocabulario se aprende durante el entrenamiento. El contexto está limitado a 1.000 tokens, y el autor recomienda emplear `use_cache=False` en la generación para que la cabeza de copia reciba el prefijo completo. El repositorio contiene cinco cortes de entrenamiento (`ck_010` a `ck_100`) con pesos safetensors y el tokenizador oficial.

El modelo tiene escaso respaldo comunitario (0 descargas, 0 likes) y la licencia no está especificada, por lo que su uso en producción requiere revisar el código y los términos antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo Qwen3 con memoria de pares de tokens y copia causal |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | No disponible (repo en safetensors, entrenamiento en BF16) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Capas | 15 |
| Ancho (hidden size) | 640 |
| GQA | 10 cabezas de atencion / 2 cabezas KV |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 con 15 capas y anchura 640, usando atención con cabezas agrupadas (GQA) en proporción 10/2. Sobre esa base se añade un módulo de memoria de pares de tokens y una cabeza de copia causal que refuerza las continuaciones de sufijos observados; la mezcla entre la distribución del vocabulario y la copia se ajusta durante el entrenamiento en lugar de fijarse a mano. La ventana de contexto es de 1.000 tokens.

El entrenamiento parte de cero, con 500 millones de tokens oficiales en orden, semilla 101, precisión BF16, lote de 25 filas y microlote de 5. Se emplearon optimizadores Muon y AdamW, y el calendario completo está documentado en un commit concreto del repositorio `jsancs/parametro-golfo`. El presupuesto total estimado es de 297.814.198.801.800.000 FLOPs, ejecutado en una RTX 5080 durante 2.214 horas de GPU. El autor publica además cinco cortes intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) correspondientes a 50, 125, 250, 375 y 500 millones de tokens.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Reforzamiento de continuaciones de sufijos ya vistos mediante la cabeza de copia causal.
- Contexto reducido de 1.000 tokens, adecuado para ejercicios de scaling o completado corto.
- Soporte de `trust_remote_code=True` con adaptador `modeling_qwen3_copy.py`.
- Uso de `use_cache=False` en generación recomendado por el autor.
- Compatibilidad con `transformers`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Completado de texto corto en castellano, catalán, gallego o euskera: el modelo puede generar continuaciones de hasta 1.000 tokens, útil para prototipos didácticos o para medir BPB en corpus multilingües peninsulares.
- Investigación de scaling en modelos pequeños: al publicar cortes intermedios (50 M a 500 M tokens), permite estudiar curvas de pérdida y comparar resultados con presupuestos controlados.
- Experimentación con mecanismos de copia y memoria de pares: la cabeza de copia activada por sufijos permite validar si este tipo de atención auxiliar mejora la modelización de morfología rica (gallego, euskera, catalán).
- Evaluación comparativa en BPB v1.2: aunque el autor ya reporta medias por idioma, el modelo puede reutilizarse como línea base para nuevos experimentos en los mismos 600 documentos con `prefix_token_id=1`.
- Prototipos de generación controlada en entornos con pocos recursos: su tamaño pequeño (repo de 1,5 GB) permite ejecutarlo en GPU de consumo o incluso en CPU en entornos de pruebas.
- Educación y reproducibilidad: el experimento es reproducible con el código del repositorio `jsancs/parametro-golfo`, útil como ejemplo para enseñar entrenamiento desde cero y optimizadores Muon/AdamW.
- Validación interna de tokenizadores multilingües peninsulares: el modelo puede servir para depurar problemas de tokenización en la mezcla es/ca/gl/eu en corpus pequeños.

## Benchmarks y rendimiento

Los resultados publicados corresponden a bits por byte (BPB) sobre los 600 documentos de BPB v1.2 evaluados en FP32 con `prefix_token_id=1`. Menor es mejor.

| Corte | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 50 M | 1.1969 | 1.3550 | 1.4077 | 1.5632 | 1.3440 |
| ck_025 | 125 M | 1.1238 | 1.2640 | 1.3274 | 1.4710 | 1.2620 |
| ck_050 | 250 M | 1.0944 | 1.2225 | 1.2835 | 1.4268 | 1.2243 |
| ck_075 | 375 M | 1.0317 | 1.1543 | 1.2153 | 1.3421 | 1.1550 |
| ck_100 | 500 M | 0.9594 | 1.0628 | 1.1218 | 1.2297 | 1.0666 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandarizadas en la información disponible.

## Requisitos de hardware

- El repositorio completo pesa 1,5 GB en safetensors, por lo que los cinco cortes juntos caben con holgura en cualquier GPU con 4 GB o más de VRAM en BF16.
- El entrenamiento se realizó en una RTX 5080 (2.214 horas de GPU), lo que indica que las versiones evaluadas pueden ejecutarse también en tarjetas de consumo recientes.
- El tamaño por corte es inferior a 1 GB; la inferencia en FP32 en GPU y en BF16 en GPU de consumo (por ejemplo, RTX 3060 o superior) es viable, aunque no se han publicado mediciones de latencia ni de throughput.
- Opciones de despliegue: al ser un modelo de `transformers` y con adaptador propio (`modeling_qwen3_copy.py`), la ruta principal es `AutoModelForCausalLM` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Debido al requisito de `use_cache=False` para la cabeza de copia, la inferencia es más lenta que con caché activada; se recomienda usarlo en contextos de investigación más que en despliegues de baja latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parámetro Minigolfo Eco (este) | no disponible | 1.000 tokens | es, ca, gl, eu | no disponible | Hugging Face |
| Qwen3 base | no disponible | no disponible | multilingüe | no disponible | Hugging Face |
| Modelos pequeños es/ca/gl/eu (p.ej. líneas tipo MiniLM/BERT) | no disponible | no disponible | es, ca, gl, eu | no disponible | Hugging Face |

No se dispone de datos comparativos detallados de otros modelos de la misma categoría en la información proporcionada; los benchmarks publicados solo cubren la evolución de los cinco cortes del propio modelo.

## Limitaciones y advertencias

- Contexto de solo 1.000 tokens; no es apto para tareas que requieran contexto largo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` para cargar el adaptador `modeling_qwen3_copy.py`; el propio autor recomienda revisar ese adaptador antes de habilitarlo.
- El modo de generación recomendado (`use_cache=False`) implica mayor coste computacional que la decodificación con caché.
- Sin benchmarks de tareas estándar (razonamiento, código, matemáticas), solo BPB multilingüe.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Repositorio con 0 descargas y 0 likes; sin validación externa visible.
- Riesgo de sesgos y alucinaciones propio de un modelo entrenado desde cero con 500 M de tokens en cuatro lenguas; no hay auditoría de sesgos publicada.
- El uso de `prefix_token_id=1` en la evaluación sugiere que el comportamiento generativo puede depender de cómo se inyecte el prefijo; conviene testear en producción antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javixy/parametro-golfo-minigolfo-eco-pares-5080
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Código del experimento (commit): https://github.com/jsancs/parametro-golfo/commit/a555856dce4d078b6b07ad83ebe050163dee302c
