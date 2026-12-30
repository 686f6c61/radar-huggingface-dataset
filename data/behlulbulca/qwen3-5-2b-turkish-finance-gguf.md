# BehlulBulca/qwen3.5-2b-turkish-finance-gguf

## Resumen

Qwen3.5-2B Turkish Finance Analyst (GGUF, Q4_K_M) es un ajuste fino de dominio del modelo base Qwen3.5-2B, publicado por el usuario BehlulBulca en Hugging Face. Su propósito concreto es traducir valores numéricos de indicadores técnicos y de riesgo del índice BIST30 de la Bolsa de Estambul (RSI, MACD, Beta, R², Alpha, Sharpe, Sortino, bandas de Bollinger, ADX, SMA20/50, volumen y número de observaciones) a interpretaciones breves en turco sencillo, sin preámbulo, sin recomendaciones de inversión y con rechazo explícito («Bu konuda yorum yapamıyorum.») ante preguntas fuera de alcance.

El modelo deriva de una arquitectura híbrida `qwen35` de 24 capas, con componentes Gated DeltaNet y atención completa, 1.9B de parámetros de texto y una ventana de contexto declarada de 262K tokens. Se ha afinado con QLoRA de 4 bits (r=16, alpha=16, 7 módulos lineales) mediante Unsloth y TRL sobre el modelo `unsloth/Qwen3.5-2B`, y se distribuye únicamente como GGUF cuantizado en Q4_K_M (1.22 GB; repositorio de 1.3 GB).

Su relevancia ahora es la de un caso de ajuste fino de nicho sobre un modelo pequeño: permite ejecutar análisis de indicadores financieros en local, incluso en CPU, con Ollama o llama.cpp, sin depender de APIs en la nube. Es un proyecto educativo y de cartera técnica, no una herramienta de asesoramiento financiero. La model card advierte de que el modelo se entrenó con bloques de razonamiento vacíos y que el modo de pensamiento (etiquetas think) debe desactivarse en inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen35`: 24 capas, híbrida Gated DeltaNet / atención completa |
| Parámetros totales | 1.9B (parámetros de texto; el recuento de parámetros del repositorio está sin verificar) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 262K tokens (según la model card del ajuste) |
| Tipos de cuantización | Q4_K_M (única variante publicada) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto únicamente), 1.22 GB (`1 274 396 256` bytes) |

Datos adicionales: método de ajuste 4-bit QLoRA SFT con r=16, alpha=16 y 7 módulos lineales, usando Unsloth + TRL; SHA-256 del archivo: `267b0d58be37cfc814b164885453d1ff47ca7ef3e129b73f073e0aef042ad121`; pipeline `text-generation`; librería `gguf`; descargas y likes: 0 en el momento de la consulta; creado y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-2B: un transformer de 24 capas que combina capas Gated DeltaNet con capas de atención completa, lo que la model card describe como arquitectura híbrida `qwen35`. El base cuenta con 1.9B de parámetros de texto y una ventana de contexto de 262K tokens. El ajuste no modifica la arquitectura, sino que adapta los pesos mediante QLoRA de 4 bits con rango 16, alpha 16 y 7 módulos lineales, entrenado con Unsloth y TRL en una fase de SFT.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo RLHF o DPO. Sí se documenta que el ajuste se realizó con bloques de razonamiento vacíos, de modo que el modelo produce respuestas directas en turco en lugar de cadenas de pensamiento. La model card recomienda explícitamente desactivar el modo de pensamiento (`--think=false`, `"think": false` o `--reasoning-budget 0`) porque mantenerlo activado puede agotar el presupuesto de tokens o provocar alucinaciones. El formato de entrada esperado es `<TICKER> analiz:` seguido de líneas con pares indicador-valor, por ejemplo `RSI(14): 78.3` o `Beta: 1.35`.

## Capacidades

- Interpretación en turco sencillo de indicadores técnicos y de riesgo del BIST30: RSI, MACD, Beta, R², Alpha, Sharpe, Sortino, bandas de Bollinger, ADX, SMA20/50, volumen y número de observaciones.
- Generación de texto conversacional con formato de chat (etiqueta `conversational`, pipeline `text-generation`).
- Salida directa sin preámbulo: la model card indica que el ajuste busca respuestas cortas y sin introducción.
- Comportamiento de rechazo estricto: ante preguntas fuera de alcance responde literalmente «Bu konuda yorum yapamıyorum.».
- Restricción de no asesoramiento: el modelo no predice precios ni emite recomendaciones de inversión por diseño del ajuste.
- Modo de pensamiento (etiquetas think) nativo del base, pero no recomendado: debe desactivarse en inferencia.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso con Ollama, llama.cpp y, por extensión, cualquier runtime GGUF.
- No se documentan capacidades de código, matemáticas avanzadas, visión, audio, tool calling ni razonamiento multi-paso más allá del alcance descrito.

## Casos de uso

- Panel de análisis técnico en un producto financiero: el modelo recibe los valores de RSI, MACD, beta y demás indicadores por ticker y devuelve una frase de interpretación. Encaja porque su prompt de sistema y su formato de entrada están definidos para ese flujo exacto.
- Resumen en turco llano para inversores no técnicos: traducir una tabla de indicadores a una o dos frases comprensibles, sin jerga, gracias a que el ajuste se centró en «sade Türkçe».
- Inferencia local en CPU: con 1.22 GB en Q4_K_M, se puede ejecutar en portátiles sin GPU mediante Ollama o llama.cpp, lo que permite prototipos y demos sin coste de API.
- Asistente edukativo embebido en una plataforma de análisis: integrado como componente que verbaliza indicadores de una cartera BIST30, con rechazo explícito de preguntas fuera de dominio.
- Generación de comentarios automáticos en informes periódicos: dado un conjunto de observaciones de indicadores, producir textos breves reutilizables en PDFs o dashboards.
- Pruebas de evaluación de ajuste de dominio: sirve como referencia para comparar técnicas QLoRA sobre modelos de 2B con rechazo controlado y salida restrictiva.
- Despliegue mediante la API REST de Ollama o el endpoint de chat: la model card incluye un ejemplo funcional con `temperature: 0.3`, `top_p: 0.9`, `repeat_penalty: 1.1` y `num_predict: 256`.
- Por su alcance reducido y lenguaje, no se recomienda para asesoramiento financiero real, cumplimiento normativo ni decisiones de trading automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye tablas con MMLU, HumanEval, GSM8K ni métricas específicas del dominio BIST. El único ejemplo cualitativo documentado es la respuesta a «THYAO analiz: RSI(14): 78.3, Beta: 1.35», que produce: «RSI 78.3 ile aşırı alım bölgesine yakın, düzeltme gelebilir. THYAO'nin beta katsayısı 1.35 olup piyasadan daha volatil.»

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 1.22 GB, por lo que la inferencia cabe en torno a 1.5–2 GB de memoria, más el espacio de la ventana de contexto activa. No se aportan mediciones oficiales de VRAM en la model card.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM debería poder cargar el modelo; no se especifican pruebas en modelos concretos.
- CPU: la model card destaca explícitamente la inferencia «CPU-friendly» mediante Ollama o llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/BehlulBulca/qwen3.5-2b-turkish-finance-gguf --think=false`), `Modelfile` local con `ollama create`, llama.cpp (`llama-cli -hf ... --reasoning-budget 0`) y API REST de Ollama. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.
- Parámetros de generación sugeridos en la model card: `temperature 0.3`, `top_p 0.9`, `repeat_penalty 1.1`, `num_predict 256`; desactivar el modo de pensamiento con `--think=false` o `--reasoning-budget 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BehlulBulca/qwen3.5-2b-turkish-finance-gguf | 1.9B (texto) | 262K | Finanzas BIST30 en turco | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| unsloth/Qwen3.5-2B (base) | 2B | 262K | Generalista, multilingüe | Apache 2.0 (según base) | Pesos del modelo base |
| Qwen/Qwen3.5-2B | 2B | 262K | Generalista, multilingüe | Apache 2.0 (según model card) | Pesos originales |

La comparativa se limita al base declarado en la información disponible. No hay datos de rendimiento del ajuste frente a otros modelos financieros en turco, por lo que la comparación de calidad no es posible. La diferencia principal del ajuste es la especialización por prompt de sistema, el rechazo explícito de preguntas fuera de dominio y la salida sin razonamiento visible; el modelo original, en cambio, es generalista y activa pensamiento por defecto.

## Limitaciones y advertencias

- No es asesoramiento financiero: la model card advierte de que las salidas no constituyen recomendación de inversión, asesoría ni señales de trading. Es un proyecto educativo y de cartera técnica.
- Riesgo de alucinación: si se deja activado el modo de pensamiento, la model card indica que puede agotar el presupuesto de tokens o provocar alucinaciones. También puede generar interpretaciones erróneas si los valores numéricos de entrada están mal formateados.
- Alcance muy restringido: entrenado solo para interpretar indicadores del BIST30 en turco. Fuera de ese dominio responde con rechazo fijo; no es un modelo de código, matemáticas generales o conversación abierta.
- Idioma único: solo turco (`tr`). No se documenta soporte multilingüe.
- Dependencia del prompt de sistema y formato: requiere el prompt de sistema en turco y el formato `<TICKER> analiz:` seguido de pares indicador-valor; sin ellos el comportamiento puede degradarse.
- Ajuste con razonamiento vacío: el modelo puede emitir etiquetas think si no se pasa `--think=false` o `--reasoning-budget 0`; es imperativo desactivarlo en producción.
- Estado del repositorio: 0 descargas y 0 likes en la información disponible, sin benchmarks publicados ni verificación externa del rendimiento.
- Licencia Apache 2.0: permisiva para uso comercial según la información disponible, pero el autor no ofrece garantías de idoneidad financiera.
- Recuento de parámetros del repositorio sin verificar: no deben inferirse tamaño de pesos ni VRAM a partir de él más allá del tamaño de archivo указанного.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BehlulBulca/qwen3.5-2b-turkish-finance-gguf
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto (BIST Financial Analytics Platform): https://github.com/BehlulBulca/project
