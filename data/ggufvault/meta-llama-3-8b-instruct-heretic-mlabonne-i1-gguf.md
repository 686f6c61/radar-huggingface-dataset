# ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF

## Resumen

`ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato `IQ4_XS` generadas con llama.cpp a partir del modelo `lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne`, una variante "abliterated" (sin mecanismos de rechazo) de Llama 3 8B Instruct de Meta. Lo publica la cuenta ggufvault, especializada en empaquetar pesos cuantizados listos para inferencia local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es un transformer decoder-only de 8.030.261.248 parámetros (8,03 B) con una ventana de contexto de 8.192 tokens, entrenado originalmente para instrucciones en inglés y posteriormente modificado para reducir las tasas de rechazo en peticiones. La cuantización `IQ4_XS` con protección de tensores de salida y embeddings en `Q8_0` reduce el peso a 4,94 GB, lo que permite ejecutarlo en GPU de consumo con unos 6 GB de VRAM.

Su relevancia práctica reside en combinar un formato de despliegue universal (GGUF con plantilla de chat Llama 3 embebida, compatible con `--jinja`), un perfil de cuantización calibrado con un corpus híbrido de chat, tool calling, código y razonamiento matemático, y un comportamiento de rechazo muy reducido (6/100 frente a 98/100 del Llama 3 8B Instruct original según las cifras que cita la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, ~4,25 bpw) con tensores de salida y embeddings protegidos en Q8_0; Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (tambien safetensors/python en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Llama 3 8B Instruct, un transformer decoder-only con atención causal y normalización RMSNorm, del que se derivó una versión "heretic"/"abliterated" que elimina la dirección de rechazo en el espacio de activaciones. Sobre esa variante se han aplicado las cuantizaciones IQ* de llama.cpp, que usan una matriz de importancia (iMatrix) para asignar presupuesto de bits de forma no lineal y mantienen los tensores de salida y de embeddings en Q8_0 para limitar la degradación de perplejidad. El repositorio incluye el perfil `sota_protect` con corpus de referencia `bartowski_v6`.

La calibración se realizó con el corpus híbrido v6 de GGUFVault, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que equilibra conversación multiturno, function calling, razonamiento matemático y código Python. La model card no documenta el proceso de abliteración del modelo base ni los detalles del preentrenamiento y del ajuste por instrucciones originales de Llama 3, por lo que esos datos figuran como no disponibles en esta ficha.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat Llama 3 (tokens `<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>` y `<|eom_id|>`).
- Instrucciones y diálogo multi-turno con system prompt explícito.
- Razonamiento y resolución de problemas matemáticos básicos e intermedios, con corpus de calibración que incluye GSM8K.
- Generación de código y de instrucciones de programación en Python, apoyada en el corpus de calibración de código.
- Tool calling y function calling heredados del formato Instruct de Llama 3.
- Comportamiento con muy baja tasa de rechazo (6/100 rechazos en la evaluación citada por la model card), orientado a usos donde las restricciones de seguridad del modelo original resultan limitantes.
- Modo conversacional servido por llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No incluye visión, audio ni capacidades multimodales.

## Casos de uso

- Asistentes locales de conversación sin conexión: el GGUF IQ4_XS de 4,94 GB se ejecuta en una GPU de consumo con ~6 GB de VRAM y una plantilla de chat embebida, lo que permite desplegar un asistente privado en Ollama o LM Studio sin salida de datos a la nube.
- Investigación sobre seguridad y alineación: la variante abliterated, con 6/100 rechazos frente a 98/100 del Llama 3 8B Instruct original, sirve para estudiar qué contenidos permanecen bloqueados tras eliminar la dirección de rechazo y para auditar derivas de comportamiento.
- Redacción técnica y creativa sin filtros de seguridad: útil en entornos de autoría profesional (marketing, guiones, redacción técnica) donde las negativas automáticas del modelo original interrumpen el flujo de trabajo.
- Prototipado de agentes con tool calling: al conservar la plantilla Instruct de Llama 3 y soportar el formato de function calling, puede conectarse a herramientas locales mediante endpoints compatibles en llama.cpp u Ollama.
- Generación asistida de código para entornos sin red: el corpus de calibración incluye instrucciones de Python y el modelo mantiene capacidades de completado de código en una ventana de 8K tokens, suficiente para ficheros y funciones de tamaño medio.
- Evaluación comparativa de cuantizaciones: el repositorio permite contrastar IQ4_XS (~4,25 bpw) con las variantes K-quant del repositorio hermano para medir el impacto en calidad y velocidad sobre el mismo modelo base.
- Base para ajuste fino o LoRA experimental: al ser un modelo de 8B con licencia llama3, puede servir como punto de partida para experimentos de fine-tuning en inglés cuando se necesita un modelo pequeño de referencia.

## Benchmarks y rendimiento

La model card solo publica dos métricas del modelo base, antes de la cuantización:

| Metrica | Este modelo | meta-llama/Meta-Llama-3-8B-Instruct |
|---|---:|---:|
| Divergencia KL | 0,0799 | 0 (por definición) |
| Rechazos | 6/100 | 98/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, entre otros) del modelo cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada para inferencia con IQ4_XS: ~6,0 GB según la model card (fichero de 4,94 GB más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 (con margen amplio para contextos de 8K y mayor velocidad por token), A100/H100 solo en despliegues multi-cliente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~6-8 GB de VRAM dedicada; también en placas como RTX 3050 8 GB o laptops con 8 GB si se usa contexto reducido.
- Opciones de despliegue: llama.cpp (`llama serve` con `-hf`), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponible (no se publican mediciones concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil de rechazo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF | 8,03 B | 8.192 | 6/100 (citado) | llama3 | GGUF IQ4_XS, 4,94 GB |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | 98/100 (citado) | llama3 | Safetensors oficial en HF |
| ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF | 8,03 B | 8.192 | Igual al modelo base | llama3 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne | 8,03 B | 8.192 | 6/100 (citado) | llama3 | Safetensors en HF |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será pobre.
- La variante abliterated elimina barreras de seguridad, por lo que puede generar contenido sensible sin rechazarlo; no es apta para productos orientados al público sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 8B con ventana de 8.192 tokens, ante datos desactualizados o fuera de contexto.
- La cuantización IQ4_XS introduce pérdida adicional frente al modelo base en FP16, aunque los tensores de salida y embeddings estén protegidos en Q8_0.
- Licencia llama3: impone restricciones de uso (prohibición de usos descritos en la Llama 3 Community License, obligación de atribución y política de nombres de producto) y requiere revisión legal antes de uso comercial.
- No se han publicado evaluaciones de seguridad, sesgo ni calidad institucional del derivado abliterated; el corpus de calibración no incluye castellano.
- El repositorio solo publica el fichero IQ4_XS en esta edición i1-GGUF; para K-quants estándar hay que acudir al repositorio hermano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF/resolve/main/Meta-Llama-3-8B-Instruct-heretic-mlabonne.i1-IQ4_XS.gguf
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF
- Modelo base: https://huggingface.co/lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne
- Modelo original: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
