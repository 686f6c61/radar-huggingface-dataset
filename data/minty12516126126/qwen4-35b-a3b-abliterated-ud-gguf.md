# MINTY12516126126/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización dinámica en formato GGUF de un modelo de la familia Qwen4 con arquitectura MoE (mixture-of-experts), publicada por el usuario MINTY12516126126. El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, del que deriva como cuantización; la variante "abliterated" indica que se ha aplicado una técnica de abliteración para eliminar o reducir los mecanismos de rechazo del modelo original, orientándolo a usos de red-teaming y generación sin censura.

La ficha técnica disponible es escasa: el repositorio ocupa 272,4 GB e incluye el sufijo "UD" (dynamic quantization), típico de cuantizaciones GGUF con niveles de precisión mixtos por capa. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada (imagen y texto), aunque no se detallan en la información proporcionada. Está publicado bajo licencia Apache-2.0 y declara soporte para inglés y chino.

Su relevancia es limitada y controvertida: se trata de un modelo derivado y modificado por un tercero, con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados. Debe tratarse como un artefacto experimental de la comunidad más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), según tags del repositorio |
| Parametros totales | 35B (según el identificador del modelo; no verificado) |
| Parametros activos | 3B (según el identificador "A3B"; no verificado) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinámica (UD, dynamic quantization); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según se deduce del nombre del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La modificación principal respecto al modelo base `unsloth/Qwen4-35B-A3B-GGUF` es la abliteración, una técnica que identifica y neutraliza las direcciones de activación asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. Los tags mencionan además "tensor-transplant", "lora" y "dynamic", lo que sugiere una combinación de trasplante de tensores y adaptadores LoRA durante el proceso de cuantización o modificación. No hay detalle técnico publicado sobre el procedimiento exacto.

## Capacidades

- Generación de texto en inglés y chino.
- Capacidad multimodal de entrada (pipeline `image-text-to-text`), aunque sin detalle de implementación.
- Razonamiento y modo de pensamiento (tags "reasoning"; etiquetas think mencionadas en el ecosistema Qwen, sin confirmación específica aquí).
- Contexto largo (tag "long-context", sin longitud concreta publicada).
- Comportamiento "uncensored" / "abliterated": menor tendencia a rechazar peticiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo está explícitamente orientado a este uso (tag "red-teaming"); permite generar respuestas que un modelo alineado rechazaría, útil para probar filtros y clasificadores de contenido.
- Investigación sobre alineación y abliteración: sirve para estudiar el efecto de eliminar direcciones de rechazo en modelos MoE, comparando con el modelo base sin modificar.
- Generación de contenido creativo sin restricciones: para prototipos de escritura donde se necesita baja tasa de rechazo, asumiendo los riesgos de contenido inapropiado.
- Despliegue local con llama.cpp: al estar en GGUF, puede ejecutarse en equipos con GPU modesta usando cuantizaciones de baja precisión, aunque el tamaño del repositorio (272,4 GB) indica múltiples variantes.
- Experimentación con modelos MoE de contexto largo: para probar cargas de trabajo de contexto extendido en entornos de investigación.
- Análisis de sesgos y comportamiento en inglés y chino: útil para comparar respuestas entre ambos idiomas en un modelo abliterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 272,4 GB e incluye múltiples cuantizaciones, por lo que el requisito depende del nivel GGUF elegido (no se detallan los niveles).
- GPU recomendadas: no disponible; por el tamaño nominal de 35B totales con 3B activos, un MoE de este tipo suele requerir GPU de gama alta (A100, H100) para precisión completa, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable solo en cuantizaciones muy bajas y con memoria suficiente, sin datos oficiales.
- Opciones de despliegue: llama.cpp (formato GGUF); otras opciones (vLLM, Ollama, TGI) no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / 3B (según nombre) | no disponible | no disponible | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (referenciado en la model card) | 35B / 3B (según nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- El modelo es una modificación de terceros con cero descargas y cero likes; no hay validación comunitaria ni mantenimiento demostrado.
- El tamaño del repositorio (272,4 GB) y la falta de detalle sobre los niveles de cuantización dificultan planificar el despliegue.
- La licencia Apache-2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base y de la modificación antes de uso comercial.
- Los datos de parámetros (35B/3B) provienen del nombre del modelo y no están verificados; no deben usarse para inferir tamaño de pesos o VRAM.
- La capacidad multimodal (`image-text-to-text`) se declara en el pipeline pero no se documenta su implementación.

## Enlaces

- Hugging Face: https://huggingface.co/MINTY12516126126/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio referenciado en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
