# mradermacher/Qim-1.5B-GGUF

## Resumen

Qim-1.5B es un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) especializado en generacion de codigo, con enfasis particular en C++ e ImGui (Dear ImGui). Desarrollado originalmente por Antinimus y publicado como modelo base, esta version concreta es una cuantizacion estatica en formato GGUF realizada por mradermacher para facilitar su despliegue en hardware de consumo.

El modelo parte de Qwen2.5-Coder-1.5B-Instruct (segun la licencia referenciada) y ha sido afinado mediante SFT (supervised fine-tuning) sobre un dataset orientado a codigo C++ e interfaces con Dear ImGui. Su tamano compacto lo hace adecuado para entornos con recursos limitados, CPU o GPUs de gama baja, manteniendo capacidades de generacion de codigo y conversacion.

Esta ficha cubre la version GGUF cuantizada, que ofrece 12 variantes de cuantizacion desde Q2_K (0,8 GB) hasta f16 (3,2 GB), permitiendo elegir el equilibrio entre calidad y consumo de memoria. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Antinimus/Qim-1.5B emplea la arquitectura Qwen2 (transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm), heredada de Qwen2.5-Coder-1.5B-Instruct. Sobre esa base se aplico un proceso de supervised fine-tuning (SFT) orientado a codigo C++ y a la libreria Dear ImGui, segun indican las etiquetas de la model card (cpp, imgui, dear-imgui, sft, fine-tune).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La model card del repositorio cuantizado no incluye estos datos y no se ha publicado un informe tecnico asociado en la informacion disponible. La cuantizacion fue realizada por mradermacher con quantize_version 2, generando cuantizaciones estaticas (no se proporcionan variantes ponderadas/imatrix).

## Capacidades

- Generacion de codigo, con especializacion en C++ y en la libreria Dear ImGui.
- Generacion de texto conversacional en ingles y ruso.
- Razonamiento basico y respuesta a instrucciones (modelo Instruct afinado por SFT).
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se ha documentado soporte explicito de tool calling, function calling ni capacidades de agente.
- No se ha documentado capacidad de vision, audio ni modo de razonamiento extendido (thinking).
- Capacidades multilingues limitadas a ingles y ruso segun la model card.

## Casos de uso

- Asistencia en desarrollo de interfaces con Dear ImGui: el modelo puede generar y completar codigo de widgets, layouts y callbacks en C++, aprovechando su fine-tuning especifico en esta libreria.
- Autocompletado de codigo C++ en editores: integrable via llama.cpp u Ollama para sugerencias en linea, gracias a su tamano reducido y baja latencia en hardware de consumo.
- Generacion de snippets y ejemplos de codigo: util para prototipado rapido en proyectos C++ donde se necesita codigo boilerplate de ImGui.
- Chat de soporte tecnico en ingles y ruso: conversaciones multi-turno sobre programacion en C++ y uso de Dear ImGui.
- Despliegue en entornos con recursos limitados: al caber en menos de 1 GB en Q4_K_S, puede ejecutarse en CPU o GPUs integradas para tareas de generacion de codigo sin infraestructura dedicada.
- Educacion y aprendizaje de C++/ImGui: el modelo puede explicar fragmentos de codigo y proponer ejemplos didacticos en un entorno local y sin coste de API.
- Prototipado offline en portatiles: mediante llama.cpp u Ollama, permite trabajar sin conexion en maquinas con 4-8 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~0,8 GB; Q4_K_S/Q4_K_M ~1,0-1,1 GB; Q8_0 ~1,7 GB; f16 ~3,2 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o CPU con suficiente RAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4; para f16 se recomienda al menos 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base puede usarse con transformers y vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en tiempo real en GPU de consumo y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qim-1.5B (esta ficha) | 1,54 B | no disponible | en, ru | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion publica del modelo base) | multilingue | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-1.3B-Instruct | 1,3 B | 16.384 tokens (segun documentacion publica) | en, zh | DeepSeek License | safetensors, GGUF |

Nota: los datos de contexto de los modelos comparables provienen de su documentacion publica habitual; no se han verificado en la informacion proporcionada para esta ficha. El rendimiento comparativo en benchmarks no esta disponible.

## Limitaciones y advertencias

- Modelo pequeno (1,5 B): capacidad de razonamiento y conocimiento general limitada en comparacion con modelos de mayor tamano.
- Especializado en C++ e ImGui: su rendimiento en otros lenguajes o dominios puede ser notablemente inferior.
- Idiomas limitados a ingles y ruso; el castellano no esta declarado como soportado.
- Riesgo de alucinacion en codigo: puede generar APIs inexistentes o firmas incorrectas, especialmente fuera del dominio ImGui.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad.
- La cuantizacion Q2_K y Q3_K_M pueden degradar la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen2.5-Coder-1.5B-Instruct; conviene revisar los terminos del modelo original.
- No hay garantias de soporte ni mantenimiento por parte del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Qim-1.5B-GGUF
- Modelo base: https://huggingface.co/Antinimus/Qim-1.5B
- Licencia referenciada (Qwen2.5-Coder-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qim-1.5B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
