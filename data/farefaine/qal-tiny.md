# farefaine/qal-tiny

## Resumen

Qal tiny es un modelo de lenguaje de tipo GPT entrenado desde cero para el tigriña (idioma `ti`, código ISO 639-1), una lengua semítica etíope de bajos recursos. Lo desarrolla el autor independiente farefaine como parte de la serie *Building Qal*, y esta es la variante más pequeña de un conjunto de cinco tallas entrenadas con los mismos datos, tokenizador y receta, lo que permite compararlas entre sí. El modelo es deliberadamente minúsculo: 5,8 millones de parámetros, dos capas de transformer y una ventana de contexto de solo 128 tokens.

Su relevancia es metodológica más que de producto. La mayoría de los modelos multilingües apenas cubren el tigriña con unos pocos miles de tokens en sus corpus, mientras que Qal se entrena exclusivamente con texto en ese idioma y publica la receta completa, el código y las métricas de validación y test. Sirve como línea base reproducible para investigar modelos de lenguaje en lenguas de bajos recursos y como punto de partida para escalar a las tallas superiores de la familia.

No es un modelo de propósito general ni un asistente: no ha pasado por ajuste de instrucciones ni por RLHF, y su función realista es la investigación, la experimentación con tokenizadores y arquitecturas sobre tigriña, y la generación de texto de relleno o demostrativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (2 capas, 4 cabezas, dimensión de embedding 256) |
| Parámetros totales | 5.805.568 (según model card); 5.838.336 según los safetensors del repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Tigriña (`ti`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (carga mediante la clase `GPT` del repositorio de GitHub, librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con embeddings posicionales absolutos aprendidos, 2 capas, 4 cabezas de atención y una dimensión oculta de 256. El tokenizador es un BPE con un vocabulario de 8.192 tokens, entrenado presumiblemente sobre el mismo corpus. La ventana de contexto de 128 tokens es extremadamente corta incluso para los estándares de modelos pequeños y condiciona por completo los usos posibles.

El entrenamiento se hizo desde cero sobre una versión limpiada del dataset `farefaine/tigrinya-pretraining`, de unos 79 millones de tokens por época, durante 30 épocas (96.420 pasos) con batch de 192 secuencias de 128 tokens. Se usó AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, precisión mixta BF16 y una única GPU. El schedule de learning rate es warmup-stable-decay: pico de 0,004, mantenido durante el 80 % del entrenamiento y decaído después. No se documenta ningún tipo de ajuste fino supervisado, RLHF ni DPO. Las fuentes de datos declaradas son TLMD (Gaim, Yang y Park, 2021), el corpus de la SeReT Foundation Language Team y TiQuAD (Gaim, Yang, Park y Park, 2023), en su mayoría texto periodístico.

## Capacidades

- Generación de texto autoregresiva en tigriña, con muestreo por temperatura (el ejemplo de la model card usa temperatura 0,8).
- Modelado de lenguaje puro: no hay ajuste de instrucciones, por lo que no responde a prompts como órdenes.
- Tokenización BPE específica para tigriña con vocabulario de 8.192 piezas, reutilizable en otros proyectos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de pensamiento (thinking), visión, audio ni modalidad alguna más allá del texto.
- Monolingüe: solo tigriña; no se documenta capacitación en amárico, ge'ez ni inglés.

## Casos de uso

- Línea base de investigación en lenguas de bajos recursos: sirve para medir perplejidad de referencia (49,5 en validación, 50,1 en test) antes de entrenar modelos mayores sobre el mismo corpus, ya que las cinco tallas de Qal comparten datos y receta.
- Estudio de tokenizadores para tigriña: el vocabulario BPE de 8.192 tokens y el script de entrenamiento del repositorio permiten analizar la fertilidad del tokenizador y comparar con tokenizadores multilingües comerciales.
- Pruebas de infraestructura y pipelines de entrenamiento: con 5,8 M de parámetros cabe en cualquier GPU consumer y permite validar de extremo a extremo un pipeline (tokenización, bucle de entrenamiento, evaluación, publicación en Hugging Face) en minutos.
- Generación de texto sintético de relleno en tigriña para pruebas de interfaz, demostraciones o datasets de aumento, aceptando que el contenido no será fiable factualmente.
- Docencia y divulgación: es un ejemplo completo y abierto de cómo entrenar un modelo de lenguaje desde cero, con código, datos, hiperparámetros y métricas publicados, adecuado para cursos de NLP.
- Experimentos de eficiencia y ablaciones: por su tamaño, permite ejecutar barridos de hiperparámetros, comparar schedules de learning rate o probar variantes arquitectónicas con coste computacional despreciable.
- Completado de texto muy corto en tigriña (menos de 128 tokens) en herramientas de demostración o investigación lingüística, sin expectativa de coherencia más allá de unas pocas frases.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de pérdida y perplejidad del propio autor; no hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes en tigriña).

| Split | Loss | Perplejidad |
|---|---|---|
| Validación | 3,901 | 49,5 |
| Test | 3,913 | 50,1 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en FP32 (unos 23 MB de pesos más activaciones y tokenizador); en BF16 o FP16, en torno a 12 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se hizo en una única GPU, sin especificar modelo.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 3050, RTX 4090) y también en CPU, donde la latencia sería aceptable dado el tamaño.
- Opciones de despliegue: la vía documentada es PyTorch con la clase `GPT` del repositorio `farefaine/qal` y la librería `tokenizers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no se puede desplegar directamente en esas herramientas sin conversión.
- Latencia y throughput: no disponibles; por el tamaño, la generación de decenas de tokens debería ser del orden de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en tigriña dentro de la información proporcionada. La comparación más pertinente es interna, con las otras tallas de la familia Qal, de las que solo se sabe que existen y que comparten datos, tokenizador y receta, sin cifras publicadas.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal tiny | 5,8 M | 128 | ti | CC BY-SA 4.0 | Hugging Face + GitHub |
| Otras tallas de Qal | no disponible | no disponible | ti | no disponible | no disponible en la información |
| Modelos multilingües pequeños (p. ej. familia mT5 small, Qwen pequeños) | del orden de cientos de millones a miles de millones | 512 a 32.000 | decenas de idiomas, cobertura mínima de ti | variable (Apache 2.0, MIT, etc.) | Hugging Face |

La comparación con modelos multilingües pequeños es cualitativa: aquellos tienen mucha más capacidad y contexto, pero una cobertura de tigriña marginal, mientras que Qal tiny está entrenado solo en tigriña con un corpus reducido. No hay datos objetivos para decidir cuál genera mejor tigriña.

## Limitaciones y advertencias

- Alucinación alta: el autor advierte explícitamente de que produce tigriña que parece fluida pero no es fiable para hechos.
- No está ajustado para seguir instrucciones; no debe usarse como asistente conversacional.
- Contexto de solo 128 tokens, insuficiente para documentos, diálogos multi-turno o código.
- Entrenado con unos 79 M de tokens de texto mayoritariamente periodístico, por lo que hereda los sesgos de esas fuentes (políticos, geográficos, de género y de actualidad).
- Monolingüe: no comprende ni genera otros idiomas, incluidos el amárico o el inglés.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Discrepancia menor entre el recuento de parámetros de la model card (5.805.568) y los safetensors (5.838.336); conviene verificar la configuración exacta al cargar.
- Sin cuantizaciones publicadas ni soporte en runtimes de inferencia habituales (llama.cpp, vLLM), lo que limita su despliegue fuera de PyTorch.
- Corpus de entrenamiento de dominio estrecho (noticias); el rendimiento caerá en registros técnicos, literarios o conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-tiny
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- Código del proyecto: https://github.com/farefaine/qal
- Serie *Building Qal*: https://farefaine.substack.com
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation Language Team): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD
