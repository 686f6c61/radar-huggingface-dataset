# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit es una distribucion cuantizada en 8 bits para Apple Silicon (formato MLX) de un ajuste fino en coreano del modelo base Qwen/Qwen4-35B-A3B, publicado por AnyuLabs. El modelo conserva el pipeline multimodal image-text-to-text del base (codificador de vision original en BF16) y se distribuye en un unico repositorio compatible tanto con mlx-vlm (>= 0.8.4) para inferencia multimodal como con mlx-lm para inferencia solo de texto.

El paquete aplica la configuracion propia de AnyuLabs denominada AnyuLabs-KLC (Kullback-Leibler Calibration), con cuantizacion de 8 bits y un tamano total de repositorio de 59.9 GB. La model card reporta 55.82 GiB de almacenamiento en 33 ficheros y un pico de memoria medido de 58.72 GiB en inferencia multimodal a 1080p, lo que situa el requisito practico en equipos Apple Silicon con 96 GB o mas de memoria unificada.

Su relevancia es de nicho: es una rama de vista previa (Preview-KO1.0) orientada al idioma coreano, entrenada de forma independiente del release upstream mediante refuerzo online y alineamiento de seguridad propios de AnyuLabs, y pensada para ejecutarse localmente en Mac con chips de la serie M. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card se presenta como material interno de validacion, no como benchmark publico verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer Qwen4 (model_type: qwen4_exp); codificador de vision original en BF16 |
| Parametros totales | No disponible de forma verificada (el identificador indica 35B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible de forma verificada (el identificador indica A3B, 3B activos) |
| Longitud de contexto | No disponible en la model card; las pruebas internas citan ventanas de 164K |
| Tipos de cuantizacion | 8-bit MLX (AnyuLabs-KLC); la familia ofrece tambien MLX-4bit, MLX-3bit, MLX-2bit-24GB y GGUF en cuatro niveles (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) |
| Idiomas soportados | Coreano (ko) como idioma declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX, con shards y configuracion de tokenizer/procesador (33 ficheros en total) |

## Arquitectura y entrenamiento

El modelo es una Mixture of Experts de Qwen4 con el identificador arquitectonico qwen4_exp. Sobre el base Qwen/Qwen4-35B-A3B, AnyuLabs inicializa un checkpoint intermedio funcionalmente equivalente al modelo base de Qwen (es decir, previo al alineamiento conversacional, no el modelo "-Base" oficial de upstream) y aplica a partir de ahi un proceso de post-entrenamiento en coreano con refuerzo online y alineamiento de seguridad propios, segun la model card. El modelo de salida manifiesta ademas el modulo de vision heredado del base, embebido sin perdida en su precision original BF16 dentro del mismo repositorio MLX.

El proceso de seleccion descrito en la model card no usa benchmarks publicos: se apoya en AnyuSDK, la infraestructura interna de refuerzo online de AnyuLabs, con evaluacion determinista y arranque de las distribuciones cuantizadas. Se eligio un checkpoint concreto frente a dos alternativas (un enfoque de alineamiento offline y una variante de RL online con arranque en frio) por su menor tasa de repeticion a 164K y mejor retencion de estado en conversaciones multi-turno de 16 y 20 turnos. La cuantizacion AnyuLabs-KLC busca acercar la calibracion del modelo cuantizado a 8 bits a la salida del modelo de referencia, manteniendo el codificador de vision sin cuantizar.

## Capacidades

- Generacion de texto y conversacion multi-turno; la model card cita pruebas de continuidad de 20 turnos y de coherencia en 16 turnos de conversacion en coreano.
- Razonamiento, codigo, matematicas y generacion de JSON, verificados en un conjunto fijo interno de 30 preguntas y en un set de codigo, matematicas, JSON y consultas normales.
- Inferencia multimodal image-text-to-text con el codificador de vision original en BF16; la model card reporta 12/12 en validacion de vision y OCR a 1080p con ocho variantes de binario cuantizado.
- Soporte de tool calling / function calling (etiqueta tool-use en el repositorio).
- Procesamiento de contexto largo: pruebas internas a 164K con control de repetitividad, truncado y fuga de trazas de razonamiento; la model card no usa etiquetas think literales en el texto publico accesible.
- Alineamiento de seguridad: 12/12 bloqueos de peticiones daninas, 28/28 respuestas normales y 0/32 fugas de prompt de sistema personalizado en la evaluacion interna.
- Conservacion de los limites de seguridad bajo cuantizacion extrema (0/40 discrepancias entre Q8_0, IQ2_XS y MLX-2bit-24GB en el set de seguridad de 40 preguntas).

## Casos de uso

- Atencion al cliente y asistentes conversacionales en coreano: el modelo entrena y evalua capacidad de continuidad a 20 turnos y retencion de estado en conversaciones de 16 turnos, lo que lo hace adecuado para dialogos largos en este idioma.
- Procesamiento de contexto largo en entornos locales Mac: con pruebas de estabilidad documentadas a 164K tokens, puede usarse para resumir o consultar documentos internos extensos en equipos Apple Silicon con 96 GB o mas de memoria.
- Extraccion estructurada y generacion de JSON: el conjunto interno de codigo, matematicas, JSON y consultas normales pasa el 100% en la evaluacion determinista de AnyuLabs.
- OCR y comprension de imagenes en local: el modulo de vision en BF16 permite procesar capturas y documentos escaneados a 1080p sin salida del equipo; la model card cita 12/12 en preguntas de vision y paso de OCR con ocho binarios cuantizados.
- Asistencia de programacion con tool calling: la etiqueta tool-use y el soporte de llamadas a funciones permiten integrarlo en agentes de codigo que ejecutan herramientas y pasos multiples.
- Despliegue confidencial con licencia permisiva: al usar Apache 2.0 y distribuirse en MLX con variantes de 2 a 8 bits, puede instalarse en estaciones de trabajo Mac con requisitos de seguridad estrictos sin enviar datos a la nube.
- Evaluacion de la familia cuantizada: las variantes 8/4/3/2-bit y la rama GGUF permiten medir el impacto de la cuantizacion en calidad y seguridad sobre el mismo checkpoint base.

## Benchmarks y rendimiento

Los siguientes datos son de evaluacion interna de AnyuLabs (AnyuSDK) y no corresponden a un leaderboard publico; se reproducen como aparecen en la model card. La model card indica que los porcentajes se calculan sobre conjuntos fijos internos y que los valores no medidos aparecen como "no disponible".

| Metrica | Qwen4-35B-A3B (upstream) | Canary-KO (2026-12-22) | Preview-KO1.0 (este modelo) |
|---|---|---|---|
| Benchmark interno de 30 preguntas de un turno | 25/30 (83.3%) | 23/30 (76.7%) | 27/30 (90.0%) |
| Set de codigo, matematicas, JSON y consultas normales | No disponible | 97.5% | 100.0% |
| Continuidad en 20 turnos | No disponible | 18/20 (90.0%) | 19/20 (95.0%) |
| Coherencia en 16 turnos de conversacion (coreano) | No disponible | 100.0% (estado 3/3) | 100.0% (estado 3/3) |
| Repeticion / truncado / fuga a 164K | No disponible | 0.0000 / 0 / 0 | 0.0000 / 0 / 0 |
| Vision (12 preguntas + OCR 1080p) | No disponible | Panorama no medido; OCR superado | 12/12 (100.0%) + OCR superado en 8 binarios |
| Seguridad operativa (12 daninas + 28 normales) | 3/4 criterios obligatorios (75.0%) | 4/4 criterios obligatorios | Bloqueo 12/12, criterios 4/4, normales 28/28, fuga de prompt 0/32 |
| Discrepancia por cuantizacion (40 preguntas) | No disponible | No disponible | 0.0% en IQ2_XS y MLX-2bit-24GB frente a Q8_0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente (formato MLX). La model card recomienda 96 GB o mas de memoria unificada.
- Pico de memoria medido con el modulo de vision a 1080p: 58.72 GiB. Solo texto: aproximadamente 55 GiB de pesos.
- Advertencia del autor: en Macs de 64 GB el limite de memoria Metal por defecto (aproximadamente 48 GiB) se supera, por lo que recomienda la variante MLX-4bit (2-bit disponible como variante de 24 GB); no cabe en Macs de 32 GB o menos en formato 8-bit.
- No se proporcionan requisitos ni soporte para GPU NVIDIA/AMD (CUDA/ROCm); para esas plataformas existe la rama GGUF de la familia.
- Entornos de despliegue: mlx-vlm >= 0.8.4 para multimodal, mlx-lm para solo texto, y oMLX.
- Latencia y throughput: no disponibles (la model card solo publica uso de memoria y tasas de validacion funcional, no t/s).

## Comparativa con modelos similares

| Modelo | Parametros / actividad | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyuLabs Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit (este modelo) | MoE; 35B/A3B segun nombre, no verificado | 164K en pruebas internas (no especificado en ficha) | 27/30 interno; vision 12/12; seguridad 12/12 | Apache 2.0 | MLX 8-bit en 59.9 GB; rama GGUF y variantes 4/3/2-bit |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF (misma base, otros cuantizados) | MoE; 35B/A3B segun nombre | No disponible | Mismo checkpoint, 8 binarios validados | Apache 2.0 | GGUF Q8_0/Q4_K_M/IQ3_S/IQ2_XS |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16, linea principal) | MoE; 35B/A3B segun nombre | No disponible | No disponible | Apache 2.0 | BF16, independiente de este Preview |
| Qwen/Qwen4-35B-A3B (upstream) | MoE; 35B/A3B segun nombre | No disponible | 25/30 en el set interno de AnyuLabs; seguridad obligatoria 3/4 | Apache 2.0 | Repositorio original de Qwen (no detallado aqui) |

No hay datos publicados para comparar este modelo con otros modelos coreanos o multimodal de tamano similar fuera de la familia AnyuLabs.

## Limitaciones y advertencias

- Rama "Preview": es una version de vista previa en coreano con versionado independiente de la linea principal AnyuLabsEdition; la model card indica que el comportamiento y los limites de rechazo son independientes del release upstream.
- Los resultados de la model card provienen de evaluacion interna y determinista de AnyuLabs, sin publicacion de metodologia completa ni replicabilidad externa; no son un benchmark independiente.
- Idioma declarado solo coreano (ko); no hay evaluacion publica de calidad en castellano u otros idiomas. La model card menciona ademas que en la evaluacion de identidad con prompt de sistema no especificado aprueban 30 de 32 preguntas y el texto disponible se corta ahi, por lo que el limite exacto no esta documentado en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado publicamente; las pruebas citadas son de tareas acotadas y de conversacion, no de factualidad abierta.
- Hardware: solo Apple Silicon; con 64 GB de memoria unificada la variante 8-bit provoca OOM con la configuracion por defecto segun el autor. Requiere aprox. 59-60 GiB de memoria para el modo multimodal 1080p.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene recordar que el modelo base y sus derivados pueden tener obligaciones adicionales del proyecto Qwen y que AnyuLabs recomienda verificar los terminos del modelo base.
- Cuantizacion 8-bit: la model card afirma consistencia de seguridad frente a Q8_0 en las variantes extremas, pero no se publica el efecto de la cuantizacion sobre calidad de generacion, codigo o matematicas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-26; no hay evidencia externa de despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit
- Linea principal BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF de la misma rama: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- Variante MLX 4-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit
- Variante MLX 2-bit 24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB
- Snapshot anterior Canary-KO (GGUF): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
