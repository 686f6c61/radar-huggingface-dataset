# mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF

## Resumen

Qwen3.5-4B-HomeVoice-v1-GGUF es la version cuantizada en formato GGUF del modelo dinadur/Qwen3.5-4B-HomeVoice-v1, un ajuste fino (LoRA) sobre Qwen3.5-4B orientado a asistentes de voz para el hogar, integracion con Home Assistant y llamadas a funciones y herramientas. La cuantizacion la publica mradermacher, un autor habitual de versiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local.

El modelo hereda la arquitectura Qwen3.5 de 4.000 millones de parametros y anade capacidades especificas de asistente domestico: function calling, tool calling y compatibilidad con el flujo kokoro-tts para sintesis de voz. Esta pensado para ejecutarse en hardware modesto, incluso en GPU de consumo, lo que lo hace relevante para proyectos de domotica local y asistentes de voz privados que no dependen de la nube.

El repositorio ofrece 12 variantes de cuantizacion, desde Q2_K (2,1 GB) hasta f16 (8,8 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. La licencia Apache 2.0 facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino LoRA sobre Qwen3.5-4B |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parametros de la familia Qwen3.5. Los tags del repositorio indican que el ajuste se ha especializado en tareas de asistente de voz para el hogar, integracion con Home Assistant, function calling y tool calling, con soporte para el pipeline kokoro-tts y compatibilidad con MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del ajuste LoRA y la cuantizacion GGUF realizada por mradermacher. Las cuantizaciones son estaticas; el autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de asistente domestico.
- Function calling y tool calling, pensados para invocar servicios y dispositivos de Home Assistant.
- Integracion con sintesis de voz mediante kokoro-tts para flujos de asistente por voz.
- Razonamiento multi-turno para conversaciones de control del hogar.
- Compatibilidad con el ecosistema transformers y con inferencia local via GGUF (llama.cpp).
- Soporte de cuantizacion para despliegue en hardware con memoria limitada.
- Capacidades multilingues: solo ingles segun los metadatos del repositorio.

## Casos de uso

- Asistente de voz para el hogar: el modelo puede gestionar conversaciones multi-turno para controlar dispositivos de Home Assistant mediante tool calling, y combinarse con kokoro-tts para convertir las respuestas en audio en un asistente local sin dependencia de la nube.
- Automatizacion de domotica por comandos de voz: integrado en un pipeline de reconocimiento de voz y TTS, el modelo interpreta ordenes como encender luces o ajustar termostatos y las traduce en llamadas a funciones sobre la API de Home Assistant.
- Ejecucion local en Raspberry Pi o mini-PC: las cuantizaciones Q4_K_S (2,7 GB) y Q3_K_M (2,5 GB) permiten ejecutar el modelo en hardware de bajo consumo con llama.cpp, manteniendo la privacidad de los datos del hogar.
- Prototipado de agentes domesticos: los tags de function calling y tool calling lo hacen adecuado para desarrollar agentes que encadenan varias llamadas a herramientas en un mismo turno conversacional.
- Asistente en GPU de consumo: con cuantizaciones Q6_K o Q8_0 (3,7-4,7 GB) puede ejecutarse en GPUs como la RTX 3060 o superiores, ofreciendo respuestas de baja latencia para interaccion por voz.
- Evaluacion de ajustes finos especializados: sirve como referencia para comparar el rendimiento de un LoRA de dominio especifico (asistente de hogar) frente al modelo base Qwen3.5-4B en tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 GB (Q3_K_M) y 4,7 GB (Q8_0) para los pesos; anadir aproximadamente 1-2 GB adicionales para el contexto y el overhead de ejecucion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090; en entornos de servidor, A100 o H100 (aunque el modelo es pequeno para estas GPUs).
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HomeVoice-v1-GGUF | 4B | No disponible | Apache 2.0 | GGUF | Ajuste fino para asistente de hogar y tool calling |
| Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista sin especializacion en domotica |
| Modelos de asistente domestico de 3-7B (p. ej. variantes de Llama o Phi ajustadas) | 3-7B | Variable | Variable | GGUF, safetensors | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El ajuste fino esta orientado a un dominio concreto (asistente de voz para el hogar), por lo que su rendimiento en tareas generales puede ser inferior al del modelo base Qwen3.5-4B.
- Riesgo de alucinacion en llamadas a funciones y en la interpretacion de comandos de domotica; se recomienda validar las acciones antes de ejecutarlas sobre dispositivos reales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S, Q4_K_M o superiores para uso en produccion.
- El recuento de parametros no esta verificado y el tamano del repo (40,3 GB) incluye todas las cuantizaciones, no un unico archivo de pesos.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento del ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste deben cumplir tambien con las condiciones de sus respectivos autores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF
- Modelo base (ajuste fino): https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Lista de cuantizaciones y descargas: https://hf.tst.eu/model#Qwen3.5-4B-HomeVoice-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
