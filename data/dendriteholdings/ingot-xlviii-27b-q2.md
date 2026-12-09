# dendriteholdings/Ingot-XLVIII-27B-Q2

## Resumen

Ingot-XLVIII-27B-Q2 es un modelo de lenguaje de 26.895.998.464 parámetros (aproximadamente 27B) distribuido en formato GGUF y publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo maestro fijo y el validador corona la copia que permanece más próxima a él. El modelo parte de prism-ml/Ternary-Bonsai-2-27B-gguf y conserva sus códigos ternarios, mientras que el resto de pesos han sido reajustados por el minero para acercarse al maestro Qwen3.8-27B.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización extrema: pesos ternarios empaquetados a 1,75 y 2,125 bits por peso, con ficheros de 5,95 GB y 7,21 GB respectivamente para un modelo de 27B. Por otro, ilustra un flujo de trabajo poco habitual en el que la evaluación se hace por divergencia KL respecto a un profesor BF16 en lugar de por benchmarks de tarea.

El modelo es de generación de texto y no funciona con llama.cpp estándar: requiere el fork de DendriteLabs de llama.cpp de PrismML en un commit concreto, e incluye un drafter de decodificación especulativa opcional (DFlash 2) para acelerar la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal y rotación Hadamard (familia Ternary Bonsai 2); detalles completos no disponibles |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 a 1,75 bits por peso y PQ2_0 a 2,125 bits por peso (mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML, que emplea pesos ternarios y, según las referencias del repositorio, incluye atención lineal y una rotación Hadamard aplicada a las activaciones; el fork de Dendrite fusiona en Metal esa rotación con la actualización de estado de la atención lineal. No se dispone de detalles sobre número de capas, dimensión oculta, cabezas de atención ni composición exacta del bloque transformer.

El entrenamiento es un refinamiento (finetune) sobre el modelo base: el minero conserva los códigos ternarios de Bonsai 2 y reajusta el resto de pesos para acercarse al maestro Qwen3.8-27B. No se documenta el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La evaluación se realiza midiendo la divergencia KL entre las distribuciones del siguiente token del profesor BF16 y las del modelo, sobre los tokens de respuesta de cada dominio y ponderando por la cuota de muestras de cada dominio. El resultado reportado es KL = 0,07698 frente a 0,07819 del modelo coronado anterior. El repositorio incluye además un drafter DFlash 2 de decodificación especulativa entrenado para esta familia.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, condicionado por el maestro Qwen3.8-27B hacia el que se ha ajustado.
- Capacidad multimodal opcional: se puede añadir la torre de visión de Ternary-Bonsai-2-27B como proyector (mmproj en Q8_0 o BF16); la calidad de imagen no está probada para estos pesos.
- Decodificación especulativa mediante el drafter DFlash 2, con ~1,8x de aceleración en decodificación greedy y ~1,3-1,4x con sampling, a cambio de ~6 GB adicionales de VRAM.
- Compatibilidad con endpoints (tag endpoints_compatible) y servidor llama-server con plantilla Jinja (--jinja).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de gama alta con VRAM limitada: con 5,95 GB (PTQ1_0) o 7,21 GB (PQ2_0), el modelo cabe en GPUs de consumo de 8-12 GB y permite servir un modelo de 27B donde un BF16 equivalente no cabría. Adecuado para prototipos y demos locales.
- Servicio de chat en GPU de servidor: en una RTX PRO 6000 Blackwell (96 GB) el modelo decodifica a 137-145 tok/s y procesa prompt a 3.865 tok/s, suficiente para atención al cliente automatizada con conversaciones multi-turno y baja latencia percibida.
- Inferencia en Apple Silicon: en un Mac Studio M3 Ultra (80 núcleos GPU, 512 GB) con el fork de Dendrite se obtienen 52,8-56,4 tok/s de decodificación y 368-432 tok/s de prompt, útil para entornos de desarrollo y estaciones de trabajo sin GPU NVIDIA.
- Aceleración de generación con drafter: en aplicaciones de chat en streaming o generación de código en un IDE, el drafter DFlash 2 reduce el tiempo hasta el primer token completo y aumenta el throughput greedy en ~1,8x, con un coste de ~6 GB de VRAM adicional.
- Investigación sobre cuantización ternaria: el par de ficheros PTQ1_0 y PQ2_0, que contienen los mismos pesos con distinto empaquetado, permite estudiar el compromiso entre tamaño (1,75 frente a 2,125 bpw) y velocidad de decodificación en GPU (145 frente a 137 tok/s en RTX PRO 6000).
- Evaluación de alineamiento por KL: el modelo sirve como caso de estudio de metodologías de evaluación basadas en divergencia respecto a un profesor, útil para quienes diseñan pipelines de selección de modelos en entornos tipo Bittensor.
- Experimentos multimodales: añadiendo el mmproj de Bonsai 2 se puede probar entrada de imágenes en tareas de descripción o VQA, asumiendo que la calidad no está validada para estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de calidad es la divergencia KL frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ este modelo) en su eval ganadora | 0,07698 |
| KL(profesor ‖ modelo coronado anterior) en la misma eval | 0,07819 |

Rendimiento de inferencia (llama-bench, tg128 y pp512, batch 1):

| Plataforma | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB), -ngl 99 -fa 1 | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB), -ngl 99 -fa 1 | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; no se han medido otras tarjetas.

## Requisitos de hardware

- VRAM para pesos: 5,95 GB con PTQ1_0 y 7,21 GB con PQ2_0. El fichero de 2 bits decodifica más rápido en GPU; el de 1,75 bpw ocupa menos.
- VRAM adicional para el drafter DFlash 2 (Q8_0): aproximadamente 6 GB.
- VRAM adicional para la torre de visión (mmproj Q8_0 o BF16): no cuantificada en la información disponible.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) medida a 137-145 tok/s; RTX 5090 reportada por PrismML a 142 tok/s con PQ2_0; cualquier GPU con al menos 8-12 GB de VRAM libre debería poder cargar los pesos, aunque no se han publicado medidas en tarjetas de consumo menores.
- Cabe en GPU de consumo: sí, por tamaño de pesos (7,21 GB en PQ2_0), siempre que se use el fork de llama.cpp compatible.
- Opciones de despliegue: llama-server del fork DendriteLabs de llama.cpp en el commit 40e2018879d328e41cb0695ecaa862755172612c; no funciona con llama.cpp estándar. No se menciona soporte para vLLM, TGI u Ollama.
- Aceleración Apple Silicon: el fork de Dendrite con parche Metal mejora la decodificación de 43-44,5 a 52,8-56,4 tok/s frente al fork stock.
- Throughput: 3.865 tok/s de prompt en RTX PRO 6000 Blackwell; 368-432 tok/s de prompt en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Ingot-XLVIII-27B-Q2 | 26,9B | no disponible | Ternaria 1,75 / 2,125 bpw | KL 0,07698; 137-145 tok/s en RTX PRO 6000 | no disponible |
| Ternary-Bonsai-2-27B (Prism ML, base) | ~27B | no disponible | Ternaria (PQ2_0, PTQ1_0) | 142 tok/s en RTX 5090 (PQ2_0); KL no disponible | no disponible |
| Ingot-genesis-27B-Q2 (dendriteholdings) | ~27B | no disponible | Ternaria Q2 | no disponible | no disponible |
| Qwen3.8-27B (profesor de referencia) | ~27B | no disponible | BF16 (referencia) | usado como profesor; sin datos de rendimiento | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del inglés o de los idiomas cubiertos por el maestro Qwen3.8-27B.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin medirla empíricamente.
- No funciona con llama.cpp estándar: requiere el fork de DendriteLabs en un commit concreto; esto limita la portabilidad y complica el mantenimiento en producción.
- La calidad se ha evaluado únicamente por divergencia KL frente al profesor, no por benchmarks de tarea; un KL bajo no garantiza buen rendimiento en razonamiento, código o matemáticas.
- La capacidad de visión es experimental: la torre mmproj se diseñó para genesis, no para estos pesos, y la calidad de imagen no está probada.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 27B cuantizado a 2 bits, es esperable una degradación respecto al profesor BF16, aunque el ajuste del minero busca minimizarla.
- Sesgos: no documentados.
- El drafter DFlash 2 añade ~6 GB de VRAM y su ganancia (~1,8x greedy, ~1,3-1,4x con sampling) depende del régimen de decodificación.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVIII-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector de visión (Q8_0): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión (BF16): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Drafter especulativo: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
