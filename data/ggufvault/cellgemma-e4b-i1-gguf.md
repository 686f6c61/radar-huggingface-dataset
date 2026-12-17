# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es una cuantización GGUF del modelo google/cellgemma-e4b, un modelo especializado en biología computacional orientado a datos de célula única (single-cell), transcriptómica, predicción de perturbaciones y expresión génica. La cuantización la publica ggufvault bajo el perfil i1-GGUF (iMatrix) y está pensada para ejecutarse localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 (arquitectura `Gemma4ForCausalLM`, variante `gemma4_text`) con 7.730.531.626 parámetros y una ventana de contexto de 131.072 tokens. La cuantización emplea métodos no lineales compactos (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con protección de tensores de salida y embeddings en `Q8_0`, calibrados con el corpus híbrido `bartowski_v6` que combina chat multi-turno, tool calling, razonamiento matemático y código.

Su relevancia radica en que permite desplegar un modelo de dominio biológico con contexto muy largo en hardware modesto, manteniendo la plantilla de chat oficial de Gemma 4 y la compatibilidad con el ecosistema de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`gemma4_text`) |
| Parametros totales | 7.730.531.626 (7,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con tensores de salida/embeddings en Q8_0); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Gemma4ForCausalLM` (familia `gemma4_text`) con 7,73 B de parámetros y soporte de contexto de 131.072 tokens. La cuantización se ha generado con llama.cpp aplicando cuantización no lineal `IQ*` y protección de tensores críticos (`sota_protect`), de modo que las capas de salida y los embeddings se mantienen en `Q8_0` para reducir la degradación de calidad.

La calibración usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración indicados son `--chunks 40` y `--chunk 512`, lo que supone aproximadamente 20.480 tokens de calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se aplicaron técnicas de RLHF o DPO.

La plantilla de chat es la Gemma 4 Turn Format, copiada de `google/gemma-4-E4B-it` (18.566 caracteres), con tokens de parada `<turn|>` y `<eos>`, y compatible con `--jinja`.

## Capacidades

- Generación de texto con contexto largo (hasta 131.072 tokens), adecuada para secuencias genómicas y perfiles de expresión extensos.
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre instrucciones de código Python.
- Tool calling y function calling, con plantilla de chat que incluye formateo de parámetros y bucles de herramientas.
- Conversación multi-turno con formato de turnos de Gemma 4.
- Dominio biológico: single-cell, transcriptómica, predicción de perturbaciones y expresión génica.
- Compatibilidad con agentes y razonamiento multi-paso a través de la plantilla de chat con soporte de herramientas.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de datos de célula única en local: el modelo puede procesar matrices de expresión génica y anotaciones de clústeres con hasta 128K tokens de contexto, permitiendo resumir experimentos completos sin truncar información.
- Predicción de perturbaciones génicas: uso como asistente para generar hipótesis sobre efectos de perturbaciones a partir de descripciones textuales de experimentos, integrándose en pipelines de biología computacional.
- Asistencia en transcriptómica: interpretación y redacción de informes sobre perfiles de expresión génica, con soporte de contexto largo para incluir múltiples genes y condiciones experimentales.
- Generación de código para bioinformática: gracias a la calibración con instrucciones de código Python, puede generar scripts de análisis (Scanpy, Seurat, etc.) y llamadas a herramientas mediante function calling.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al estar cuantizado en GGUF con IQ4/IQ3, puede ejecutarse en Ollama o LM Studio en equipos con GPU de consumo, facilitando prototipado biológico local.
- Integración en asistentes de laboratorio: mediante tool calling y plantilla Jinja, puede conectarse a APIs de bases de datos genómicas y orquestar consultas multi-paso.
- Chat multi-turno especializado: atención a consultas técnicas de biología molecular con contexto conversacional largo, usando la plantilla oficial de Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en IQ4_NL/IQ4_XS y 3-4 GB en IQ3_M, considerando 7,73 B de parámetros y protección Q8_0 en embeddings/salida. El tamaño del repo es de 18,3 GB, lo que incluye todas las variantes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones IQ4; A100/H100 no son necesarias pero permiten mayor throughput y contexto completo de 128K.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más para IQ4, y en 4-6 GB para IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints de la librería transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (este) | 7,73 B | 131.072 | apache-2.0 | GGUF en HF (ggufvault) |
| google/cellgemma-e4b | 7,73 B | 131.072 | apache-2.0 | safetensors en HF |
| ggufvault/cellgemma-e4b-GGUF | 7,73 B | 131.072 | apache-2.0 | GGUF K-quants estándar |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | safetensors en HF |

La comparativa se limita a variantes del mismo modelo base y a su linaje Gemma 4; no se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de dominio biológico, puede heredar sesgos de los datasets de entrenamiento del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; en contexto científico es especialmente crítico, por lo que las salidas deben validarse contra fuentes primarias.
- Limitaciones de contexto o idioma: el contexto máximo es de 131.072 tokens, pero el rendimiento en contextos muy largos puede degradarse; los idiomas soportados no están documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/cellgemma-e4b y de Gemma 4 por si imponen términos adicionales.
- Caveats para producción: las cuantizaciones IQ3_M pueden degradar la precisión en tareas numéricas o de razonamiento biológico; se recomienda IQ4_NL o IQ4_XS para uso científico. La calibración se hizo con un corpus generalista (chat, código, matemáticas) y no específicamente biológico, lo que puede afectar la fidelidad en el dominio.
- El modelo está etiquetado como `text-generation`; no se documentan capacidades multimodales ni de visión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje Gemma 4: https://huggingface.co/google/gemma-4-E4B-it
- Repo de K-quants estándar: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
