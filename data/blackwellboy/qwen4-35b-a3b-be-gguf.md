# BlackwellBoy/Qwen4-35B-A3B-BE-GGUF

## Resumen

Qwen4-35B-A3B-BE-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BlackwellBoy bajo el nombre "Blackwell Edition". Se trata de una variante "uncensored" (etiquetada como "heretic" en los tags) del modelo base, distribuida como un único archivo GGUF de 31,8 GB en cuantización IQ4_XS. El modelo base cuenta con 35 000 millones de parámetros totales con arquitectura de mezcla de expertos (MoE) y solo 3000 millones de parámetros activos por token.

La propuesta central de esta publicación no es el modelo en sí, sino un empaquetado y una configuración de offload de expertos optimizada para ejecutar un modelo de 35B en tarjetas gráficas de consumo de 8, 12 y 16 GB, apoyándose en RAM del sistema y en lectura desde SSD. El autor proporciona scripts de instalación, builds de llama.cpp y tablas de flags medidas para cada configuración de VRAM y RAM.

Es relevante para desarrolladores que quieran desplegar un modelo MoE grande en hardware modesto con velocidades de generación de 47 a 75 tok/s, a costa de requerir 32 GB de RAM, 35 GB de SSD libre y un flujo de instalación específico. Los pesos del modelo base están publicados con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con capas DeltaNet y expertos compartidos (segun la model card) |
| Parametros totales | 56 376 690 560 (dato de safetensors); la model card indica 35B, con 3B activos por token |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | Hasta 256K en GPU de 16 GB; 128K en 12 GB; 64K en 8 GB (medido con el prompt lleno) |
| Tipos de cuantizacion | IQ4_XS para expertos; capas de atencion, experto compartido y DeltaNet a 6-8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-BE-IQ4_XS.gguf`, 31,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos en la que solo se activan 3000 millones de parámetros por token de los 35 000 millones totales. La model card menciona capas DeltaNet junto con atención y un experto compartido, lo que sugiere una arquitectura híbrida que combina mecanismos de atención con capas de estado lineal. El dato de safetensors (56 376 690 560 parámetros) no coincide con la cifra de 35B indicada en la model card, probablemente porque incluye parámetros adicionales o porque la cifra de 35B se refiere a una convención de nombrado del modelo; esta discrepancia no se aclara en la información disponible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La variante "BE" se describe como "uncensored" y "heretic", lo que indica que se ha aplicado algún proceso de eliminación o atenuación de rechazos y alineamiento de seguridad, pero no se detalla la metodología. La cuantización emplea datos de importancia (imatrix) derivados de las propias respuestas del modelo, y mantiene las capas críticas (atención, experto compartido, DeltaNet) en 6-8 bits para preservar calidad.

## Capacidades

- Generación de texto conversacional y de formato largo, con contexto de hasta 256K tokens en configuraciones de 16 GB.
- Razonamiento de múltiples pasos y conversaciones multi-turno, según el pipeline de text-generation y la etiqueta "conversational".
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, lo que permite integrarlo con clientes y frameworks existentes.
- Ejecución local en GPU de consumo mediante llama.cpp con offload de expertos a RAM y lectura del n-gram table desde SSD.
- Capacidad "uncensored": el modelo ha sido modificado para reducir rechazos, lo que amplía el rango de respuestas pero elimina buena parte de las salvaguardas del modelo base.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con una RTX de 16 GB y 32 GB de RAM, el modelo ofrece 73-76 tok/s a 128K de contexto, suficiente para sesiones de chat largas sin depender de la nube.
- Procesamiento de documentos extensos: los 256K tokens de contexto en una GPU de 16 GB permiten analizar contratos, informes o bases de código completas en una sola pasada, manteniendo el prompt en memoria.
- Generación de texto sin filtros para investigación: la variante "uncensored" resulta adecuada para estudios sobre sesgos, seguridad y comportamiento de modelos, donde los rechazos del modelo base interferirían con la recogida de datos.
- Prototipado de aplicaciones con API compatible OpenAI: el servidor llama.cpp expuesto en `/v1` permite apuntar SDKs y frameworks existentes al endpoint local sin cambios de código.
- Despliegue en equipos con GPU modesta: con una tarjeta de 8 GB y 32 GB de RAM se obtienen 47 tok/s a 32K de contexto, viable para asistentes de código o redacción en máquinas de gama media.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de calidad (KL, GSM8K, MMLU) frente a la cuantización de 4 bits de Unsloth, lo que sirve como referencia para decidir entre formatos.
- Automatización de tareas de redacción y resumen por lotes: el throughput de lectura de prompt (1040-1780 tok/s según configuración) permite procesar lotes de entradas largas con latencia controlada.

## Benchmarks y rendimiento

La model card incluye una comparación de calidad frente a la cuantización de 4 bits de Unsloth, pero no se presentan resultados absolutos de benchmarks estándar del modelo base.

| Metrica | BE IQ4_XS | Unsloth 4-bit |
|---|---|---|
| KL divergence | 0,064 | 0,063 |
| GSM8K | 195 | 194 |
| MMLU | 294 | 292 |

Rendimiento medido por el autor en una RTX 5090 limitada a la memoria de cada tarjeta, con Ryzen 7 9800X3D, DDR5 y un solo usuario:

| GPU | RAM | Configuracion | Contexto | Velocidad escritura | Lectura de prompt |
|---|---|---|---:|---:|---:|
| 16 GB | 32 GB | `-cmoe --moe-cache-mib 7900` | 131 072 | 73-76 tok/s | 1160 tok/s |
| 16 GB | 16 GB | `-ncmoe 21` | 131 072 | 54 tok/s | 1780 tok/s |
| 12 GB | 32 GB | `-cmoe --moe-cache-mib 5700` | 65 536 | 67 tok/s | 1140 tok/s |
| 12 GB | 16 GB | `-ncmoe 26` | 65 536 | 50 tok/s | 1750 tok/s |
| 8 GB | 32 GB | `-cmoe --moe-cache-mib 2800` | 32 768 | 47 tok/s | 1040 tok/s |
| 8 GB | 32 GB | `-ncmoe 33` | 32 768 | 43 tok/s | 1500 tok/s |

## Requisitos de hardware

- VRAM: 14,9 GiB en tarjeta de 16 GB; 10,9 GiB en 12 GB; 7,1 GiB en 8 GB (con `-cmoe` y cache de expertos ajustada).
- RAM del sistema: 32 GB recomendados (16,7 GiB usados por el modelo); 16 GB funcionan con `-ncmoe` y velocidades algo menores.
- Almacenamiento: 35 GB libres en SSD; el modelo lee parte de sí mismo desde disco durante la ejecución, por lo que un HDD resulta lento.
- GPU recomendadas: RTX 5090 (referencia de las mediciones), así como cualquier NVIDIA con 8, 12 o 16 GB y driver 570 o superior. El autor menciona variantes específicas para tarjetas de 32 GB (`Qwen4-35B-A3B-BE`) y para DGX Spark (`Qwen4-35B-A3B-BE-Spark`).
- Cabe en GPU de consumo: sí, en tarjetas de 8, 12 y 16 GB, con offload de expertos a RAM.
- Despliegue: llama.cpp (build del 6 de diciembre de 2026 o posterior) mediante el instalador del autor o `llama-server`; el autor advierte que LM Studio, Ollama y los botones de Hugging Face ignoran los flags medidos y ofrecerán rendimiento muy inferior o no cabrán en la tarjeta.
- Latencia y throughput: 47-76 tok/s de escritura y 1040-1780 tok/s de lectura de prompt según configuración, medidos con un solo usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-GGUF (esta ficha) | 35B (MoE) | 3B | 64K-256K segun GPU | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B (MoE) | 3B | no disponible | Apache 2.0 | Pesos en HF |
| Cuantizacion 4-bit de Unsloth (referencia del autor) | 35B (MoE) | 3B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks absolutos ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La variante "uncensored"/"heretic" elimina o atenúa los rechazos del modelo base, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado sin salvaguardas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- El rendimiento depende críticamente de usar los flags y el build de llama.cpp del autor; otras herramientas (LM Studio, Ollama) no aplican la configuración medida.
- Requiere 32 GB de RAM y 35 GB de SSD libre para el rendimiento anunciado; con 16 GB de RAM la velocidad baja (50-54 tok/s) y el contexto útil se reduce.
- El contexto máximo (256K) solo se alcanza en GPU de 16 GB; en 8 GB queda en 64K y en 12 GB en 128K.
- No se documentan los idiomas soportados ni evaluaciones multilingües.
- La discrepancia entre los 35B declarados y los 56 376 690 560 parámetros de safetensors no está aclarada y conviene verificarla antes de dimensionar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero la modificación "uncensored" puede entrar en conflicto con políticas de uso aceptable en entornos productivos regulados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para GPU de 32 GB: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Variante para DGX Spark: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Instalador Windows: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-GGUF/resolve/main/install.bat?download=true
- Instalador Linux/WSL2: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-GGUF/resolve/main/install.sh
- Instalador PowerShell: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-GGUF/resolve/main/install.ps1
