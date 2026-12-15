# ExclusiveMoviesOfficial/mrex-ultra-sovereign-17m-arabic-fullpass

## Resumen

MR EX (`mrex-ultra-sovereign-17m-arabic-fullpass`) es un modelo de lenguaje en árabe de arquitectura Mixture of Experts (MoE) con 17.507.656 parámetros totales, desarrollado por ExclusiveMoviesOfficial. Se trata de un modelo base de modelado de lenguaje por predicción del siguiente token, entrenado durante una pasada completa sobre una muestra de corpus árabe con licencia (6.406.144 tokens efectivos). No incorpora ajuste por instrucciones, alineamiento ni evaluación más allá de la perplejidad en dominio.

La relevancia del artefacto es limitada y de carácter experimental: su tamaño (17M) y su contexto (128 tokens) lo sitúan muy por debajo de los estándares actuales de modelos de propósito general, y el autor declara explícitamente que no debe exponerse a usuarios finales. Su interés reside en ser un ejemplo reproducible de entrenamiento MoE en una única GPU Tesla T4 con precisión mixta fp16, con trazabilidad de datos (hashes SHA-256 de cada shard) y métricas antes/después.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), clase `UltraSovereignLLM`, hidden 256, 8 capas, 8 cabezas |
| Parametros totales | 17.507.656 |
| Parametros activos | 2 de 4 expertos activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (entrenado en AMP fp16; no se documentan formatos cuantizados) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Propietaria (`proprietary-exclusive-movies-ltd`), acceso sin cesión de derechos de uso ni redistribución |
| Formato de pesos | PyTorch (`model.pt`, checkpoint con `config` y `model_state_dict`); tokenizador SentencePiece (`ar_bpe32000.model`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 8 capas con dimensión oculta 256, 8 cabezas de atención y 4 expertos de los cuales 2 están activos por token. El vocabulario es de 32.000 tokens, generado con SentencePiece 0.2.3 y `byte_fallback` activado. La secuencia de entrenamiento es de 128 tokens.

El entrenamiento consistió en 1.564 pasos con tamaño de lote 32 y longitud 128, lo que suma 6.406.144 tokens, equivalente a una pasada completa sobre 6.406.870 tokens del corpus. Se ejecutó en una Tesla T4 de 15,6 GB con AMP fp16, a 22.741 tokens/s durante 4,7 minutos, con optimizador AdamW (lr 3e-4), recorte de gradiente 1.0 y semilla 42. No hubo SFT, RLHF, DPO ni preferencia alguna.

El corpus de entrenamiento se compone de cinco shards con hash SHA-256 documentado: arwiki (1.904.441 tokens), arwikisource (1.966.605), hindawi (1.913.092), tatoeba (173.040) y arwiktionary (786.898). La evaluación se realizó sobre 337.206 tokens (el 5% final de cada shard), lo que el autor califica como evaluación en dominio y más débil que un split genuinamente held-out.

## Capacidades

- Modelado de lenguaje autoregresivo en árabe (predicción del siguiente token).
- Generación de continuaciones de texto a partir de un prefijo, con ventana máxima de 128 tokens.
- Tokenización BPE de 32.000 entradas con `byte_fallback` para caracteres fuera del vocabulario.
- No soporta instrucciones, chat, tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe: únicamente árabe.

## Casos de uso

- Experimentación académica con arquitecturas MoE de bajo coste: el modelo sirve como referencia reproducible para estudiar el efecto de activar 2 de 4 expertos en un transformer pequeño entrenado en una sola T4, con curvas de pérdida documentadas paso a paso.
- Estudio de tokenización árabe: el tokenizador SentencePiece de 32.000 entradas con `byte_fallback` puede analizarse de forma aislada para medir la eficiencia de compresión en textos árabes frente a otros vocabularios.
- Prototipado de pipelines de entrenamiento en precisión mixta: la configuración completa (AdamW, lr 3e-4, grad clip 1.0, AMP fp16, semilla 42) permite replicar el experimento y validar infraestructura de entrenamiento antes de escalar.
- Evaluación de perplejidad en dominio árabe: útil como línea base de perplejidad (1.180,5 tras el entrenamiento frente a 33.708,6 en inicialización aleatoria) para comparar tokenizadores o arquitecturas en corpus árabes pequeños.
- Docencia y formación: ejemplo didáctico de un MoE funcional con código de carga incluido en el repositorio, adecuado para explicar mezcla de expertos, embeddings y cabezas de salida en un modelo de 17M.
- Auditoría de trazabilidad de datos: los hashes SHA-256 por shard y del tokenizador permiten verificar la procedencia del corpus en estudios de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pérdida de validación y perplejidad sobre el 5% final de cada shard (evaluación en dominio):

| Metrica | Antes (init aleatoria) | Despues (1.564 pasos) |
|---|---|---|
| Val loss | 10,4255 | 7,0737 |
| Perplejidad | 33.708,6 | 1.180,5 |

Curva de pérdida de validación por paso: 200: 8,5045; 400: 8,0024; 600: 7,7097; 800: 7,4968; 1000: 7,3405; 1200: 7,2284; 1400: 7,1552.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (17,5M parámetros, aproximadamente 35 MB de pesos más activaciones para contexto de 128 tokens).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el entrenamiento se realizó en una Tesla T4 de 15,6 GB.
- Cabe holgadamente en GPU consumer: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, entre otras.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y la clase `UltraSovereignLLM` incluida en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se midieron 22.741 tokens/s en Tesla T4 con AMP fp16; no se reportan cifras de inferencia.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de 17M parámetros MoE especializados en árabe con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es apto para seguimiento de instrucciones, chat, alineamiento ni ninguna tarea downstream, y que no debe ponerse delante de un usuario.
- Riesgo elevado de alucinación y de generación incoherente: no ha recibido SFT, RLHF ni DPO, y solo ha visto una pasada sobre 6,4M tokens.
- Ventana de contexto de 128 tokens, insuficiente para la mayoría de aplicaciones prácticas.
- Evaluación en dominio (5% final de cada shard), no un split held-out genuino; las métricas de perplejidad pueden ser optimistas.
- Licencia propietaria (`proprietary-exclusive-movies-ltd`): el acceso no concede licencia de uso ni de redistribución, lo que impide su empleo comercial o su integración en productos.
- Sesgos conocidos: no disponibles; el corpus procede de fuentes enciclopédicas y diccionarios árabes (Wikipedia, Wikisource, Hindawi, Tatoeba, Wiktionary) y no se documenta ningún análisis de sesgo.
- Publicación pública por saturación de la cuota privada de la organización en Hugging Face, según indica el autor en la model card; el artefacto se publicó bajo licencia propietaria sin plan de pago.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-ultra-sovereign-17m-arabic-fullpass
