# botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida Mini es una cuantización GGUF en tailandés del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La variante la publica el usuario botnick bajo el paraguas del proyecto srida.ai, y su objetivo es ofrecer un modelo de 35B totales (unos 3B activos por token) capaz de ejecutarse en equipos con poca memoria unificada, en concreto un Mac de 16 GB, manteniendo competencia en tailandés e inglés. El archivo principal recomendado ocupa 15,7 GB y alcanza 24-26 tok/s en un Apple M6 de 16 GB con llama.cpp.

El modelo parte de la cuantización IQ3_XXS de ISTA-DASLab (GSQ-RCO) y le sustituye la cabeza de salida por una versión afinada para tailandés (rank-3, Q8_0). Sobre esa base se aplican dos variantes: una "incrustada" que elimina la dirección de rechazo directamente en los pesos (122 tensores modificados) y una "original" que mantiene los pesos intactos y aplica un vector de control en tiempo de inferencia con valor −0,1. La model card reporta 0 rechazos en 800 peticiones de prueba y una calidad medida por pares equivalente a Srida v2 Q8_0 (60 GB) sin diferencias significativas.

La relevancia actual está en la combinación de tres factores: un MoE de 35B con solo 3B activos, una cuantización agresiva que lo hace caber en 16 GB, y un ajuste específico de tailandés con decodificación asistida por tabla n-gram almacenada en disco (11,5 GB) que no consume RAM. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q8_0 (variante incrustada); IQ3_XXS (variante original); tabla n-gram en IQ4_NL y Q8_0 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en shards de 2 partes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, según la model card. Srida Mini no reentrena el modelo: parte de la cuantización IQ3_XXS de ISTA-DASLab (método GSQ-RCO) y de la cuantización Q8_0 de Srida v2. Sobre esa base se sustituye la cabeza `output.weight` por una versión afinada para tailandés en Q8_0, con una receta de rango 3 heredada del proyecto centillex (Wisp). El resto de tensores (910 en la variante original) se mantienen byte a byte idénticos al archivo de ISTA.

La innovación técnica principal es doble. Por un lado, la variante "incrustada" aplica una edición de 122 tensores para eliminar la dirección de rechazo de los pesos, de modo que el modelo no requiere configuración adicional en tiempo de ejecución. Por otro, se incorpora una tabla n-gram de decodificación especulativa (11,5 GB en IQ4_NL o 21,8 GB en Q8_0) que se lee desde disco fila a fila, sin ocupar RAM, lo que acelera la generación en hardware limitado. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original de Qwen4 ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto en tailandés e inglés con calidad medida por pares frente a Srida v2 Q8_0.
- Razonamiento y conversación multi-turno (capacidad heredada del modelo base Qwen4-35B-A3B).
- Generación de código y matemáticas (capacidad heredada del modelo base; no se aportan benchmarks específicos).
- Modo "sin censura": la model card reporta 0 rechazos en 800 peticiones de prueba, tanto en la variante incrustada como en la original con vector de control.
- Decodificación especulativa mediante tabla n-gram almacenada en disco.
- Ejecución en Apple Silicon con memoria unificada de 16 GB.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en tailandés en hardware de consumo: el modelo permite desplegar un asistente multi-turno en un Mac de 16 GB a 24-26 tok/s, adecuado para prototipos y uso personal sin infraestructura GPU dedicada.
- Generación de contenido en tailandés sin restricciones temáticas: la variante sin censura evita rechazos en tareas creativas, periodismo o investigación donde el filtrado por defecto resulta limitado.
- Investigación sobre alineación y abliteración: la disponibilidad de dos variantes (incrustada y con vector de control) permite comparar el efecto de cada método sobre el mismo modelo base.
- Despliegue en portátiles Apple Silicon para desarrolladores que viajan o trabajan sin acceso a clúster: el archivo IQ3_XXS de 15,7 GB encaja en 16 GB de memoria unificada.
- Evaluación comparativa de cuantizaciones: los cinco tamaños publicados (13,6 a 38,2 GB) permiten medir el compromiso entre calidad y huella de memoria en un mismo modelo.
- Servicio de generación de texto de bajo coste con licencia Apache-2.0: al no requerir GPU de datacenter, se puede ofrecer como backend en entornos con recursos limitados.
- Fine-tuning o experimentación sobre la cabeza tailandesa: la receta rank-3 documentada y los archivos separados facilitan reproducir el ajuste idiomático sobre otras cuantizaciones.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas operativas:

| Metrica | Valor |
|---|---|
| Throughput en Apple M6 16 GB (llama.cpp) | 24-26 tok/s |
| Rechazos en prueba de 800 peticiones | 0/800 |
| Calidad frente a Srida v2 Q8_0 (60 GB) | Equivalente por pares, sin diferencias significativas |
| Tamano del archivo principal recomendado | 15,7 GB (IQ3_XXS) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB para IQ3_XXS (15,7 GB de pesos); 13,6 GB para IQ2_S; 14,6 GB para Q2_K_XL; 16,7 GB para IQ3_S; 38,2 GB para Q8_0.
- La tabla n-gram (11,5 GB en IQ4_NL o 21,8 GB en Q8_0) se lee desde disco y no consume RAM, pero requiere espacio en almacenamiento.
- GPU recomendadas: no se especifican GPU de datacenter en la model card; el caso documentado es Apple Silicon (M6, 16 GB). Para el archivo Q8_0 se necesitaría al menos 40 GB de memoria.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de memoria unificada o VRAM (por ejemplo, Apple Silicon de 16 GB); para GPUs discretas de 16 GB habría que verificar el soporte de llama.cpp con offload parcial.
- Opciones de despliegue: llama.cpp (versión b13146 o superior; el vector de control requiere el commit `db7654f` del 5 de diciembre de 2026). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 24-26 tok/s en Apple M6 de 16 GB con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Srida Mini (este) | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF en HF | Cuantización tailandesa sin censura, 15,7 GB |
| Srida v2 Q8_0 | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF en HF | 60 GB, referencia de calidad usada en la comparación por pares |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | HF | Modelo original de Alibaba Cloud, sin ajuste tailandés ni abliteración |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF en HF | Cuantización GSQ-RCO base, sin cabeza tailandesa |

## Limitaciones y advertencias

- Modelo "sin censura": la eliminación de la dirección de rechazo puede producir contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por cuantizaciones agresivas (IQ2_S, Q2_K_XL).
- Idiomas limitados a tailandés e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con ventanas largas.
- El recuento de parámetros (35B) figura como no verificado en los metadatos de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La variante original requiere aplicar el vector de control con valor −0,1 y una versión concreta de llama.cpp; una configuración incorrecta puede reactivar los rechazos.
- La tabla n-gram requiere espacio en disco (11,5 o 21,8 GB) y su ausencia o mal nombrado impide el funcionamiento de la decodificación especulativa.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- Fecha de publicación (diciembre de 2026) y autoría (botnick) implican un modelo reciente con poca validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización sin censura de referencia: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Ajuste tailandés de referencia: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Srida v2 GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Srida v2 FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Srida v2 NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
- Licencia: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF/blob/main/LICENSE
