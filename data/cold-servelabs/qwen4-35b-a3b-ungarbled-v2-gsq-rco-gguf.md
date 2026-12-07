# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF es una distribución cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. El modelo parte del checkpoint base de Qwen y le aplica una fusión de dos LoRA (la propia Ungarbled v1 de Cold-Serve Labs y la German-Fix de Max77788990) mediante concatenación de bloques de bajo rango en CPU, que se integra directamente sobre las cuantizaciones GSQ-RCO de ISTA-DASLab. El objetivo es corregir las fugas multilingües del modelo base (mezcla de idiomas y caracteres de otros alfabetos durante la generación) sin degradar el rendimiento en tareas de código, matemáticas o instrucciones.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de Qwen4, con aproximadamente 20.480 millones de parámetros reales según safetensors, y un diseño que incluye capas de atención completa, Gated DeltaNet (SSM), expertos enrutados GSQ-RCO y una cabeza de decodificación especulativa MTP integrada en la capa `blk.40`. El resultado es un modelo pensado para inferencia local y en servidores con llama.cpp y derivados, con tres niveles de cuantización (Q2_K_XL, IQ3_XXS e IQ3_S) que caben en GPUs de consumo de gama alta.

La relevancia actual del modelo radica en que combina tres piezas poco habituales: una corrección multilingüe verificada con métricas de fugas (de 64,0 % a 9,1 % en modo Thinking-HIGH), una fusión de LoRA con error de truncamiento de rango nulo y una preservación bit a bit de los tensores no modificados del modelo upstream, verificada mediante SHA-256. Está liberado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa, Gated DeltaNet (SSM), expertos enrutados GSQ-RCO y cabeza MTP de decodificación especulativa |
| Parametros totales | 20.480.458.752 (según safetensors); el nombre comercial indica 35B con 3B activos |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por cuantización más tabla n-gram PLE en shard 2) |

## Arquitectura y entrenamiento

El modelo es una fusión por concatenación de bloques de bajo rango ejecutada en CPU, que combina la LoRA Ungarbled v1 de Cold-Serve Labs (peso 1.0) con la LoRA German-Fix de Max77788990 (peso 1.0) y la integra directamente sobre las cuantizaciones GSQ-RCO de ISTA-DASLab. La fusión afecta a 251 tensores adaptados (311 módulos PEFT): 250 proyecciones del cuerpo no experto (atención completa, `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha` de Gated DeltaNet y `shared_expert`) fusionadas en F16, más `output.weight` (lm_head) fusionado en F32 para retener el delta exacto. Los 660 tensores no modificados del shard 1, incluidos los 256 expertos enrutados GSQ-RCO por capa, el `token_embd` en BF16, las hyper-connections, el indexer, las proyecciones PLE y la capa MTP `blk.40`, se verifican como bit-idénticos por SHA-256 respecto al upstream.

El entrenamiento original corresponde al modelo base Qwen4-35B-A3B de Qwen, sobre el que se aplican las LoRA de corrección. La innovación técnica principal es la corrección de fugas multilingües: en modo Thinking-HIGH las fugas bajan del 64,0 % al 9,1 % (0,0 % de fugas entre alfabetos CJK/Hangul), y en modo Thinking-OFF del 60,8 % al 15,2 % (0 de 125 fugas entre alfabetos). La decodificación especulativa MTP viene integrada en el propio GGUF, sin necesidad de pasar `--lora` en tiempo de ejecución. El modelo incorpora además una tabla n-gram PLE en shard 2 que se mapea en CPU sin consumir VRAM.

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino, con corrección específica de fugas de idioma y de alfabeto.
- Razonamiento en modo Thinking-HIGH y Thinking-OFF, con etiquetas think integradas en el modelo base.
- Generación de código: se reporta paridad exacta en HumanEval (164/164) respecto al modelo sin corregir.
- Matemáticas: paridad exacta en GSM8K (n=100, 94,0 %).
- Seguimiento de instrucciones: sin regresión estadísticamente significativa en IFEval (n=200).
- Generación creativa de HTML y renderizado Three.js sin regresión.
- Decodificación especulativa MTP integrada para acelerar la inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes multilingües en producción europea: el modelo corrige las fugas de idioma en alemán, francés y neerlandés, lo que lo hace adecuado para atención al cliente o generación de contenido donde la mezcla de idiomas sería inaceptable.
- Generación de texto en japonés: la corrección de fugas entre alfabetos CJK/Hangul (0,0 % en Thinking-HIGH) permite usar el modelo en aplicaciones dirigidas al mercado japonés sin que aparezcan caracteres chinos o coreanos espurios.
- Despliegue local en GPU de consumo: las cuantizaciones Q2_K_XL e IQ3_XXS ocupan entre 16,74 y 17,70 GiB, por lo que caben en tarjetas de 24 GB de VRAM con la tabla de embeddings en CPU.
- Evaluación de código en pipelines de CI: la paridad en HumanEval (164/164) permite usar el modelo como generador de código en pruebas automatizadas sin degradación respecto al base.
- Razonamiento matemático con contexto educativo: la paridad en GSM8K (94,0 %) lo hace válido para tutores o generadores de problemas resueltos en varios idiomas.
- Investigación sobre fusión de LoRA: el modelo sirve como referencia reproducible de concatenación de bloques de bajo rango con error de truncamiento nulo y verificación SHA-256, útil para estudiar técnicas de merge.
- Generación creativa web: la ausencia de regresión en HTML y Three.js permite usarlo para prototipado de interfaces o demos interactivas generadas por el modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| HumanEval | 164/164 | Paridad exacta con el modelo sin corregir |
| GSM8K (n=100) | 94,0 % | Empate exacto con el modelo sin corregir |
| IFEval (n=200) | Sin regresión significativa | No se reporta cifra exacta |
| Fugas multilingües Thinking-HIGH | 64,0 % → 9,1 % | Medido en alemán, francés, japonés y polaco zero-shot |
| Fugas multilingües Thinking-OFF | 60,8 % → 15,2 % | 0 de 125 fugas entre alfabetos |
| Fugas entre alfabetos CJK/Hangul | 0,0 % (Thinking-HIGH) | 0/125 en Thinking-OFF |

No se han publicado resultados de MMLU ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para GSQ-RCO-Q2_K_XL: ~15,7 GiB con `token_embd` en CPU; archivo de 16,74 GiB.
- VRAM estimada para GSQ-RCO-IQ3_XXS (recomendada): ~16,7 GiB; archivo de 17,70 GiB.
- VRAM estimada para GSQ-RCO-IQ3_S: ~17,6 GiB; archivo de 18,64 GiB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). Cabe en GPUs de consumo de 24 GB con la tabla n-gram PLE en CPU.
- La tabla n-gram PLE (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`, 20,27 GiB) se mapea en CPU sin consumir VRAM; también existe una versión BF16 de 38,15 GiB de ISTA-DASLab, compatible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime que soporte GGUF con decodificación especulativa MTP. Para vLLM se ofrece una LoRA PEFT o GGUF de runtime de 153,25 MiB que funciona sobre GGUF Q4–Q8.
- Latencia y throughput estimados: no disponible.
- Aviso de muestreo crítico: usar `presence_penalty=0.0` (o `--presence-penalty 0.0`) para evitar fugas hacia inglés o chino simplificado; el preset por defecto de Qwen4 usa 1.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF | 20,48B (3B activos) | no disponible | Apache-2.0 | GGUF | Corrección multilingüe y MTP integrado |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache-2.0 | safetensors | Modelo base sin corrección de fugas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF | Cuantización GSQ-RCO sin LoRA de corrección |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA | 35B (3B activos) | no disponible | Apache-2.0 | PEFT / GGUF LoRA | Versión ligera de la corrección, aplicable sobre Q4–Q8 |

## Limitaciones y advertencias

- El nombre comercial indica 35B, pero el recuento real en safetensors es de 20.480.458.752 parámetros; conviene no asumir el tamaño nominal.
- La corrección de fugas se ha validado en alemán, francés, japonés y polaco zero-shot; el comportamiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base Qwen4; no se documentan mitigaciones específicas.
- El uso de `presence_penalty` distinto de 0.0 reintroduce fugas de idioma y alfabeto.
- La longitud de contexto no está documentada en la información disponible.
- El modelo depende de la tabla n-gram PLE en shard 2 para el funcionamiento completo; sin ella el comportamiento puede diferir.
- Aunque la licencia es Apache-2.0, el modelo incorpora componentes de varios autores (Qwen, ISTA-DASLab, Max77788990) cuyas condiciones deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se documentan capacidades de tool calling, agentes o visión; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- LoRA ligera v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- LoRA Ungarbled v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- LoRA German-Fix: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Cuantización GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Research de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
