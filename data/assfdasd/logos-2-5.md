# assFDASD/logos-2.5

## Resumen

Logos 2.5 (4B) es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Thinking-2507, desarrollado por el usuario assFDASD y publicado en Hugging Face bajo licencia Apache 2.0. Su objetivo es convertir un modelo compacto de 4.000 millones de parametros en un asistente fiable para programacion de archivo unico, razonamiento paso a paso y depuracion practica, con la particularidad de que se ejecuta comodamente en GPUs de 8 GB de VRAM.

El modelo se distribuye actualmente solo en la variante "Thinking", que conserva trazas de razonamiento mediante etiquetas think antes de emitir la respuesta final. Incluye pesos en formato GGUF (cuantizaciones Q8_0 y Q4_K_M), adaptadores LoRA sin fusionar y ficheros Modelfile listos para Ollama. Su utilidad ahora mismo es doble: por un lado, demuestra que un ajuste fino de apenas 6.000 ejemplos puede orientar un modelo de 4B hacia codigo y depuracion; por otro, ofrece una opcion local realista que no requiere hardware de gama alta.

El pipeline de entrenamiento completo se ejecuto en una unica GPU T4 de Colab gratuita en 146,2 minutos, lo que lo convierte en un caso interesante para estudiar como se lleva a cabo un flujo completo de ajuste, fusion de adaptadores, conversion a GGUF, cuantizacion y subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Thinking-2507), con modo de razonamiento que emite etiquetas think |
| Parametros totales | 4,0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la ficha; el ajuste fino se realizo con MAX_LEN = 1536, por lo que rinde peor en contextos amplios |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF); adaptadores LoRA sin cuantizar en `adapters/thinking/` |
| Idiomas soportados | Ingles (`en` declarado en la ficha; el entrenamiento incluye 10 % de ingles y chat) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (base y adaptadores), GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

Logos 2.5 es un fine-tune por LoRA sobre Qwen3-4B-Thinking-2507, un transformer decoder-only de 4.000 millones de parametros. Se ha entrenado preservando el modo de razonamiento del modelo base, de modo que el modelo produce trazas delimitadas por etiquetas think antes de dar la respuesta final. No se han introducido innovaciones arquitectonicas propias: la contribucion se concentra en el ajuste de dominio.

El dataset consta de 6.000 ejemplos con longitud maxima de 1.536 tokens y una unica epoca (243 pasos). La mezcla tematica es 35 % codigo poliglota verificado en test, 30 % razonamiento con trazas think verificadas, 20 % depuracion (causa raiz, parche minimo, prevencion), 10 % ingles y conversacion multi-turno, y 5 % diseno de juegos (bucles, colisiones, maquinas de estados en pygame, Godot, Unity y Canvas). Las fuentes son KodCode-V1-SFT-R1 (con backfill de KodCode-V1-SFT-4o), OpenCoder opc-sft-stage2 (`educational_instruct`), CodeFeedback-Filtered-Instruction y ultrachat_200k (`train_sft`). La perdida descendio de 0,566 en el paso 25 a 0,416 en el paso 50 y se mantuvo en 0,411-0,447 entre los pasos 75 y 125. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en un solo archivo y en multiples lenguajes (el autor lo describe como "poliglota").
- Razonamiento paso a paso con trazas de razonamiento mediante etiquetas think antes de responder.
- Depuracion practica: identificacion de causa raiz, propuesta de parche minimo y prevencion del bug.
- Creacion de juegos y prototipos con pygame, Godot, Unity y Canvas (juegos simples, colisiones, maquinas de estados).
- Conversacion multi-turno en ingles con respuestas fundamentadas.
- Resolucion de problemas de matematicas y logica de varios pasos.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues fuera del ingles.

## Casos de uso

- Programacion de scripts y utilidades autocontenidas: pedir al modelo que escriba un script completo (por ejemplo, un clon de Snake en pygame con puntuacion, incremento de velocidad y reinicio) y obtener codigo en un solo archivo listo para ejecutar.
- Depuracion de funciones concretas: pegar una funcion con un error y solicitar causa raiz, parche minimo y medida para evitar reincidencias. El entrenamiento dedica un 20 % a este dominio, con un formato de respuesta estructurado.
- Tutor de razonamiento verificable: plantear un problema de logica o matematicas y revisar la traza think para comprobar cada paso; resulta util en entornos educativos o de revision.
- Generacion de pruebas unitarias y ejemplos de codigo para bibliotecas conocidas: el dataset KodCode y OpenCoder esta verificado en test, lo que aporta cierta fiabilidad en ese tipo de peticiones.
- Prototipado de juegos pequenos: el modelo conoce los patrones habituales de pygame, Godot y Unity, por lo que puede servir para generar un primer esqueleto jugable en minutos.
- Asistencia offline en equipos modestos: con Q8_0 o Q4_K_M en una GPU de 8 GB, se puede integrar en editores o pipelines locales donde no se permite salida a internet.
- Chat tecnico de asistencia en ingles: con contexto de hasta 1.536 tokens entrenado, gestiona conversaciones cortas de consultoria puntual sobre APIs y algoritmos.

## Benchmarks y rendimiento

El autor indica que los benchmarks del modelo ajustado estan pendientes de medicion local y publica unicamente los datos del modelo base antes del ajuste, junto a dos referencias:

| Modelo | MMLU-Pro | GPQA Diamond | LiveCodeBench (v6) |
|---|---|---|---|
| Logos 2.5 Thinking (ajustado) | Pendiente | Pendiente | Pendiente |
| Base pre-ajuste (Thinking Base Floor) | 74,0 % | 65,8 % | 55,2 % |
| Claude 3.5 Sonnet (oct 2024) | 78,0 % | 65,0 % | 38,9 % |
| Gemma 4 E4B | 69,4 % | 58,6 % | 52,0 % |

No se han publicado resultados de benchmarks propios del modelo ajustado en la informacion disponible.

## Requisitos de hardware

- GPU de 8 GB de VRAM: recomendada por el autor con cuantizacion Q8_0. En esta configuracion cabe el modelo (4,0B a 8 bits) con algo de margen para contexto corto.
- GPU de 8 GB con contexto largo: el autor sugiere Q4_K_M para ampliar ventana de contexto o reducir huella.
- GPUs de consumo compatibles: cualquier tarjeta con al menos 8 GB (RTX 3060 Ti, 3070, 4060 Ti, 4070, etc.). No cabe en GPUs de 6 GB con Q8_0; en ese caso habria que recurrir a Q4_K_M.
- GPUs de datacenter: A100, H100, L40S o T4 funcionan sin problemas; el propio ajuste se hizo en una T4.
- Despliegue: Ollama (con los ficheros Modelfile incluidos), llama.cpp (formato GGUF), transformers (adaptadores LoRA o pesos fusionados).
- Latencia y throughput: no disponibles en la informacion proporcionada. El tiempo del pipeline completo (146,2 min en T4) corresponde al entrenamiento y conversion, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA Diamond | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Logos 2.5 Thinking (ajustado) | 4,0B | No especificado (entrenado a 1.536) | Pendiente | Pendiente | Pendiente | Apache 2.0 | Hugging Face y Ollama |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | No disponible | 74,0 % | 65,8 % | 55,2 % | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | No disponible | No disponible | 69,4 % | 58,6 % | 52,0 % | No disponible | No disponible |
| Claude 3.5 Sonnet (oct 2024) | No disponible (propietario) | No disponible | 78,0 % | 65,0 % | 38,9 % | Propietaria | API |

La comparativa no es completamente homogenea: los valores de Logos 2.5 Thinking corresponden al modelo base antes del ajuste y Claude 3.5 Sonnet es un modelo cerrado de gran escala. No se dispone de datos que permitan comparar el rendimiento post-ajuste.

## Limitaciones y advertencias

- Capacidad de 4B: el propio autor advierte de que el conocimiento general, los detalles de librerias poco comunes y la memoria de casos limite son limitados en comparacion con modelos de mayor escala.
- Techo de contexto: el ajuste se hizo con MAX_LEN = 1.536, por lo que el rendimiento es peor en codebases grandes o peticiones con mucho historial; no esta pensado para tareas multi-archivo extensas.
- Sobrecoste de razonamiento: las preguntas factuales simples pueden generar trazas think innecesariamente largas. Hay una variante Instruct (sin razonamiento) anunciada pero no publicada.
- Cuantizacion: se recomienda Q8_0 sobre Q4_K_M cuando la VRAM lo permite, especialmente en razonamiento multivuelta.
- Idiomas: solo se declara ingles; no hay garantias de calidad en castellano ni en otros idiomas, aunque el modelo base Qwen3 tenga cobertura multilingue.
- Sin datos verificados de rendimiento post-ajuste: los benchmarks del modelo ajustado estan pendientes, por lo que cualquier evaluacion de calidad en produccion debe realizarse de forma local.
- Datos de evaluacion del autor: los valores de la tabla de benchmarks corresponden al modelo base antes del ajuste y no a Logos 2.5; no deben interpretarse como rendimiento del fine-tune.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero deben revisarse tambien las condiciones de los modelos y datasets de origen (Qwen3-4B-Thinking-2507, KodCode, OpenCoder, ultrachat_200k).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/assFDASD/logos-2.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset KodCode-V1-SFT-R1: https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-R1
- Dataset OpenCoder opc-sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Fichero GGUF Q8_0: https://huggingface.co/assFDASD/logos-2.5/resolve/main/logos25-thinking-q8_0.gguf
- Fichero GGUF Q4_K_M: https://huggingface.co/assFDASD/logos-2.5/resolve/main/logos25-thinking-q4_k_m.gguf
- Modelfile para Ollama (Q8_0): https://huggingface.co/assFDASD/logos-2.5/resolve/main/Modelfile.thinking.q8
- Modelfile para Ollama (Q4_K_M): https://huggingface.co/assFDASD/logos-2.5/resolve/main/Modelfile.thinking
