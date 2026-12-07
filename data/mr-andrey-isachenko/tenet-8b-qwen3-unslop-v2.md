# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino de Qwen/Qwen3-8B publicado por mr-andrey-isachenko, un laboratorio de investigacion unipersonal. El modelo se presenta como el buque insignia de la familia Tenet v2 y su objetivo declarado es preservar la integridad del razonamiento interno (la cadena de pensamiento delimitada por etiquetas think) mientras se eliminan comportamientos de rechazo excesivo y respuestas vacias, un fenomeno que el autor denomina "slop". Se distribuye con licencia Apache 2.0 y con 8.190.735.360 parametros reales en safetensors.

La propuesta tecnica combina tres piezas: una cirugia de pesos por fases que el autor llama Tri-Anchor Lancet, un entrenamiento con GRPO de ventana dual y calibracion de longitud, y una cuantizacion GGUF calibrada por dominio. Sobre el papel, el modelo busca un equilibrio poco habitual en ajustes de 8B: mantener capacidad de razonamiento y de uso de herramientas sin degradar el formato estructurado ni la coherencia del bloque de pensamiento.

Es relevante para desarrolladores que necesitan un modelo de 8B desplegable en una sola GPU, con soporte declarado de tool calling, SQL de solo lectura y generacion de codigo, y que valoran disponer de cuantizaciones GGUF oficiales para llama.cpp, Ollama y LM Studio. No obstante, conviene tratarlo con cautela: los benchmarks son autodeclarados, no verificados, y provienen de un unico autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de despliegue usan 16384 tokens) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; FP8 E4M3 |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de unos 8.200 millones de parametros, y aplica sobre el un proceso de ajuste en varias fases que el autor describe como Tri-Anchor Lancet. La idea central es intervenir los pesos de forma segmentada para eliminar direcciones de rechazo y de estilo redundante sin tocar las regiones asociadas al razonamiento y a la autocorreccion dentro del bloque de pensamiento. El autor afirma que la ablacion de secuencia completa convencional colisiona con los marcadores de deliberacion internos, y su receta busca evitarlo anclando por separado el ancla de cadena de pensamiento, el ancla de razonamiento y el ancla de herramientas y SQL.

El entrenamiento posterior combina GRPO con una ventana de longitud dual y compuertas calibradas por dominio, apoyado en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del corpus. La model card declara ademas una cuantizacion GGUF calibrada por dominio con una receta de subespacio protegido (i1-CKA-Q4_K_M) y advierte de que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio intervenido.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de modo de razonamiento explicito mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas aritmeticos de varios pasos.
- Generacion y edicion de codigo, orientada a tareas de ingenieria de software.
- Tool calling y function calling, con enfasis declarado en agentes y razonamiento multi-paso.
- Generacion de SQL de solo lectura sobre esquemas dados (el autor reporta 6 de 6 consultas correctas en su evaluacion interna).
- Salida estructurada en JSON y cumplimiento de instrucciones con formato estricto.
- Capacidades multilingues limitadas a ingles, chino y ruso segun los metadatos declarados.
- Modo de pensamiento abreviado (preset terse-think) y variante sin ajuste de estilo (unslop-only) configurables mediante la herramienta tenet-lab.

## Casos de uso

- Agentes de codigo en pipelines de CI/CD: el modelo puede leer errores de compilacion, proponer parches y encadenar llamadas a herramientas gracias al soporte declarado de function calling, con un tamano que cabe en una GPU de 24 GB en cuantizacion de 4 bits.
- Asistentes de analitica sobre bases de datos: su capacidad declarada de generar SQL de solo lectura permite construir interfaces de lenguaje natural a consulta para equipos de datos, limitando el riesgo al restringir el acceso a lectura.
- Atencion al cliente automatizada: al ser un modelo conversacional afinado para reducir rechazos innecesarios, encaja en flujos de soporte donde se busca respuesta directa y no evasiva, aunque requiere validacion humana en dominios sensibles.
- Extraccion de datos estructurados: la preservacion de JSON y de formatos estrictos lo hace util para convertir texto libre en registros normalizados dentro de procesos ETL.
- Tutoria y resolucion de problemas matematicos: con un 90,9 por ciento de acierto declarado en GSM8K, puede emplearse en herramientas educativas que muestran el razonamiento paso a paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF oficiales permiten ejecutarlo con Ollama o LM Studio en equipos sin GPU de datacenter, util para prototipado y entornos con requisitos de privacidad.
- Evaluacion comparativa de técnicas de ajuste: investigadores interesados en ablacion selectiva y GRPO pueden usar el modelo y sus datasets como referencia reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados de forma independiente, ejecutados con vLLM sobre su suite Tenet OpenEvals (3.566 prompts).

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8078 |
| IFEval | Instruction-level Strict Accuracy | 0,8681 |
| MATH-500 | Accuracy | 0,7220 |
| GSM8K | Strict Match | 0,8931 |
| GSM8K | Accuracy | 0,9090 |
| GSM8K | Flexible Extract | 0,9090 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4040 |
| MMLU-Pro | Accuracy | 0,5972 |

No se han publicado en la informacion disponible resultados de HumanEval ni de otros benchmarks de codigo, pese a que el modelo se promociona para tareas de programacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, unos 16,4 GB solo de pesos, por lo que se recomienda una GPU de 24 GB o mas para dejar margen a la cache KV; en FP8 E4M3, alrededor de 8,2 GB; en Q4_K_M, aproximadamente 4,9 GB; en Q8_0, unos 8,7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090 y RTX 3090 son suficientes en FP8 o cuantizacion de 4-6 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 12-16 GB usando Q4_K_M o IQ4_XS; en 8 GB solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: vLLM (formato de referencia de las evaluaciones del autor), llama.cpp, Ollama, LM Studio y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona que la cuantizacion busca ahorrar VRAM, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8,19 B | no disponible | Apache 2.0 | Ajuste con ablacion selectiva y GRPO; benchmarks autodeclarados |
| Qwen/Qwen3-8B | 8,19 B | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base; referencia natural de comparacion |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Licencia comunitaria Llama 3.1 | Alternativa generalista con ecosistema amplio |
| Mistral 7B Instruct | 7,24 B | 32 K | Apache 2.0 | Menor tamano y contexto mas corto, ampliamente desplegado |

La comparacion cuantitativa con el modelo base no es posible con los datos disponibles, ya que no se aportan resultados de Qwen3-8B en la misma suite. La ventaja declarada del ajuste es la integridad del bloque de pensamiento y la reduccion de rechazos, no una mejora general de capacidad.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y estan marcados como no verificados; no hay evaluacion independiente.
- El proceso de ablacion de pesos puede alterar el comportamiento del modelo en dominios sensibles y reducir la calibracion de sus rechazos; el propio autor reporta un 2,72 por ciento de reaparicion del subespacio FP8, lo que sugiere que la intervencion no es perfecta.
- Riesgo de alucinacion propio de un modelo de 8B, especialmente en GPQA Diamond, donde el 40,4 por ciento de acierto indica un conocimiento cientifico avanzado limitado.
- Cobertura idiomatica declarada solo para ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la informacion disponible; los ejemplos de despliegue usan 16.384 tokens, por debajo de lo que sugiere el modelo base.
- Las cuantizaciones de terceros pueden degradar el comportamiento segun el autor; se recomienda usar exclusivamente los GGUF oficiales del repositorio complementario.
- Proyecto mantenido por una sola persona, con riesgo de falta de soporte a largo plazo y de cambios de criterio en la receta de cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo en aplicaciones reguladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
