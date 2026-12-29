# ggufvault/code-any-shape-4b-i1-GGUF

## Resumen

`ggufvault/code-any-shape-4b-i1-GGUF` es una cuantización en formato GGUF (perfil `IQ4_XS` con matriz de importancia o imatrix) del modelo `Dyfcalid/code-any-shape-4b`, un modelo multimodal de generación de código orientado a la síntesis de programas para modelado procedural, CAD y generación de formas 3D a partir de imágenes. Lo publica el usuario `ggufvault`, que actúa como cuantizador, no como autor del modelo original. El linaje declarado en la model card es `Qwen/Qwen3.5-4B`, sobre cuya arquitectura (`Qwen3_5ForConditionalGeneration`) se construye el modelo.

El modelo resuelve un problema muy específico: traducir entradas visuales y textuales en código ejecutable que produzca geometría (scripts de Blender, funciones geométricas, código CAD), algo útil en pipelines de diseño generativo y automatización de assets. Con aproximadamente 4.205.751.296 parámetros (4,54 B segun la model card), está pensado para ejecutarse en local con llama.cpp, Ollama, LM Studio o Jan, sin necesidad de infraestructura de servidor.

Su relevancia actual reside en que combina capacidades de visión-lenguaje con generación de código dentro de un tamaño de 4 B, un rango que cabe en GPUs de consumo con cuantización de 4 bits. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La información disponible sobre benchmarks, contexto e idiomas es limitada, como se detalla en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers) |
| Parametros totales | 4.205.751.296 (4,54 B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con protección de tensores de salida/embedding en Q8_0; el repo alternativo ggufvault/code-any-shape-4b-GGUF ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos del repo: tamaño 2,7 GB, librería declarada transformers, pipeline text-generation, plantilla de chat ChatML (Qwen / Thinking-Ready) de 7.756 caracteres lista para `--jinja`, tokens de parada `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, la clase de modelo multimodal de la familia Qwen3.5, lo que encaja con las etiquetas `vision-language`, `image-to-3d` y el uso de tokens de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) en la plantilla Jinja2 embebida en el GGUF. El modelo base es `Dyfcalid/code-any-shape-4b`, entrenado sobre el dataset `Dyfcalid/CAS-600K`, del que no se dispone de detalles de composición ni de número de tokens en la información proporcionada. No se documenta si hubo RLHF, DPO u otras etapas de alineamiento.

Esta ficha corresponde a una cuantización, no a un entrenamiento: `ggufvault` aplica cuantización no lineal `IQ*` con imatrix calibrada sobre un corpus híbrido denominado `bartowski_v6` (combinación de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con protección en Q8_0 de tensores de salida y de embedding. El perfil indicado es `kaggle_27b_q8` y la referencia de corpus es `bartowski_v6`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en el dominio de modelado procedural, CAD, Blender y funciones geométricas (`geofunc`).
- Generación de formas 3D a partir de imágenes (`image-to-3d`).
- Capacidades de visión-lenguaje: la plantilla de chat admite contenido multimodal con imágenes y vídeos.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con JSON de nombre y argumentos.
- Plantilla de chat compatible con modo de razonamiento ("Thinking-Ready" segun la model card), con etiquetas think.
- Generación de texto conversacional multi-turno en formato ChatML.
- Uso en inglés (`en` es el único idioma declarado).
- Compatible con endpoints type API (etiqueta `endpoints_compatible`) y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Generación de scripts de Blender a partir de una descripción o imagen: el modelo produce código Python para Blender que construye la geometría; es adecuado porque el entrenamiento del base está orientado a modelado procedural y el tamaño de 4 B permite ejecución local iterativa.
- Automatización de assets 3D en pipelines de diseño: convertir bocetos o fotos en código CAD reutilizable, aprovechando la capacidad image-to-3d y la salida en forma de programa en lugar de una malla opaca.
- Asistentes de programación especializados en geometría computacional: completar funciones `geofunc` y código de CAD dentro de un IDE o CI/CD, con tool calling para invocar utilidades de validación geométrica.
- Integración en flujos agenticos de diseño generativo: el modelo puede emitir `<tool_call>` para invocar un renderizador o un validador CAD y refinarse en varios pasos con el resultado.
- Prototipado local en estaciones de trabajo sin GPU dedicada de gran tamaño: la cuantización IQ4_XS y el tamaño de repo de 2,7 GB permiten cargar el modelo en máquinas con 8-12 GB de memoria unificada.
- Educación y demostraciones de visión-lenguaje y generación de código en entornos controlados: el uso en inglés y la licencia Apache 2.0 facilitan su distribución en cursos y talleres.
- Generación de código de propósito general en inglés con modo de razonamiento, si se acepta la limitación de no tener benchmarks verificados para tareas fuera del dominio geométrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del modelo cuantizado en la información disponible. La model card incluye únicamente la gráfica de benchmarks de `Qwen/Qwen3.5-4B` como figura de referencia previa a la cuantización, sin valores numéricos tabulados y sin evaluación del modelo `Dyfcalid/code-any-shape-4b` ni de esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: en torno a 3-3,5 GB de pesos efectivos más overhead de contexto y KV cache; no se proporcionan cifras oficiales.
- GPUs recomendadas: no disponibles; por tamaño, tarjetas de 8 GB o más (RTX 3060/4060/4070/4090, Apple Silicon con memoria unificada de 16 GB o superior) deberían ser suficientes para el modelo, pero no hay datos verificados en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con 8 GB o más en IQ4_XS, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja requiere `--jinja` en llama.cpp para tool calling.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/code-any-shape-4b-i1-GGUF | 4,54 B | no disponible | GGUF IQ4_XS (imatrix) | apache-2.0 | Cuantización del modelo de Dyfcalid |
| ggufvault/code-any-shape-4b-GGUF | 4,54 B | no disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Mismo base, cuantizaciones K-quant estándar |
| Dyfcalid/code-any-shape-4b | 4,54 B | no disponible | pesos originales (transformers) | apache-2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3.5-4B | 4 B aprox. | no disponible | pesos originales | no disponible en la información | Linaje declarado, modelo generalista |

No se dispone de modelos comparables adicionales de otras familias con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto no está documentada, lo que impide dimensionar aplicaciones con prompts largos sin verificación empírica.
- La cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; no hay evaluación publicada del impacto sobre tareas de generación de código o visión.
- Riesgo de alucinación en código generado: los scripts de CAD o Blender producidos deben validarse y ejecutarse antes de su uso.
- La model card menciona adaptaciones para “Thinking-Ready” y tool calling, pero no incluye evaluación de fiabilidad del modo de razonamiento.
- El modelo base no tiene papers ni benchmarks públicos asociados en la información disponible, por lo que las cifras de la familia Qwen3.5 no garantizan el comportamiento de esta especialización.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda validar el origen de los datos de entrenamiento (`Dyfcalid/CAS-600K`) no documentado en detalle.
- Las etiquetas de visión (imágenes y vídeos) presentes en la plantilla pueden no estar soportadas por completo en todos los runtimes GGUF; verificar compatibilidad según el cliente utilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Linaje declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
