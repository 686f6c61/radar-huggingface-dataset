# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen

WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all es un espejo de preservación publicado por LOPATA-AI-Hub de una conversión de WaveCut del modelo Qwen4-35B-A3B (creado originalmente por el equipo Qwen) al formato NInfer v3. El modelo de origen es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, cuantizado en UD-IQ4_XS (esquema de cuantización de Unsloth) y convertido posteriormente a un único archivo binario `.ninfer`.

El propósito declarado de este repositorio es servir como copia de respaldo para el proyecto de escritura de guiones «Песня → клип» dentro de la aplicación LOPATA, y como material de referencia en un estudio sobre el orden de referencias y similitud de personajes con MiniMax H3. No es un modelo nuevo ni un fine-tune: es un espejo byte a byte de la conversión de WaveCut, con la model card reescrita y el binario, el informe de conversión, la licencia y el aviso de atribución sin cambios.

Su relevancia es acotada: interesa a desarrolladores que trabajen con el ecosistema NInfer (motor de inferencia con soporte en Windows) o que necesiten reproducir exactamente los pesos usados en el estudio de LOPATA. Para uso general, la referencia canónica es el repositorio original de WaveCut.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (detalle interno no disponible) |
| Parámetros totales | 35B (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | 3B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | UD-IQ4_XS (cuantización de Unsloth, según el nombre); formato final NInfer v3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), archivo único de 21.638.727.424 bytes |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de lo que indica el nombre del modelo: un transformer MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token. No se proporcionan detalles sobre número de capas, dimensión del modelo, número de expertos, mecanismo de enrutamiento ni atención (estándar, lineal o híbrida).

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas. Lo único documentado es la cadena de transformaciones: el equipo Qwen creó el modelo original, Unsloth produjo la cuantización GGUF UD-IQ4_XS, WaveCut la convirtió a NInfer v3 y LOPATA-AI-Hub replicó esa conversión como espejo. Se menciona además una tabla de n-gramas IQ4_NL emparejada en un repositorio hermano (`WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all`), lo que sugiere el uso de decodificación especulativa basada en n-gramas en el motor NInfer, aunque la model card no lo confirma explícitamente.

## Capacidades

- Generación de texto en el dominio de escritura de guiones y análisis de referencias visuales, según el uso declarado en el proyecto LOPATA.
- Análisis de imágenes para preanálisis de referencias, según el estudio relacionado (el conjunto WaveCut se usó para análisis de referencias; las pruebas del codificador v5 usaron pesos W4A8 separados).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Escritura de guiones para vídeos musicales: el modelo se emplea en el modo «сценарист» de la aplicación LOPATA para transformar una canción en un guion de clip; LOPATA verifica el conjunto de archivos y descarga los que falten automáticamente.
- Análisis previo de imágenes de referencia: en el estudio MiniMax H3 × Qwen4, este conjunto WaveCut se usó para el preanálisis de referencias antes de generar con MiniMax H3.
- Reproducción de experimentos: al ser un espejo byte a byte con SHA-256 documentado (`27d44f12ff04f6609391fed9882408aea60644f7623cf0198d451cba17420e48`), permite verificar que los resultados de un estudio se obtuvieron con exactamente estos pesos.
- Despliegue local en Windows con NInfer: el binario `ninfer-all` para Windows está publicado en GitHub (release 2026-12-19.9), lo que permite ejecutar el modelo sin infraestructura cloud.
- Inferencia con decodificación especulativa por n-gramas: el repositorio hermano con la tabla IQ4_NL sugiere que el par modelo + tabla está pensado para acelerar la generación en NInfer.
- Archivado y preservación de artefactos: útil para equipos que necesiten mantener una copia estable de una conversión concreta ante posibles cambios o retiradas del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 21,6 GB (21.638.727.424 bytes), por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime; no se especifica el margen exacto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; 21,6 GB de pesos superan la VRAM de la mayoría de tarjetas de consumo actuales, aunque no hay datos oficiales al respecto.
- Opciones de despliegue: NInfer v3 (motor principal, con binario para Windows en el release `2026-12-19.9` de `iamwavecut/ninfer-all`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all (este) | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | `.ninfer` | Espejo en LOPATA-AI-Hub |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | `.ninfer` | Repositorio original de WaveCut |
| WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all | No aplica (tabla de n-gramas) | No aplica | No disponible | Tabla IQ4_NL | Repositorio hermano en LOPATA-AI-Hub |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: cualquier mejora o corrección debe buscarse en el repositorio original de WaveCut o en el modelo base de Qwen.
- La model card está parcialmente en ruso y no documenta arquitectura interna, contexto, idiomas ni benchmarks; la evaluación técnica queda limitada a lo que indica el nombre del archivo.
- El formato `.ninfer` es específico de NInfer v3; no es directamente compatible con llama.cpp, vLLM, Ollama ni TGI sin conversión.
- El uso declarado está orientado a un caso concreto (escritura de guiones en LOPATA) y a un estudio de referencias; no hay evidencia publicada de su comportamiento en otras tareas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el repositorio incluye un archivo NOTICE con créditos upstream que debe mantenerse.
- El tamaño del repositorio (21,6 GB) y la ausencia de cuantizaciones alternativas en este espejo limitan su despliegue en entornos con poca memoria.
- La fecha de creación del repositorio (diciembre de 2026) y la referencia a un modelo «Qwen4» no permiten verificar la procedencia del modelo base con la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Repositorio original de WaveCut (revisión 8b9b81171545662df45815b77aed3d28c6fd16ab): https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all/tree/8b9b81171545662df45815b77aed3d28c6fd16ab
- Tabla de n-gramas IQ4_NL emparejada: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all para Windows (release 2026-12-19.9): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9
- Proyecto LOPATA: https://github.com/PiTrolKun/LOPATA
- Estudio MiniMax H3 × Qwen4 (ruso): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.ru.md
- Estudio MiniMax H3 × Qwen4 (inglés): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.en.md
- Dataset del estudio y herramientas de verificación: https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study
