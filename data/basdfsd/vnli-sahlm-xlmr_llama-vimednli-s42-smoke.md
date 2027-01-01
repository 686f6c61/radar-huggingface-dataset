# BASDFSD/vnli-sahlm-xlmr_llama-vimednli-s42-smoke

## Resumen

`vnli-sahlm-xlmr_llama-vimednli-s42-smoke` es un checkpoint experimental de clasificación de texto en vietnamita para la tarea de inferencia de lenguaje natural (NLI), publicado por el usuario BASDFSD en Hugging Face. El modelo parte de un codificador `FacebookAI/xlm-roberta-base` combinado con un decodificador congelado de `meta-llama/Llama-3.2-3B-Instruct`, un esquema híbrido poco habitual en clasificación.

El propio autor advierte de que se trata de una prueba de humo ("smoke test") del pipeline sobre 48 ejemplos y de que las métricas obtenidas carecen de significado. Los resultados publicados (Macro-F1 de 0,1667 en dev y 0,2330 en test) son coherentes con un entrenamiento de apenas 0,2 minutos en una NVIDIA H200.

Por su naturaleza experimental y las métricas degeneradas, el modelo no es apto para uso en producción. Su interés es únicamente como referencia de una arquitectura híbrida codificador-decodificador aplicada a NLI en un idioma de bajos recursos como el vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador XLM-RoBERTa-base + decodificador Llama-3.2-3B-Instruct congelado |
| Parametros totales | 3.546.331.395 |
| Parametros activos | No disponible (no es MoE); 333.581.571 parámetros entrenados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decodificador congelado en 4 bits (según model card) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible (se aplican las licencias de los modelos base) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo combina dos piezas de base: el codificador `FacebookAI/xlm-roberta-base`, que procesa el texto de entrada, y el decodificador de `meta-llama/Llama-3.2-3B-Instruct`, cuyos pesos se mantienen congelados y cuantizados en 4 bits. Solo se entrenaron 333.581.571 de los 3.546.331.395 parámetros totales, lo que indica que únicamente se ajustó un subconjunto pequeño (probablemente proyecciones y cabeza de clasificación) sobre el dataset `vimednli`.

El entrenamiento se describe como una prueba corta del pipeline: 0,2 minutos sobre una NVIDIA H200 con un pico de memoria de 45,1 GiB en un escenario de "smoke test" de 48 ejemplos y semilla 42. No se especifica técnica de alineación (RLHF, DPO ni supervisión adicional), composición del dataset de entrenamiento ni número de tokens procesados. Los pesos entrenados se guardan en `best.pt` y los del decodificador provienen del modelo base congelado.

## Capacidades

- Clasificación de pares de frases en vietnamita para la tarea NLI (etiquetas de implicación, contradicción o neutralidad, según el dataset `vimednli`).
- Salida de probabilidades por clase mediante la cabeza de clasificación del pipeline `text-classification`.
- Capacidad multilingüe limitada: el codificador base (XLM-R) es multilingüe, pero el modelo solo se ha trabajado y evaluado en vietnamita.
- No se documentan capacidades de generación de texto libre, tool calling, agentes de múltiples pasos, razonamiento matemático ni visión.
- No se describe modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Validación de pipelines de NLI en vietnamita: el modelo sirve como referencia mínima para comprobar que el flujo de entrenamiento, carga de pesos y evaluación funciona de extremo a extremo antes de lanzar experimentos serios.
- Prototipado de sistemas de paráfrasis o detección de contradicciones en vietnamita: aunque las métricas son degeneradas, permite probar la integración de un modelo NLI en un prototipo de API de clasificación.
- Demostración de arquitecturas híbridas codificador-decodificador: útil en investigación para estudiar cómo congelar un decodificador cuantizado a 4 bits y entrenar solo proyecciones para tareas de clasificación.
- Reproducción de benchmarks de NLI en `vimednli`: el modelo y el script asociado (semilla 42) sirven como línea base reproducible para comparar configuraciones futuras.
- Experimentos de eficiencia: la cifra de latencia (6,40 ms/ejemplo, batch 32 en H200) permite estimar el coste de inferencia de arquitecturas con decodificador congelado y cuantizado.
- Educación y divulgación: ejemplo didáctico de cómo conectar un codificador como XLM-RoBERTa con un decodificador como Llama-3.2-3B-Instruct para una tarea discriminativa.

## Benchmarks y rendimiento

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0,1667 | 0,3333 |
| test | 0,2330 | 0,3542 |

El autor indica explícitamente que estas puntuaciones corresponden a una prueba de pipeline sobre 48 ejemplos y que "las puntuaciones no tienen significado". No se han publicado resultados adicionales ni comparaciones con modelos de referencia.

## Requisitos de hardware

- Inferencia en precisión completa: el tamaño total del repositorio es de 1,3 GB, coherente con un checkpoint mixto en el que el decodificador ya va cuantizado en 4 bits.
- GPU: el entrenamiento se realizó en una NVIDIA H200 con un pico de 45,1 GiB de VRAM; se puede asumir una demanda similar para cargar el modelo completo con el decodificador en 4 bits.
- En GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB): no disponible; el pico de memoria observado en H200 sugiere que el modelo no encaja con holgura en 24 GB sin optimizaciones adicionales.
- Latencia reportada: 6,40 ms por ejemplo con batch 32 en NVIDIA H200.
- Opciones de despliegue: la model card solo menciona PyTorch (`best.pt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Metrica relevante |
|---|---|---|---|---|---|---|
| vnli-sahlm-xlmr_llama-vimednli-s42-smoke | NLI híbrido (XLM-R + Llama-3.2-3B) | 3,55 mil M (0,33 mil M entrenados) | No disponible | No disponible | Hugging Face (0 descargas) | Macro-F1 test 0,2330 |
| XLM-RoBERTa-base | Codificador multilingüe | ~278 M | 512 tokens | MIT | Hugging Face | No aplica a NLI directamente |
| Llama-3.2-3B-Instruct | Decodificador generativo | 3,21 mil M | 128 mil tokens | Llama 3.2 Community License | Hugging Face, licencia restringida | No aplica a NLI directamente |

No se dispone de otros modelos NLI en vietnamita comparables en la información aportada.

## Limitaciones y advertencias

- El propio autor declara que el modelo es una prueba de humo con métricas sin significado; no debe usarse como referencia de rendimiento ni en producción.
- Las métricas en dev y test son peores que un clasificador aleatorio en varias clases (Macro-F1 de 0,1667 y accuracy de 0,3333 en un problema de tres clases), lo que sugiere un modelo apenas entrenado o mal calibrado.
- No hay información sobre sesgos del modelo, ya que no se ha realizado evaluación lingüística ni demográfica.
- Riesgo alto de alucinación e inconsistencias en las etiquetas por lo escaso del entrenamiento.
- Licencia no disponible: se aplican las licencias de los modelos base (MIT de XLM-R y Llama 3.2 Community License para el decodificador), lo que puede restringir uso comercial del resultado combinado.
- Solo soporta vietnamita según la metadata; no hay garantías para otros idiomas.
- No hay documentación sobre estabilidad en contextos largos ni sobre el comportamiento con entradas fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-xlmr_llama-vimednli-s42-smoke
- Modelo base codificador: https://huggingface.co/FacebookAI/xlm-roberta-base
- Modelo base decodificador: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de evaluación: no disponible como enlace en la información proporcionada
