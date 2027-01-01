# BASDFSD/vnli-sahlm-encoder_infoxlm-vimednli-s42-smoke

## Resumen

El modelo `BASDFSD/vnli-sahlm-encoder_infoxlm-vimednli-s42-smoke` es un clasificador de texto para la tarea de inferencia de lenguaje natural (NLI) en vietnamita, obtenido mediante ajuste fino del encoder multilingüe `microsoft/infoxlm-base`. Lo publica el usuario BASDFSD como un experimento de tipo smoke test: la propia model card advierte de que las métricas proceden de una prueba de pipeline sobre 48 ejemplos y carecen de valor interpretativo.

El modelo tiene 278.045.955 parámetros y se distribuye en un repositorio de 1,1 GB con pesos en formato PyTorch (`best.pt`). Su relevancia es limitada: se trata de un artefacto de validación técnica más que de un modelo listo para producción, útil únicamente como referencia de cómo se estructura un fine-tuning de InfoXLM-base sobre el corpus ViMedNLI con semilla 42.

No se dispone de información sobre la licencia, los datos exactos de entrenamiento ni resultados de benchmarks fiables, por lo que cualquier evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (InfoXLM-base, base de XLM-RoBERTa) |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona pesos de decodificador congelados en 4 bits procedentes del modelo base) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible (la model card indica que se aplican las licencias de los modelos base) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/infoxlm-base`, un encoder transformer de la familia XLM-RoBERTa preentrenado con objetivos de modelado de lenguaje enmascarado sobre corpus multilingües, con énfasis en datos de baja recursos como el vietnamita. Sobre esa base se ha realizado un ajuste fino supervisado para clasificación de pares de frases en la tarea NLI del dataset ViMedNLI, con semilla 42.

Los detalles de entrenamiento son mínimos según la model card: se indica una duración de 0,0 minutos en una NVIDIA H200 con pico de memoria de 6,5 GiB, lo que sugiere un entrenamiento muy corto o una ejecución de prueba (smoke test) sin épocas completas. No se especifica número de tokens, composición del dataset, ni uso de técnicas como RLHF o DPO (no aplicables habitualmente a tareas de clasificación). Los pesos de `best.pt` incluyen el modelo ajustado, mientras que los pesos del decodificador en 4 bits proceden congelados del modelo base.

## Capacidades

- Clasificación de pares de frases para NLI en vietnamita (entailment, contradiction, neutral, según el formato del dataset ViMedNLI).
- Codificación de texto en vietnamita con representaciones contextuales.
- Inferencia en modo encoder-only, sin generación de texto.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al vietnamita por los datos de ajuste, aunque la base InfoXLM es multilingüe.

## Casos de uso

- Validación de pipelines de clasificación NLI en vietnamita: sirve como ejemplo reproducible para comprobar que un flujo de fine-tuning con semilla fija funciona de extremo a extremo antes de lanzar experimentos completos.
- Prototipado de sistemas de detección de contradicciones en textos vietnamitas: puede integrarse como clasificador base en un pipeline de verificación de afirmaciones, siempre que se reentrene con datos suficientes.
- Pruebas de integración en entornos de desarrollo: al tener un tamaño manejable (278 M de parámetros) y pesos PyTorch, encaja en tests de humo de infraestructura de inferencia.
- Referencia para investigaciones sobre ajuste fino de InfoXLM en corpus médicos vietnamitas (ViMedNLI), documentando hiperparámetros y consumo de memoria en H200.
- Benchmark interno de latencia: la model card reporta 1,19 ms/ejemplo con batch 32 en H200, útil como línea base para comparar configuraciones de despliegue.
- Estudio de cuantización: los pesos de decodificador congelados en 4 bits permiten explorar técnicas de compresión sobre encoders multilingües.

## Benchmarks y rendimiento

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0,1906 | 0,3125 |
| test | 0,2311 | 0,3333 |

La model card advierte explícitamente de que estos resultados proceden de una prueba de pipeline sobre 48 ejemplos y no tienen significado. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 1,1 GB para los pesos (278 M de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en FP16/BF16: aproximadamente 0,6 GB de pesos, cómodo en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card reporta pruebas en NVIDIA H200 con pico de 6,5 GiB durante entrenamiento.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4070, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime. No se ha validado para vLLM, llama.cpp ni Ollama (no son encoders estándar para esos motores).
- Latencia y throughput reportados: 1,19 ms/ejemplo con batch 32 en NVIDIA H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BASDFSD/vnli-sahlm-encoder_infoxlm-vimednli-s42-smoke | 278 M | no disponible | NLI vietnamita | no disponible | Hugging Face |
| microsoft/infoxlm-base | ~278 M | 512 tokens (XLM-R estándar) | Modelo base multilingüe | MIT (según repositorio original) | Hugging Face |
| xlm-roberta-base | ~278 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| VietAI/vit5-base | ~220 M | 512 tokens | Generación vietnamita | MIT | Hugging Face |

La comparativa se limita a modelos base de tamaño similar, ya que este artefacto es un ajuste fino con fines de prueba y no tiene métricas fiables que permitan comparar rendimiento.

## Limitaciones y advertencias

- Las métricas publicadas (Macro-F1 0,19 en dev, 0,23 en test) corresponden a un smoke test sobre 48 ejemplos y no son representativas.
- El modelo no está entrenado de forma completa; probablemente no generaliza a datos reales.
- Licencia no declarada explícitamente: se indica que aplican las licencias de los modelos base, pero conviene verificar antes de cualquier uso comercial.
- Alcance idiomático restringido al vietnamita tras el ajuste.
- No hay información sobre sesgos, riesgo de alucinación (limitado al ser clasificador) ni robustez frente a entradas fuera de dominio.
- No se recomienda su uso en producción sin un reentrenamiento completo y una evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-encoder_infoxlm-vimednli-s42-smoke
- Modelo base: https://huggingface.co/microsoft/infoxlm-base
- Paper de InfoXLM: no disponible en la información proporcionada
- Dataset ViMedNLI: no disponible en la información proporcionada
