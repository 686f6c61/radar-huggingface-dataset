# mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF` es una cuantizacion GGUF del modelo `master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated`, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos. Se trata de una variante derivada de la familia Qwen, orientada a generacion de codigo, con el sufijo "Uncensored-Abliterated" que indica que se ha aplicado una tecnica de "abliteration" para eliminar total o parcialmente los mecanismos de rechazo y alineacion del modelo original.

El nombre sugiere una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token (patron A3B, habitual en la familia Qwen3-MoE), aunque el dato real de parametros reportado por Hugging Face en safetensors es de 56.376.690.560, cifra que no coincide con la nomenclatura del nombre. El repositorio ocupa 89,3 GB e incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K), generadas con imatrix/weighted quants.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de cuantizacion de un modelo derivado, sin model card tecnica propia, sin licencia declarada y sin benchmarks publicados. Resulta util para quienes ya conozcan el modelo base y quieran desplegarlo en local con llama.cpp u Ollama, pero no constituye una referencia fiable para evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, patron A3B; sin confirmacion en la model card) |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors segun Hugging Face |
| Tamano del repositorio | 89,3 GB |
| Metodo de cuantizacion | weighted/imatrix quants (convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la model card del repositorio. El nombre del modelo base (`Qwen4-35B-A3B-Coder-Uncensored-Abliterated`) sugiere una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, siguiendo el esquema de las variantes MoE de la familia Qwen. El calificador "Coder" indica un ajuste orientado a codigo, y "Uncensored-Abliterated" indica la aplicacion de tecnicas de abliteration para reducir los comportamientos de rechazo del modelo alineado original.

El repositorio en si no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. La model card unicamente describe el proceso de cuantizacion: cuantizaciones ponderadas con imatrix, generadas a partir del modelo base `master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated` mediante una version 2 del pipeline de conversion (convert_type: hf). No se detalla ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y codigo: el sufijo "Coder" indica especializacion en tareas de programacion, aunque no hay evaluacion publicada que lo confirme.
- Conversacion multi-turno: el tag `conversational` aparece en los metadatos del repositorio.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Comportamiento sin censura: la abliteration elimina o reduce los rechazos del modelo alineado, lo que cambia el perfil de respuestas en temas sensibles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y modo thinking: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue local de un modelo de codigo: las cuantizaciones GGUF (desde IQ1_S hasta Q6_K) permiten ejecutar el modelo en estaciones de trabajo con llama.cpp, eligiendo el nivel de cuantizacion segun la VRAM disponible.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, el modelo evita enviar codigo propietario a APIs externas, algo relevante en entornos regulados.
- Experimentacion con modelos sin alineacion: util para investigadores que estudian el efecto de la abliteration en la calidad y el comportamiento del modelo.
- Integracion en pipelines de CI/CD: mediante llama.cpp server u Ollama se puede exponer el modelo como endpoint compatible con OpenAI y usarlo para revision de codigo automatizada.
- Prototipado rapido en portatiles con GPU consumer: las variantes de baja cuantizacion (IQ2, Q2_K, Q3) reducen el peso del modelo lo suficiente para pruebas en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en la calidad de generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra suite, y no se han encontrado datos del modelo base en la busqueda web realizada.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Con 56.376 millones de parametros reales, una cuantizacion Q4_K_M requeriria aproximadamente 32-35 GB de VRAM o memoria unificada; Q6_K superaria los 45 GB; las variantes IQ2/IQ1 podrian situarse en torno a 16-20 GB, con perdida notable de calidad.
- GPU recomendadas: para las cuantizaciones medias y altas, A100 80 GB, H100 80 GB o configuraciones multi-GPU. Para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian ser suficientes en el limite.
- GPU consumer: solo las cuantizaciones IQ2/IQ1 y Q2_K son viables en GPUs de 16-24 GB; las cuantizaciones Q4 o superiores no caben en una unica GPU consumer.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere soporte en infraestructura tipo TGI o endpoints de Hugging Face, aunque no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF (este) | 56,4B reales (nombre: 35B-A3B) | no disponible | no disponible | GGUF | Cuantizacion de un derivado abliterated |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B-A3B (segun nombre) | no disponible | no disponible | GGUF | Cuantizacion de otro modelo abliterated de la familia Qwen |
| Modelo base master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated | 35B-A3B (segun nombre) | no disponible | no disponible | safetensors | Origen de esta cuantizacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide determinar si el uso comercial esta permitido. Verificar la licencia del modelo original de Qwen antes de cualquier uso en produccion.
- Modelo derivado sin documentacion tecnica: la model card solo describe el proceso de cuantizacion, sin datos de arquitectura, entrenamiento o evaluacion.
- Abliteration: la eliminacion de mecanismos de rechazo puede degradar la coherencia del modelo en temas sensibles y aumentar la probabilidad de respuestas inapropiadas o incorrectas. No es adecuado para aplicaciones orientadas al usuario final sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; sin benchmarks no hay evidencia sobre la fiabilidad factual del modelo.
- Inconsistencia en el numero de parametros: el nombre indica 35B-A3B pero safetensors reporta 56,4B, lo que sugiere que el nombre puede no reflejar la arquitectura real o que el modelo base fue modificado.
- Idiomas: no se declara el conjunto de idiomas soportados; el rendimiento fuera del ingles y el chino (idiomas habituales de la familia Qwen) es incierto.
- Contexto: sin dato publicado, no se puede planificar su uso en tareas de contexto largo.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de cuantizacion previa del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
