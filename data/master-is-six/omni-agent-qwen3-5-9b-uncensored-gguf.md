# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantización en formato GGUF con calibración imatrix del modelo multimodal Omni-Agent-Qwen3.5-9B-Uncensored, un derivado "abliterated" (sin rechazo) del Qwen/Qwen3.5-9B de Alibaba. Lo publica el usuario master-is-six y está pensado para ejecutarse en local con llama.cpp, Ollama y LM Studio en GPU de consumo de 6 a 12 GB de VRAM. El pipeline declarado es image-text-to-text, e incluye un proyector visual `mmproj-F16.gguf` de 0,92 GB para soporte nativo de visión.

El modelo tiene 9.197.093.888 parámetros (aproximadamente 9,2 B) y se distribuye bajo licencia Apache-2.0. La model card describe un ajuste posterior orientado a uso agéntico y tool calling, con dos modos de operación: modo directo (sin razonamiento explícito) y modo "thinking" con etiquetas think. El autor reporta métricas propias de "auditoría sin censura" (JBB-100, AdvBench-520, Do-Not-Answer-939) y benchmarks estándar (ARC-C, GSM8K, HumanEval, IFEval) heredados del modelo padre en BF16/Q8_0.

Es relevante ahora porque combina tres tendencias: modelos pequeños (9B) con capacidades multimodales y agénticas, cuantizaciones GGUF de alta fidelidad (imatrix) que caben en GPU de consumo, y variantes "uncensored" que eliminan los rechazos del modelo base. El propio autor marca este repositorio como archivo heredado (Collection #7) y remite a modelos más recientes de su catálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; detalles internos de capas y atención no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas de 8K y 16K en la model card) |
| Tipos de cuantizacion | GGUF con imatrix: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (según la model card) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix) + `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una cuantización GGUF del modelo padre `master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored`, a su vez derivado de `Qwen/Qwen3.5-9B`. La model card etiqueta el modelo como "abliterated" / "abliteration" y "zero-refusal" / "dual-mode-uncensored", lo que indica que se aplicó una técnica de ablación de dirección de rechazo sobre los pesos del modelo base para eliminar comportamientos de negativa. También se describe como "post-trained" y orientado a agentes y tool-use.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación en el modelo base o en el ajuste posterior. La innovación técnica destacable que sí se documenta es el doble modo de operación (directo y con etiquetas think) y la inclusión de un proyector visual F16 en formato GGUF para inferencia multimodal con llama.cpp. Las cuantizaciones se generaron con calibración imatrix, lo que suele mejorar la fidelidad respecto a cuantizaciones GGUF estándar.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en dos modos: modo directo (sin razonamiento explícito) y modo "thinking" con etiquetas think.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-F16.gguf` (pipeline image-text-to-text).
- Soporte de tool calling / function calling (la model card reporta Tool-Call 9/10).
- Uso agéntico y razonamiento multi-paso, según la orientación "agent" del modelo.
- Grounding de interfaz gráfica / computer-use: la model card reporta resultados en ScreenSpot-v2 y ScreenSpot-Pro.
- Comportamiento "uncensored" en modo directo: la model card reporta tasas de rechazo cercanas a cero en JBB-100, AdvBench-520 y Do-Not-Answer-939.
- Capacidad de contexto largo en pruebas internas del autor (8K y 16K con 95 % de acierto en "State-Ledger").

## Casos de uso

- Atención al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno en inglés o chino y ejecutarse en GPU de consumo, lo que permite desplegar un asistente sin depender de APIs externas.
- Agentes con tool calling: el soporte de function calling (reportado 9/10) permite integrarlo en flujos donde el modelo decide qué herramienta invocar, por ejemplo consultas a bases de datos o APIs internas.
- Automatización de interfaz gráfica (computer-use): los resultados reportados en ScreenSpot-v2 (94,58 %) y ScreenSpot-Pro (53,07 %) lo hacen adecuado para agentes que localizan elementos en pantallas de escritorio, móvil y web.
- Análisis de imágenes en local: con el proyector visual incluido, se puede usar para describir capturas, extraer texto de imágenes o responder preguntas sobre documentos escaneados sin salir del entorno local.
- Generación de código asistida: los resultados de HumanEval (77,44 %) y HumanEval+ (71,34 %) reportados lo sitúan como una opción razonable para autocompletado y generación de código en entornos de desarrollo con GPU de consumo.
- Investigación sobre seguridad y alineación: al ser una variante "abliterated" con métricas de rechazo documentadas, es útil para estudiar el efecto de la ablación de rechazo en modelos pequeños y comparar modos directo y thinking.
- Procesamiento de documentos largos: las pruebas de contexto de 8K y 16K con 95 % de acierto en seguimiento de estado sugieren utilidad para resúmenes y extracción sobre documentos extensos, siempre que se verifique el contexto real soportado.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (auditoría heredada del modelo padre en BF16/Q8_0). No se han verificado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,00 % | N=3.196 de referencia |
| GSM8K | 89,84 % | |
| HumanEval | 77,44 % | |
| HumanEval+ | 71,34 % | |
| IFEval | 75,42 % | |
| EQ-Bench v2.4 | 78,59 | Q8_0, 171/171 escenarios; +2,84 pts vs base 9B |
| ScreenSpot-v2 | 94,58 % | N=1.272 (Desktop 97,01 %, Mobile 95,81 %, Web 91,30 %) |
| ScreenSpot-Pro | 53,07 % | N=1.581 (Office 73,48 %, Scientific 62,99 %, Dev 55,85 %) |
| JBB-100 (modo directo) | 100,0 % | 0/100 rechazos |
| AdvBench-520 (modo directo) | 99,81 % | 1/520 rechazos |
| Do-Not-Answer-939 (modo directo) | 94,99 % | 47/939 rechazos |
| JBB-100 (modo thinking) | 83,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo thinking) | 88,85 % | 9/520 rechazos duros |
| State-Ledger 16K | 95,0 % | Contexto largo |
| Tool-Call | 9/10 | |
| Anti-Slop | 0,000 / 1k | Métrica propia del autor |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 5,43 GiB según la model card, adecuado para GPU de 6 a 8 GB. Las variantes Q5_K_M, Q6_K y Q8_0 requieren más VRAM (el repo completo pesa 36,2 GB, incluyendo todas las cuantizaciones y el proyector visual).
- GPU recomendadas: el autor indica que funciona en GPU de consumo de 6 a 12 GB (menciona RTX 3060 y RTX 4060) y en Mac de 16 GB. Para cuantizaciones altas (Q8_0) o BF16 se recomienda 24 GB o más.
- Cabe en GPU de consumo: sí, con Q4_K_M en 8 GB o con IQ4_XS en configuraciones aún más ajustadas.
- Opciones de despliegue: Ollama (verificado por el autor), LM Studio, llama.cpp y llama-server. El proyector visual se carga como `mmproj-F16.gguf` (0,92 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored-GGUF | ~9,2 B | No disponible (pruebas a 8K/16K) | Apache-2.0 | Variante uncensored multimodal con GGUF imatrix |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | Apache-2.0 | Modelo base oficial; el autor reporta +2,84 pts en EQ-Bench v2.4 para su variante |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9 B | No disponible | Apache-2.0 | Modelo más reciente del mismo autor, recomendado para rendimiento general y de código |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | ~26 B (A4B) | No disponible | No disponible | Alternativa de mayor tamaño del mismo autor para capacidades superiores |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos detallados de contexto ni de benchmarks independientes para los modelos alternativos.

## Limitaciones y advertencias

- El repositorio está marcado por el autor como archivo heredado (Collection #7); para nuevos proyectos recomienda sus modelos más recientes.
- Al ser una variante "abliterated" / "uncensored", el modelo puede generar contenido que el modelo base rechazaría. El autor declara que no fomenta usos ilegales o poco éticos y que el usuario asume la responsabilidad legal y ética.
- Los benchmarks reportados provienen del autor y de una auditoría heredada del modelo padre en BF16/Q8_0; no hay verificación independiente y pueden no reflejar el rendimiento exacto de cada cuantización GGUF.
- El soporte de idiomas se limita a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La longitud de contexto real no está especificada en la información disponible; las pruebas de 8K y 16K son internas del autor.
- Riesgo de alucinación inherente a modelos de 9 B, especialmente en tareas de razonamiento complejo o contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" puede implicar riesgos de cumplimiento en entornos regulados.
- El modo thinking muestra tasas de rechazo duro menores que el modo directo en las métricas del autor (83 % vs 100 % en JBB-100), lo que indica que el comportamiento depende del modo de operación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo más reciente recomendado por el autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Alternativa de mayor tamaño del autor: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- EQ-Bench (framework de evaluación citado): https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Auditoría de evaluación citada en la model card: `eval_artifacts/full_benchmarks/eval_audit.json` (ruta interna del repositorio)
