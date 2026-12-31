# brainworkup/medgemma-2-E4B-it-UNCENSORED-heretic-oQ8e

## Resumen

MedGemma 2 E4B-it-UNCENSORED-heretic-oQ8e es una cuantizacion mixta del modelo MedGemma 2 en su variante instruct de 4B (denominada E4B por su origen eficiente), adaptada por el usuario brainworkup y publicada en Hugging Face el 30 de diciembre de 2026. El checkpoint emplea el formato oQ (mixed-precision quantization) generado con oMLX v0.8.10.dev2, una herramienta de cuantizacion para el stack MLX de Apple Silicon, y combina pesos en 8 bits con grupos de 64 y un pequeño subconjunto en BF16 para alcanzar una media efectiva de 8,946 bits por peso.

El modelo esta orientado a tareas medicas multimodales: la model card desglosa el almacenamiento en un modelo de lenguaje de 7,469B parametros logicos, un codificador de vision de 0,167B y un codificador de audio de 0,305B. Los sufijos del nombre ("UNCENSORED", "heretic") indican que el autor ha aplicado un proceso de fine-tuning o ajuste de pesos orientado a reducir los rechazos del modelo base en dominios sensibles, lo que resulta relevante para investigacion clinica, aunque introduce riesgos regulatorios y eticos notables en entornos de produccion sanitaria.

Su interes practico radica en que permite ejecutar inferencia multimodal medica de un modelo de 4B parametros activos en hosts con MLX y memoria unificada, con un checkpoint de 8,271 GiB que cabe en equipos Apple de gama alta con 16-24 GB de RAM unificada. La publicacion no incluye pipeline, licencia ni idiomas declarados, y tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de lenguaje, vision y audio); familia Gemma 4 segun la etiqueta del repositorio; detalles internos no disponibles |
| Parámetros totales | 7,941B lógicos (7,469B lenguaje + 0,167B vision + 0,305B audio); no disponible la cifra de parametros activos |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: 94,047% pesos en affine 8-bit con grupo 64 (8,50 bits/peso) y 5,953% en BF16 (16,00 bits/peso); media efectiva 8,946 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tamano del repositorio 8,9 GB |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente la cuantizacion, no la arquitectura interna. El nombre del modelo y las etiquetas `gemma4` y `mlx` apuntan a un modelo de la familia Gemma 4 con codificadores de vision y audio integrados, del que se conserva el checkpoint de lenguaje, el codificador de vision y el codificador de audio en un unico paquete MLX compatible con Apple Silicon.

No se detalla en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base aplico RLHF, DPO u otra etapa de alineacion. El unico proceso documentado es la cuantizacion mixta mediante oQ (oMLX v0.8.10.dev2), que mantiene en BF16 el 5,953% de los pesos logicos (0,473B, 0,881 GiB) y comprime el resto en 8 bits con grupos de 64. La model card no documenta el metodo concreto de "heretic" o elimininacion de rechazos aplicado antes de la cuantizacion.

## Capacidades

- Generacion de texto en dominio medico y biomedico, segun el origen MedGemma del checkpoint.
- Procesamiento de imagenes gracias al codificador de vision de 0,167B parametros incluido en el checkpoint.
- Procesamiento de audio gracias al codificador de 0,305B parametros incluido en el checkpoint (procesamiento de audio; las capacidades exactas de transcripcion o comprension no estan detalladas).
- Conversacion multiturno en estilo instruct (`-it`) aunque los detalles de plantilla no se incluyen en la informacion.
- Comportamiento con menor tasa de rechazo que el modelo base por el ajuste declarado en el nombre; no se cuantifica el efecto.
- Capacidades de tool calling, razonamiento multi-paso, agentes y modo de pensamiento: no disponibles en la informacion proporcionada.
- Idiomas multilingues: no disponibles.

## Casos de uso

- Prototipado de asistentes medicos en Apple Silicon: el checkpoint en formato MLX permite ejecutar inferencia local de un modelo multimodal de 4B parametros con 8,271 GiB de almacenamiento de pesos, util para desarrolladores que necesitan evaluar respuestas medicas antes de llevar un modelo a GPU de datacenter.
- Analisis de imagenes clinicas en investigacion: el codificador de vision incluido (0,167B) permite pasar radiografias o imagenes dermatologicas al modelo y obtener descripciones textuales en un flujo local, sin exportar datos de pacientes a la nube.
- Procesamiento de notas de voz o informes dictados: el codificador de audio permite ingestas habladas en un unico modelo, evitando orquestar dos servicios de inferencia.
- Investigacion sobre sesgos y rechazos en IA medica: la variante "UNCENSORED-heretic" puede usarse como objeto de estudio en comparacion con el MedGemma base para medir el impacto de la desactivacion de rechazos en respuestas de riesgo clinico.
- Generacion de documentacion sintetica para datasets medicos anonimizados: uso en pipelines de aumento de datos o generacion de resumenes con control local, sujeto a revision humana.
- Educacion y formacion: simulacros de consulta clinica o explicaciones divulgativas generadas localmente en portatiles Mac con memoria unificada de 16-24 GB, evitando costes de API.
- Triage de contenido textual y multimodal: clasificacion preliminar de documentos e imagenes (informes, capturas) con un modelo de un solo archivo y etiquetas en espanol o ingles (no se confirman idiomas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: los pesos en disco suman 8,271 GiB (8,881 GB); con la sobrecarga de MLX, buffer KV y activaciones, se requiere aproximadamente entre 10 y 12 GB de memoria unificada como minimo, variando con la longitud de contexto elegida.
- GPU recomendadas: Apple M-series con memoria unificada; el formato `mlx` esta disenado para Apple Silicon y no carga directamente en GPUs NVIDIA sin conversion previa. No se disponen recomendaciones de A100/H100/RTX 4090 para este checkpoint concreto en la informacion proporcionada.
- Compatibilidad con GPU de consumo: cabe en Mac Studio o MacBook Pro con 16 GB o mas de memoria unificada; en GPUs NVIDIA de consumo (RTX 4090 24 GB class) no esta documentado el procedimiento de conversion.
- Opciones de despliegue: `mlx-lm` y oMLX (oMLX v0.8.10.dev2 es la herramienta que genero el checkpoint); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto, aunque requeririan conversion al no ser formatos GGUF ni safetensors estandar Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| brainworkup/medgemma-2-E4B-it-UNCENSORED-heretic-oQ8e | 7,941B logicos (~8,946 bits/peso) | no disponible | MLX safetensors oQ | no disponible | benchmarks no disponibles |
| MedGemma 2 E4B-it (base, sin cuantizar) | approx. 4B activos (no confirmado) | no disponible | safetensors HF | Gemma terms (no confirmado en informacion) | no disponible |
| Gemma 4 E4B-it (base) | no disponible | no disponible | safetensors HF | Gemma terms (no confirmado) | no disponible |

No hay datos suficientes en la informacion proporcionada para construir una comparativa con cifras; las filas marcadas "no disponible" o "no confirmado" reflejan la ausencia de datos verificables en la ficha.

## Limitaciones y advertencias

- El sufijo "UNCENSORED-heretic" indica que se ha reducido o eliminado el filtrado de seguridad del modelo base; esto aumenta el riesgo de respuestas daninas en contextos medicos y no debe usarse para atender pacientes reales sin supervision humana.
- Riesgo de alucinacion: no hay benchmarks publicados en la informacion disponible que verifiquen exactitud clinica tras la cuantizacion ni tras el ajuste "heretic".
- Cuantizacion: el 94% de los pesos esta en 8 bits con grupos de 64; no se documenta la perdida de calidad frente al checkpoint original.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial permitido; conviene consultar la licencia del MedGemma y Gemma base antes de cualquier despliegue.
- Idiomas y contexto: no disponibles; no puede garantizarse soporte de espanol ni de ventanas largas.
- Licencia y responsabilidad regulatoria: modelos medicos pueden estar sujetos a normativa sanitaria (MDR/IVDR en la UE); este artefacto no cuenta con marcado ni conformidad documentada.
- Reproducibilidad: con 0 descargas y 0 likes y sin pipeline ni licencia declarados, el artefacto no tiene trazabilidad suficiente para produccion.
- Formato MLX: no es compatible de forma nativa con vLLM, TGI ni llama.cpp sin conversion; el coste de portabilidad es relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brainworkup/medgemma-2-E4B-it-UNCENSORED-heretic-oQ8e
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
- Modelo base MedGemma 2 E4B-it: no disponible
- Paper tecnico: no disponible
- Blog o demo: no disponible
