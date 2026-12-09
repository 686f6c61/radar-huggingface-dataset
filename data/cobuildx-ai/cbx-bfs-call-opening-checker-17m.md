# CobuildX-AI/cbx-bfs-call-opening-checker-17M

## Resumen

cbx-bfs-call-opening-checker-17M es un modelo de clasificación de tokens (token classification) desarrollado por CobuildX-AI, afinado a partir del encoder Ettin de 17M de parámetros (jhu-clsp/ettin-encoder-17m, arquitectura ModernBERT). Su función es analizar la apertura de una llamada de atención al cliente en el sector bancario y financiero, a partir de una transcripción etiquetada por hablante, y determinar con evidencia si el agente se identificó, si nombró a la institución, si informó de que la llamada se graba o monitoriza, con qué finalidad y si la transcripción cubre el inicio real de la conversación.

El modelo resuelve un problema concreto de control de calidad y cumplimiento en contact centers: verificar automáticamente los elementos obligatorios del protocolo de apertura de llamada sin necesidad de revisión manual. Devuelve cinco campos categóricos más un conjunto de spans de evidencia sobre el texto de entrada, lo que permite auditar cada decisión.

Con solo 16,8 millones de parámetros y un contexto de 512 tokens, está diseñado para inferencia de bajo coste y alta velocidad en pipelines de procesamiento masivo de transcripciones. Su licencia Apache-2.0 facilita la integración comercial, aunque el propio autor advierte de que no debe usarse como decisión de cumplimiento ni para evaluar individualmente a agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin), clasificación de tokens |
| Parametros totales | 16.805.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a este límite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 17M de parámetros (jhu-clsp/ettin-encoder-17m), una arquitectura ModernBERT orientada a clasificación y etiquetado de secuencias. Sobre esa base se realizó un fine-tuning para token classification, con el objetivo de extraer spans de evidencia y derivar de ellos cinco etiquetas categóricas (identificación del agente, identificación de la institución, aviso de grabación, finalidad de la grabación y cobertura de la apertura).

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en un encoder de clasificación). Sí especifica el formato de entrada: una línea de metadatos seguida de turnos etiquetados como `Agent:`, `Customer:` o `IVR:`, limitado a los primeros 12 turnos y truncado a 512 tokens. Los inputs de prueba tenían una mediana de unos 270 tokens y un máximo de unos 700, con un 2,2 % de casos que superaban el límite de 512. La innovación principal es la incorporación de la señal de cobertura de apertura: cuando la transcripción no incluye el inicio de la llamada, los campos que serían `absent` o `none` se degradan a `unclear` para no confundir ausencia observada con ausencia confirmada.

## Capacidades

- Clasificación de la apertura de llamadas bancarias a partir de transcripciones con hablantes etiquetados.
- Identificación del agente: distingue `present`, `absent` y `unclear`; un genérico "this is customer service" no cuenta como identificación.
- Identificación de la institución: detecta el nombre aunque el ASR lo escriba mal o aparezca dentro de un nombre de producto; "the bank" a secas se marca como `unclear`.
- Aviso de grabación: clasifica en `definite_recording`, `possible_recording`, `monitoring_only`, `none` o `unclear`, aplicando la regla de que el aviso más fuerte prevalece.
- Finalidad de la grabación: lista de `quality`, `training`, `security`, `other`, o `not_stated` / `unclear`; vacía si no hay aviso.
- Cobertura de la apertura: `complete`, `incomplete` o `unknown`, usando metadatos cuando están disponibles.
- Extracción de spans de evidencia con tipo (`AGENT`, `INST`, `NOTICE`, `PURPOSE`, `NEGATED`, `DISTRACTOR`), posición inicial y final, y texto.
- Detección de distractores: frases que suenan a aviso pero no lo son ("let me record your address") o preguntas del cliente sobre grabación.
- Detección de avisos negados ("this call is not recorded") mediante el span `NEGATED`.
- Procesamiento de turnos de agente y de IVR; los turnos del cliente no cuentan para las etiquetas.
- No soporta tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría de cumplimiento en contact centers bancarios: procesar por lotes las transcripciones del día y marcar las llamadas en las que falta la identificación del agente o el aviso de grabación, para revisión humana posterior.
- Control de calidad del protocolo de apertura: generar informes agregados por equipo o franja horaria sobre la tasa de aperturas completas, sin evaluar individualmente a agentes.
- Filtrado previo en pipelines de analítica de llamadas: descartar o etiquetar transcripciones incompletas antes de pasarlas a modelos mayores de análisis, usando el campo `opening_coverage`.
- Verificación de avisos de grabación en sectores regulados: comprobar que el aviso existe y que la finalidad declarada (calidad, formación, seguridad) está presente en el texto.
- Integración en herramientas de supervisión en tiempo casi real: con 17M de parámetros y contexto de 512 tokens, el coste por llamada es mínimo y permite procesar volúmenes altos en CPU o GPU modesta.
- Detección de transcripciones mal recortadas: identificar llamadas cuyo texto empieza a mitad de conversación mediante la combinación de metadatos y análisis del texto.
- Enrutamiento de casos dudosos: usar la política de decisión (`pass` / `fail` / `review`) que ofrece la librería de ejemplo para derivar a revisión manual solo los casos `unclear`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,8M de parámetros ocupan unos 67 MB en pesos); el grueso del consumo es el tokenizador y el runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, e incluso GPUs integradas) y en CPU.
- Opciones de despliegue: PyTorch nativo (librería `cbx_call` incluida en el repo), exportación a ONNX o TorchScript para servir en producción; al ser un encoder pequeño, también es viable con runtimes de inferencia ligeros.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en lote, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-bfs-call-opening-checker-17M | 16,8M | 512 tokens | Clasificación de apertura de llamadas | Apache-2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-17m (base) | ~17M | no disponible | Encoder general | no disponible | Hugging Face |
| Encoders tipo BERT-base para clasificación | ~110M | 512 tokens | Clasificación de texto genérica | variable | Hugging Face |

La comparativa con alternativas específicas de verificación de aperturas de llamada no está disponible: no se han identificado modelos públicos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas.
- Dominio restringido a banca y finanzas; el rendimiento fuera de ese dominio no está documentado.
- No es una decisión de cumplimiento: el autor indica explícitamente que no debe usarse para monitorizar o juzgar a agentes individuales.
- Solo analiza la apertura de la llamada (hasta el turno del agente que responde a la primera petición explícita del cliente); nombres o avisos posteriores no cuentan.
- No verifica si el nombre o la institución son correctos, ni el tono, ni nada posterior a la apertura, ni el audio.
- La cobertura de apertura inferida solo del texto se entrenó y probó con transcripciones recortadas artificialmente; se recomienda pasar el flag de inicio de llamada cuando el sistema lo conozca.
- Riesgo de alucinación limitado por ser un modelo de clasificación, pero los spans de evidencia pueden ser imprecisos en textos con ruido de ASR o errores de etiquetado de hablantes.
- Entrada truncada a 512 tokens: un 2,2 % de los inputs de prueba superaban ese límite y se recortaron.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Ettin.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-call-opening-checker-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
