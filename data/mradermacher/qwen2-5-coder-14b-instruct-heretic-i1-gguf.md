# mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF

## Resumen

Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo richardyoung/Qwen2.5-Coder-14B-Instruct-heretic, que a su vez deriva del Qwen2.5-Coder-14B-Instruct de Alibaba. Se trata, por tanto, de un modelo de lenguaje de 14.770.033.664 parámetros especializado en código, con ajuste instructivo y con las capas de rechazo (refusals) eliminadas mediante técnicas de abliteración o decensurado, orientado a investigación en seguridad de IA y experimentación.

El modelo conserva la arquitectura y el entrenamiento del Qwen2.5-Coder-14B-Instruct original, pero el autor del modelo base lo modificó para eliminar los mecanismos de rechazo, de ahí las etiquetas "heretic", "uncensored", "decensored" y "abliterated". mradermacher publica únicamente las cuantizaciones GGUF (con y sin imatrix), no los pesos originales en safetensors, lo que facilita su despliegue en llama.cpp, Ollama y otros motores compatibles con GGUF.

Su relevancia actual radica en que permite ejecutar un modelo de código de 14B con cuantizaciones desde 3,7 GB (i1-IQ1_S) hasta formatos de mayor calidad, en hardware de consumo, y con la particularidad de que el modelo base ha sido modificado para reducir los rechazos, algo relevante para red-teaming y evaluación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, y otras variantes i1 (Q4_K, Q5_K, Q6_K, IQ4_NL, etc. segun la lista de quants del repo); tambien versiones estaticas en el repo hermano Qwen2.5-Coder-14B-Instruct-heretic-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-Coder-14B-Instruct, un transformer denso de 14.770.033.664 parámetros. El modelo original de Alibaba fue entrenado específicamente para tareas de código y ajustado con instrucciones (Instruct). Sobre esa base, richardyoung aplicó un proceso de "heretic" (abliteración/decensurado) para eliminar los mecanismos de rechazo del modelo, y mradermacher generó las cuantizaciones GGUF con cuantización ponderada por imatrix (etiqueta "i1").

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La model card de mradermacher indica que las cuantizaciones son reproducibles ("reproducible") y que se ofrecen tanto versiones con imatrix (i1) como estáticas en un repositorio separado. El repositorio incluye un archivo imatrix (0,1 GB) para crear cuantizaciones propias.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Generación y asistencia de código, con especialización heredada de Qwen2.5-Coder (etiquetas "code", "codeqwen", "qwen-coder").
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language ("en").
- Capacidad especial: modelo "uncensored"/"abliterated", con los rechazos eliminados, pensado para investigación en seguridad y red-teaming.
- Compatible con endpoints (etiqueta "endpoints_compatible") y con la librería transformers.
- No se mencionan capacidades de visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo, al tener los rechazos eliminados, permite estudiar comportamientos del modelo ante prompts adversarios y evaluar la eficacia de las técnicas de abliteración, tal como indica el autor del modelo base en su solicitud de acceso.
- Evaluación de robustez de filtros de seguridad: se puede usar como referencia para comparar respuestas del modelo censurado frente al decensurado en tareas de moderación y análisis de contenido.
- Generación de código en entornos de desarrollo local: las cuantizaciones GGUF permiten ejecutar un modelo de código de 14B en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, para autocompletado y asistencia de código sin depender de la nube.
- Experimentación personal y docencia: la licencia Apache 2.0 y la disponibilidad de cuantizaciones desde 3,7 GB facilitan su uso en cursos y talleres sobre modelos de lenguaje y cuantización.
- Creación de cuantizaciones propias: el archivo imatrix incluido permite a desarrolladores generar sus propias cuantizaciones GGUF adaptadas a su hardware y caso de uso.
- Integración en pipelines de inferencia compatibles con GGUF: mediante endpoints compatibles (etiqueta "endpoints_compatible") y motores como llama.cpp, se puede desplegar en servicios de generación de código o chat técnico.
- Análisis de sesgos y comportamiento en inglés: al estar limitado al inglés, es adecuado para estudios comparativos de comportamiento lingüístico en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida. Las cuantizaciones i1-IQ1_S (3,7 GB) e i1-IQ1_M (4,0 GB) caben en GPUs de 6-8 GB; i1-IQ2_XXS a i1-IQ2_M (4,4-5,5 GB) en GPUs de 8 GB; i1-Q3_K_S a i1-Q3_K_L (6,8-8,0 GB) en GPUs de 8-12 GB; i1-IQ4_XS e i1-Q4_0 (8,2-8,6 GB) en GPUs de 12 GB; las cuantizaciones Q4_K_M, Q5_K y Q6_K, aunque no se listan con tamaño completo en el fragmento disponible, requieren aproximadamente 9-12 GB según el patrón habitual de GGUF para 14B.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 para despliegues de mayor throughput o cuantizaciones de mayor precisión.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ1/IQ2 en GPUs de 6-8 GB hasta Q4/Q5 en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base es compatible con transformers y endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF (este) | 14,77B | no disponible | no disponible | apache-2.0 | GGUF en HF (cuantizaciones i1) |
| Qwen2.5-Coder-14B-Instruct (original) | 14,77B | no disponible | no disponible en esta ficha | apache-2.0 | safetensors en HF |
| Qwen2.5-Coder-14B-Instruct-heretic (modelo base de richardyoung) | 14,77B | no disponible | no disponible | apache-2.0 | safetensors en HF, con acceso restringido (gated) |
| Qwen2.5-Coder-14B-Instruct-heretic-GGUF (cuantizaciones estaticas de mradermacher) | 14,77B | no disponible | no disponible | apache-2.0 | GGUF en HF |

La principal diferencia frente al original es la eliminación de rechazos (abliteración) y el formato GGUF con cuantizaciones i1 ponderadas por imatrix; frente al modelo base de richardyoung, este repositorio ofrece únicamente cuantizaciones GGUF y no requiere el acceso restringido del modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo decensurado, puede producir contenido que el modelo original rechazaría.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, existe riesgo de generar código o texto incorrecto.
- Limitaciones de contexto o idioma: el campo language indica únicamente inglés ("en"); no se dispone de la longitud de contexto.
- Restricciones de licencia: la licencia es Apache 2.0, pero el modelo base de richardyoung está sujeto a un acceso restringido (gated) con compromiso de uso lícito y no dañino; el autor solicita citar su trabajo en investigación o producción.
- Caveats para producción: el modelo está liberado para investigación en seguridad de IA y red-teaming; su uso en producción debe evaluarse con cautela por la eliminación de rechazos y la posible generación de contenido inapropiado. Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad, según las propias notas del autor ("very low quality", "for the desperate").
- El repositorio ocupa 171,0 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF
- Modelo base (richardyoung): https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF
- Licencia del modelo original Qwen2.5-Coder-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct/blob/main/LICENSE
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- CV del autor del modelo base: https://cv.deepneuro.ai
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
