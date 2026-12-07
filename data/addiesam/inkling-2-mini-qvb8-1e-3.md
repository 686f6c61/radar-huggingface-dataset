# addiesam/Inkling-2-Mini-QVB8-1e-3

## Resumen

Inkling-2-Mini-QVB8-1e-3 es un paquete de pesos cuantizados del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab y comprimido por el investigador independiente Addie Sam mediante el formato QVB8. No se trata de un modelo nuevo, sino de una versión comprimida con una cota de error certificada L∞ sobre cada peso restaurado, lo que garantiza que la desviación máxima respecto al checkpoint bf16 original es inferior a tau = 0.001. El paquete contiene 834 millones de parámetros reales en safetensors y ocupa 18 GB en disco.

La relevancia de este artefacto no reside en la compresión en sí (que el autor califica de modesta), sino en que solo puede ejecutarse con el motor de inferencia QVB8, que decodifica los pesos comprimidos directamente en la GPU dentro de sus propios kernels CUDA. Esto permite ejecutar el modelo con un consumo de VRAM cercano al tamaño del archivo comprimido, en lugar del checkpoint bf16 completo, y además comprime la caché KV para habilitar contextos largos en hardware limitado.

El modelo base es image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La torre de visión no se comprime: se almacena en bf16 exacto dentro del paquete, por lo que las características de imagen son idénticas al original. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete no detalla la arquitectura interna) |
| Parametros totales | 834.004.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor menciona soporte de contexto largo mediante caché KV comprimida, sin cifra concreta) |
| Tipos de cuantizacion | QVB8 con tau = 0.001; 6.543 tensores comprimidos a 5,32 bits por peso de media; torre de visión en bf16 sin comprimir |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | QVB8 (safetensors para la torre de visión); no cargable en transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, número de capas, dimensiones ocultas, mecanismos de atención) ni sobre su proceso de entrenamiento, número de tokens, composición del dataset o uso de RLHF/DPO. La model card del paquete de cuantización no incluye estos datos y la información proporcionada no los cubre.

Lo que sí se documenta es el proceso de compresión: cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica después del empaquetado, registrando en `manifest.json` el error máximo (`max_err`) entre el valor restaurado y el peso bf16 original para cada tensor, sin que ninguno supere tau = 0.001. El empaquetado no utiliza datos de calibración: depende únicamente de los pesos. El paquete está certificado para restauración en fp16 y bf16 (`restore: fp16+bf16`), e incluye `escape_tables.json` para acelerar la decodificación en ejecuciones fp16.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imágenes con características exactas, ya que la torre de visión se conserva en bf16 sin comprimir.
- Conversación multi-turno (etiqueta conversational en el modelo base).
- Ejecución con contexto largo gracias a la caché KV comprimida del motor QVB8, que reduce el consumo de memoria en ejecuciones de contexto extendido.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni otras modalidades en la información disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue de un modelo multimodal en GPU de consumo: al requerir un consumo de VRAM cercano a los 18 GB del paquete, permite ejecutar un modelo image-text-to-text en tarjetas de gama alta para consumo en lugar de necesitar el checkpoint bf16 completo.
- Análisis de documentos con imágenes en entornos con memoria limitada: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con preguntas en texto, y la torre de visión sin comprimir garantiza que las características visuales no se degradan por la cuantización.
- Asistentes conversacionales con contexto largo: la caché KV comprimida del motor QVB8 hace viables sesiones de conversación extendidas en hardware donde un motor estándar agotaría la memoria.
- Investigación sobre cuantización certificada: el paquete sirve como caso de estudio reproducible para evaluar el impacto de una cota L∞ estricta (tau = 0.001) frente a métricas medias de perplejidad, con verificación tensor a tensor en `manifest.json`.
- Pruebas de robustez de motores de inferencia: al no cargar en transformers, permite comparar el comportamiento de QVB8 frente a otros motores y analizar diferencias de salida debidas al orden de operaciones en coma flotante.
- Prototipado de aplicaciones imagen-texto en estaciones de trabajo con una sola GPU: el formato autocontenido del paquete (nada se lee del checkpoint original) simplifica el despliegue en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y solo menciona cualitativamente que un tau menor produce una perplejidad más cercana al original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB, equivalente al tamaño del paquete en disco, según el autor, gracias a la decodificación de pesos en los kernels CUDA del motor.
- La caché KV también se comprime y decodifica en GPU, lo que reduce adicionalmente el consumo en contextos largos.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona que necesita máquinas para probar otras generaciones de GPU. Por el perfil de 18 GB encaja en tarjetas con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100), aunque no hay confirmación oficial.
- Cabe en GPU de consumo con 24 GB de VRAM según la estimación del autor; no se confirma para tarjetas de 16 GB.
- Opciones de despliegue: exclusivamente el motor QVB8 v1.3.0 o superior (github.com/addiesam/qvb8). No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini-QVB8-1e-3 (tau 1e-3) | 834 M | no disponible | QVB8, 18 GB | Apache-2.0 | QVB8 |
| Inkling-2-Mini-QVB8-5e-4 (tau 5e-4) | 834 M | no disponible | QVB8, 18 GB | Apache-2.0 | QVB8 |
| thinkingmachines/Inkling-2-Mini (bf16) | no disponible | no disponible | bf16 | Apache-2.0 | transformers y otros |

La única comparación documentada es con el propio modelo base y con el paquete de tau más estricto (5e-4), que ofrece una cota de error menor con el mismo tamaño en disco. No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- El paquete no carga en transformers ni en otros motores: requiere obligatoriamente el motor QVB8 v1.3.0 o superior, lo que limita la portabilidad y crea dependencia de un proyecto mantenido por un único investigador.
- La cota L∞ cubre únicamente los pesos almacenados; no garantiza que las respuestas del modelo sean idénticas a las del original ni correctas. Diferencias en el motor, el tamaño de lote o el orden de las operaciones en coma flotante producen salidas ligeramente distintas incluso con pesos sin cuantizar.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no se publica una cifra concreta, solo la afirmación de que la caché KV comprimida habilita contextos largos.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantía alguna sobre el funcionamiento del paquete ni del motor.
- El repositorio tiene 60 descargas y 0 likes, con un único mantenedor; la madurez y el soporte a largo plazo son limitados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/addiesam/Inkling-2-Mini-QVB8-1e-3
- Paquete con tau 5e-4: https://huggingface.co/addiesam/Inkling-2-Mini-QVB8-5e-4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.3.0: https://github.com/addiesam/qvb8/releases/tag/v1.3.0
- Artículo: Sam, Chi Ngai. *Certified L∞-Bounded Compression for AI Models, I: The Contract and the Virtual-Band Index.* doi:10.5281/zenodo.23815007
- Patrocinio del autor: https://github.com/sponsors/addiesam
