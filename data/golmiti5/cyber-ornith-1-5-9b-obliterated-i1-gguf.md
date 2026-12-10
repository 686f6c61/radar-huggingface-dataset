# golmiti5/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF

## Resumen

Cyber-Ornith-1.5-9B-OBLITERATED es un modelo de lenguaje de ~8.950 millones de parámetros (8,95 B) afinado para ciberseguridad, uso agéntico en terminal y razonamiento, desarrollado por DuoNeural. Esta ficha concreta corresponde a la publicación de golmiti5, que redistribuye los cuantizados GGUF del modelo base generados con imatrix por mradermacher. El modelo parte de una base Qwen (la etiqueta del repo indica `qwen3_5`) y ha sido ajustado mediante QLoRA con Unsloth sobre un conjunto de datasets especializados en ciberseguridad, comandos de shell, conversaciones agénticas y function calling.

El interés del modelo reside en su especialización vertical: en lugar de un asistente generalista, se orienta a tareas de análisis de seguridad, operación de terminal (CLI), razonamiento multi-paso y uso de herramientas. Su tamaño de 9 B lo sitúa en el rango que puede ejecutarse en GPUs de consumo con cuantización de 4 bits, lo que facilita despliegues locales para equipos de seguridad que no quieren enviar datos sensibles a APIs externas.

La licencia Apache 2.0 y la disponibilidad de pesos en formato GGUF (con una amplia matriz de cuantizaciones, desde IQ1_S de 2,8 GB hasta Q6_K) lo hacen accesible tanto para prototipado en portátiles como para despliegue en servidores. La información pública disponible es escasa en cuanto a benchmarks y detalles de entrenamiento, por lo que esta ficha marca explícitamente los datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen, etiqueta `qwen3_5`; detalles no disponibles) |
| Parámetros totales | 8.953.803.264 (~8,95 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; más fichero imatrix |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizados i1 con imatrix); el modelo base original en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de ~9 B de parámetros, derivado de la familia Qwen (la etiqueta del repositorio apunta a `qwen3_5`). El autor no publica detalles sobre el número de capas, cabezas de atención, dimensión oculta ni longitud de contexto nativa, por lo que estos datos deben considerarse no disponibles. El ajuste se realizó con QLoRA mediante Unsloth sobre el checkpoint base `DuoNeural/Cyber-Ornith-1.5-9B-OBLITERATED`, que a su vez es un fine-tune del modelo Qwen subyacente.

Los datos de entrenamiento combinan ocho datasets: `oi-uae/cyber-security` y `hotdogs/uka-cyber-dataset` (dominio de ciberseguridad), `trend-cybertron/Primus-Reasoning` y `open-thoughts/OpenThoughts3-1.2M` (razonamiento), `Lite-Coder/LiteCoder-Terminal-SFT` y `emirkaanozdemr/bash_command_data_6K` (terminal y comandos bash), `rajistics/openhands-synthetic-conversations` (conversaciones agénticas) y `NousResearch/hermes-function-calling-v1` (function calling). No se especifican el número total de tokens, la mezcla exacta ni si hubo fases de RLHF o DPO posteriores al SFT. La publicación de esta ficha es una redistribución de cuantizados GGUF generados con imatrix (weighted/imatrix quants) por mradermacher.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial énfasis en dominios técnicos de seguridad.
- Conocimiento especializado en ciberseguridad: análisis de vulnerabilidades, interpretación de logs, reconocimiento y respuesta a incidentes (según los datasets de entrenamiento).
- Operación de terminal y CLI: generación y explicación de comandos bash y flujos de shell.
- Function calling y tool use: entrenado explícitamente con `hermes-function-calling-v1`.
- Comportamiento agéntico: conversaciones sintéticas de OpenHands orientadas a tareas multi-paso con herramientas.
- Razonamiento estructurado: posible modo de razonamiento con etiquetas think (heredado de la base Qwen y de los datasets de reasoning); no confirmado en la documentación.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Análisis de logs de seguridad: el modelo puede procesar y resumir logs de servidores, firewalls o IDS, identificando patrones anómalos y proponiendo consultas de correlación, gracias a su entrenamiento en datasets de ciberseguridad.
- Asistente de operaciones en terminal: generación y explicación de comandos bash para tareas de administración, diagnóstico y automatización, apoyándose en los datasets de terminal y bash.
- Triaje de alertas SOC: clasificación y priorización de alertas con razonamiento multi-paso, integrable en pipelines que requieran function calling para consultar APIs de ticketing o SIEM.
- Agente de respuesta a incidentes: ejecución de flujos multi-paso (recogida de evidencia, aislamiento de hosts, verificación) mediante tool calling y conversaciones agénticas.
- Generación de scripts de hardening y auditoría: producción de scripts de configuración segura y comprobaciones de cumplimiento, con explicación de cada paso.
- Automatización de tareas de pentesting autorizado: borradores de comandos de reconocimiento y explotación en entornos de laboratorio, siempre bajo supervisión humana.
- Despliegue local en estaciones de trabajo de seguridad: al ser un modelo de 9 B con cuantizaciones de 4-5 bits, puede ejecutarse en GPUs de consumo manteniendo los datos dentro de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - IQ2/IQ3 (3,2-5,0 GB): ~4-6 GB de VRAM, apto para GPUs de 6-8 GB.
  - Q4_K_M (5,7 GB): ~7-8 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
  - Q5_K_M (6,4 GB): ~8-9 GB de VRAM.
  - Q6_K (no listado en el fragmento, típicamente ~7,5 GB): ~9-10 GB de VRAM.
  - FP16 (modelo base): ~18 GB de VRAM; requiere A100 40 GB, H100, L40S o RTX 4090 24 GB.
- GPUs recomendadas: RTX 4090 o RTX 3090 para FP16 y cuantizaciones altas; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4/Q5; A100/H100 para despliegue concurrente con vLLM.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2/IQ3 en GPUs de 6-8 GB hasta Q6_K en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI para el modelo base en safetensors (los GGUF no son compatibles con vLLM/TGI en su formato nativo).
- Latencia y throughput: no disponibles; dependen de la cuantización y del hardware. Como referencia cualitativa, un 9 B en Q4_K_M en una RTX 4090 suele superar las decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Ornith-1.5-9B-OBLITERATED (este) | ~8,95 B | no disponible | Ciberseguridad, terminal, agentic | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-7B-Instruct | ~7,6 B | 32 K (128 K con RoPE) | Generalista, código | Apache 2.0 | safetensors, GGUF |
| Llama-3.1-8B-Instruct | ~8,0 B | 128 K | Generalista, tool calling | Llama 3.1 Community | safetensors, GGUF |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32 K | Generalista | Apache 2.0 | safetensors, GGUF |

La comparación es aproximada: no hay benchmarks publicados de este modelo que permitan contrastar calidad frente a las alternativas generalistas. La ventaja diferencial es la especialización en ciberseguridad y terminal; la desventaja, la falta de datos de rendimiento y el soporte únicamente en inglés.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado y probablemente sea degradado.
- Riesgo de alucinación: como todo modelo de 9 B, puede inventar comandos, rutas, CVEs o procedimientos; en ciberseguridad esto es especialmente peligroso y exige validación humana.
- Sesgos: no documentados; los datasets de ciberseguridad y terminal pueden introducir sesgos hacia entornos Linux y patrones concretos de herramientas.
- Contexto: longitud no documentada; no se debe asumir una ventana larga sin verificarla experimentalmente.
- Uso dual: el modelo está entrenado para tareas ofensivas y defensivas; su uso debe limitarse a entornos autorizados y con supervisión.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del cumplimiento normativo y de las políticas de uso de los datasets subyacentes.
- Producción: no hay benchmarks ni evaluación de seguridad publicada; se recomienda evaluar exhaustivamente antes de desplegar en pipelines automatizados.
- Cuantizaciones muy bajas (IQ1, IQ2): degradación notable de calidad; para uso serio, Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/golmiti5/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/DuoNeural/Cyber-Ornith-1.5-9B-OBLITERATED
- Cuantizados estáticos de mradermacher: https://huggingface.co/mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-GGUF
- Página de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset `oi-uae/cyber-security`: https://huggingface.co/datasets/oi-uae/cyber-security
- Dataset `hotdogs/uka-cyber-dataset`: https://huggingface.co/datasets/hotdogs/uka-cyber-dataset
- Dataset `trend-cybertron/Primus-Reasoning`: https://huggingface.co/datasets/trend-cybertron/Primus-Reasoning
- Dataset `Lite-Coder/LiteCoder-Terminal-SFT`: https://huggingface.co/datasets/Lite-Coder/LiteCoder-Terminal-SFT
- Dataset `rajistics/openhands-synthetic-conversations`: https://huggingface.co/datasets/rajistics/openhands-synthetic-conversations
- Dataset `emirkaanozdemr/bash_command_data_6K`: https://huggingface.co/datasets/emirkaanozdemr/bash_command_data_6K
- Dataset `NousResearch/hermes-function-calling-v1`: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset `open-thoughts/OpenThoughts3-1.2M`: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
