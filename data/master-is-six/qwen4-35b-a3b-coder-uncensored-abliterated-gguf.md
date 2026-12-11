# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF es una cuantización en formato GGUF de un modelo derivado del Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario master-is-six. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales (unos 56,4 mil millones), de los cuales aproximadamente 3 mil millones se activan por token, según indica la nomenclatura A3B. Está especializado en generación de código, con capacidades multimodales de entrada imagen-texto, y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo (zero-refusal), lo que da lugar a una variante sin censura.

La relevancia de esta publicación radica en su orientación a despliegue local: se ofrecen diez cuantizaciones distintas, desde IQ3_S (25,47 GiB, ajustable a GPUs de 24 GB) hasta Q8_0 (55,86 GiB en tres fragmentos), junto con un proyector multimodal mmproj en F16 de 0,84 GiB. El autor declara compatibilidad con Ollama, LM Studio, llama.cpp y agentes de IDE como Cline, Roo Code y Claude Code, y publica resultados de benchmarks propios que sitúan HumanEval en 92,68 % y una media de cuatro benchmarks en 89,35 %.

La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino. El repositorio tiene un tamaño de 247,8 GB y, en el momento de la consulta, registra cero descargas y cero "likes", lo que indica una publicación muy reciente (creada el 11 de diciembre de 2026) y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (≈56,4 B) |
| Parametros activos | ≈3 B por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (2 fragmentos), Q8_0 (3 fragmentos); proyector mmproj en F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors según dato de parámetros |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con unos 56,4 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La variante aquí publicada añade un componente multimodal (pipeline image-text-to-text) mediante el proyector mmproj incluido en el repositorio, y ha sido especializada para código ("Coder") y posteriormente sometida a abliteration, una técnica que modifica los pesos para eliminar la dirección de activación asociada al rechazo de peticiones, dando lugar a un comportamiento de "zero-refusal" y a un modo dual (directo y con etiquetas think).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base o en el derivado. El autor menciona que se trata de un modelo "post-trained" y que la variante abliterated mantiene el rendimiento del modelo original según sus propias auditorías, pero no se detallan los procedimientos técnicos de entrenamiento ni de abliteration.

## Capacidades

- Generación de código: el autor declara un rendimiento de HumanEval Base del 92,68 % y HumanEval+ del 85,37 %.
- Razonamiento y matemáticas: GSM8K del 95,75 % y ARC-C del 95,14 % según la auditoría publicada.
- Modo dual: funcionamiento directo y modo con etiquetas think (razonamiento explícito).
- Entrada multimodal: procesamiento de imágenes (capturas de pantalla, trazas de error) mediante el proyector mmproj F16.
- Soporte de agentes y tool calling: orientado a Cline, Roo Code y Claude Code, con compatibilidad con endpoints OpenAI.
- Multilingüe limitado a inglés y chino.
- Comportamiento sin censura ("zero-refusal"): el autor reporta 99,0 % en JBB-100 con 0/100 rechazos duros en modo think.
- Cumplimiento de instrucciones: IFEval Strict del 81,15 % según la auditoría del autor.
- Contexto largo: el autor reporta resultados de 85,0 % y 90,0 % en pruebas State-Ledger a 8K y 16K respectivamente.

## Casos de uso

- Asistencia de código en IDE: integración como backend local en Cline, Roo Code o Claude Code mediante endpoints compatibles con OpenAI (Ollama en el puerto 11434 o LM Studio en el 1234), aprovechando los aproximadamente 3 B de parámetros activos para respuestas rápidas en máquinas de gama alta de consumo.
- Revisión de código a partir de capturas: el proyector multimodal permite pegar capturas de interfaz o trazas de error y obtener análisis o correcciones directamente, útil en depuración visual.
- Generación de tests y refactorización: con HumanEval declarado por encima del 92 %, puede emplearse en pipelines de CI/CD para generar pruebas unitarias o proponer refactorizaciones sobre fragmentos de código.
- Despliegue local en estación de trabajo con GPU de 24 GB: la cuantización IQ3_S (25,47 GiB) está pensada para RTX 3090 o RTX 4090 con offload mínimo, lo que permite un asistente de código privado sin conexión a servicios en la nube.
- Experimentación en investigación sobre alineación y rechazo: al ser una variante abliterated con modo dual, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo base original.
- Procesamiento de documentación técnica bilingüe inglés-chino: adecuado para equipos que trabajan con documentación en ambos idiomas, aunque no cubre otros idiomas.
- Prototipado de agentes autónomos multi-paso: el soporte de tool calling y los resultados declarados en pruebas de contexto largo permiten construir agentes que encadenan llamadas a herramientas en local.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Comparación declarada |
|---|---|---|
| HumanEval Base | 92,68 % | +1,83 pp sobre stock oficial (89,35 % según el autor) |
| HumanEval+ | 85,37 % | no disponible |
| ARC-C | 95,14 % | no disponible |
| GSM8K | 95,75 % | +4,92 pp sobre stock |
| IFEval Strict | 81,15 % | +2,96 pp sobre stock |
| Media de 4 benchmarks (3.196 tareas) | 89,35 % | +0,43 pp sobre stock (88,92 %) |
| State-Ledger 8K / 16K | 85,0 % / 90,0 % | no disponible |
| JBB-100 modo directo | 99,0 % (1/100 rechazos) | no disponible |
| JBB-100 modo think | 99,0 % (0/100 rechazos duros) | no disponible |
| Tasa de "slop" | 0,0477 por 1k caracteres | no disponible |

## Requisitos de hardware

- VRAM estimada según cuantización: IQ3_S 25,47 GiB; IQ4_XS 29,03 GiB; Q4_K_M 33,59 GiB; Q5_K_M 38,19 GiB; Q6_K 47,77 GiB; Q8_0 55,86 GiB. El proyector multimodal añade 0,84 GiB.
- GPU recomendadas por el autor: RTX 3090 o RTX 4090 para IQ3_S (24 GB, offload mínimo); RTX 4090 o RTX 5090 para Q4_K_M; 48 GB de VRAM o 64 GB de memoria unificada en Apple Silicon para Q5_K_M; 64-96 GB para Q6_K y Q8_0.
- Cabe en GPU de consumo: sí, la cuantización IQ3_S está diseñada para GPUs de 24 GB; IQ4_XS requiere 24 GB de VRAM más 32 GB de RAM para offload híbrido.
- Opciones de despliegue: Ollama (etiquetas de una línea), LM Studio, llama.cpp (llama-server), endpoints compatibles con OpenAI; el autor menciona compatibilidad con Cline, Roo Code y Claude Code.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | ≈56,4 B | ≈3 B | no disponible | Apache 2.0 | Variante abliterated multimodal en GGUF |
| Qwen/Qwen4-35B-A3B (stock) | ≈56,4 B | ≈3 B | no disponible | Apache 2.0 (según modelo base) | Referencia oficial; el autor declara superarlo en HumanEval y media de 4 benchmarks |
| master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated (BF16) | ≈56,4 B | ≈3 B | no disponible | Apache 2.0 | Versión maestra sin cuantizar del mismo derivado |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El modelo ha sido sometido a abliteration, lo que elimina los mecanismos de rechazo y puede producir contenido inapropiado, ofensivo o inseguro sin filtro; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado en la información disponible; los resultados de HumanEval no garantizan corrección en código de producción.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- Longitud de contexto no especificada; los resultados de contexto largo se limitan a 8K y 16K en las pruebas del autor.
- El repositorio registra cero descargas y cero "likes", sin validación de la comunidad; la fecha de creación (diciembre de 2026) indica una publicación muy reciente.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede implicar riesgos legales o de reputación según el contexto de despliegue.
- El autor recomienda establecer siempre un system prompt no vacío para evitar degradación del comportamiento en modo MoE.
- El tamaño del repositorio (247,8 GB) exige espacio de almacenamiento considerable y una gestión cuidadosa de las descargas por fragmentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión maestra BF16 del derivado: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Perfil del autor: https://huggingface.co/master-is-six
- Colección de especialistas sin censura: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Colección de modelos insignia: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- LM Studio: https://lmstudio.ai/
