# jiwonl/monbe-340m

## Resumen

monbe-340m (también identificado como DeepSeekStyle500M_5090) es un modelo de lenguaje híbrido de 339,9 millones de parámetros desarrollado por el usuario jiwonl, orientado prioritariamente al coreano y entrenado desde cero, con post-entrenamiento posterior. Combina 11 etapas híbridas que integran bloques Mamba, atención MLA (Multi-head Latent Attention) con RoPE y FFN SwiGLU, además de tres cabezas de borrador MTP independientes para decodificación especulativa. El autor indica que el entrenamiento completo costó aproximadamente 19 dólares en tiempo de GPU alquilada.

El modelo resuelve el problema de disponer de un LM coreano-first de tamaño pequeño y arquitectura no Transformer estándar, con un pipeline de post-entrenamiento completo (SFT, OPD, DPO, RL con STaR+DAPO, realineado MTP y QAT INT8/INT4). Su relevancia reciente radica en la versión v1.5 (26 de diciembre de 2026), que corrige un sesgo fuerte hacia la generación de código detectado en v1.0 y realinea las cabezas MTP sobre datos de chat limpios.

La longitud de contexto es de 2.048 tokens, el vocabulario de 32.768 tokens y los pesos se distribuyen en formato PyTorch (.pt) en bf16. No es un AutoModel de `transformers`: requiere el código de modelo incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 11 etapas de Mamba + RoPE MLA (Multi-head Latent Attention) + SwiGLU FFN, con RMSNorm y residuales |
| Parametros totales | 339.889.024 (~340M): backbone 307.239.808 + 3 bloques MTP 32.649.216 (9,61%) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | QAT INT8 e INT4 (ficheros `deepseek_500m_qat_int8.pt`, `deepseek_500m_qat_int4.pt`, `deepseek_500m_int8_export.pt`); pesos base en bf16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` en bf16 (.pt); 746.824.863 bytes para v1.5; repo de 17,4 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en 11 etapas híbridas, cada una compuesta por un bloque Mamba (d_state=16, d_conv=4, expand=2, dos capas residuales por etapa, 22 en total), seguido de atención MLA con RoPE (16 cabezas de 64 dimensiones, longitud máxima 2.048) y un FFN SwiGLU con dimensión oculta 2.816. La atención MLA emplea KV latente comprimido (`kv_down` de 1024 a 256, `k_up`/`v_up` de 256 a 1024). El modelo tiene d_model=1024 y una cabeza de salida Linear(1024→32768) con pesos compartidos con el embedding de tokens (33,6M). Las tres cabezas MTP (`IndependentDraftBlock`) concatenan 2048→1024 con SiLU, aplican MLA con 8 cabezas y latente 128, y un FFN SwiGLU de 2048; se entrenan con pérdida auxiliar de peso 0,15 y se realinean en v1.5 con 500 pasos y backbone congelado.

El entrenamiento de v1.0 incluyó 14.000 pasos de preentrenamiento y 2.000 pasos de SFT sobre datos con etiquetas think (formato `<생각>`), seguido de seis etapas de post-entrenamiento: OPD, DPO, RL (STaR+DAPO), OPD de chat coreano, realineado MTP y QAT INT8/INT4. El SFT original mezcló 8.000 prompts de código en inglés de Magicoder con 4.000 instrucciones de KoAlpaca, lo que provocó un sesgo hacia el código. La v1.5 reinicia el SFT desde el checkpoint `checkpoints/step14000.pt` con un conjunto limpio de chat diario coreano e inglés, con 0% de código, preguntas de respuesta corta y terminación en `<EOS>`. El tokenizador (`deepseek_500m_tok.json`, Hugging Face `tokenizers`) tiene 32.768 tokens; el token EOS es `<|endoftext|>` (id 4).

## Capacidades

- Generación de texto en coreano e inglés con formato de chat de pregunta-respuesta (`질문:` / `답변:`).
- Conversación diaria, small talk, presentaciones, agradecimientos y expresiones cotidianas (según los datos de entrenamiento v1.5).
- Sentido común y definiciones simples; aritmética básica (el propio autor cita ejemplos como "1+1" y la capital de Corea del Sur).
- Formato de continuidad con parada explícita en `<|endoftext|>` (el SFT v1.5 enmascara la pérdida solo a la respuesta).
- Decodificación especulativa mediante tres cabezas MTP independientes.
- Cuantización QAT INT8/INT4 disponible para despliegue con menor huella de memoria.
- Motor de inferencia en Rust con `wgpu` (compatible con AMD Radeon RX 7800 XT) y script de CPU en PyTorch puro con `mambapy`.
- No dispone de tool calling, function calling, capacidades de visión, audio ni modo de razonamiento (thinking) operativo en v1.5; v1.0 usaba etiquetas think pero la v1.5 las elimina.

## Casos de uso

- Chatbot coreano de dominio acotado: el modelo responde preguntas cortas de daily chat con terminación limpia en `<|endoftext|>`, adecuado para asistentes conversacionales simples en coreano donde se requiera baja latencia y poco tamaño de modelo.
- Generación de texto en inglés para respuestas breves: la v1.5 fue filtrada para inglés ASCII sin código, permitiendo respuestas cortas de definición y sentido común.
- Prototipado de investigación en arquitecturas híbridas: sirve como referencia reproducible de Mamba + MLA + SwiGLU con MTP y QAT, útil para estudiar decodificación especulativa sin depender de un Transformer estándar.
- Inferencia en GPU de gama de consumo AMD: con el motor Rust + wgpu, el modelo puede mantener todo el peso en VRAM de una RX 7800 XT a 95,5 tok/s, adecuado para pruebas en estaciones de trabajo con GPUs AMD.
- Evaluación de QAT: los ficheros INT8/INT4 permiten comparar calidad y tamaño frente al BF16 en pipelines de despliegue experimental.
- Generación de respuestas para datasets coreanos de preguntas de conocimiento breve: el modelo está ajustado a respuestas cortas (10-260 caracteres) filtradas de KoAlpaca y datos manuales.
- Baseline educativo para estudiar sesgos de SFT: la comparativa v1.0 vs v1.5 documentada por el autor muestra cómo la composición del dataset de SFT afecta a la generación de código y a las etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor declara explícitamente que no se ha ejecutado evaluación con MMLU, KoBEST ni HumanEval. La única evidencia de rendimiento publicada es:

| Prueba | Resultado | Condiciones |
|---|---|---|
| Test greedy v1.5 | 10/10 prompts respondidos en 1-2 frases limpias; 10/10 terminan en `<\|endoftext\|>`; 0 bloques de código; 0 etiquetas think | 10 prompts de chat coreano/inglés |
| Test greedy v1.0 (antes) | 7/10 respuestas divagantes, con etiquetas think o código | Mismos prompts |
| Throughput motor Rust (wgpu) | 95,5 tok/s; 256 tokens en 2,7 s | AMD Radeon RX 7800 XT, pesos residentes en VRAM |
| Throughput inicial del esqueleto Rust | 4,9 tok/s (mejora de 19,5×) | AMDA Radeon RX 7800 XT |

## Requisitos de hardware

- VRAM estimada: el peso bf16 de la v1.5 ocupa aproximadamente 746,8 MB (fichero .pt), con parte del total del repo (17,4 GB) correspondiente a checkpoints de pretrain, SFT, post-entrenamiento y QAT. Los ficheros INT8 e INT4 reducen el peso en inferencia.
- GPU recomendadas: el autor reporta ejecución completa en VRAM de una AMD Radeon RX 7800 XT con el motor Rust + wgpu. Para el código PyTorch (`inference_cpu.py`) se puede ejecutar en CPU; para entrenamiento se usaron kernels CUDA de `mamba_ssm` (versión 2.3.2.post1).
- Cabe en GPU de consumidor: sí, por el tamaño (~340M parámetros); el autor lo ejecuta en una GPU de gama de consumidor AMD Radeon RX 7800 XT.
- Opciones de despliegue: motor Rust propio con kernels WGSL (wgpu), `inference_cpu.py` con `mambapy==1.2.0` en CPU, y el código de modelo PyTorch `model_def.py`. No es compatible con `transformers` AutoModel; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 95,5 tok/s en RX 7800 XT con el motor Rust; no se reportan latencias de PyTorch en GPU ni en CPU.

## Comparativa con modelos similares

No disponible. El autor no proporciona comparativas con otros modelos en la información disponible y no hay datos de benchmarks que permitan comparar frente a alternativas del mismo rango de tamaño.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluación estándar (MMLU, KoBEST, HumanEval); el único respaldo de calidad son 10 pruebas greedy documentadas por el autor.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribución.
- El contexto es de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas limitados a coreano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación no medido; el ajuste a respuestas cortas de chat puede producir contestaciones insuficientes en preguntas complejas.
- El SFT v1.0 tenía sesgo fuerte hacia código y etiquetas think; aunque la v1.5 lo corrige, el sesgo de los datos de preentrenamiento (14.000 pasos) no se ha analizado.
- Los datos de SFT v1.5 incluyen respuestas filtradas de KoAlpaca y Alpaca, con posible presencia de sesgos de esas fuentes.
- No soporta tool calling ni function calling; no apto para flujos de agentes.
- Requiere código de modelo propio; sin integración nativa con `transformers`, lo que complica su uso en ecosistemas estándar.
- El MTP solo se ha realineado durante 500 pasos en v1.5; el rendimiento de la decodificación especulativa con las cabezas realineadas no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiwonl/monbe-340m
- Fichero de pesos v1.5 (recomendado): `posttrain/v1_5/monbe_340m_v1_5_mtp.pt` (dentro del repositorio de Hugging Face)
- Fichero de pesos v1.0 SFT: `deepseek_500m_final.pt`
- Ficheros post-entrenamiento BF16: `posttrain/qat/deepseek_500m_bf16_original.pt`
- Ficheros QAT INT8/INT4: `posttrain/qat/deepseek_500m_qat_int8.pt`, `posttrain/qat/deepseek_500m_qat_int4.pt`, `posttrain/qat/deepseek_500m_int8_export.pt`
- Checkpoints de preentrenamiento: `checkpoints/step1000.pt` … `step14000.pt`, `sft_step500…2000.pt`
- Tokenizador: `deepseek_500m_tok.json` (Hugging Face `tokenizers`)
- Código de inferencia CPU: `inference_cpu.py` (dependencia `mambapy==1.2.0`)
- Código del modelo: `model_def.py`
- Datos de SFT v1.5: `v1_5_data/clean_ko_en_chat.jsonl`
- Dependencia de entrenamiento Mamba: `mamba_ssm` 2.3.2.post1
- No se han encontrado paper, blog, repositorio de GitHub ni demo pública en la información disponible.
