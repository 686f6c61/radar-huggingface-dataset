# blackss3/Qwen4-35B-A3B-Heretic-v3-KO-Gate-NVFP4-Q8-PLE_IQ4_NL

## Resumen

Este repositorio contiene una conversión al formato `.basalt` del modelo `pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate`, un fine-tuning del Qwen4-35B-A3B de Qwen Team al que se le ha aplicado la metodología del proyecto Heretic para reducir su tendencia a rechazar peticiones, junto con un ajuste específico para coreano denominado KO-Gate. El autor de la conversión es blackss3, y el resultado son tres archivos empaquetados con distintos niveles de cuantización para el motor de inferencia Basalt.

El modelo subyacente es un transformer con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica su nombre. La conversión incluye el proyector de visión y un modelo borrador MTP (multi-token prediction) con matrices de expertos en Q2_0, lo que apunta a decodificación especulativa integrada y capacidad multimodal heredada del modelo base.

Es relevante porque demuestra un flujo completo de cuantización mixta (NVFP4 para expertos enrutados, Q8_0 para matrices densas y capa de salida, IQ4_NL para la tabla PLE) orientado a ejecutar un MoE de 35B en una GPU de consumo de 32 GB, en este caso una RTX 5090. El repositorio no incluye evaluación de benchmarks, solo verificaciones cualitativas de carga y generación breve en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de visión y modelo borrador MTP |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 4.096 tokens en la configuración de prueba; máximo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0, NVFP4 (E2M1 con escalas UE4M3 cada 16 valores y escala FP32 por matriz), IQ4_NL (tabla PLE), Q2_0 (expertos del borrador MTP) |
| Idiomas soportados | Coreano (declarado); el modelo base Qwen4 es multilingüe pero no se detalla en la ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B parámetros totales y 3B activos, desarrollado por Qwen Team. Sobre él, el autor del modelo base aplicó la metodología Heretic, que modifica un conjunto acotado de matrices para reducir la propensión al rechazo de peticiones; en esta variante se intervinieron 78 matrices, que en los tres archivos publicados se mantienen en Q8_0. El ajuste KO-Gate añade una corrección específica para coreano que afecta a la capa de salida, también preservada en Q8_0 en todas las variantes.

La conversión a Basalt se realizó desde los pesos BF16 con el conversor `tools/convert/convert.py` en su ruta para checkpoints Qwen4-MoE. Los expertos enrutados se cuantizaron una sola vez de BF16 a NVFP4; las matrices densas, la capa de salida y los embeddings de tokens quedan en Q8_0. Para la variante PLE_IQ4_NL, la tabla PLE (n-gram) se redujo a IQ4_NL aplicando la regla de redondeo que el conversor usa para tablas FP8: escala fp16 por bloque de 32 valores con amax/127 y selección del valor más cercano del codebook. El archivo Q8_0 reutiliza los bloques del NVFP4-Q8 byte a byte y solo recuantiza los expertos enrutados a Q8_0 según el estándar ggml, con verificación capa a capa contra una implementación de referencia en NumPy. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto en coreano, verificado cualitativamente en descripciones, traducción coreano-inglés, explicación de código Python y aritmética.
- Reducción de la tendencia al rechazo gracias a la metodología Heretic aplicada sobre el modelo base.
- Capacidad de visión heredada del modelo base, con proyector incluido en los archivos, aunque desactivada en la configuración de prueba.
- Decodificación especulativa mediante el modelo borrador MTP incluido (expertos en Q2_0).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara coreano; el resto de idiomas del modelo base no se detalla.

## Casos de uso

- Asistencia conversacional en coreano: el ajuste KO-Gate y la corrección de la capa de salida están orientados a mejorar la calidad en este idioma, por lo que encaja en productos de atención al cliente o asistentes para usuarios coreanohablantes.
- Despliegue en estación de trabajo con GPU de consumo: la variante NVFP4-Q8-PLE_IQ4_NL ocupa 19,7 GiB en carga y deja margen en una RTX 5090 de 32 GB, lo que permite servir el modelo localmente sin infraestructura de centro de datos.
- Investigación sobre alineación y rechazo: al incorporar Heretic, sirve para estudiar cómo varía la tasa de negativas ante peticiones sensibles en comparación con el modelo base sin modificar.
- Experimentación con cuantización mixta: los tres archivos permiten comparar Q8_0 frente a NVFP4 en expertos enrutados y IQ4_NL en la tabla PLE manteniendo el resto de secciones idénticas, útil para medir el impacto de cada decisión de cuantización.
- Procesamiento de documentos con componente visual: el proyector de visión está incluido y puede activarse en la configuración de Basalt, lo que habilita tareas de descripción de imágenes o extracción de información de capturas.
- Generación asistida con decodificación especulativa: el borrador MTP integrado permite activar decodificación especulativa para reducir latencia en entornos con GPU única.
- Traducción coreano-inglés en pipelines internos: verificado cualitativamente por el autor, adecuado para borradores que pasen por revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realizó evaluación de benchmarks y que la verificación se limitó a carga y generación breve en coreano con Basalt v0.7.0 sobre RTX 5090, con caché KV INT8, contexto de 4.096 tokens, MTP y visión desactivados y decodificación voraz.

Datos de carga medidos por el autor:

| Archivo | Tamano en disco | Carga en GPU | Carga en RAM |
|---|---:|---:|---:|
| Q8_0 | 61,80 GB | 28,4 GiB | 6,3 GiB |
| NVFP4-Q8 | 45,70 GB | 19,2 GiB | 0,5 GiB |
| NVFP4-Q8-PLE_IQ4_NL | 35,46 GB | 19,2 GiB | 0,5 GiB |

El autor señala que la variante Q8_0, al no caber completa en 32 GB de VRAM, coloca parte de los expertos en RAM y resulta notablemente más lenta en generación que las variantes NVFP4.

## Requisitos de hardware

- VRAM estimada: 19,2 GiB para las variantes NVFP4 (con 0,5 GiB adicionales en RAM) y 28,4 GiB para Q8_0 (con 6,3 GiB en RAM).
- GPU verificada: RTX 5090 de 32 GB, única GPU, con Basalt v0.7.0.
- Cabe en GPU de consumo: sí, las variantes NVFP4 en tarjetas de 24 GB o más; Q8_0 requiere 32 GB para evitar desbordamiento a RAM.
- Opciones de despliegue: exclusivamente el motor Basalt (`bin/basalt serve --config basalt_config.json`), con soporte de caché KV INT8 y contexto configurable. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor solo indica que Q8_0 es considerablemente más lento que las variantes NVFP4 en la RTX 5090 por el desbordamiento de expertos a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4-Q8-PLE_IQ4_NL) | 35B totales / 3B activos | 4.096 en prueba | `.basalt` | Apache-2.0 | Cuantización mixta, requiere Basalt |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base de esta conversión, sin cuantizar |
| pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | Apache-2.0 | Misma configuración sin la modificación Heretic |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Modelo original de Qwen Team |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No se han publicado benchmarks; el rendimiento real frente al modelo base o a otras variantes es desconocido.
- La modificación Heretic reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido que el modelo original declinaría; requiere filtros y políticas de uso adicionales en producción.
- El modelo está ajustado específicamente para coreano; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse respecto al Qwen4 original.
- El formato `.basalt` es propietario del motor Basalt: no es compatible con llama.cpp, vLLM, TGI ni Ollama, lo que limita la portabilidad.
- La configuración de prueba usa solo 4.096 tokens de contexto; no se documenta el comportamiento con ventanas más largas ni el coste de memoria asociado.
- El autor declara el modelo exclusivamente para fines de investigación y traslada al usuario toda la responsabilidad legal sobre el uso y la distribución de las salidas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blackss3/Qwen4-35B-A3B-Heretic-v3-KO-Gate-NVFP4-Q8-PLE_IQ4_NL
- Modelo base de la conversión: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Variante sin Heretic en Basalt: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt
- Modelo original de Qwen Team: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Metodología Heretic: https://github.com/p-e-w/heretic
