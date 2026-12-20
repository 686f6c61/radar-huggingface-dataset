# billingsmoore/mlotsawa-ground-base

## Resumen

mlotsawa-ground-base es un modelo de traduccion automatica neuronal para tibetano clasico a ingles, desarrollado por billingsmoore en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia, como parte del proyecto MLotsawa. Se trata de un fine-tuning de google-t5/t5-base, con 222,8 millones de parametros, especializado en textos budistas tibetanos en escritura Uchen.

El modelo resuelve la necesidad de traduccion accesible y ligera de corpus dharma tibetanos, un dominio con escasez de traductores cualificados y de herramientas automatizadas. Es un modelo "ground" o base: su rendimiento es razonable, pero el autor lo disena explicitamente como punto de partida para fine-tuning posterior sobre corpus mayores o tradiciones especificas (por ejemplo, Dzogchen). Su tamano compacto le permite ejecutarse en CPU local, lo que lo hace util para editores de traduccion de escritorio y flujos de trabajo sin GPU.

Utiliza un tokenizador propio llamado getok (billingsmoore/getok-v0) y espera entradas en escritura Uchen. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 base) |
| Parametros totales | 222.805.248 (~223 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de fine-tuning usa max_length=256) |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantizacion via transformers/PyTorch) |
| Idiomas soportados | Tibetano (bo) y ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google-t5/t5-base, un transformer encoder-decoder de tipo text-to-text con 223 millones de parametros. T5 emplea un objetivo de denoising span-corruption durante el preentrenamiento y aqui se adapta a la tarea de traduccion mediante fine-tuning supervisado con pares tibetano-ingles.

El autor describe el modelo como un "ground model": entrenado sobre un corpus inicial de textos budistas tibetanos, con la intencion de servir de base para fine-tuning adicional. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (T5 base tipicamente no usa RLHF). La investigacion asociada, Moore & Lauren (2025), "Optimizing T5 for Lightweight Tibetan-English Translation", documenta el procedimiento de optimizacion del modelo. El tokenizador getok-v0 es una pieza tecnica destacable, disenado especificamente para tibetano.

## Capacidades

- Traduccion de tibetano clasico (escritura Uchen) a ingles.
- Generacion de texto en ingles como salida de la traduccion.
- Procesamiento por lotes de frases o lineas mediante pipeline de transformers.
- Ejecucion en CPU y GPU (el ejemplo oficial usa device='cpu').
- Integracion con la interfaz grafica SimpleTranslationUI para traducir documentos .txt, .docx y .pdf.
- Fine-tuning posterior sobre datasets propios (receta de entrenamiento incluida en la model card).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de textos liturgicos y sadhanas budistas: el modelo traduce lineas de plegarias y versos en Uchen a ingles, como demuestra el ejemplo de la model card con tres lineas de alabanza y oracion.
- Edicion y revision de traducciones en escritorio: mediante SimpleTranslationUI, un traductor puede cargar documentos .docx o .pdf y obtener borradores de traduccion en local sin GPU, acelerando el flujo de trabajo editorial.
- Fine-tuning por tradicion especifica: investigadores pueden reentrenar el modelo sobre corpus de Dzogchen o de una escuela concreta para mejorar la calidad en ese subdominio, usando la receta proporcionada.
- Procesamiento de corpus para investigacion academica: digitalizacion y traduccion preliminar de colecciones tibetanas para analisis textual, busqueda y alineamiento.
- Base para modelos mayores: al ser un ground model ligero, sirve como punto de partida en pipelines de investigacion que luego escalan a modelos mayores o a corpus mas amplios.
- Herramientas de aprendizaje de tibetano: estudiantes pueden usar el modelo para obtener traducciones de referencia rapidas de pasajes y comparar con traducciones humanas.
- Integracion en aplicaciones web o de linea de comandos: el pipeline de transformers permite incrustar la traduccion en herramientas propias con endpoints compatibles con text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (BLEU, chrF, TER) en la informacion disponible. La model card declara las metricas bleu, ter y chrf como parte de la evaluacion, pero no incluye sus valores. El autor remite al benchmark y leaderboard del Khyentse Vision Project (kvp-tibetan-translation-benchmark-v0.4) para evaluacion comparativa, sin cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en precision completa (fp32) para los 223 M de parametros; alrededor de 0,45 GB en fp16/bf16. El repo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no las necesita.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Opciones de despliegue: transformers (pipeline oficial), text-generation-inference (tag endpoints_compatible), y despliegue local via SimpleTranslationUI. No se menciona soporte GGUF/llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor indica que el modelo esta pensado para ejecucion en CPU local, lo que sugiere latencias de segundos por lote de frases, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mlotsawa-ground-base | ~223 M | No disponible | bo, en | MIT | Fine-tuning de T5-base, tokenizador getok, orientado a textos budistas |
| google-t5/t5-base | ~223 M | 512 tokens (configuracion estandar de T5) | Multilingue (preentrenamiento) | Apache 2.0 | Modelo base generalista; no especializado en tibetano |
| Modelos del Khyentse Vision Project | No disponible | No disponible | bo, en | No disponible | Benchmark y leaderboard de traduccion tibetano-ingles; alternativas evaluadas alli |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Rendimiento limitado por diseno: el autor lo califica como "ground model", pensado como base para fine-tuning, no como solucion final de maxima calidad.
- Restriccion de escritura: espera entrada en escritura Uchen; otras escrituras tibetanas (por ejemplo, Umê) no estan soportadas segun la informacion disponible.
- Dominio restringido: entrenado para textos budistas tibetanos; el rendimiento fuera de ese dominio (lenguaje coloquial, textos modernos, otros generos) es incierto.
- Riesgo de alucinacion: como todo modelo generativo de traduccion, puede producir traducciones plausibles pero incorrectas en pasajes dificiles o terminos tecnicos.
- Contexto limitado: el ejemplo de fine-tuning usa max_length=256; la longitud de contexto real no esta documentada, lo que puede truncar pasajes largos.
- Idiomas: solo tibetano e ingles; no soporta otros pares de idiomas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la informacion disponible.
- Sin datos de benchmarks publicados: no es posible verificar cuantitativamente la calidad frente a alternativas sin acudir al leaderboard externo del Khyentse Vision Project.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- Tokenizador getok: https://huggingface.co/billingsmoore/getok-v0
- Repositorio MLotsawa: https://github.com/billingsmoore/MLotsawa
- Codigo del paper: https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Paper (Moore & Lauren, 2025): https://doi.org/10.21203/rs.3.rs-7409829/v1
- SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Benchmark Khyentse Vision: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard tibetano: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
