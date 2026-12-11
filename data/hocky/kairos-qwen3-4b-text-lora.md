# hocky/kairos-qwen3-4b-text-lora

## Resumen

Kairos es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario hocky, que resuelve una tarea muy concreta: identificar, entre cuatro momentos de un directo transcrito a texto, aquel en el que el chat en vivo se rio con mas intensidad. La respuesta esperada es una unica letra (A, B, C o D). El adaptador se entrena con Halo 1.3.0 mediante SFT y se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,1 GB.

El modelo no es un modelo generalista, sino un ajuste fino orientado a una competicion de post-entrenamiento (White Circle Halo). Se apoya en las capacidades del Qwen3-4B-Instruct-2507 base, que aporta el conocimiento linguistico y el razonamiento sobre transcripciones con ruido conversacional (marcas como [laughs], pausas, hablantes y lineas enfatizadas). La relevancia actual es limitada: el incremento de precision reportado es pequeno y cae dentro del ruido estadistico de la evaluacion.

El adaptador esta pensado para experimentacion e investigacion sobre analisis de humor en directos, no para produccion general. La licencia Apache-2.0 heredada del modelo base permite uso comercial, aunque la tarea y el dataset de entrenamiento condicionan fuertemente su aplicabilidad fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen3-4B-Instruct-2507. Se entreno con Halo 1.3.0 (`halo launch sft`) en una unica GPU H200 a traves de Hugging Face Jobs: 140 pasos, 7,2 minutos, semilla 0, learning rate 1e-4 con schedule coseno, 2 epocas, batch 4 x 4 y perdida solo sobre completions.

Los datos de entrenamiento son 1.172 conjuntos extraidos de 38 directos con licencia CC BY de 14 canales distintos, publicados en el dataset hocky/kairos-laugh. Cada conjunto contiene cuatro fragmentos de transcripcion con matices (sonidos como [laughs], pausas, hablantes y lineas marcadas como (loud)) y la etiqueta corresponde al momento en que el chat se rio mas. La receta concreta esta en `kairos/configs/sft-qwen3-4b-text-lora.yaml` del fork publico de Halo.

## Capacidades

- Clasificacion de cuatro opciones sobre transcripciones de directos: selecciona la letra del momento mas divertido segun el chat.
- Procesamiento de texto con ruido conversacional: reconoce marcas de sonido, pausas, cambios de hablante y enfasis.
- Razonamiento sobre contexto narrativo corto (cuatro fragmentos de un mismo directo).
- Soporte multilingue limitado a ingles, indonesio y malayo, segun los tags del autor.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo thinking ni decodificacion especulativa especifica del adaptador.

## Casos de uso

- Analisis de humor en directos: dado un directo transcrito, el adaptador puede puntuar que momento genero mas reaccion del chat, util para resumenes automaticos de highlights.
- Investigacion sobre comprension de matices conversacionales: sirve como banco de pruebas para estudiar si un modelo de 4B capta senales de humor en transcripciones ruidosas.
- Etiquetado asistido de clips: en pipelines de edicion, puede priorizar fragmentos candidatos a clip viral a partir de la transcripcion y la reaccion del chat.
- Evaluacion de adaptadores LoRA: al ser un caso reproducible con receta publica, se usa como referencia para comparar metodos de post-entrenamiento.
- Moderacion y analisis de audiencia: permite inferir donde se concentra la atencion emocional del publico en un directo, con fines de analitica.
- Docencia y experimentacion: ejemplo didactico de SFT con Halo sobre un modelo Qwen3-4B, con dataset y script de evaluacion publicos.

## Benchmarks y rendimiento

Evaluacion sobre 124 items reservados de 32 directos de 12 canales no vistos en entrenamiento, con letras balanceadas (azar = 0,25) y decodificacion greedy.

| Modelo | Precision | Intervalo 95% |
|---|---|---|
| Qwen3-4B-Instruct-2507 | 0,371 | 0,291-0,459 |
| + este adaptador | 0,403 | 0,321-0,491 |

El autor senala que la mejora es pequena y cae dentro del ruido de 124 items. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un LoRA sobre un modelo de 4B, el requisito vendra determinado por el modelo base y su cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia se puede usar cualquier GPU que soporte el modelo base Qwen3-4B-Instruct-2507.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion del modelo base, aunque no se aportan cifras concretas.
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles; el entrenamiento completo duro 7,2 minutos en una H200 para 140 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Qwen3-4B text LoRA (este) | LoRA sobre 4B | no disponible | 0,403 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,371 | apache-2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables fuera del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base es de 0,032 puntos absolutos y el intervalo de confianza se solapa ampliamente; el autor la califica como dentro del ruido.
- El adaptador esta especializado en una unica tarea de clasificacion de cuatro opciones; no es un modelo de proposito general.
- Idiomas limitados a ingles, indonesio y malayo; no se garantiza comportamiento en castellano.
- Riesgo de alucinacion y de sesgo hacia los patrones del dataset hocky/kairos-laugh (38 directos de 14 canales), con posible sobreajuste a esos canales.
- La tarea depende de transcripciones con marcas de sonido y hablantes; sin ese formato de entrada el rendimiento puede degradarse.
- Licencia Apache-2.0 permite uso comercial, pero la calidad en produccion no esta validada por los resultados publicados.
- No se documentan cuantizaciones ni formatos alternativos de despliegue para el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-qwen3-4b-text-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup de la competicion: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
