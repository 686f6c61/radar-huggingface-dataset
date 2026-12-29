# azemel/Qwen3.5-0.8B-GGUF-4bit

## Resumen

Qwen3.5-0.8B-GGUF-4bit es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario azemel. El repositorio incluye únicamente la parte de texto del modelo original (sin entrada de imagen ni cabeza de predicción multi-token), pensada para su uso con llama.cpp en dispositivos, con especial foco en Android y ejecución on-device.

El archivo ocupa unos 647 MB y combina cuantización GPTQ en grupos de 64 con escalas únicas, traducida a bloques Q4_0 y Q8_0 de llama.cpp: las capas ffn_gate, ffn_up, atención q/k/v/output y la atención lineal qkv usan Q4_0, mientras que ffn_down, la salida y puerta de la atención lineal y la tabla de tokens usan Q8_0. El resto de pesos pequeños (normas, convoluciones) quedan en F32.

Su relevancia radica en servir como base para los adaptadores de traducción del mismo autor (43 MB por par de idiomas), que modifican los códigos almacenados y permiten mejorar traducciones entre inglés, polaco y ruso sin recuantizar el modelo. Sin adaptador, funciona como un pequeño modelo de chat ordinario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (centrada en Qwen3.5), parte de texto únicamente |
| Parametros totales | 752.393.024 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ en grupos de 64 con una escala; mapeado a Q4_0 y Q8_0 en GGUF (más F32 para pesos pequeños) |
| Idiomas soportados | en, pl, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base Qwen3.5-0.8B, del que se conserva solo la parte textual. Según la model card, los pesos se seleccionaron mediante GPTQ en grupos de 64 con una única escala por grupo; como Q4_0 y Q8_0 de llama.cpp usan una escala por cada 32 pesos, cada escala aparece dos veces y los códigos se copian sin un segundo redondeo. La asignación de tipos es: Q4_0 para ffn_gate, ffn_up, proyecciones de atención q/k/v/output y atención lineal qkv; Q8_0 para ffn_down, salida y puerta de la atención lineal y tabla de tokens; F32 para normas, convoluciones y otros pesos pequeños. Un grupo de ceros tiene escala 2^-14 y códigos cero (en el archivo Core ML la escala es 0; los adaptadores tratan ambos casos igual).

No se detalla en la información disponible el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO. La innovación destacable del repositorio es la compatibilidad numérica con la versión Core ML 4-bit del mismo autor, de modo que los adaptadores de traducción (43 MB por par de idiomas) funcionan sobre ambos formatos. Los adaptadores no son LoRA de llama.cpp: modifican los códigos almacenados y aplican la escala del grupo k/2 al bloque k de cada fila.

## Capacidades

- Generación de texto conversacional en inglés, polaco y ruso.
- Traducción entre inglés, polaco y ruso mediante adaptadores específicos (inglés↔polaco, polaco↔ruso, inglés↔ruso).
- Ejecución on-device con llama.cpp, orientada a Android.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Sin adaptador, actúa como un modelo de chat pequeño convencional.
- No incluye entrada de imagen (parte de texto únicamente).
- No incluye cabeza de predicción multi-token.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Traducción inglés↔polaco en dispositivos móviles: con el adaptador correspondiente (43 MB), el modelo traduce frases con chrF medio de 61,1 (en→pl) y 70,6 (pl→en) en llama.cpp b13805, lo que permite integrar traducción offline en aplicaciones Android sin conexión.
- Traducción polaco↔ruso en entornos sin GPU: el par de adaptadores añade traducción bidireccional (69,5 pl→ru, 71,9 ru→pl) sobre un modelo de 647 MB, adecuado para aplicaciones de mensajería o atención al cliente multilingüe en dispositivos de gama media.
- Chat local en Android: el modelo funciona como chat ordinario en llama.cpp sin adaptador, útil para asistentes básicos offline en inglés, polaco o ruso con requisitos mínimos de memoria.
- Base para adaptadores personalizados de traducción: al coincidir numéricamente con la versión Core ML 4-bit, sirve como punto de partida para entrenar adaptadores adicionales por pares de idiomas sobre el mismo archivo de pesos.
- Prototipado de pipelines de traducción sin conexión: investigadores pueden evaluar calidad de traducción en llama.cpp con muestras pequeñas (73-74 frases de Tatoeba por dirección) antes de escalar a modelos mayores.
- Integración en aplicaciones Edge/NPU: el tamaño de 647 MB y el formato GGUF permiten desplegar el modelo en entornos con memoria limitada (Raspberry Pi, móviles) usando llama.cpp como motor de inferencia.

## Benchmarks y rendimiento

La model card publica chrF medio por frase en llama.cpp b13805 frente al modelo PyTorch sobre 73-74 frases de Tatoeba excluidas del entrenamiento (la incertidumbre de la muestra es de varios puntos):

| Dirección | Este archivo + adaptador | PyTorch |
|---|---:|---:|
| Inglés → Polaco | 61,1 | 60,3 |
| Polaco → Inglés | 70,6 | 70,9 |
| Ruso → Polaco | 69,5 | 69,8 |
| Polaco → Ruso | 71,9 | 71,8 |
| Inglés → Ruso | 75,2 | 76,1 |
| Ruso → Inglés | 75,8 | 75,8 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6-0,8 GB para el archivo GGUF de 647 MB con su contexto asociado; el resto depende de la longitud de contexto.
- GPU recomendadas: no se especifica un modelo; por tamaño, funciona en GPUs consumer de gama baja y en CPUs.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre (por ejemplo, GTX 1050 Ti o superiores); también en CPU y dispositivos Android.
- Opciones de despliegue: llama.cpp (versión b13805 usada en las pruebas), con soporte de endpoints; el formato GGUF también es compatible con herramientas como Ollama o llama-cpp-python, aunque no se mencionan explícitamente.
- Latencia y throughput estimados: no disponibles; las pruebas se realizaron en procesador con llama.cpp b13805 sin cifras de velocidad publicadas.
- Compatibilidad con el archivo Core ML 4-bit del mismo autor: los adaptadores sirven para ambos formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azemel/Qwen3.5-0.8B-GGUF-4bit | 752.393.024 | no disponible | GGUF (Q4_0/Q8_0/F32) | apache-2.0 | Hugging Face, 0 descargas |
| azemel/Qwen3.5-0.8B-CoreML-4bit | no disponible | no disponible | Core ML | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0.8B (aprox.) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos frente a otros modelos cuantizados de tamaño similar.

## Limitaciones y advertencias

- Errores conocidos en traducción: las sumas en zloty polaco a menudo se convierten a otra moneda; se detectan errores gramaticales y palabras inventadas, especialmente en polaco.
- Solo se verificaron los idiomas inglés, polaco y ruso; otros idiomas no se comprobaron.
- La muestra de evaluación es pequeña (73-74 frases por dirección), con incertidumbre de varios puntos; los resultados no son extrapolables a dominios generales.
- El modelo no incluye entrada de imagen ni cabeza de predicción multi-token; es solo texto.
- Riesgo de alucinación y sesgos: no hay información específica en la model card.
- Los archivos .adapter no son LoRA de llama.cpp; requieren el procedimiento de aplicación descrito en el repositorio de adaptadores (escala de grupo k/2 por bloque k).
- El repositorio tiene 0 descargas y 0 likes, y está creado y actualizado el mismo día; no hay historial de mantenimiento.
- Licencia apache-2.0 permite uso comercial, pero el autor declara no estar afiliado ni respaldado por el equipo Qwen.
- Longitud de contexto no disponible: debe consultarse el modelo base para planificar despliegues con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/azemel/Qwen3.5-0.8B-GGUF-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión Core ML 4-bit: https://huggingface.co/azemel/Qwen3.5-0.8B-CoreML-4bit
- Adaptadores de traducción: https://huggingface.co/azemel/Qwen3.5-0.8B-translation-adapters
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper GPTQ: https://arxiv.org/abs/2210.17323
