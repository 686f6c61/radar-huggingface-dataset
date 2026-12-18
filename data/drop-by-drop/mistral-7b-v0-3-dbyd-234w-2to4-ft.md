# Drop-by-Drop/Mistral-7B-v0.3-DbyD-234W-2to4-FT

## Resumen

Mistral-7B-v0.3-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Mistral-7B-v0.3 (Mistral AI) desarrollado por Drop-by-Drop (DbyD) mediante una técnica de cuantización aditiva "any-precision". El checkpoint permite ejecutar el mismo conjunto de pesos a 2, 3 o 4 bits por peso sin recuantizar, ya que las precisiones inferiores son prefijos de las superiores.

El modelo resuelve el problema de tener que almacenar y servir checkpoints separados para cada nivel de precisión, lo que simplifica el despliegue en entornos con restricciones de memoria variables. La arquitectura subyacente es la de Mistral-7B-v0.3 (transformer denso con 7.250 millones de parámetros en el modelo base; los pesos cuantizados del repo suman 3.762.819.072 elementos almacenados), con una ventana de contexto de 32.768 tokens en el modelo base y 4.096 tokens en la evaluación publicada.

Es relevante porque demuestra una aproximación práctica a la cuantización de precisión variable con degradación controlada de perplejidad, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-7B-v0.3), pesos cuantizados con cuantizacion aditiva DbyD |
| Parametros totales | 7.250 millones (modelo base); 3.762.819.072 elementos de peso en el checkpoint cuantizado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; evaluado a 4.096 tokens |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, cambio en caliente sin recargar); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only denso de Mistral AI con atención de ventana deslizante y 32.768 tokens de contexto. Sobre esos pesos, DbyD aplica cuantización aditiva con 4 codebooks, códigos de 8 bits y grupos de 8 pesos, combinada con una rotación Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atípicos.

El proceso de calibración utiliza el conjunto de entrenamiento de WikiText-2 (1.024 secuencias de 4.096 tokens). Tras una calibración capa por capa, se aplica un ajuste fino con pérdida KL de tipo Matryoshka simultáneamente a 2, 3 y 4 bits, lo que permite que las precisiones bajas sean prefijos de las altas y se pueda cambiar de precisión en tiempo de ejecución mediante `set_bits()` sin recargar el modelo. La medición reportada de bits por peso es 4,01 a 4 bits, 3,01 a 3 bits y 2,01 a 2 bits.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas heredados del modelo base (no se detalla la lista).
- Razonamiento y conocimiento general propios de Mistral-7B-v0.3.
- Generación de código y matemáticas (capacidades heredadas del modelo base, no evaluadas en la model card).
- Cambio dinámico de precisión (2, 3 o 4 bits) en tiempo de ejecución sin recuantizar ni recargar pesos.
- Compatible con `text-generation-inference` y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Despliegue con presupuesto de memoria variable: cargar el checkpoint a 4 bits y bajar a 3 o 2 bits bajo presión de VRAM mediante `set_bits()`, sin necesidad de mantener tres checkpoints distintos en disco.
- Servicio de generación de texto en GPUs de gama media: a 2 bits el checkpoint ocupa aproximadamente la mitad que a 4 bits, permitiendo servir Mistral-7B en GPUs consumer con memoria limitada.
- Evaluación comparativa de precisión: usar el mismo checkpoint para medir el impacto de 2, 3 y 4 bits sobre una tarea concreta (perplejidad, QA, resumen) sin variabilidad entre checkpoints.
- Prototipado de pipelines de cuantización any-precision: servir como referencia reproducible para investigar técnicas de cuantización aditiva y rotaciones Hadamard.
- Inferencia en entornos con TGI: al estar etiquetado como `endpoints_compatible` y `text-generation-inference`, puede desplegarse detrás de la API de TGI para aplicaciones de chat o completado.
- Experimentación académica: citar y reproducir los resultados de perplejidad en WikiText-2 y C4 a 2, 3 y 4 bits como línea base frente a otros métodos de cuantización.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4.096, una sola ejecución):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4,95 | 7,48 |
| 4 bits | 4,01 | 5,05 | 7,67 |
| 3 bits | 3,01 | 5,31 | 8,09 |
| 2 bits | 2,01 | 6,67 | 10,42 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según bits/peso medidos y 7.250 millones de parámetros):
  - 4 bits: ~3,6 GB de pesos + overhead de activaciones y KV cache.
  - 3 bits: ~2,7 GB de pesos + overhead.
  - 2 bits: ~1,8 GB de pesos + overhead.
  - A 4.096 tokens de contexto, el KV cache añade aproximadamente 0,5-1 GB adicionales según lote.
- GPU recomendadas: A100, H100 o L40S para producción con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia de un solo usuario.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente a 3 o 4 bits.
- Opciones de despliegue: `transformers` con el módulo `dbyd_hf` incluido en el repo (carga mediante `load_dbyd`), y `text-generation-inference` (etiqueta `text-generation-inference`). No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-234W-2to4-FT | 7,25B | 32.768 (base) | 2/3/4 bits any-precision | Apache 2.0 | Hugging Face (Drop-by-Drop) |
| mistralai/Mistral-7B-v0.3 | 7,25B | 32.768 | FP16/BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | FP16/BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Checkpoints GGUF de Mistral-7B (p. ej. Q4_K_M) | 7,25B | 32.768 | 4-5 bits fijos | Apache 2.0 | Hugging Face (comunidad) |

La ventaja diferencial del checkpoint DbyD es la precisión variable en un único archivo; los GGUF ofrecen mayor compatibilidad con llama.cpp pero requieren un archivo por nivel de cuantización.

## Limitaciones y advertencias

- La model card advierte de que los resultados de perplejidad provienen de una única ejecución; no hay validación repetida ni intervalos de confianza.
- El modelo es una cuantización del base, por lo que hereda sus sesgos y su riesgo de alucinación; la cuantización a 2 bits degrada notablemente la perplejidad (6,67 en WikiText-2 frente a 4,95 en FP16).
- No se documenta el soporte de idiomas ni evaluaciones multilingües del checkpoint cuantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que los pesos fueron modificados por cuantización; conviene verificar obligaciones de atribución respecto al modelo base.
- No se documenta compatibilidad con llama.cpp, Ollama ni vLLM; el uso está orientado a `transformers` con el módulo `dbyd_hf` o a TGI.
- La cita del paper contiene marcadores `TODO` sin completar; no hay referencia bibliográfica definitiva.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio del autor en Hugging Face: https://huggingface.co/Drop-by-Drop
