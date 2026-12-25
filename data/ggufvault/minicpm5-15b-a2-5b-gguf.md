# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el propio nombre del modelo. Emplea la arquitectura `MiniCPM5MoEForCausalLM` y soporta una ventana de contexto de hasta 524.288 tokens, lo que lo sitúa entre las opciones de contexto largo mas agresivas de su categoria de tamano.

Esta ficha corresponde a la version cuantizada en formato GGUF elaborada por ggufvault, un tercero que convierte los pesos originales a cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) mediante llama.cpp. El objetivo es facilitar el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos.

Su relevancia actual radica en la combinacion de tres factores: arquitectura MoE con solo 2.500 millones de parametros activos (coste de inferencia bajo pese a los 15.000 millones totales), contexto de 512K tokens y soporte explicito de tool calling mediante plantilla ChatML preparada para modo pensamiento (etiquetas think) y ejecucion multi-paso de herramientas. La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (`minicpm5_moe`), mezcla de expertos |
| Parametros totales | 15.002.556.640 (15,00 B) |
| Parametros activos | ~2,5 B (segun denominacion A2.5B) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (`minicpm5_moe`) con 15.000 millones de parametros totales y unos 2.500 millones activos por token. La cuantizacion GGUF de ggufvault conserva esa estructura MoE y se genero con llama.cpp mediante conversion K-Quant estatica. La calibracion empleo el corpus `bartowski_v6` en su variante GGUFVault v6 Hybrid (chat, tool calling, codigo y cadena de pensamiento), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). Existe ademas un repositorio hermano con iQuants ponderados por iMatrix (`ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF`).

Los datos de entrenamiento del modelo base, segun los metadatos de la model card, incluyen `openbmb/Ultra-FineWeb`, `openbmb/UltraX-Preview`, `openbmb/Ultra-FineWeb-L3`, `openbmb/UltraData-Math`, `openbmb/UltraData-Code` y `openbmb/UltraData-SFT-2605`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion porcentual de cada dataset, ni si se aplicaron fases de RLHF o DPO. La plantilla de chat es ChatML de estilo Qwen, preparada para modo pensamiento y con soporte de Jinja (`--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del `generation_config.json` son `temperature=1.0` y `top_p=0.95`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` / `<|im_start|>`.
- Razonamiento en modo pensamiento, con plantilla "Thinking-Ready" que admite etiquetas think.
- Tool calling y function calling: la plantilla admite definiciones de herramientas en bloques `<tools>` y devolucion de llamadas en objetos tool_call con nombre y argumentos.
- Ejecucion multi-paso de herramientas, con deteccion de respuestas de herramienta (`<tool_response>`) en la plantilla Jinja.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos, repositorios de codigo o historiales de conversacion largos.
- Capacidades matematicas y de codigo, reflejadas en los datasets de entrenamiento (UltraData-Math, UltraData-Code) y en el corpus de calibracion (gsm8k, instrucciones de codigo Python).
- Multilingue limitado a ingles y chino.
- Despliegue en entornos de borde y on-device gracias a la cuantizacion GGUF y al bajo numero de parametros activos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial extenso gracias a sus 524.288 tokens de contexto, evitando truncar interacciones largas; la plantilla ChatML con tokens de parada claros simplifica la integracion en backends de chat.
- Agentes con uso de herramientas: la plantilla Jinja admite definiciones de herramientas en `<tools>` y respuestas en tool_call, ademas de cadenas multi-paso con `<tool_response>`, lo que permite construir agentes que consulten APIs, bases de datos o buscadores.
- Asistente de codigo en local: con 15.000 millones de parametros totales y 2.500 millones activos, puede ejecutarse en estaciones de trabajo con GPU de consumo para autocompletado, explicacion de codigo y generacion de tests, sin enviar codigo propietario a la nube.
- Analisis de documentos largos: la ventana de 512K tokens permite procesar libros, contratos o informes completos en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas sobre el documento.
- Razonamiento matematico asistido: el entrenamiento incluye UltraData-Math y la calibracion incorpora gsm8k, por lo que es adecuado para resolver problemas paso a paso en modo pensamiento.
- Despliegue en dispositivos de borde: las cuantizaciones Q4_K_M y Q6_K reducen el peso en disco y memoria, permitiendo ejecucion en portatiles con GPU integrada o en servidores pequenos con llama.cpp u Ollama.
- Prototipado rapido en LM Studio y Open WebUI: los ficheros GGUF se cargan directamente en estas interfaces sin conversion adicional, lo que acelera la evaluacion interna de casos de uso antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (15,00 B parametros totales): Q8_0 en torno a 16 GB; Q6_K en torno a 13-14 GB; Q5_K_M en torno a 11-12 GB; Q4_K_M en torno a 9-10 GB. Son estimaciones basadas en el tamano de los pesos, sin incluir la cache KV, que crece con el contexto.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q8_0 y Q6_K con contextos medios; RTX 3090 o 4080 para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con Q4_K_M y contexto moderado, en GPUs de 12 GB como RTX 3060 o 4070.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card no menciona vLLM ni TGI para esta version GGUF, aunque el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El bajo numero de parametros activos (~2,5 B) sugiere throughput alto respecto a modelos densos de 15 B, pero no hay cifras publicadas en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B GGUF (este) | 15,00 B totales / ~2,5 B activos | 524.288 tokens | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | MoE, tool calling, en/zh |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,00 B totales / ~2,5 B activos | 524.288 tokens | Apache 2.0 | safetensors | Modelo original en transformers |
| ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF | 15,00 B totales / ~2,5 B activos | 524.288 tokens | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo, cuantizacion iMatrix |

No se han proporcionado datos de rendimiento comparativo con otros modelos de la misma categoria, por lo que no es posible establecer comparaciones cuantitativas frente a alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente con corpus en ingles y chino (Ultra-FineWeb y derivados), es previsible un sesgo hacia esos idiomas y sus contextos culturales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas de fidelidad en los datos disponibles.
- Limitaciones de idioma: solo se declaran ingles y chino; el castellano no esta soportado oficialmente y su rendimiento sera inferior.
- Limitaciones de contexto: aunque la ventana nominal es de 524.288 tokens, el rendimiento real en contextos muy largos depende de la cache KV y de la cuantizacion elegida; en Q4_K_M con contexto completo la memoria necesaria puede superar la de GPUs de consumo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no impone restricciones adicionales conocidas.
- Caveats para produccion: esta es una cuantizacion de terceros (ggufvault), no la publicacion oficial de OpenBMB; para cargas criticas conviene validar la fidelidad frente al modelo base en safetensors. Las cuantizaciones K-Quant estaticas pueden degradar mas que las iQuant en tareas de codigo y matematicas. La plantilla ChatML con modo pensamiento requiere `--jinja` en llama.cpp para funcionar correctamente. Los valores de muestreo por defecto (`temperature=1.0`, `top_p=0.95`) pueden no ser optimos para todas las tareas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio iQuant hermano: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
