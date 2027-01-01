# cuberone/Draw-Encoder

## Resumen

Draw-Encoder (empaquetado como "Dabbed Draw Encoder") es un componente de codificación de texto derivado de Veritone/siglip2-base-patch16-224-text, pensado para ser usado dentro de la aplicación Dabbed en Apple silicon. El paquete incluye únicamente el tokenizador comprimido, la torre de texto de SigLIP 2 Base cuantizada a INT4 y un adaptador en FP32 con proyección y embeddings de texto de 345 nombres de conceptos. Es decir, no es un modelo generativo completo: es la entrada de texto de un pipeline de dibujo desde descripción textual.

El problema que resuelve es acotado: transformar descripciones cortas en inglés u otros idiomas en embeddings compatibles con el decodificador de dibujo que se distribuye aparte desde Penling v3. La app descarga estos componentes tras confirmación del usuario y todo el cómputo (codificación de texto, generación y renderizado) ocurre localmente en el Mac. Es relevante ahora por su enfoque de despliegue local en hardware de consumo con cuantización agresiva, aunque su utilidad fuera de esa aplicación concreta es muy limitada.

El repositorio ocupa 0,2 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó y actualizó el 1 de enero de 2027. No incluye pipeline declarado ni lista de idiomas más allá de la etiqueta "multilingual".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de texto SigLIP 2 Base (transformer de visión-lenguaje), patch 16, resolución 224 |
| Parametros totales | no disponible (repositorio de 0,2 GB; incluye pesos cuantizados y adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en vocabulario y matrices densas del modelo de texto; FP32 en el adaptador |
| Idiomas soportados | etiqueta "multilingual"; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (siglip2.safetensors y adapter.safetensors) y tokenizer.json.gz |

## Arquitectura y entrenamiento

El componente central es la torre de texto de SigLIP 2 Base con patch 16 y entrada de 224 píxeles, heredada de Veritone/siglip2-base-patch16-224-text. Sobre esa base se aplica una cuantización INT4 tanto al vocabulario como a las matrices densas, según la model card. El paquete añade un adaptador en FP32 que contiene la proyección y los embeddings de texto de 345 nombres de conceptos, que actúan como espacio objetivo del encoder.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otros refinamientos. La model card indica que el decodificador de dibujo, el vocabulario de trazos y los objetivos de concepto se distribuyen por separado desde Penling v3, de modo que el entrenamiento relevante para la tarea de dibujo reside fuera de este repositorio. El tokenizador se distribuye comprimido sin pérdida (tokenizer.json.gz).

## Capacidades

- Codificación de descripciones cortas de texto en embeddings compatibles con el decodificador de dibujo de Penling v3.
- Soporte de proyección hacia 345 nombres de conceptos mediante un adaptador FP32 específico de la aplicación.
- Tokenización multilingüe heredada de SigLIP 2 (etiqueta "multilingual"), aunque la lista de idiomas no está publicada.
- Capacidad de visión: no, este paquete contiene solo la torre de texto, no la torre de imagen.
- Generación de texto, razonamiento, código, matemáticas: no. El modelo no es generativo y la model card advierte explícitamente de que el encoder por sí solo no puede dibujar.
- Tool calling, function calling, uso como agente: no disponible.
- Modo de razonamiento o "thinking mode": no disponible.

## Casos de uso

- Integración en la aplicación Dabbed para Mac con Apple silicon: el encoder convierte la descripción escrita por el usuario en el vector que consume el decodificador de Penling v3, todo en local y sin enviar la entrada a servicios externos.
- Investigación en pipelines de dibujo desde texto: sirve como referencia de cómo cuantizar a INT4 la torre de texto de SigLIP 2 Base manteniendo compatibilidad con un decodificador externo, útil para reproducir o variar la codificación de texto.
- Estudios de espacio de conceptos: el adaptador FP32 con 345 nombres de conceptos permite analizar cómo se distribuyen descripciones cortas respecto a un conjunto cerrado de conceptos objetivo.
- Despliegue offline en portátiles Mac: el paquete de 0,2 GB y la cuantización INT4 lo hacen adecuado para aplicaciones de escritorio que necesitan codificar texto sin conexión ni GPU dedicada de datacenter.
- Evaluación de la degradación por cuantización INT4 en torres de texto SigLIP 2: comparando este paquete con el modelo base en FP16/FP32 se puede medir el impacto en recuperación semántica de descripciones cortas.
- Prototipado de herramientas de asistencia al dibujo para docentes o ilustradores: el flujo descripción a código de trazos permite generar bocetos guiados en tiempo real sobre hardware local, siempre que el decodificador Penling v3 esté instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,2 GB, coherente con una torre de texto Base cuantizada a INT4 más el adaptador, por lo que debería caber sin problemas en memoria unificada de Apple silicon.
- GPU recomendadas: no disponible. La model card menciona explícitamente Apple silicon como plataforma objetivo.
- Cabe en GPU de consumo: previsiblemente sí, por tamaño, pero no hay confirmación en la información disponible sobre pesos en memoria ni latencia.
- Opciones de despliegue: integración nativa en la app Dabbed; no se documentan vLLM, llama.cpp, Ollama ni TGI. La cuantización INT4 no es de un formato estándar de GGUF, por lo que la carga requiere el runtime de la aplicación o un script propio que lea safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cuberone/Draw-Encoder | Torre de texto SigLIP 2 Base cuantizada INT4 + adaptador de conceptos | no disponible (repo de 0,2 GB) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Veritone/siglip2-base-patch16-224-text | Torre de texto SigLIP 2 Base sin cuantizar | Base, no disponible en cifra | no disponible | no disponible | modelo base declarado |
| sirish27/penling (Penling v3) | Decodificador de dibujo, vocabulario de trazos y objetivos de concepto | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de ninguna de las alternativas en la información proporcionada; la comparativa solo puede hacerse por rol en el pipeline.

## Limitaciones y advertencias

- El encoder no dibuja: la model card advierte de que sin el decodificador, el vocabulario de trazos y los objetivos de concepto de Penling v3 el paquete es inútil para generar imágenes.
- Descripciones largas o ambiguas pueden malinterpretarse, según el propio autor.
- Descripciones en distintos idiomas pueden producir resultados diferentes; la lista exacta de idiomas no está publicada.
- La cuantización INT4 en vocabulario y matrices densas puede introducir pérdida de precisión semántica frente al modelo base en FP16, aunque no hay métricas publicadas.
- Es un paquete específico de aplicación: la proyección del adaptador está ajustada a 345 nombres de conceptos concretos y no se garantiza su comportamiento fuera de ese espacio.
- Licencia apache-2.0 heredada, con obligación de conservar la atribución de los materiales originales según NOTICE y LICENSE.
- Repositorio sin descargas ni likes y sin pipeline declarado; no hay evidencia pública de validación independiente.
- No hay información sobre sesgos, alucinación o comportamiento en producción más allá de las advertencias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cuberone/Draw-Encoder
- Modelo base: https://huggingface.co/Veritone/siglip2-base-patch16-224-text
- Decodificador Penling v3: https://huggingface.co/sirish27/penling
- NOTICE del repositorio (cambios y créditos upstream): no disponible como URL directa en la información proporcionada
- LICENSE del repositorio (Apache 2.0): no disponible como URL directa en la información proporcionada
