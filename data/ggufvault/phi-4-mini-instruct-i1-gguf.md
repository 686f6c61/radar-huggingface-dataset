# ggufvault/Phi-4-mini-instruct-i1-GGUF

## Resumen

Phi-4-mini-instruct-i1-GGUF es una reedición cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario ggufvault. El modelo original es un transformer causal de 3,84 mil millones de parámetros (arquitectura Phi3ForCausalLM) orientado a generación de texto, razonamiento y código, con una ventana de contexto de 131.072 tokens. Esta reedición aplica cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e importancia calibrada mediante iMatrix y el corpus bartowski_v6.

El interés de esta ficha radica en que ofrece variantes compactas (entre 2,17 GB y 2,49 GB) pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con protección de tensores de salida y embeddings en Q8_0 para preservar calidad. La licencia MIT del modelo base facilita su uso comercial. El repositorio acumula 1.252 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | multilingüe; etiquetados ar, zh, cs, da, nl, en, fi |
| Licencia | MIT |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

Datos adicionales del repositorio: tamaño total 7,0 GB, plantilla de chat Phi (423 caracteres, compatible con `--jinja`), tokens de parada `<|end|>` y `<|endoftext|>`, pipeline text-generation, librería transformers, región US, endpoints compatibles.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Phi-4-mini, con arquitectura Phi3ForCausalLM y 3,84B de parámetros densos. La model card de esta reedición no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de Microsoft y no se reproduce aquí.

La innovación de esta reedición es el proceso de cuantización: se emplean cuantizaciones no lineales IQ con importancia calibrada (iMatrix) y protección de tensores de salida y embeddings en Q8_0. La calibración usa el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matemático y código. Según la model card, IQ4_NL supera a Q4_K_S a tamaño similar e IQ3_M supera a Q3_K_M.

## Capacidades

- Generación de texto conversacional con plantilla de chat Phi.
- Razonamiento y matemáticas (calibración con GSM8K).
- Generación de código (calibración con instrucciones de Python).
- Soporte de tool calling / function calling vía plantilla Jinja con etiquetas de herramienta.
- Capacidades multilingües: inglés, árabe, chino, checo, danés, neerlandés y finés.
- Ventana de contexto de 128K tokens para conversaciones y documentos extensos.
- Compatible con endpoints OpenAI (llama.cpp serve, Ollama, LM Studio).
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de 131.072 tokens, suficiente para incluir historial extenso y documentación de producto sin truncar.
- Asistente de código en local: con cuantización IQ4_XS (2,39 GB) puede ejecutarse en un portátil con GPU de 4-6 GB y usarse en autocompletado o generación de funciones Python, apoyado en la calibración con `python_code_instructions`.
- Automatización de agentes con tool calling: la plantilla Phi con etiquetas de herramienta permite integrar el modelo en flujos que invocan APIs externas o herramientas locales.
- Razonamiento matemático asistido: útil para resolver problemas de aritmética y álgebra paso a paso en entornos educativos o de análisis, con la calibración GSM8K como referencia.
- Procesamiento de documentos largos en local: la ventana de 128K permite resumir o extraer información de contratos, informes o transcripciones sin servicios en la nube.
- Despliegue en borde o sin conexión: al ser GGUF y licencia MIT, puede empaquetarse en aplicaciones de escritorio (LM Studio, Jan) o en contenedores con Ollama para uso offline en entornos con requisitos de privacidad.
- Chat multilingüe: soporte etiquetado para árabe, chino, checo, danés, neerlandés y finés, adecuado para asistentes en mercados europeos y de Oriente Medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica comparaciones cualitativas de cuantización (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M) sin cifras numéricas.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización: IQ3_M ~2,8 GB; IQ4_XS ~3,0 GB; IQ4_NL ~3,1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090) puede ejecutar IQ4_XS; para contexto largo (128K) se recomienda al menos 8-12 GB por el KV cache.
- Cabe en GPU consumer: sí, en tarjetas de 4 GB o más con cuantizaciones IQ4_XS o IQ3_M; en CPU con RAM suficiente también es viable.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama, LM Studio, Jan, Open WebUI; compatible con `--jinja` y `-fa auto`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el repositorio completo ocupa 7,0 GB, pero solo es necesario descargar el archivo GGUF de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-4-mini-instruct-i1-GGUF (este) | 3,84B | 128K | MIT | GGUF en Hugging Face |
| microsoft/Phi-4-mini-instruct (base) | 3,84B | 128K | MIT | safetensors en Hugging Face |
| ggufvault/Phi-4-mini-instruct-GGUF (K-quants) | 3,84B | 128K | MIT | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es el esquema de cuantización (IQ con iMatrix frente a K-quants estándar) y el tamaño resultante.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo base de Microsoft puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de 3,84B; las cuantizaciones de 3 bits (IQ3_M) pueden incrementar errores en tareas sensibles a precisión.
- Limitaciones de contexto o idioma: aunque se etiquetan siete idiomas, el inglés es el idioma principal; el rendimiento en el resto no está cuantificado.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; verificar los términos del modelo base de Microsoft por si añaden condiciones adicionales.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS priorizan tamaño sobre fidelidad; para tareas críticas se recomienda IQ4_NL o las K-quants del repositorio separado. La ventana de 128K exige VRAM adicional por el KV cache.
- La model card no detalla el dataset de entrenamiento original ni resultados de evaluación, lo que dificulta validar el impacto real de la cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS recomendado: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ3_M.gguf
