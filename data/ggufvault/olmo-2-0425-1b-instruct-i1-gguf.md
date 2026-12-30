# ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF

## Resumen

OLMo-2-0425-1B-Instruct-i1-GGUF es la version cuantizada en formato GGUF del modelo instructivo `allenai/OLMo-2-0425-1B-Instruct`, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 1.484.916.736 parametros (1,48 B) con arquitectura `Olmo2ForCausalLM`, pensado para generacion de texto conversacional en ingles y distribuido bajo licencia Apache 2.0.

Esta variante concreta aplica cuantizacion no lineal de tipo `IQ*` (IQ4_NL, IQ4_XS e IQ3_M) construida con llama.cpp sobre una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6`, que mezcla chat multi-turno, tool calling, razonamiento matematico y codigo. El objetivo es reducir el peso a ~1 GB para permitir inferencia local en CPU o GPU de gama baja con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia radica en que ofrece un modelo abierto y pequeno con ventana de contexto de 4.096 tokens, entrenado con RLVR sobre `allenai/RLVR-MATH`, y que en los benchmarks del modelo base alcanza un promedio de 42,7 puntos, por encima de alternativas de tamano similar como SmolLM2 1.7B (34,2) o Gemma 3 1B (38,3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo2ForCausalLM (transformer causal) |
| Parametros totales | 1.484.916.736 (1,48 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizacion no lineal con proteccion de tensores de salida/embedding en Q8_0); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en otro repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers como modelo base) |

## Arquitectura y entrenamiento

El modelo base es `allenai/OLMo-2-0425-1B-Instruct`, un transformer causal denso de 1,48 B de parametros con ventana de contexto de 4.096 tokens, derivado de la linea `allenai/OLMo-2-0425-1B-RLVR1`. El proceso de ajuste incluye SFT y DPO (los benchmarks distinguen OLMo 2 1B SFT, OLMo 2 1B DPO y OLMo 2 1B final), con entrenamiento de refuerzo verificado (RLVR) sobre el dataset `allenai/RLVR-MATH`.

La cuantizacion i1-GGUF de ggufvault emplea una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica proteccion de tensores de salida y de embedding en Q8_0 (`sota_protect`), lo que preserva la calidad en cuantizaciones de 4 y 3 bits. La plantilla de chat es de estilo Phi, embebida en `tokenizer.chat_template` y lista para `--jinja`, con tokens de parada `<|end|>` y `<|endoftext|>`.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno (system/user/assistant).
- Razonamiento matematico y resolucion de problemas de varios pasos, reforzado mediante RLVR sobre `allenai/RLVR-MATH`.
- Generacion de codigo, con calibracion especifica sobre instrucciones de Python (`python_code_instructions_18k_alpaca`).
- Seguimiento de instrucciones (IFEval elevado en el modelo base: 70,1).
- Soporte de tool calling / function calling en el perfil de calibracion, aunque la model card no documenta un protocolo de herramientas nativo.
- Generacion de texto en contextos de hasta 4.096 tokens.
- Modo conversacional instructivo con plantilla Phi y tokens EOS/EOT definidos.
- Sin soporte documentado de vision, audio, agentes multi-paso complejos ni modos de razonamiento explicitos (no se mencionan etiquetas think).

## Casos de uso

- Asistente local de bajo consumo: el modelo cabe en ~1,7 GB de RAM/VRAM con IQ4_NL, por lo que se puede ejecutar en portatiles sin GPU discreta mediante Ollama o llama.cpp para tareas de chat y resumen.
- Prototipado rapido de aplicaciones conversacionales: la plantilla Phi y los tokens de parada permiten integrar el modelo en pipelines de generacion con `--jinja` sin adaptaciones adicionales.
- Generacion asistida de codigo en entornos con restricciones de privacidad: al ser Apache 2.0 y caber en memoria, se puede desplegar en estaciones de trabajo sin enviar codigo a la nube.
- Tutor de matematicas basicas: el entrenamiento RLVR sobre RLVR-MATH lo hace adecuado para resolver problemas de aritmetica y algebra con explicaciones en ingles, dentro de la ventana de 4.096 tokens.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el repositorio documenta el corpus de calibracion y la proteccion de tensores, por lo que sirve como referencia para comparar IQ4_XS frente a Q4_K_M en tareas de chat.
- Filtrado y clasificacion ligera de texto: en tareas de una pasada (etiquetado, extraccion de entidades simples) el modelo de 1,48 B ofrece un coste de inferencia minimo en CPU.
- Base para fine-tuning experimental: al ser Apache 2.0 y de tamano reducido, se puede usar como punto de partida para ajustes con LoRA en un solo GPU consumer.

## Benchmarks y rendimiento

Los datos siguientes provienen del modelo base pre-cuantizacion (copiados en la model card desde `allenai/OLMo-2-0425-1B-Instruct`). No hay benchmarks especificos de las versiones cuantizadas.

| Modelo | Average | AlpacaEval 2 LC | BBH | DROP | GSM8K | IFEval | MATH | MMLU | Safety | PopQA | TruthQA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OLMo 1B 0724 | 24.4 | 2.4 | 29.9 | 27.9 | 10.8 | 25.3 | 2.2 | 36.6 | 52.0 | 12.1 | 44.3 |
| SmolLM2 1.7B | 34.2 | 5.8 | 39.8 | 30.9 | 45.3 | 51.6 | 20.3 | 34.3 | 52.4 | 16.4 | 45.3 |
| Gemma 3 1B | 38.3 | 20.4 | 39.4 | 25.1 | 35.0 | 60.6 | 40.3 | 38.9 | 70.2 | 9.6 | 43.8 |
| Llama 3.1 1B | 39.3 | 10.1 | 40.2 | 32.2 | 45.4 | 54.0 | 21.6 | 46.7 | 87.2 | 13.8 | 41.5 |
| Qwen 2.5 1.5B | 41.7 | 7.4 | 45.8 | 13.4 | 66.2 | 44.2 | 40.6 | 59.7 | 77.6 | 15.5 | 46.5 |
| OLMo 2 1B SFT | 36.9 | 2.4 | 32.8 | 33.8 | 52.1 | 50.5 | 13.2 | 36.4 | 93.2 | 12.7 | 42.1 |
| OLMo 2 1B DPO | 40.6 | 9.5 | 33.0 | 34.5 | 59.0 | 67.1 | 14.1 | 39.9 | 89.9 | 12.3 | 46.4 |
| OLMo 2 1B | 42.7 | 9.1 | 35.0 | 34.6 | 68.3 | 70.1 | 20.7 | 40.0 | 87.6 | 12.9 | 48.7 |

Segun la model card, la cuantizacion IQ4_NL supera a Q4_K_S de tamano similar, y la recomendada para descarga rapida es IQ4_XS (1,05 GB). No se publican cifras de perplejidad ni degradacion tras cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada con IQ4_NL: ~1,7 GB minimos segun la model card; el fichero ocupa 1,08 GB. IQ4_XS ocupa 1,05 GB. IQ3_M es una opcion aun mas ligera (tamano no disponible en la informacion proporcionada).
- Cabe en cualquier GPU consumer: tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) sobran; incluso puede ejecutarse en CPU en portatiles con 4-8 GB de RAM.
- GPU recomendadas: innecesarias para este tamano; si se busca mayor throughput, cualquier RTX de gama media o superior. A100/H100 no aportan ventaja practica.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags declaran `endpoints_compatible`. No se menciona soporte de vLLM ni TGI para este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Average | Licencia | Formato disponible |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (este) | 1,48 B | 4.096 | 42,7 | Apache 2.0 | GGUF (i1 y K-quants), transformers |
| SmolLM2 1.7B | 1,7 B | no disponible en la informacion proporcionada | 34,2 | no disponible en la informacion proporcionada | no disponible |
| Gemma 3 1B | 1 B | no disponible en la informacion proporcionada | 38,3 | no disponible en la informacion proporcionada | no disponible |
| Llama 3.1 1B | 1 B | no disponible en la informacion proporcionada | 39,3 | no disponible en la informacion proporcionada | no disponible |
| Qwen 2.5 1.5B | 1,5 B | no disponible en la informacion proporcionada | 41,7 | no disponible en la informacion proporcionada | no disponible |

OLMo 2 1B lidera en promedio y en GSM8K (68,3) entre los modelos de ~1 B, aunque pierde claramente en MATH (20,7) frente a Gemma 3 1B (40,3) y Qwen 2.5 1.5B (40,6), y en MMLU (40,0) frente a Qwen 2.5 1.5B (59,7) y Llama 3.1 1B (46,7).

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado para otros idiomas.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion propio de un modelo de 1,48 B sin herramientas de verificacion; los datos de MMLU (40,0) y TruthQA (48,7) indican fiabilidad factual moderada.
- Los benchmarks corresponden al modelo base sin cuantizar: la cuantizacion IQ4_XS e IQ3_M puede degradar la precision, especialmente en matematicas y seguimiento de instrucciones, aunque no se publican medidas de la perdida.
- No se documenta un protocolo nativo de tool calling ni soporte de agentes; la calibracion con datos de tool calling no garantiza esa capacidad.
- El modelo procede de la linea RLVR1; pueden persistir sesgos de los datos de entrenamiento del preentrenamiento de OLMo 2, no detallados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales, pero conviene revisar la model card del modelo base para condiciones de acceso al dataset RLVR-MATH.
- No hay garantias de rendimiento en produccion sin evaluaciones propias; el repositorio tiene 972 descargas y 1 like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Linea RLVR1: https://huggingface.co/allenai/OLMo-2-0425-1B-RLVR1
- Repositorio con Q8_0/Q6_K/Q5_K_M/Q4_K_M: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
