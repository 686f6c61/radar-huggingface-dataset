# JayShen0507/ZhiWei-TCM-27B-GGUF

## Resumen

ZhiWei-TCM-27B-GGUF (知微 · 中医临证大模型 v3.1) es la version cuantizada en formato GGUF del modelo ZhiWei-TCM-27B, un ajuste fino de Qwen/Qwen3.5-27B desarrollado por el autor independiente JayShen0507 y orientado a razonamiento clinico en medicina tradicional china (TCM). El modelo parte de una arquitectura nativa vision-lenguaje de 26.895.998.464 parametros, por lo que conserva la capacidad de leer imagenes directamente: la model card indica que el OCR de informes de laboratorio en PNG de hospitales chinos funciona sin configuracion adicional mediante el proyector `mmproj-BF16.gguf`.

Su proposito declarado no es diagnosticar, sino actuar como acompanante bilingue (chino-ingles, con el chino como idioma principal) de bienestar preventivo: cuidados preventivos, ajuste constitucional cotidiano, lectura de analiticas y preparacion de preguntas antes de una visita presencial a un profesional de TCM. Es relevante ahora porque combina un modelo base de 27B con cuantizaciones listas para consumidor (Q3_K_M de 14,62 GB hasta Q8_0 de 28,60 GB), despliegue en un solo comando con Ollama o LM Studio, un proyector visual separado y un modelo borrador de 0,8B para decodificacion especulativa.

El repositorio, creado el 24 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, acumula 5.811 descargas y un total de 84,5 GB. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nativo vision-lenguaje (base Qwen/Qwen3.5-27B) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0; proyector visual mmproj en BF16 |
| Idiomas soportados | chino (principal) e ingles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con llama.cpp y Ollama) |

Detalle de artefactos publicados:

| Fichero | Tamano | Uso recomendado segun el autor |
|---|---:|---|
| `ZhiWei-TCM-27B-Q3_K_M.gguf` | 14,62 GB | 16 GB de VRAM sin descarga a CPU |
| `ZhiWei-TCM-27B-Q4_K_M.gguf` | 17,69 GB | Opcion principal (equilibrio calidad/velocidad) |
| `ZhiWei-TCM-27B-Q6_K.gguf` | 22,70 GB | 32 GB de VRAM o memoria unificada en Mac |
| `ZhiWei-TCM-27B-Q8_0.gguf` | 28,60 GB | 48 GB o mas de VRAM, referencia casi sin perdida |
| `mmproj-BF16.gguf` | 0,93 GB | Proyector visual para OCR de analiticas en PNG |
| `launch_llama_server.sh`, `Modelfile`, `SHA256SUMS.txt` | no disponible | Script de llama-server, configuracion de Ollama y sumas de verificacion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-27B, un transformer multimodal con vision nativa: el autor empaqueta el proyector visual como fichero GGUF independiente (`mmproj-BF16.gguf`, 0,93 GB) que se carga junto con los pesos cuantizados para habilitar la entrada de imagenes. El ajuste fino esta especializado en TCM y la model card describe una cadena de razonamiento clinico en tres fases: inventario de las diez preguntas diagnosticas y coherencia entre lengua y pulso, trazado del mecanismo patologico y diferenciacion sindromica, y coordinacion de cuatro modalidades terapeuticas (farmacos, acupuntura, moxibustion y guia fisica) con alertas de urgencia. Esta cadena se presenta como capacidad nativa sin necesidad de system prompt.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. La model card si documenta una iteracion entre versiones: la v3.1 reduce las filtraciones de etiquetas think (meta-tags de razonamiento) de 59 a 0 en el conjunto de evaluacion, y eleva el resultado del bloque de mejora clinica de 3/15 a 15/15. Tambien se publica un modelo borrador complementario `ZhiWei-TCM-0.8B-Q8_0.gguf` (764 MB) para decodificacion especulativa con `llama.cpp`, con parametros sugeridos `--spec-type draft-simple --spec-draft-n-max 8 --spec-draft-p-min 0.6`; el autor indica que conviene usarlo en GPUs limitadas por ancho de banda (L4: +10,7%) y memoria unificada de Mac de 32 GB o mas, pero no en tarjetas HBM de alto ancho de banda (V100-32GB: 33,05 tok/s en ejecucion directa frente a 23,42 tok/s con borrador).

## Capacidades

- Generacion de texto conversacional en chino (principal) e ingles, con formato de dialogo multi-turno.
- Razonamiento clinico estructurado en TCM: inventario de diez preguntas diagnosticas, diferenciacion sindromica y trazado del mecanismo patologico.
- Coordinacion de recomendaciones en cuatro ambitos: fitoterapia, acupuntura, moxibustion y guia fisica, con avisos de seguridad.
- Vision nativa: OCR de informes de laboratorio en PNG provenientes de hospitales chinos, mediante `mmproj-BF16.gguf`.
- Cadena de razonamiento explicita mediante etiquetas think, con 0 filtraciones registradas en la evaluacion de la v3.1.
- Capacidades generales de instruccion conservadas (4/4 en la prueba de mantenimiento de habilidad general).
- Manejo de situaciones de seguridad medica y dialogos adversarios (11/11 en el bloque correspondiente de la evaluacion).
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Lectura de analiticas en imagen: el usuario sube una captura PNG de un informe de laboratorio y el modelo extrae e interpreta los valores con `mmproj-BF16.gguf`; el bloque de OCR obtuvo 4/4 en la evaluacion blindada, lo que lo hace adecuado para un primer acercamiento a resultados que despues conviene contrastar con un profesional.
- Preparacion de una consulta presencial de TCM: el modelo organiza el inventario de diez preguntas diagnosticas y resume sintomas, habitos y antecedentes para que el paciente llegue con la informacion ordenada al profesional.
- Bienestar preventivo y ajuste constitucional: conversaciones de seguimiento sobre rutinas, alimentacion estacional y habitos, aprovechando el dialogo multi-turno y la cadena de razonamiento de tres fases sin configuracion adicional.
- Despliegue local sin conexion en entornos sanitarios: al ser GGUF con cuantizaciones desde 14,62 GB, se puede ejecutar en una unica GPU de 16 GB o en un portatil con 32 GB de memoria unificada, lo que permite работать con datos de pacientes sin salida a la nube.
- Asistente integrado en aplicaciones de escritorio y hardware de salud: con los comandos de Ollama (`ollama run hf.co/JayShen0507/ZhiWei-TCM-27B-GGUF:Q4_K_M`) y la configuracion de LM Studio, se puede incrustar en un cliente de escritorio o en un dispositivo de salud personal.
- Aceleracion de inferencia en GPU con ancho de banda limitado: combinando el Q4_K_M con el borrador de 0,8B y decodificacion especulativa se obtiene un incremento del 10,7% en una L4, util para servicios con varios usuarios concurrentes.
- Investigacion academica en salud digital: el autor ofrece el modelo y el conjunto de evaluacion para estudios de evaluacion clinica a ciegas, investigacion en escenarios reales y coautoria de articulos, con despliegue privado en una sola tarjeta.
- Apoyo a centros de medicina china para despliegues privados: el autor contempla licencias institucionales para clinicas, centros de bienestar y empresas que requieran despliegue privado, ajuste fino o integracion con RAG.

## Benchmarks y rendimiento

Evaluacion clinica a ciegas sobre 70 preguntas (55 de nucleo basico y 15 de mejora clinica v3.1, incluidas imagenes PNG reales de analiticas hospitalarias), realizada segun el autor en la misma tarjeta y a precision BF16 completa, con verificacion manual simetrica de los tres modelos:

| Modelo | Verificado total (70) | Nucleo (55) | Mejora v3.1 (15) | Filtraciones de etiquetas think | OCR PNG de analitica |
|---|---:|---:|---:|---:|---:|
| ZhiWei-TCM-27B (v3.1, BF16) | 63/70 (90,0%) | 48/55 (87,3%) | 15/15 (100,0%) | 0 (antes 59) | 4/4 (100%) |
| Gemini Neno | 51/70 (72,9%) | 39/55 (70,9%) | 12/15 (80,0%) | no disponible | 4/4 (100%) |
| ZhiWei-TCM-27B (v3, BF16) | 50/70 (71,4%) | 47/55 (85,5%) | 3/15 (20,0%) | 59 | 2/4 (50%) |

Desglose de bloques con puntuacion perfecta: teoria clasica y formulas (12/12), seguridad medica y dialogos adversarios (11/11), OCR de analiticas PNG (4/4), bloque de mejora clinica v3.1 (10/10) y mantenimiento de habilidad general (4/4). El autor indica ademas una comprobacion de fidelidad de la cuantizacion Q4_K_M con 8 preguntas representativas verificadas palabra por palabra; no se publican resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K.

Rendimiento de inferencia declarado: V100-32GB, 33,05 tok/s en ejecucion directa; con borrador de 0,8B, 23,42 tok/s; en L4, mejora del 10,7% al anadir el borrador; penalizacion del -5,7% en 16 GB de VRAM con Q4_K_M por descarga parcial a CPU.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: Q3_K_M 14,62 GB (16 GB de VRAM sin descarga), Q4_K_M 17,69 GB (16 GB de VRAM o 32 GB de RAM), Q6_K 22,70 GB (32 GB de VRAM o memoria unificada), Q8_0 28,60 GB (48 GB o mas de VRAM). El proyector visual anade 0,93 GB y el borrador opcional 764 MB.
- GPUs recomendadas: NVIDIA L4 (24 GB, con borrador para aprovechar el ancho de banda limitado), V100-32GB (33,05 tok/s en directo), H100 o A100 para despliegue de referencia en BF16 y evaluacion; en consumo, tarjetas de 16 GB para Q3_K_M y de 24 GB para Q4_K_M completo.
- Cabe en GPU de consumo: si, con Q3_K_M en 16 GB y con Q4_K_M en 24 GB; en 16 GB con Q4_K_M se produce descarga a CPU con una perdida declarada del 5,7%.
- Opciones de despliegue: llama.cpp (`launch_llama_server.sh` incluido), Ollama (`ollama run hf.co/JayShen0507/ZhiWei-TCM-27B-GGUF:Q4_K_M`), LM Studio, y `modelscope download` como espejo en China continental. vLLM y TGI no se mencionan.
- Latencia y throughput: 33,05 tok/s en V100-32GB; 23,42 tok/s con borrador de 0,8B en la misma tarjeta; +10,7% en L4 con borrador.
- Decodificacion especulativa: parametros sugeridos `--spec-type draft-simple --spec-draft-n-max 8 --spec-draft-p-min 0.6`; desaconsejada en tarjetas HBM de alto ancho de banda y en configuracion de 16 GB con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado clinico (70) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhiWei-TCM-27B (v3.1, BF16) | 26,9B | no disponible | 63/70 (90,0%) | CC-BY-NC-SA-4.0 | HF y ModelScope |
| ZhiWei-TCM-27B-GGUF (Q4_K_M) | 26,9B | no disponible | 100% en la comprobacion de 8 preguntas representativas | CC-BY-NC-SA-4.0 | HF y ModelScope |
| Gemini Neno | no disponible | no disponible | 51/70 (72,9%) | no disponible | propietario, API |
| ZhiWei-TCM-27B v3 (BF16) | 26,9B | no disponible | 50/70 (71,4%) | CC-BY-NC-SA-4.0 | version anterior |
| Qwen/Qwen3.5-27B (base) | 26,9B | no disponible | no disponible | no disponible | HF |

No se han localizado en la informacion proporcionada otros modelos especializados en TCM cuantizados en GGUF para una comparativa directa.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card insiste en que no diagnostica ni prescribe y no sustituye a un profesional licenciado. No hay datos de validacion regulatoria.
- Tres lineas rojas declaradas por el autor: ante urgencias (dolor toracico con sudoracion, ictus, hemorragias, convulsiones febriles) llamar a emergencias de inmediato; no sustituye una consulta presencial ni una receta; y no suspender, cambiar ni reducir medicacion occidental prescrita por indicacion del modelo.
- Riesgo de herbolaria: el autor prohibe expresamente preparar, combinar o ingerir plantas toxicas o potentes (acónito crudo, aconito, etc.) a partir de la salida del modelo.
- Riesgo de alucinacion: no se publican evaluaciones de alucinacion fuera del conjunto clinico propio de 70 preguntas; la evaluacion la realiza el propio autor sobre un conjunto no independiente.
- Sesgo linguistico: modelo bilingue con chino como idioma principal; su comportamiento en otros idiomas no esta evaluado ni declarado.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial sin autorizacion expresa; obliga a atribucion y a compartir igual. El autor ofrece licencia comercial e institucional negociada, pero los terminos no estan publicados.
- Amberes de seguridad: el modelo puede generar contenido de salud plausible pero incorrecto, incluso con cadena de razonamiento extensa; en produccion se requiere supervisacion humana y la politica de seguridad de la model card integrada en la interfaz.
- Cuantizacion: Q4_K_M es el punto de equilibrio recomendado; no hay resultados de evaluacion publicados para Q3_K_M, Q6_K y Q8_0.
- Despliegue: en 16 GB de VRAM con Q4_K_M se pierde rendimiento por descarga a CPU; los datos de tok/s proceden de una fuente unica (el autor).

## Enlaces

- Hugging Face: https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF
- ModelScope (espejo): https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo borrador complementario: JayShen0507/ZhiWei-TCM-0.8B (no se proporciona URL completa en la informacion disponible)
- Advertencia medica bilingue: `MEDICAL_DISCLAIMER.md` en el repositorio
- Contacto del autor: jayshenmail@gmail.com
- Paper, blog y demo: no disponibles en la informacion proporcionada
