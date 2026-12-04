# Kai9987kai/SONAPSE-CONFLUENCE

## Resumen

SONAPSE-CONFLUENCE es un conjunto de modelos experimentales de investigación publicados por el usuario Kai9987kai en Hugging Face. No se trata de un modelo de lenguaje generativo de gran escala, sino de una colección de artefactos de estudio entrenados sobre tareas sintéticas generadas por el propio autor: un modelo de entorno que lee observaciones de señal y distractor y elige izquierda o derecha en una bifurcación, y un modelo de lenguaje que predice el siguiente token dentro de una gramática restringida de localización de objetos. Los pesos se distribuyen en formato NumPy y en el formato compacto propietario CFMODEL1, con un manifiesto de hashes SHA-256.

El paquete incluye además el vocabulario del modelo de lenguaje, un puntero de ranura de respuesta y siete checkpoints de estudio de topología GRU o de conectoma. Los tamaños son extremadamente reducidos: 1.110 bytes para el modelo de entorno y 3.468 bytes para el de lenguaje, incluidos los metadatos del adaptador. La relevancia es puramente metodológica y de reproducibilidad, no de aplicación productiva: sirve como material de investigación sobre arquitecturas recurrentes y cuantización en CPU.

La model card reporta que la precisión sin ayuda del modelo de lenguaje osciló entre el 22,9 % y el 28,4 % en cinco semillas de entrenamiento, y que el puntero depende de un desplazamiento fijo de gramática. El replay PICO-1 utiliza un modelo upstream y no mide estos pesos nuevos. No hay pipeline declarado ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (GRU) y estudios de topología de conectoma; no es un transformer |
| Parametros totales | no disponible (los artefactos pesan 1.110 bytes y 3.468 bytes, incluidos metadatos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (gramática restringida de localización de objetos) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en NumPy y en formato compacto CFMODEL1 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | NumPy y CFMODEL1 (formato compacto propietario), con manifiesto `model_manifest.json` y SHA-256 |

## Arquitectura y entrenamiento

La arquitectura se basa en redes recurrentes de tipo GRU y en estudios de topología de conectoma, según las etiquetas y la descripción del repositorio. No se trata de un transformer ni de un modelo MoE. El modelo de entorno procesa observaciones de señal y distractor y emite una decisión binaria (izquierda o derecha) en una bifurcación. El modelo de lenguaje predice el siguiente token dentro de una gramática de localización de objetos deliberadamente restringida, lo que limita el espacio de salidas y hace que la tarea sea acotada y verificable.

El entrenamiento se realizó sobre tareas originales generadas por el autor, no sobre corpus naturales. La model card indica que la precisión sin ayuda del modelo de lenguaje estuvo entre el 22,9 % y el 28,4 % en cinco semillas, lo que sugiere una tarea con alta entropía o un modelo de capacidad muy limitada. El puntero de respuesta se apoya en un desplazamiento fijo de gramática, un mecanismo de atajo que conviene interpretar con cautela. No se documentan número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. El replay PICO-1 emplea un modelo upstream y no evalúa estos pesos.

## Capacidades

- Predicción de siguiente token en una gramática restringida de localización de objetos.
- Toma de decisiones binarias en un entorno simulado (izquierda o derecha) a partir de observaciones de señal y distractor.
- Estudio de topologías recurrentes (GRU y conectoma) mediante siete checkpoints separados.
- Ejecución local en CPU con NumPy, sin dependencia de GPU.
- Distribución en formato compacto CFMODEL1 con verificación de integridad por SHA-256.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Reproducción de experimentos de investigación: el paquete permite replicar los estudios de topología GRU y conectoma con los siete checkpoints incluidos, usando el runtime de referencia del repositorio fuente.
- Docencia sobre modelos recurrentes: sirve para ilustrar cómo un GRU resuelve una tarea de decisión binaria en un entorno simulado, con pesos de apenas 1.110 bytes.
- Estudio de formatos compactos de pesos: el formato CFMODEL1 y el manifiesto SHA-256 permiten analizar serialización y verificación de integridad en modelos de tamaño mínimo.
- Análisis de gramáticas restringidas: el modelo de lenguaje con gramática de localización de objetos es útil para estudiar decodificación constreñida y el efecto de atajos como el puntero de desplazamiento fijo.
- Pruebas de cuantización en CPU: las etiquetas de cuantización y el tamaño reducido permiten experimentar con precisión numérica en entornos sin GPU.
- Evaluación de robustez ante distractores: el modelo de entorno con observaciones de señal y distractor sirve para medir cómo afectan entradas irrelevantes a una decisión binaria.
- Referencia para auditoría de reproducibilidad: los hashes y el informe científico del repositorio permiten contrastar resultados entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la precisión sin ayuda del modelo de lenguaje, entre 22,9 % y 28,4 % en cinco semillas de entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos están diseñados para ejecución local en CPU con NumPy.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier equipo consumer: los artefactos pesan 1.110 bytes y 3.468 bytes, por lo que la huella de memoria es despreciable.
- Opciones de despliegue: runtime de referencia del repositorio fuente (`confluence.portable`, `confluence.study`) sobre NumPy y `huggingface_hub` para la descarga. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría, dado que se trata de artefactos de investigación de tamaño mínimo y tarea sintética, no de modelos de lenguaje de propósito general.

## Limitaciones y advertencias

- No es un modelo de lenguaje de propósito general: la gramática está restringida a la localización de objetos.
- Precisión sin ayuda baja y variable: entre 22,9 % y 28,4 % en cinco semillas, lo que indica un rendimiento limitado incluso en su tarea acotada.
- El puntero de respuesta depende de un desplazamiento fijo de gramática, un atajo que puede inflar métricas sin reflejar comprensión real.
- El replay PICO-1 usa un modelo upstream y no mide estos pesos nuevos; no debe citarse como validación de este modelo.
- Solo soporta inglés (en).
- Riesgo de alucinación: no aplica en el sentido habitual, pero la predicción de siguiente token en gramática restringida puede producir salidas válidas sintácticamente y erróneas semánticamente.
- Sesgos conocidos: no documentados; al entrenarse sobre tareas sintéticas generadas, los sesgos reflejan el generador de tareas del autor.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción y carece de garantías.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-03), sin pipeline declarado: madurez y mantenimiento no verificables.
- Requiere el checkout fuente concreto (commit `92ea17d5ba8f7ba8ce43c058cf0a0246e1766ece`) para ejecutar el runtime de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-CONFLUENCE
- Repositorio fuente: https://github.com/kai9987kai/SONAPSE-CONFLUENCE/tree/92ea17d5ba8f7ba8ce43c058cf0a0246e1766ece
- Informe científico: https://github.com/kai9987kai/SONAPSE-CONFLUENCE/blob/92ea17d5ba8f7ba8ce43c058cf0a0246e1766ece/reports/SCIENTIFIC_REPORT.md
