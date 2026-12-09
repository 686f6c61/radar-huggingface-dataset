# hartd/Nemotron-3.5-Bolt-E2B-MLX-6bit

## Resumen

Nemotron 3.5 Bolt E2B MLX 6-bit es una conversión no oficial del modelo NVIDIA Nemotron 3.5 Bolt E2B en precisión BF16 al formato MLX con cuantización afín de 6 bits, publicada por el usuario hartd. El objetivo es ofrecer una versión compacta y ejecutable en Apple Silicon mediante la librería MLX-LM, reduciendo el peso del modelo a 4,71 GB distribuidos en seis shards de SafeTensors. No se trata de un modelo entrenado desde cero, sino de una compilación cuantizada del checkpoint original de NVIDIA.

El modelo base pertenece a la familia Nemotron 3.5 Bolt, identificada en las etiquetas como gemma4, lo que sugiere una arquitectura derivada de la familia Gemma. Cuenta con 5.104.297.539 parámetros totales según los metadatos de SafeTensors. La conversión aplica cuantización afín de 6 bits con tamaño de grupo 64 únicamente a las matrices de texto y embeddings elegibles, manteniendo el resto de pesos en su precisión de origen, sin fine-tuning ni cuantización de la caché KV.

La relevancia de esta ficha radica en que permite evaluar el comportamiento de un modelo de ~5.100 millones de parámetros en hardware de consumo Apple, con un formato listo para MLX-LM 0.32.2. La model card reporta evaluaciones comparativas entre la versión BF16 original y esta conversión de 6 bits, mostrando paridad en pruebas cortas de asistente y herramienta, pero una degradación notable en la prueba LFG Core v1 (16/52 frente a 7/52).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiquetas del repo) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín, group size 64 (matrices de texto y embeddings elegibles); resto de pesos en precisión de origen |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (con archivos Apache-2.0 y NOTICE incluidos) |
| Formato de pesos | safetensors (MLX), 6 shards, 4,71 GB / 4,39 GiB |
| Libreria | mlx (MLX-LM 0.32.2) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (revision a72c56a64fbff24246ca8ffb44e7e445c1d08631) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta gemma4 y la designación como transformer de la familia Nemotron 3.5 Bolt. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni innovaciones como decodificación especulativa o atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Lo que sí está documentado es el proceso de conversión: se aplicó cuantización afín de 6 bits con group size 64 a las matrices de texto y embeddings elegibles, dejando el resto de pesos en su precisión original. No se realizó fine-tuning ni cuantización de la caché KV. El resultado son 4.712.825.094 bytes de pesos repartidos en seis shards de SafeTensors. La model card incluye un manifiesto de cuantización (quantization-report.json) y sumas de verificación SHA-256.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas cortas, verificado con el ejemplo de aritmética "17 + 26" en la model card.
- Soporte de tool calling y function calling, según la prueba "Short text and tool smoke" reportada.
- Modo de razonamiento desactivable mediante el parámetro de plantilla de chat `enable_thinking`, usado en las evaluaciones con `thinking-off`.
- Escenarios de asistente local con formato estricto, evaluados en 24 casos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local en Apple Silicon: el modelo está empaquetado en MLX 6 bits y cabe en 4,71 GB, por lo que puede ejecutarse en un Mac con MLX-LM 0.32.2 para tareas de asistente conversacional sin conexión.
- Respuestas aritméticas y de formato corto: el ejemplo verificado de la model card (suma simple con `--temp 0` y `--max-tokens 32`) demuestra su uso para consultas deterministas de una sola línea.
- Integración en pipelines de tool calling: la prueba "Short text and tool smoke" con paridad 8/12 frente al BF16 sugiere que puede emplearse en flujos donde el modelo debe emitir llamadas a funciones estructuradas.
- Prototipado de agentes conversacionales: los escenarios de asistente local con formato estricto (15/24, o 19/24 al eliminar vallas de código JSON) indican que puede usarse para validar diálogos multi-turno antes de pasar a producción.
- Evaluación comparativa de cuantización: sirve como referencia para medir la degradación de un modelo BF16 al pasar a 6 bits en MLX, con datos de la prueba LFG Core v1 (16/52 frente a 7/52).
- Desarrollo y pruebas en local antes de desplegar en GPU: al ser una conversión ligera, permite iterar en un M3 Pro y luego validar el comportamiento en el checkpoint BF16 sobre RTX 5070, como se hizo en las evaluaciones.

## Benchmarks y rendimiento

| Prueba | BF16 original | MLX 6-bit |
|---|---:|---:|
| Short text and tool smoke | 8/12 | 8/12 |
| Escenarios de asistente local, formato estricto | 15/24 | 15/24 |
| Mismos escenarios, eliminando vallas de código JSON externas | 19/24 | 19/24 |
| LFG Core v1, comprobaciones ocultas (límite de 64 turnos) | 16/52 | 7/52 |

Las evaluaciones son comparaciones greedy con thinking desactivado, realizadas en una RTX 5070 y un M3 Pro. La model card advierte que no establecen paridad general entre BF16 y 6 bits. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,71 GB en pesos; el consumo real dependerá de la caché KV y del backend. No se proporciona una cifra de VRAM.
- GPU recomendadas: Apple Silicon (verificado en M3 Pro con MLX 0.32.5). La comparación BF16 se realizó en una RTX 5070, pero esta conversión MLX está orientada a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para 4,71 GB de pesos más caché. No se detalla el mínimo de memoria unificada.
- Opciones de despliegue: MLX-LM 0.32.2 mediante `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E2B MLX 6-bit (este) | 5.104.297.539 | no disponible | openmdw-1.1 | safetensors MLX 6 bits | Hugging Face, 0 descargas |
| NVIDIA Nemotron 3.5 Bolt E2B BF16 (base) | no disponible en la información | no disponible | openmdw-1.1 | BF16 | Hugging Face (nvidia) |
| Otros modelos de ~5B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por NVIDIA y puede no reproducir el comportamiento del checkpoint BF16 en todos los dispositivos y configuraciones.
- Degradación en pruebas largas: en LFG Core v1 la versión 6 bits obtiene 7/52 frente a 16/52 del BF16, una caída superior al 50 % en esa prueba.
- Las evaluaciones son greedy y con thinking desactivado; no cubren modo de razonamiento activo ni decodificación estocástica.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de idioma.
- Licencia openmdw-1.1: es necesario revisar los términos del archivo LICENSE.OpenMDW-1.1 y el NOTICE de atribución antes de uso comercial; la model card incluye también una licencia Apache-2.0.
- No se aplicó cuantización de la caché KV, por lo que el consumo de memoria en contextos largos puede crecer sin control documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hartd/Nemotron-3.5-Bolt-E2B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Revisión del modelo base: a72c56a64fbff24246ca8ffb44e7e445c1d08631
- Licencia OpenMDW-1.1: LICENSE.OpenMDW-1.1 (incluida en el repo)
- Licencia Apache-2.0: LICENSE.Apache-2.0 (incluida en el repo)
- Aviso de atribución: NOTICE (incluido en el repo)
- Manifiesto de cuantización: quantization-report.json (incluido en el repo)
- Sumas de verificación: SHA256SUMS (incluido en el repo)
