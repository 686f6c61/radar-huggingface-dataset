# ggufvault/Foundation-Sec-8B-i1-GGUF

## Resumen

Foundation-Sec-8B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Foundation-Sec-8B, un modelo de lenguaje especializado en ciberseguridad desarrollado por fdtn-ai. Esta version concreta ha sido cuantizada por ggufvault utilizando el metodo iMatrix (cuantizacion no lineal compacta con proteccion de tensores de salida y embeddings en Q8_0), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.

El modelo base deriva de la arquitectura Llama 3.1 8B (LlamaForCausalLM) con 8.031 millones de parametros y una ventana de contexto de 131.072 tokens. Su especializacion en ciberseguridad lo hace relevante para tareas de analisis de amenazas, inteligencia de amenazas (CTI) y evaluacion de riesgos, donde supera a Llama 3.1 8B en benchmarks especificos del dominio.

Esta publicacion ofrece dos variantes de cuantizacion (IQ4_NL e IQ4_XS) con tamanos de 5,15 GB y 4,94 GB respectivamente, pensadas para despliegue local con requisitos de VRAM moderados (en torno a 6 GB), manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.031.309.888 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en otro repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1, con 8,03B de parametros y una ventana de contexto maxima de 131.072 tokens. La arquitectura corresponde a LlamaForCausalLM, la misma que emplea Llama 3.1 8B de Meta, sobre la que fdtn-ai ha realizado un ajuste especifico para el dominio de ciberseguridad.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando calibracion iMatrix sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada combina chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Las cuantizaciones IQ aplican proteccion de tensores de salida y embeddings en Q8_0 (`sota_protect`) para preservar la precision en capas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada de su dataset de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento y cadena de pensamiento.
- Especializacion en ciberseguridad: analisis de inteligencia de amenazas (CTI), evaluacion de riesgos y tareas de seguridad ofensiva y defensiva.
- Soporte de tool calling / function calling, segun la calibracion multi-dominio empleada y la herencia de Llama 3.1.
- Capacidad de agentes y razonamiento multi-paso, heredada de la arquitectura Llama 3.1.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Generacion de codigo, reforzada por la inclusion de instrucciones de codigo Python en el corpus de calibracion.
- Capacidades matematicas basicas con cadena de pensamiento, segun la calibracion con GSM8K.
- Capacidades multilingues limitadas: el modelo esta etiquetado unicamente para ingles.

## Casos de uso

- Analisis de inteligencia de amenazas (CTI): el modelo puede procesar informes extensos de amenazas y extraer indicadores, tacticas y procedimientos (TTPs) gracias a su ventana de 131.072 tokens y su ajuste especifico en el dominio.
- Asistente de triaje de alertas de seguridad: integrado via llama.cpp u Ollama, puede clasificar y priorizar alertas de SIEM en un flujo local sin enviar datos sensibles a la nube.
- Generacion y revision de codigo seguro: el soporte de tool calling y la calibracion con instrucciones de codigo permiten usarlo en pipelines de revision de codigo para detectar patrones inseguros.
- Evaluacion de riesgos y cumplimiento: el modelo puede redactar analisis de riesgo y resumenes de vulnerabilidades a partir de documentacion tecnica larga, aprovechando el contexto extendido.
- Automatizacion de respuesta a incidentes: como agente multi-paso, puede encadenar consultas a herramientas (function calling) para recopilar evidencia y proponer pasos de contencion.
- Despliegue local en entornos air-gapped: al ser GGUF y caber en GPUs de consumo, es adecuado para equipos de seguridad que requieren inferencia totalmente local sin conexion externa.
- Educacion y formacion en ciberseguridad: puede generar explicaciones y escenarios de practica en ingles para entrenamiento de analistas.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base antes de la cuantizacion, copiados de la model card de fdtn-ai/Foundation-Sec-8B:

| Benchmark | Foundation-Sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---|---|---|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL e IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB minimos para IQ4_NL y ~6,0 GB para IQ4_XS (segun la model card).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano, caben en GPUs de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de ejecucion: la model card recomienda offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa auto`); con contexto de 32.768 tokens se sugiere `-c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B (este, cuantizado) | 8,03B | 131.072 | Ciberseguridad (base Llama 3.1 8B) | Apache 2.0 | GGUF en este repo; pesos originales en fdtn-ai/Foundation-Sec-8B |
| Llama 3.1 8B | 8,03B | 131.072 | Generalista | Llama 3.1 Community License | Pesos oficiales en meta-llama/Llama-3.1-8B |
| Llama 3.1 70B | 70B | 131.072 | Generalista | Llama 3.1 Community License | Pesos oficiales en meta-llama/Llama-3.1-70B |

En los benchmarks de dominio de ciberseguridad disponibles, Foundation-Sec-8B supera a Llama 3.1 8B en CTI-MCQA (67,39 frente a 64,14) y CTI-RCM (75,26 frente a 66,43), y se acerca a Llama 3.1 70B en CTI-MCQA (67,39 frente a 68,23) y lo supera en CTI-RCM (75,26 frente a 72,66), con un coste computacional muy inferior.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Llama 3.1, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; en tareas de seguridad, las salidas deben verificarse antes de tomar decisiones operativas.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base hereda la licencia Llama 3.1 Community License en su linaje; conviene revisar las condiciones de Meta para usos derivados.
- Caveats de cuantizacion: las cuantizaciones de 4 bits (IQ4_NL, IQ4_XS) introducen perdida de precision frente a los pesos originales; para tareas criticas se recomienda validar el rendimiento en el dominio concreto.
- Especializacion: el ajuste en ciberseguridad puede degradar el rendimiento en tareas generalistas frente a Llama 3.1 8B.
- Contexto: aunque la ventana es de 131.072 tokens, el uso practico de contextos muy largos aumenta el consumo de memoria y reduce el throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Linaje upstream (Llama 3.1 8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- Cuantizaciones K-quant estaticas: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (OpenHermes-2.5): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (GSM8K): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (Python code instructions): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
