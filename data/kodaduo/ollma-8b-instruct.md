# kodaduo/Ollma-8B-Instruct

## Resumen

Ollma-8B-Instruct es un modelo de lenguaje bilingue de 8.000 millones de parametros desarrollado por kodaduo, construido sobre uzlm/alloma-8B-Instruct, que a su vez se basa en la arquitectura Llama 3.1 8B. El modelo ha sido ajustado mediante instrucciones (SFT con QLoRA de 4 bits) usando Unsloth y TRL, y esta optimizado para conversacion natural en uzbeku (uz) e ingles (en), con enfasis en ortografia y gramatica correctas en uzbeku, razonamiento logico, generacion de JSON estructurado y programacion en Python.

Su relevancia actual radica en que cubre un nicho poco atendido: la generacion de texto de calidad en uzbeku, un idioma con escasos recursos en modelos abiertos, incorporando ademas conocimiento especifico de Uzbekistán (geografia, cultura y contextos practicos). Se distribuye en dos formatos: adaptadores LoRA en safetensors para ajuste o inferencia, y una version cuantizada Q4_K_M en GGUF de aproximadamente 4,9 GB pensada para ejecucion local con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) |
| Parametros totales | 8.000 millones (segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (segun el ejemplo de uso con max_seq_length) |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~4,9 GB); QLoRA 4-bit para ajuste |
| Idiomas soportados | uzbeku (uz), ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con atencion causal estandar, plantilla de chat de Llama 3.1 (cabeceras start_header_id y end_header_id) y tokenizador de Llama 3.1. El entrenamiento parte de uzlm/alloma-8B-Instruct, un modelo base ya ajustado para instrucciones, sobre el que kodaduo aplico un ajuste adicional supervisado (SFT) mediante QLoRA de 4 bits con Unsloth y el SFTTrainer de TRL. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion practica del modelo no reside en cambios arquitectonicos, sino en el enfoque de despliegue dual: se publican tanto los pesos del adaptador LoRA en safetensors (para reajuste o inferencia con Unsloth/Transformers) como una compilacion GGUF cuantizada Q4_K_M lista para Ollama. La plantilla de chat emplea un prompt de sistema en uzbeku, lo que orienta al modelo hacia respuestas en ese idioma por defecto.

## Capacidades

- Generacion de texto conversacional en uzbeku e ingles con fluidez bilingue.
- Razonamiento logico y respuesta a instrucciones matizadas en ambos idiomas.
- Generacion de codigo Python limpio y ejecutable.
- Generacion de JSON estrictamente formateado para flujos de desarrollo.
- Conocimiento regional de Uzbekistán: geografia, cultura y contextos practicos.
- Soporte de conversacion multi-turno mediante la plantilla de chat de Llama 3.1.
- Capacidad de ajuste adicional mediante el adaptador LoRA publicado.
- No se menciona soporte de tool calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en uzbeku: el modelo puede gestionar conversaciones multi-turno en uzbeku con hasta 2.048 tokens de contexto, adecuado para consultas frecuentes de usuarios locales en banca, telecomunicaciones o comercio electronico.
- Generacion de JSON para APIs: su capacidad de producir payloads JSON estrictamente formateados lo hace util como extractor estructurado en pipelines de datos que procesan texto en uzbeku o ingles.
- Asistente de programacion en Python: puede generar funciones Python ejecutables e integrarse en entornos de desarrollo para autocompletado o explicacion de codigo en ingles.
- Educacion y tutoria en uzbeku: explicacion de conceptos con conocimiento de contextos locales de Uzbekistán, util en plataformas educativas regionales.
- Traduccion y redaccion bilingue uzbeku-ingles: apoyo a la comunicacion entre ambos idiomas con correccion ortografica y gramatical en uzbeku.
- Despliegue local en equipos sin GPU dedicada: la version GGUF Q4_K_M (~4,9 GB) permite ejecutar el modelo via Ollama en portatiles o estaciones de trabajo modestas.
- Base para ajuste especifico de dominio: el adaptador LoRA en safetensors permite reajustar el modelo sobre datos propios con coste computacional reducido mediante QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q4_K_M (GGUF de ~4,9 GB); en 4-bit con Unsloth, alrededor de 6-8 GB; en precision completa (bf16), en torno a 16 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa o alto throughput; RTX 4090 para bf16 con holgura.
- Compatibilidad con GPU de consumo: si, la version Q4_K_M cabe en GPUs de 8 GB (RTX 3060, RTX 4060) y en CPU con llama.cpp/Ollama.
- Opciones de despliegue: Ollama (comando ollama run hf.co/kodaduo/Ollma-8B-Instruct:Q4_K_M), llama.cpp, Unsloth con Transformers, y cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ollma-8B-Instruct | 8.000 M | 2.048 tokens | uz, en | Llama 3.1 Community | safetensors (LoRA) y GGUF Q4_K_M |
| Llama 3.1 8B Instruct | 8.000 M | 128.000 tokens (segun documentacion de Meta) | multilingue (8 idiomas) | Llama 3.1 Community | safetensors, GGUF |
| uzlm/alloma-8B-Instruct | 8.000 M | no disponible | uz, en | no disponible | safetensors |

Ollma-8B-Instruct se diferencia de Llama 3.1 8B Instruct por su especializacion en uzbeku y su conocimiento regional, a costa de un contexto declarado mucho menor en los ejemplos de uso (2.048 tokens frente a los 128.000 de Llama 3.1). Frente a su modelo base uzlm/alloma-8B-Instruct, anade un ajuste adicional con Unsloth y la publicacion de una version GGUF lista para Ollama.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 8.000 millones de parametros, puede producir inexactitudes factuales en temas muy especializados; la model card recomienda verificar codigo, salidas legales o financieras antes de usarlas en produccion.
- Contexto limitado: los ejemplos de la model card usan max_seq_length de 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cobertura idiomatica restringida: solo uzbeku e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia: Llama 3.1 Community License, con las restricciones de uso comercial y atribucion que establece dicha licencia (incluida la politica de usuarios de la UE y la clausula de 700 millones de usuarios mensuales).
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el conocimiento regional esta sesgado hacia Uzbekistán.
- Madurez del proyecto: 323 descargas y 1 like en Hugging Face, lo que indica un modelo poco validado por la comunidad y sin benchmarks publicados.
- Formato de pesos: el repositorio contiene adaptadores LoRA, no pesos completos en safetensors; la inferencia con Transformers requiere cargar el modelo base uzlm/alloma-8B-Instruct junto con el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/Ollma-8B-Instruct
- Modelo base: https://huggingface.co/uzlm/alloma-8B-Instruct
- Demo en Colab: https://colab.research.google.com/github/kodaduo/colab/blob/main/Ollma_8B_Instruct_Demo.ipynb
- Repositorio de demos de kodaduo: https://github.com/kodaduo/colab
