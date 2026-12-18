# hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario hiyori-akane en Hugging Face. Se trata de una variante "abliterated" (técnica de edición de pesos que elimina o atenúa la dirección de rechazo aprendida durante el ajuste por preferencias), orientada a usos sin las restricciones de contenido típicas de los modelos alineados. El repositorio está etiquetado con cuantizaciones de 2 bits generadas mediante imatrix y está pensado para su ejecución con llama.cpp.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con una arquitectura Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según indica el propio nombre del modelo. Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, dato que conviene contrastar con la nomenclatura del modelo. El repositorio ocupa 90,6 GB y declara soporte para japonés e inglés.

Su relevancia es limitada pero específica: ofrece una alternativa sin censura y ejecutable en hardware de consumo gracias a las cuantizaciones de 2 bits, aunque el acceso está restringido (gated) y el modelo cuenta con cero descargas y cero likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; deducida del nombre y del modelo base |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun nomenclatura del modelo base |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit con imatrix (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada es Mixture-of-Experts, coherente con la nomenclatura "35B-A3B" del modelo base Qwen4: aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante publicada ha sido modificada mediante "abliteration", una técnica de edición de pesos que identifica la dirección de rechazo en el espacio de activaciones y la proyecta fuera de los pesos para reducir el comportamiento de negativa a responder. Las cuantizaciones de 2 bits se han generado con imatrix (matriz de importancia) para minimizar la pérdida de calidad en cuantizaciones agresivas. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, aunque no se documentan resultados específicos.
- Comportamiento "uncensored": la ablación de la dirección de rechazo reduce las negativas a responder a peticiones que el modelo alineado rechazaría.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües limitadas a japonés e inglés según los metadatos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración en la distribución de respuestas y en la tasa de rechazos, comparándolo con el modelo base alineado.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa adulta donde el modelo base aplicaría negativas, ejecutándose localmente con llama.cpp.
- Evaluación de cuantizaciones de 2 bits: el repositorio sirve para medir la degradación de calidad de GGUF 2-bit con imatrix frente a cuantizaciones mayores del mismo modelo base.
- Despliegue en hardware de consumo: al ser MoE con ~3B parámetros activos y cuantización de 2 bits, puede ejecutarse en GPUs consumer con VRAM limitada, útil para prototipos locales.
- Procesamiento de texto en japonés e inglés: tareas de generación y resumen en esos dos idiomas en entornos donde no se requiere acceso a la nube.
- Estudio de sesgos y comportamiento de modelos abliterated: análisis de cómo la edición de pesos afecta a la coherencia, la factualidad y la seguridad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con cuantización de 2 bits y ~35B parámetros totales, la estimación teórica ronda los 9-10 GB de pesos, más overhead de contexto y KV cache. El repositorio de 90,6 GB sugiere que contiene múltiples archivos de cuantización, no solo 2-bit.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: plausible en GPUs con 12-16 GB de VRAM para la variante 2-bit, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp (etiqueta explícita), endpoints compatibles (etiqueta endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La abliteración elimina o atenúa la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o inseguro; no es apta para producción sin filtros adicionales.
- Riesgo de alucinación: no hay datos de benchmarks que permitan estimar la factualidad; la cuantización de 2 bits puede degradar la coherencia y la precisión respecto al modelo base.
- La cuantización de 2 bits es agresiva y puede provocar pérdida notable de calidad en razonamiento y código, incluso con imatrix.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible; no se puede garantizar el soporte de conversaciones largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Apache 2.0 declarada, pero el modelo base Qwen4 puede tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo base antes de uso comercial.
- Cero descargas y cero likes: no hay evidencia de validación comunitaria ni de calidad contrastada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
