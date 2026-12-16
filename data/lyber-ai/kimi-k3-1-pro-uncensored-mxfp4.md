# lyber-ai/Kimi-K3.1-Pro-UNCENSORED-MXFP4

## Resumen

Kimi-K3.1-Pro-UNCENSORED-MXFP4 es una versión cuantizada en MXFP4 (formato de 4 bits con bloque de escala compartida) y con ajuste fino "uncensored" del modelo base moonshotai/Kimi-K3.1-Pro, publicado por el usuario lyber-ai en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) orientado a generación de texto, razonamiento y uso de herramientas (tool calling), con soporte multilingüe en inglés, chino, español, francés, japonés, coreano y ruso.

El modelo hereda la arquitectura kimi_k31 del modelo base de Moonshot AI y se distribuye en formato safetensors con código personalizado (custom_code), lo que implica que su carga requiere confiar en código remoto de la librería transformers. El repositorio ocupa 1968,7 GB, lo que refleja la escala del modelo base antes de la cuantización, y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en que ofrece una alternativa de pesos cuantizados a 4 bits (MXFP4) de un modelo MoE de gran tamaño orientada a despliegues con menor huella de memoria, además de un ajuste fino que elimina restricciones de contenido del modelo base. La licencia es "other" (kimi-k31-pro), lo que obliga a revisar los términos específicos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia kimi_k31, con código personalizado en transformers |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (4 bits, formato de punto flotante microscalado), etiquetado como 8-bit en los tags del repo |
| Idiomas soportados | inglés (en), chino (zh), español (es), francés (fr), japonés (ja), coreano (ko), ruso (ru) |
| Licencia | other (kimi-k31-pro) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura kimi_k31 de Moonshot AI, un transformer de tipo Mixture of Experts (MoE) según las etiquetas del repositorio. El ajuste publicado por lyber-ai aplica cuantización MXFP4 (Microscaling FP4), un formato de 4 bits que agrupa valores en bloques con una escala compartida, lo que reduce el tamaño de los pesos respecto al modelo base en precisión completa. El repositorio incluye código personalizado (custom_code), lo que indica que la implementación de la arquitectura no está integrada de forma estándar en transformers y requiere confiar en código remoto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco hay datos sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El ajuste "uncensored" sugiere que se ha realizado un fine-tuning sobre el modelo base para reducir los rechazos de contenido, pero no se detalla la metodología ni los datos utilizados en ese proceso.

## Capacidades

- Generación de texto en siete idiomas (en, zh, es, fr, ja, ko, ru).
- Razonamiento y modo de pensamiento (etiquetas think), según los tags del repositorio.
- Tool calling / function calling, indicado en los tags del modelo.
- Uso en agentes y razonamiento multi-paso, derivado del soporte de tool calling y del modo de razonamiento.
- Capacidades multilingües con cobertura de inglés, chino, español, francés, japonés, coreano y ruso.
- Ajuste fino "uncensored" que reduce las restricciones de contenido del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de información sobre capacidades de visión, audio u otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas (en, zh, es, fr, ja, ko, ru) y usar tool calling para consultar sistemas internos, aunque la longitud de contexto no está documentada y debe verificarse antes de desplegarlo en producción.
- Generación de código en producción: el soporte de tool calling y el modo de razonamiento permiten integrarlo en pipelines de CI/CD para generar parches, revisar código o invocar herramientas de compilación y test.
- Agentes autónomos de múltiples pasos: el modo de razonamiento y el function calling lo hacen adecuado para tareas que requieren planificación y ejecución de acciones encadenadas con herramientas externas.
- Asistentes de investigación multilingües: la cobertura de siete idiomas permite resumir y traducir documentación técnica entre inglés, chino, español, francés, japonés, coreano y ruso.
- Generación de contenido sin restricciones editoriales: el ajuste "uncensored" está orientado a casos donde el modelo base rechaza solicitudes legítimas por políticas de contenido demasiado conservadoras, como escritura creativa o análisis de temas sensibles.
- Despliegue con memoria reducida: la cuantización MXFP4 reduce la huella de pesos respecto al modelo base, lo que facilita servir el modelo en infraestructura con VRAM limitada, siempre que se valide la pérdida de calidad frente al modelo original.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de MXFP4 frente a otras cuantizaciones (GPTQ, AWQ, GGUF) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (1968,7 GB) corresponde a los pesos en MXFP4, pero no se especifica el desglose ni los parámetros totales, por lo que no se puede calcular una estimación fiable de VRAM.
- GPU recomendadas: no disponible. Dado el tamaño del repositorio, es probable que requiera múltiples GPU de datacenter (A100, H100, H200) con agregación de memoria, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio sugiere que no cabe en una GPU de consumo individual.
- Opciones de despliegue: transformers con custom_code (según la librería declarada y el tag endpoints_compatible). No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lyber-ai/Kimi-K3.1-Pro-UNCENSORED-MXFP4 | no disponible | no disponible | other (kimi-k31-pro) | gated en Hugging Face | Cuantización MXFP4 + fine-tuning uncensored del modelo base |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | kimi-k31-pro | modelo base de referencia | Versión original sin cuantizar ni ajuste uncensored |
| Otras cuantizaciones de Kimi-K3.1-Pro | no disponible | no disponible | según el autor | no disponible | No se dispone de datos de alternativas comparables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina o reduce las restricciones de contenido del modelo base, lo que puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino; requiere filtros y moderación adicionales en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan la fidelidad factual del modelo ni del ajuste.
- La cuantización MXFP4 puede degradar la calidad respecto al modelo base en precisión completa; no se han publicado evaluaciones comparativas.
- Longitud de contexto no documentada, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Licencia "other" (kimi-k31-pro): es obligatorio revisar los términos específicos antes de cualquier uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- El repositorio incluye custom_code, lo que implica ejecutar código remoto al cargar el modelo con transformers; debe auditarse antes de usarlo en entornos de producción.
- El tamaño del repositorio (1968,7 GB) implica requisitos de almacenamiento y ancho de banda muy elevados para la descarga y el despliegue.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos de los siete declarados.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Kimi-K3.1-Pro-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
