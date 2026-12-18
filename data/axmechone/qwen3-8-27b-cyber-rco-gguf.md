# axmechone/Qwen3.8-27B-cyber-RCO-GGUF

## Resumen

Qwen3.8-27B-cyber-RCO-GGUF es una cuantizacion GGUF del modelo Qwen3.8-27B en su variante "abliterated" (sin censura), publicada por el usuario axmechone en Hugging Face. El modelo base es orcarouter/Qwen3.8-27B-Uncensored, del que se parte directamente desde safetensors en bf16 para una cuantizacion en un solo paso, evitando recuantizaciones intermedias que degradan la precision. El resultado es un unico fichero de 10,72 GB con una asignacion de precision mixta por tensor (RCO, Riemannian Constrained Optimization) con una media de aproximadamente 3,1 bits por peso.

La relevancia de esta publicacion radica en su enfoque de cuantizacion: en lugar de aplicar un ancho de bits uniforme, distribuye tipos de cuantizacion (IQ3_XXS, IQ3_S, IQ2_S, Q4_K, entre otros) segun la importancia de cada tensor, lo que permite comprimir un modelo de 27.320.697.856 parametros hasta algo menos de 11 GB manteniendo un rendimiento declarado de 0,9155 en CyberMetric-2000. La model card documenta un incidente de corrupcion en la primera version (desalineacion de 32 bytes en la cabecera GGUF que provocaba NaN) corregido el 18 de diciembre de 2026, por lo que las descargas anteriores a esa fecha deben repetirse.

Se trata de un modelo orientado a conversacion y tareas de ciberseguridad, con la capa de rechazo eliminada mediante tecnicas de abliteration, lo que lo hace adecuado para entornos de investigacion controlados pero plantea caveats importantes de seguridad y de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de atencion y MoE no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en la evaluacion con `-c 65536`) |
| Tipos de cuantizacion | Precision mixta por tensor: IQ3_XXS (158), IQ3_S (80), IQ2_S (49), IQ2_XS (20), Q4_K (28), IQ4_XS (25), IQ2_XXS (25), Q2_K (20), IQ1_S (4), IQ1_M (1), F32 (360 tensores); media ~3,1 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero, 10,72 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de Qwen3.8-27B en su variante abliterated, es decir, con las direcciones de rechazo eliminadas del espacio de pesos para suprimir la negativa a responder ante solicitudes sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card solo documenta el proceso de cuantizacion.

La innovacion tecnica principal es la asignacion de precision mixta por tensor mediante RCO (Riemannian Constrained Optimization), que asigna tipos de cuantizacion IQ y K segun la importancia de cada tensor en lugar de un ancho de bits uniforme. Los tipos de la familia IQ requieren una matriz de importancia (importance matrix), por lo que el proceso no es un simple `llama-quantize` con un tipo fijo. La cuantizacion se realizo en un unico paso desde safetensors en bf16, sin recuantizar desde GGUF previos. La model card menciona ademas el uso de `--spec-type draft-mtp` en el comando de lanzamiento, lo que sugiere soporte de decodificacion especulativa con un draft MTP (multi-token prediction), aunque no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno, con ventana de contexto de hasta 65.536 tokens.
- Razonamiento y conocimiento especializado en ciberseguridad, avalado por la evaluacion en CyberMetric-2000 (0,9155).
- Modo "uncensored" (abliterated): el modelo no aplica las capas de rechazo tipicas del modelo base, lo que permite respuestas sobre temas que el modelo original declinaria.
- Soporte de plantilla de chat con `--jinja` en llama.cpp, lo que implica compatibilidad con el formato de mensajes del modelo base.
- Decodificacion especulativa mediante draft MTP (`--spec-type draft-mtp`), segun el comando de ejemplo de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades multilingues: no disponible (los idiomas del modelo no estan declarados en el Hub).

## Casos de uso

- Analisis de ciberseguridad y CTF: el modelo obtiene 0,9155 en CyberMetric-2000, por lo que es adecuado para responder preguntas tecnicas sobre vulnerabilidades, protocolos y herramientas de seguridad en entornos de investigacion o formacion.
- Asistencia conversacional sin filtros en entornos controlados: la variante abliterated permite mantener conversaciones tecnicas sobre temas sensibles (explotacion, ingenieria inversa, analisis de malware) sin las negativas del modelo base, siempre que el despliegue sea interno y con las salvaguardas organizativas adecuadas.
- Despliegue en hardware de consumo: al ocupar 10,72 GB en GGUF con ~3,1 bpw, el modelo cabe en GPUs de 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti, RTX 4080 o RTX 4090) con `-ngl 99` y contexto reducido, lo que permite ejecutar un modelo de 27B en estaciones de trabajo locales.
- Servidor de inferencia con llama.cpp: el comando documentado (`llama-server -m ... -ngl 99 -c 65536 --jinja --spec-type draft-mtp`) permite exponer el modelo como endpoint compatible con la API de OpenAI, util para integrarlo en pipelines internos de generacion de texto.
- Evaluacion comparativa de cuantizaciones: al ser un build RCO documentado tensor a tensor, sirve como referencia para medir la perdida de calidad de la cuantizacion mixta frente al modelo en bf16 en tareas de ciberseguridad.
- Generacion de contenido tecnico en contexto largo: con 65.536 tokens de ventana, el modelo puede procesar documentos extensos (informes de auditoria, codigo fuente, logs) y responder preguntas sobre ellos en una sola pasada.
- Experimentacion en investigacion sobre alineacion y seguridad: la variante abliterated es un objeto de estudio para medir el efecto de la eliminacion de direcciones de rechazo sobre el comportamiento y el rendimiento del modelo.

## Benchmarks y rendimiento

| Benchmark | Muestras | Resultado | Configuracion |
|---|---|---|---|
| CyberMetric-2000 | 2000 | 0,9155 | Abliterated, build verificado; llama.cpp CUDA, `-c 65536 -np 4 --jinja`, medido con Inspect |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,72 GB solo para los pesos en el fichero IQ3_XXS; con KV cache para 65.536 tokens y overhead de llama.cpp, el consumo real sera mayor (no se proporciona cifra exacta).
- GPU recomendadas: el autor menciona una prueba en V100 (donde se detecto el bug de NaN de la primera version); por tamano, caben en GPUs de 12-16 GB o superiores (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). No se especifican GPUs recomendadas oficialmente.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM si se reduce el contexto; con 65.536 tokens de contexto completo sera necesario mas margen de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-quantize`), con soporte de `--jinja` y `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La configuracion de evaluacion usa `-np 4` (cuatro slots paralelos) y CUDA, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| axmechone/Qwen3.8-27B-cyber-RCO-GGUF | 27,32B | 65.536 (usado en evaluacion) | GGUF IQ3_XXS RCO (~3,1 bpw, 10,72 GB) | Apache 2.0 | Hugging Face (602 descargas) |
| orcarouter/Qwen3.8-27B-Uncensored | 27B (aprox.) | no disponible | safetensors bf16 (modelo base) | no disponible | Hugging Face (modelo base declarado) |
| Qwen3.8-27B original | 27B (aprox.) | no disponible | bf16 / safetensors | Apache 2.0 (segun el repo derivado) | no disponible en la informacion |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Variante abliterated: la eliminacion de las direcciones de rechazo implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin las salvaguardas del modelo original. No es adecuado para exposicion publica sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual fuera de CyberMetric-2000; como cualquier modelo de lenguaje, puede inventar datos tecnicos.
- Corrupcion corregida: las descargas anteriores al 18 de diciembre de 2026 contienen ficheros corruptos (desalineacion de 32 bytes en la cabecera GGUF que provocaba NaN). Es obligatorio volver a descargar.
- Cuantizacion agresiva: con una media de ~3,1 bpw y tensores en IQ1_S, IQ1_M e IQ2_XXS, es esperable una perdida de calidad frente al bf16 en tareas de razonamiento complejo, aunque no se documenta su magnitud.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza abliterated del modelo puede entrar en conflicto con politicas de uso responsable y con la legislacion aplicable en determinados contextos; el usuario debe evaluar el riesgo legal.
- Idiomas: no declarados; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Contexto: los 65.536 tokens corresponden a la configuracion de evaluacion, no a una longitud de contexto maxima confirmada del modelo.
- Informacion incompleta: no hay datos de arquitectura interna, parametros activos, tool calling ni benchmarks generales, lo que limita la evaluacion para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axmechone/Qwen3.8-27B-cyber-RCO-GGUF
- Modelo base declarado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Herramienta de evaluacion Inspect (AISI): https://inspect.aisi.org.uk/
