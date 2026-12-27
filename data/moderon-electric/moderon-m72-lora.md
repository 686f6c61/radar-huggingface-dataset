# MODERON-ELECTRIC/moderon-m72-lora

## Resumen

MODERON M72 LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por MODERON-ELECTRIC. Su objetivo es especializar un modelo conversacional generalista de 7.000 millones de parámetros en el dominio de la automatización industrial MODERON M72: registros Modbus, sintaxis y API del lenguaje EEPL, precios de producto y comportamiento como asistente técnico en ruso.

El adaptador se ha entrenado mediante SFT con QLoRA sobre un corpus propio de 471 pares pregunta-respuesta (versión v2.0 del dataset MODERON-ELECTRIC/moderon-eepl-sft), que incluye cinco programas reales en formato `.es`, estructuras del lenguaje (`import ALL`, `struct`, `func`, `MODBUS_ADD_LOCAL_H_REG`) y salidas analógicas configuradas en milivoltios. Es relevante porque demuestra un caso de despliegue muy ligero (adaptador de aproximadamente 154 MB sobre una base abierta de 7B) para asistentes verticales de automatización industrial en un idioma distinto del inglés.

El repositorio ocupa 2,4 GB (fundamentalmente por los pesos del adaptador en safetensors y artefactos asociados), está etiquetado como `text-generation` y `conversational`, y se publica bajo licencia Apache 2.0, compatible con la del modelo base. El autor recomienda explícitamente combinar el modelo con RAG sobre su base de conocimiento (263 pasajes) para garantizar la exactitud factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~154 MB (r=16, alpha=32, dropout 0.05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (el modelo base Qwen2.5-7B-Instruct soporta hasta 32K según su model card original; no confirmado en esta ficha) |
| Tipos de cuantizacion | Entrenamiento en QLoRA nf4 (4 bits); el adaptador se puede aplicar sobre base en fp16/bf16 o cuantizada con BitsAndBytes |
| Idiomas soportados | Ruso (etiqueta `ru`); el modelo base Qwen2.5 soporta multitud de idiomas, pero el adaptador está especializado en ruso |
| Licencia | Apache 2.0 (datos del corpus: CC BY 4.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); la base se carga por separado en safetensors |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Libreria | peft (con transformers y trl para el entrenamiento) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros con RoPE y SwiGLU, mediante LoRA de rango 16 y alpha 32, aplicado a los módulos de atención (q/k/v/o) y de la MLP (gate/up/down). El entrenamiento se realizó con QLoRA en cuantización nf4, 3 épocas, 159 pasos, learning rate 2e-4 con scheduler coseno, secuencia máxima de 2048 tokens y fp16 en una GPU Colab T4.

El corpus de entrenamiento, MODERON EEPL SFT v2.0, contiene 471 pares pregunta-respuesta centrados en productos MODERON M72, registros Modbus, precios, sintaxis y API de EEPL, y cinco programas `.es` reales. La validación (47 ejemplos) alcanza un eval loss de aproximadamente 0,112 y una precisión media de token del 97,5 %, mejorando respecto a la versión v1 (0,24 de loss y 94,5 % de precisión sobre 132 pares). No se menciona RLHF ni DPO; el procedimiento es SFT puro con TRL.

## Capacidades

- Generación de texto conversacional en ruso especializada en automatización industrial MODERON M72.
- Conocimiento del lenguaje EEPL: construcciones como `import ALL`, `struct`, `func`, llamadas a `MODBUS_ADD_LOCAL_H_REG` y configuración de salidas analógicas en milivoltios (`AO_OUTPUT`).
- Consulta y explicación de registros Modbus y de precios de producto del catálogo MODERON M72.
- Reproducción de programas de ejemplo en formato `.es`.
- Asistencia técnica guiada por un system prompt de rol ("Tú eres MODERON, asistente sobre productos M72 y lenguaje EEPL").
- Conversación multi-turno mediante plantilla de chat de Qwen2.5.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking). El autor no menciona etiquetas think.

## Casos de uso

- Soporte técnico de campo para integradores: el asistente responde dudas sobre registros Modbus y sintaxis EEPL en ruso, con la base Qwen2.5-7B-Instruct aportando capacidad conversacional multi-turno y el adaptador aportando el vocabulario del dominio.
- Generación y revisión de programas EEPL: el modelo puede reproducir plantillas con `import ALL`, `struct`, `func` y llamadas a функции Modbus, útil como borrador previo a validación humana.
- Documentación técnica interna: consultas sobre configuración de salidas analógicas (0-10 V expresadas en mV con `AO_OUTPUT`) y parámetros de producto.
- Asistente de catálogo y precios:问答 sobre productos MODERON M72 y precios, siempre reforzado con RAG para garantizar exactitud.
- Integración en un chat corporativo con RAG: el autor proporciona `chat_app.py` y 263 pasajes en `rag/` para combinar recuperación y generación sobre el adaptador.
- Despliegue en entornos con recursos limitados: con QLoRA nf4 puede ejecutarse en una GPU T4 o en una RTX con 8-12 GB de VRAM, encajando en laboratorios de integración con hardware modesto.
- Base para fine-tuning incremental: al ser un adaptador PEFT, se puede reentrenar o fusionar con nuevos corpus sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación son del propio entrenamiento: eval loss de aproximadamente 0,112 y precisión media de token del 97,5 % sobre 47 ejemplos de validación.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA de ~154 MB se suma a la base Qwen2.5-7B-Instruct. En bf16/fp16 la base ocupa del orden de 14-15 GB; en 4 bits (nf4, como en el entrenamiento) se puede aproximar a 4-6 GB, dependiendo de la longitud de contexto y del overhead de activaciones.
- GPU recomendadas: T4, RTX 3090/4090, A10, L4, A100 o H100 según presupuesto y throughput. El propio autor usó Colab T4 en fp16.
- Cabida en GPU de consumo: sí, en modelos con 8-12 GB si se cuantiza la base a 4 bits; la combinación fp16 + base completa requiere 16-24 GB.
- Opciones de despliegue: transformers + peft (flujo oficial documentado), con cuantización BitsAndBytes; vLLM y TGI no están documentados explícitamente para este adaptador; llama.cpp/Ollama exigirían fusionar el LoRA con la base y convertir a GGUF, algo no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MODERON M72 LoRA | Qwen2.5-7B-Instruct | 7B + adaptador LoRA | 2048 en entrenamiento (base: hasta 32K) | Automatizacion industrial, EEPL, Modbus, ruso | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen2.5-7B-Instruct | — | 7B | 32K (segun model card del base) | Generalista multilingue | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-7B-Instruct + LoRA vertical de otro dominio | Qwen2.5-7B-Instruct | 7B + adaptador | Variable | Otros dominios | Variable | Depende del autor |

No se conoce en la informacion proporcionada otro adaptador LoRA publico especifico para EEPL o automatizacion industrial MODERON; la comparativa con modelos mas alla del base no esta disponible.

## Limitaciones y advertencias

- Corpus de entrenamiento pequeño (471 pares): el autor advierte que la exactitud factual no está garantizada y recomienda RAG sobre la base MODERON (263 pasajes) para consultas sobre precios, registros o API.
- El adaptador está especializado exclusivamente en ruso; su uso fuera de ese idioma o texto no responde a las instrucciones.
- Riesgo de alucinación en detalles técnicos (valores de registro, nombres de funciones, precios) cuando falta información en el corpus.
- Ventana de contexto efectiva de 2048 tokens durante el entrenamiento; puede degradarse en contextos más largos del modelo base.
- Restricción de licencia: Apache 2.0 compatible con el modelo base; el corpus asociado se publica bajo CC BY 4.0 con atribución obligatoria al propietario MODERON.
- No es un modelo standalone: requiere cargar el modelo base Qwen2.5-7B-Instruct y el adaptador con `PeftModel.from_pretrained`.
- El despliegue oficial documentado es transformers + peft; no se confirma el soporte en motores de inferencia de alto rendimiento (vLLM, TGI) ni en formatos GGUF/Ollama.
- No se documenta soporte de tool calling, agentes ni visión, por lo que no es adecuado para ese tipo de flujos sin un componente adicional.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MODERON-ELECTRIC/moderon-m72-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-eepl-sft
- Hub de conocimiento MODERON (incluye `rag/` y `chat_app.py`): https://huggingface.co/MODERON-ELECTRIC/MODERON
- Coleccion: https://huggingface.co/collections/MODERON-ELECTRIC/moderon-m72-industrial-automation-knowledge-and-ai-6b2d653f34182e51fada01fc
- Web del fabricante: https://moderon-electric.ru/
