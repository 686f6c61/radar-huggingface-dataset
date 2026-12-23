# mysimpus/llama-3.2-3b-legal-id-sft

## Resumen

`mysimpus/llama-3.2-3b-legal-id-sft` es un ajuste fino (SFT) del modelo `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, publicado por el usuario mysimpus en Hugging Face. Se trata de un derivado de la familia Llama 3.2 de Meta en su variante de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), orientado a generacion de texto conversacional y, por el nombre del repositorio, a dominio legal en indonesio ("legal-id"), aunque la model card no documenta el dataset ni el procedimiento de ajuste.

El modelo se entreno con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card, lo que sugiere un flujo de fine-tuning eficiente en memoria sobre el checkpoint base cuantizado en 4 bits. El repositorio ocupa 6,4 GB y contiene pesos en formato safetensors, con licencia Apache 2.0 heredada del modelo base.

Su relevancia es limitada pero practica: sirve como ejemplo de adaptacion de un modelo pequeno de 3B a un dominio especifico y como base para experimentar con despliegue local de bajo coste. No obstante, la ausencia de documentacion sobre datos de entrenamiento, evaluaciones o hiperparametros obliga a tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | checkpoint base en bnb 4-bit; pesos publicados en safetensors |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, disenado para inferencia eficiente en GPU de gama media. El checkpoint base empleado es `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una version cuantizada en 4 bits mediante bitsandbytes que facilita el ajuste fino en VRAM reducida.

El entrenamiento se realizo mediante Supervised Fine-Tuning (SFT) con Unsloth y TRL, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la longitud de secuencia, los hiperparametros ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documenta si el ajuste se aplico sobre pesos cuantizados o si se desplegaron adaptadores LoRA y posteriormente se fusionaron. Esta falta de trazabilidad es la principal debilidad tecnica del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas a nivel de modelo de 3B (capacidad moderada, no verificada en este ajuste).
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamano del modelo.
- Capacidad multilingue restringida: los metadatos solo declaran ingles, pese al sufijo "legal-id" del nombre.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Prototipado de asistentes legales en indonesio: el sufijo "legal-id" sugiere un ajuste orientado a consultas juridicas en ese idioma, aunque la model card no lo confirma; seria adecuado para pruebas exploratorias, no para asesoramiento legal real.
- Despliegue local en estaciones de trabajo: con 3,2B parametros y pesos safetensors, el modelo puede ejecutarse en GPU consumer para tareas de generacion de texto sin dependencia de la nube.
- Generacion de borradores de documentos: util como base para resumir o redactar textos breves en ingles dentro de pipelines internos.
- Fine-tuning iterativo como punto de partida: al estar construido con Unsloth, sirve como plantilla para nuevos ajustes de dominio con coste reducido.
- Evaluacion comparativa de tecnicas SFT: util en investigacion para medir el efecto de ajustes sobre un modelo base cuantizado en 4 bits.
- Chatbot de bajo coste para entornos con recursos limitados: puede integrarse via text-generation-inference o transformers en servicios con poca carga concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en fp16 para 3,2B parametros; alrededor de 2-3 GB si se cuantiza a 4 bits (GGUF Q4_K_M o similar).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A10G, L4 o A100 para despliegue en servidor.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en cuantizacion 4 bits, y en 8-12 GB en fp16.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF).
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mysimpus/llama-3.2-3b-legal-id-sft | 3,2B | no disponible | Apache 2.0 | Ajuste SFT de dominio, sin evaluaciones publicadas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Alternativa multilingue con buen rendimiento en codigo |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Buen rendimiento en razonamiento para su tamano |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos y calidad del ajuste.
- Riesgo elevado de alucinacion, especialmente en dominio legal, donde el modelo puede inventar normativa o jurisprudencia.
- El nombre sugiere un enfoque en indonesio, pero los metadatos solo declaran ingles; el soporte real de ese idioma no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria que conviene revisar antes de redistribuir.
- Sin benchmarks publicados, no hay evidencia de que el ajuste mejore al modelo base; podria degradar capacidades generales.
- El checkpoint base esta cuantizado en 4 bits; el ajuste sobre pesos cuantizados puede introducir perdida de precision adicional.
- No apto para asesoramiento legal en produccion sin validacion humana y sin evaluaciones especificas.

## Enlaces

- Hugging Face: https://huggingface.co/mysimpus/llama-3.2-3b-legal-id-sft
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
