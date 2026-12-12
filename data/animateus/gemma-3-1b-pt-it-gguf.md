# Animateus/gemma-3-1b-pt-it-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-it-GGUF` es una conversión a formato GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del modelo base de Gemma 3 de 1.000 millones de parámetros (759.309.184 reales en safetensors) con el vocabulario recortado específicamente para el idioma italiano. El resultado es un fichero de 0.75 GB en cuantización Q6_K, pensado para ejecutarse en llama.cpp.

La modificación principal consiste en reducir la tabla de embeddings de 262.144 tokens a 53.310, eliminando las filas de `token_embd` que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2). Se conservan además todos los tokens de control, bytes y ASCII imprimible, y se renumeran los identificadores de token. El resto de capas y pesos permanece idéntico al modelo original.

El modelo está diseñado para el motor de sugerencias de texto en dispositivo de TypeSeer, y su relevancia radica en que demuestra una técnica de compresión de vocabulario que reduce el tamaño del artefacto un 25% (de 1.01 GB a 0.75 GB) manteniendo prácticamente intacta la calidad en italiano, a costa de degradar el rendimiento en otros idiomas. Es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse para continuación de texto, no para diálogo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 759.309.184 (safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix); único fichero publicado |
| Idiomas soportados | Italiano (optimizado); otros idiomas funcionan pero con peor predicción |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); el base original en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google, con 759 millones de parámetros efectivos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; al ser un checkpoint "pt" (pre-trained), no ha pasado por ajuste por instrucciones. La model card no documenta innovaciones arquitectónicas específicas más allá de las propias de Gemma 3.

La intervención de Animateus sobre el modelo es puramente de compresión de vocabulario: se convirtió el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, se recortó la tabla de embeddings conservando los 53.310 tokens más frecuentes en italiano (más los necesarios para construir esos tokens, y todos los de control, byte y ASCII imprimible), se renumeraron los ids y se remapearon los ids de tokens especiales. Finalmente se cuantizó a Q6_K con la misma importance matrix que la versión sin recortar de Animateus. Las capas y pesos restantes no se modificaron.

## Capacidades

- Generación y continuación de texto en italiano, orientada a sugerencias de escritura en dispositivo.
- Predicción de siguiente token y autocompletado de texto (text continuation).
- Manejo de vocabulario italiano optimizado: el 100% de las líneas de prueba en italiano se tokenizan igual que con el vocabulario completo.
- Capacidad residual multilingüe: el texto en otros idiomas sigue funcionando, pero las palabras ausentes del vocabulario se deletrean con tokens más cortos o bytes y el modelo las predice notablemente peor.
- No es un modelo de instrucciones: no soporta formato de chat ni tool calling de forma nativa.
- Sin capacidades documentadas de visión, audio, agentes o razonamiento multi-paso.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso de uso original para el que se creó, integrado en TypeSeer, con un consumo medido de 242 MB de pico de memoria y 0.3 s de CPU para 120 pulsaciones de tecla.
- Aplicaciones de escritura en italiano de bajos recursos: al ocupar 0.75 GB y ejecutarse en CPU, puede desplegarse en portátiles o dispositivos sin GPU dedicada para asistencia de redacción.
- Corrección y continuación de frases en italiano: el modelo mantiene un 94.8% de sugerencias idénticas a la versión completa, lo que lo hace adecuado para predictores de teclado y editores de texto.
- Prototipado rápido de generación de texto en llama.cpp: sirve como modelo de pruebas ligero para pipelines que luego escalarán a variantes mayores de Gemma 3.
- Investigación sobre compresión de vocabulario: útil como referencia reproducible para estudiar el impacto del recorte de embeddings en la calidad por idioma.
- Filtrado y generación de texto en entornos con restricciones de memoria: su huella de 242 MB de pico permite ejecutarlo en contenedores o sistemas embebidos con RAM limitada.

## Benchmarks y rendimiento

La model card proporciona mediciones comparativas frente a la versión completa `Animateus/gemma-3-1b-pt-GGUF`. "Mismos tokens" es el porcentaje de líneas de prueba que se dividen exactamente en los mismos tokens; "caracteres ahorrados" son los caracteres ahorrados por posición en la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0).

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| it | sí | 100.0% | 94.8% | 1.72 → 1.72 | 44.2% → 42.6% |
| en | no | 21.7% | 53.1% | 2.26 → 2.20 | 55.3% → 54.1% |

Rendimiento medido con 120 pulsaciones de tecla: versión completa 2.0 s, 0.6 s de CPU, 335 MB de pico; versión recortada 1.7 s, 0.3 s de CPU, 242 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica estrictamente, ya que el modelo está pensado para CPU; en GPU, el fichero Q6_K de 0.75 GB requiere aproximadamente 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp (principal y documentado), con compatibilidad con Ollama y otros frontends basados en GGUF.
- Latencia y throughput: 1.7 s para 120 pulsaciones con 0.3 s de CPU y 242 MB de pico de memoria en la prueba de TypeSeer; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-it-GGUF | 759 M | no disponible | 53.310 tokens (recortado) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 759 M | no disponible | 262.144 tokens (completo) | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 759 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors/bf16 |

La diferencia clave frente a las otras dos versiones es el tamaño del artefacto (0.75 GB frente a 1.01 GB) y la especialización en italiano, con una degradación medible en inglés (21.7% de mismos tokens frente al 100% en italiano).

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni como asistente conversacional.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del italiano; en inglés solo el 21.7% de las líneas se tokenizan igual y la primera palabra correcta baja del 55.3% al 54.1%.
- Riesgo de alucinación inherente a un modelo de 759 M de parámetros sin ajuste por instrucciones.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy de la sección 3.2; es obligatorio revisarlas antes de cualquier uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- No se documentan sesgos específicos, longitud de contexto ni idiomas soportados más allá del italiano y el inglés medidos.
- La numeración de tokens está modificada respecto al original, por lo que no es intercambiable con tokenizadores estándar de Gemma 3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
