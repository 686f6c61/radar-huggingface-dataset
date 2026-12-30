# Mindcraft/picaro-minigolfo-s101

## Resumen

picaro (Parámetro Golfo · Minigolfo) es un modelo de lenguaje de 97.516.759 parámetros desarrollado por Mindcraft y publicado con licencia Apache 2.0. Se trata de un modelo pequeño, orientado a lenguas iberorromances (castellano, catalán, gallego) y euskera, entrenado sobre una porción (500 millones de tokens) del corpus `rubenfb23/parametro-golfo-train`.

La arquitectura, denominada Tramontana 16L, es un transformer de 16 capas con dimensión de modelo d=640, atención con query grouping de 5 grupos (GQA-5), activación xIELU, convolución de atención (CanonConv), indexación de bigramas doble y mezcla de 3 ramas. Incorpora un componente de normalización y optimización denominado NorMuon V4 y una rampa progresiva suave de pérdida por idioma y dominio durante el 55 % inicial del entrenamiento, lo que sugiere un ajuste específico para equilibrar el aprendizaje multilingüe en un presupuesto de cómputo limitado (6ND = 2,926e+17 FLOPs).

Su relevancia actual radica en ser un ejemplo de entrenamiento reproducible de un modelo compacto, con enlaces a código y configuración de entrenamiento públicos, que puede ejecutarse en hardware modesto y sirve como base experimental para técnicas de regularización multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tramontana 16L (transformer decoder-only con GQA-5, xIELU, CanonConv, doble índice de bigramas, mezcla de 3 ramas y NorMuon V4) |
| Parametros totales | 97.516.759 |
| Parametros activos | 97.516.759 (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen en safetensors |
| Idiomas soportados | castellano, catalán, gallego y euskera (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Tramontana de 16 capas (16L) con dimensión interna d=640. Utiliza atención con agrupamiento de consultas de 5 grupos (GQA-5), activación xIELU y un mecanismo denominado CanonConv, junto con indexación de bigramas doble y una mezcla de tres ramas. El optimizador y esquema de normalización se identifica como NorMuon V4.

Se entrenó sobre 500.000.000 tokens tomados como prefijo del corpus `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`). El cómputo declarado es 6ND = 2,926e+17 FLOPs, con 2,944e+17 operaciones causales medidas, dentro del límite de 3,0e17. Destaca la inclusión de una rampa progresiva suave de pérdida por idioma y dominio aplicada durante el 55 % inicial del entrenamiento, orientada a controlar el sesgo entre lenguas y dominios. El resultado reportado es de 1,0256 BPB. No se detalla si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera, según las etiquetas declaradas en la model card.
- Capacidad de modelado de lenguaje general (entrenado con objetivo autoregresivo), adecuada para tareas básicas de continuación y generación.
- Razonamiento y matemáticas: no se documentan capacidades específicas en la información disponible.
- Generación de código y tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision, audio y modo de pensamiento: no disponibles.

## Casos de uso

- Autocompletado y generación de texto en lenguas minorizadas: puede usarse como modelo base para tareas de continuación textual en gallego, euskera y catalán gracias a su entrenamiento multilingüe declarado, aunque requiere evaluación previa.
- Experimentación académica en regularización multilingüe: la rampa progresiva de pérdida por idioma y dominio lo convierte en un caso reproducible para estudiar control de mezcla de datos en modelos pequeños.
- Prototipado local en portátiles y equipos sin GPU dedicada: con ~97,5 millones de parámetros, cabe en CPU o GPU de gama de entrada, lo que permite iterar rápido en entornos de desarrollo.
- Base para fine-tuning ligero en dominios concretos: su tamaño reducido permite ajustes con LoRA o full fine-tuning en una sola GPU consumer, útil para clasificación o resumen en dominios pequeños.
- Evaluación comparativa de arquitecturas alternativas (GQA, CanonConv, xIELU): sirve como referencia para medir impacto de estas innovaciones frente a transformers estándar de igual tamaño.
- Docencia y formación en entrenamiento de LLM: la disponibilidad del commit de código y del corpus permiten reproducir el pipeline completo en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado en la model card es la pérdida en bits por byte (1,0256 BPB) sobre el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada: en fp16, aproximadamente 200 MB de pesos (97,5 M × 2 bytes); en bf16 similar; en cuantización 4 bits, en torno a 50-60 MB. Los buffers de activación y el caché KV dependen de la longitud de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM resulta suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100, etc.). Funciona sin problemas en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch/Hugging Face `transformers` si la arquitectura Tramontana está soportada; en caso contrario, requiere cargador propio a partir del código del repositorio. La conversión a GGUF/llama.cpp o la integración en vLLM, TGI u Ollama no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picaro (Parámetro Golfo · Minigolfo) | 97,5 M | no disponible | castellano, catalán, gallego, euskera | Apache 2.0 | Hugging Face + código de entrenamiento público |
| Modelos tipo GPT-2 small | ~124 M | 1.024 tokens | mayoritariamente inglés | MIT | Amplia, con soporte en transformers |
| Modelos tipo pythia-70M | ~70 M | 2.048 tokens | inglés | Apache 2.0 | Amplia, con soporte en transformers |

No se dispone de benchmarks comparativos publicados para este modelo; la comparativa se limita a parámetros, contexto y licencia. Para modelos comparables en lenguas iberorromances con entrenamiento abierto no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación elevado: al ser un modelo de ~97 M de parámetros entrenado con 500 M de tokens, su capacidad de razonamiento factual es muy limitada y puede generar contenido plausible pero incorrecto.
- Contexto no especificado: la model card no indica la longitud de contexto, lo que impide garantizar comportamiento por encima de secuencias cortas.
- Idiomas declarados solo por etiquetas: no hay evaluación cuantitativa publicada del rendimiento en castellano, catalán, gallego o euskera; el rendimiento real en estos idiomas debe verificarse empíricamente.
- Sin datos de sesgos: no se ha documentado análisis de sesgos ni de toxicidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del corpus de entrenamiento (`rubenfb23/parametro-golfo-train`) y del código fuente (repositorio de ArthurOstapenko) antes de producción.
- Soporte de herramientas: la ausencia de integración documentada con `transformers`, vLLM, llama.cpp u Ollama implica trabajo adicional de ingeniería para desplegarlo.
- Publicación reciente: creado y actualizado el 2026-12-29, sin descargas ni likes registrados; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-minigolfo-s101
- Commit de código: https://github.com/ArthurOstapenko/parametro-golfo/commit/b42cb26496d2ceb914bff5284b5f1b9d731e8392
- Corpus de entrenamiento: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
