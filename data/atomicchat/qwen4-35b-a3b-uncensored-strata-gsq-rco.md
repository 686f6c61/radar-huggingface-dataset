# AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO es una conversión al formato propietario Strata S8_K de los pesos GGUF del modelo Qwen4-35B-A3B Uncensored, una variante sin censura de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). El modelo lo publica AtomicChat, un proyecto que distribuye cuantizaciones y conversiones de pesos para inferencia local, y se apoya en el modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF.

El repositorio contiene diez conversiones Strata (cinco cuantizaciones de origen, cada una en dos variantes de layout: RCO y GSQ), con un fichero principal de 36,02 GB por variante y una tabla de consulta PLE compartida de 11,52 GB. El conjunto completo de un despliegue de texto ocupa unos 47,6 GB en disco. La nomenclatura del modelo indica 35B de parámetros totales y 3B activos por token, aunque los safetensors del repositorio declaran 20.480.458.752 parámetros reales, una discrepancia que conviene tener en cuenta.

La relevancia de esta ficha es doble: por un lado, documenta una conversión de formato que no es estándar (Strata, servido con `strata launch`), y por otro, ofrece datos medidos de MMLU, divergencia KL y velocidad de decodificación en una H100 PCIe para cada variante, lo que permite comparar el impacto de la cuantización con cifras concretas en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun etiquetas del autor; detalles de capas no disponibles |
| Parametros totales | 35B nominales (nomenclatura A3B); 20.480.458.752 reales segun safetensors |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Origen GGUF: IQ1_S, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; convertidas a Strata S8_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata, layout S8_K) + tabla PLE en GGUF (Q4) + carpeta tokenizer |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de la familia Qwen4 con 35B de parámetros totales y 3B activos por token, según la nomenclatura A3B. La información disponible no detalla el número de expertos, la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. La variante Uncensored implica un ajuste orientado a reducir los rechazos del modelo alineado original, pero no se documenta el procedimiento de entrenamiento empleado.

La innovación técnica de este repositorio no está en el modelo sino en el pipeline de conversión: AtomicChat transforma los GGUF de origen a pesos nativos Strata S8_K en dos layouts (RCO y GSQ) y publica métricas pareadas de fidelidad (MMLU y divergencia KL frente a la misma referencia) y de velocidad. La tabla PLE (lookup table) se sirve aparte en formato GGUF Q4 y es compartida por todas las variantes. El servidor empleado fue Strata 0.2.29 (Control 0.1.78, Q4Lite 0.1.77) con decodificación especulativa multi-token (MTP) desactivada.

## Capacidades

- Generación de texto en modo conversacional y de completado, según el pipeline declarado (text-generation).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4, sin documentación específica en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara lista de idiomas.
- Modo thinking con etiquetas think: no confirmado en la información disponible.
- Visión o audio: no disponibles; el repositorio es solo de texto.
- Variante sin censura: reduce los rechazos del modelo alineado, con el riesgo asociado de generar contenido no filtrado.

## Casos de uso

- Despliegue local en una sola GPU de 80 GB: con 47,6 GB de disco para un setup completo (fichero principal de 36,02 GB más PLE de 11,52 GB), el modelo cabe en una H100 PCIe y permite servir texto sin infraestructura multi-GPU, como demuestran las pruebas del autor.
- Evaluación de cuantizaciones en pipelines de investigación: las diez variantes con métricas pareadas de MMLU y KL permiten medir la degradación real de cada nivel de compresión antes de fijar una configuración de producción.
- Generación de texto sin filtros para investigación sobre alineación: la variante Uncensored sirve para estudiar comportamientos del modelo base cuando se relajan las salvaguardas, siempre con revisión humana del contenido generado.
- Servicio de inferencia de baja latencia: con velocidades de decodificación medidas entre 118,5 y 134,8 tok/s en H100 PCIe, es adecuado para aplicaciones interactivas que toleran una sola GPU dedicada.
- Experimentación con formatos de pesos alternativos: útil para equipos que evalúan Strata frente a GGUF o safetensors en términos de fidelidad (KL) y throughput.
- Prototipado de asistentes conversacionales en local: al ser un MoE con 3B activos, el coste computacional por token es menor que el de un denso de 35B, lo que facilita iterar en una estación de trabajo con GPU profesional.

## Benchmarks y rendimiento

Datos publicados por el autor para la conversión GGUF → Strata S8_K. MMLU se cuenta sobre dos paneles (/200 y /400); KL mide divergencia frente a la misma referencia en tokens reservados (menor es mejor); la velocidad es la mediana de tres peticiones con prompt largo en una H100 PCIe con MTP desactivado.

| Cuantización origen | Variante | MMLU /200 | MMLU /400 | KL medio | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| IQ1_S | GSQ | 108 → 94 | 208 → 211 | 0,94026 → 0,94449 | 129,6 → 125,3 |
| IQ1_S | RCO | 108 → 94 | 207 → 211 | 0,94009 → 0,94435 | 129,9 → 125,6 |
| IQ2_S | GSQ | 149 → 149 | 273 → 276 | 0,36200 → 0,36433 | 127,8 → 133,4 |
| IQ2_S | RCO | 149 → 148 | 274 → 277 | 0,36185 → 0,36413 | 127,4 → 133,8 |
| Q2_K_XL | GSQ | 138 → 129 | 265 → 257 | 0,29793 → 0,29816 | 126,5 → 133,5 |
| Q2_K_XL | RCO | 139 → 129 | 266 → 257 | 0,29779 → 0,29802 | 125,6 → 133,2 |
| IQ3_XXS | GSQ | 140 → 143 | 280 → 287 | 0,24336 → 0,24471 | 125,0 → 134,8 |
| IQ3_XXS | RCO | 140 → 144 | 280 → 288 | 0,24328 → 0,24462 | 124,1 → 134,5 |
| IQ3_S | GSQ | 145 → 145 | 284 → 291 | 0,20658 → 0,20866 | 124,0 → 133,9 |
| IQ3_S | RCO | 142 → 145 | 285 → 291 | 0,20648 → 0,20855 | 118,5 → 133,9 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) sobre el modelo base en la información disponible; los datos anteriores corresponden exclusivamente a la comparación de fidelidad de la conversión.

## Requisitos de hardware

- Disco: unos 47,6 GB para un setup de texto completo (36,02 GB del fichero principal más 11,52 GB de la tabla PLE y la carpeta tokenizer). El repositorio completo ocupa 372,8 GB.
- VRAM estimada: no disponible de forma explícita; el autor valida el despliegue en una NVIDIA H100 PCIe de 80 GB, por lo que se recomienda ese rango para servir las diez variantes sin cuantización adicional.
- GPU recomendadas: H100 PCIe (configuración probada por el autor). Otras GPU profesionales con 80 GB de memoria son candidatas razonables, pero no están validadas en la documentación.
- GPU de consumo: no confirmado. El tamaño del fichero principal (36 GB) y la PLE (11,5 GB) superan la VRAM de las RTX 4090 (24 GB) en una sola tarjeta; no se documenta ningún despliegue consumer.
- Opciones de despliegue: `strata launch` con la release Strata 0.2.29 (Control 0.1.78, Q4Lite 0.1.77, MTP off). El formato .strata no es compatible con vLLM, llama.cpp, Ollama ni TGI; para esos motores habría que usar los GGUF de origen.
- Latencia y throughput: decodificación medida entre 118,5 y 134,8 tok/s en H100 PCIe según variante; la latencia de primer token no está publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO | 35B (20,48B reales) | 3B | no disponible | Apache 2.0 | Strata S8_K | MMLU y KL pareados; 118-135 tok/s en H100 |
| Qwen4-35B-A3B-Uncensored-GGUF (modelo de origen) | 35B | 3B | no disponible | Apache 2.0 | GGUF | Métricas de referencia en la tabla anterior |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF (base directo) | 35B | 3B | no disponible | Apache 2.0 | GGUF | no disponible |
| GigaChat4-37B-A4B (mismo distribuidor) | 37B | 4B | no disponible | no disponible | GGUF | no disponible |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: la nomenclatura indica 35B, pero los safetensors declaran 20.480.458.752 parámetros. Conviene verificar el modelo base antes de dimensionar infraestructura.
- Formato propietario: los pesos .strata solo se sirven con el runtime Strata; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI. Para esos motores hay que recurrir a los GGUF de origen.
- Dependencia de la tabla PLE: sin el fichero PLE Q4 de 11,52 GB y la carpeta tokenizer, el modelo no funciona; es un paso adicional frente a un GGUF autocontenido.
- Variante sin censura: el ajuste Uncensored elimina parte de las salvaguardas del modelo alineado, con riesgo de generar contenido ofensivo, ilegal o inseguro. Requiere moderación externa en cualquier despliegue público.
- Alucinación: no hay datos específicos publicados; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Idiomas y contexto: el autor no declara lista de idiomas ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones de contexto largo.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por la variante sin censura.
- Madurez: el repositorio se creó el 11 de diciembre de 2026 y registra 0 descargas en el momento de la consulta, por lo que la validación comunitaria es mínima.
- Rendimiento medido en una sola configuración (H100 PCIe, MTP off); no hay datos de otras GPU ni de latencia de primer token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- GGUF de origen (árbol de ficheros): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/tree/9e54cba7ef34dc5bd8d8642fba52aa75640cce5d
- Tabla PLE Q4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/resolve/main/Qwen4-35B-A3B-PLE-Q4.gguf
- Carpeta tokenizer: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO/tree/main/tokenizer
- Mapa de ficheros y checksums: ./benchmarks/ladder-files.json
- Métricas MMLU y KL pareadas: ./benchmarks/ladder-metrics.json
- Comparativa de velocidad en H100: ./benchmarks/h100-speed.md
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Perfil del autor en Hugging Face: https://huggingface.co/AtomicChat
- Repositorio GGUF alternativo: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
