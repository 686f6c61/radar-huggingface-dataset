# influence-reward-hacking/pythia-410m-sft

## Resumen

Pythia-410M SFT es un ajuste fino supervisado (SFT) del modelo base EleutherAI/pythia-410m, publicado por el usuario influence-reward-hacking. El modelo se ha entrenado sobre la partición SFT del conjunto de datos AlpacaFarm (tatsu-lab/alpaca_farm, archivo sft.json), una colección de instrucciones y respuestas diseñada para investigación en alineamiento y aprendizaje por refuerzo con retroalimentación humana (RLHF).

Se distribuye como un adaptador PEFT (LoRA) sobre el modelo base Pythia-410M, no como pesos completos. La model card incluye un ejemplo de carga que instancia el base con `AutoModelForCausalLM`, redimensiona los embeddings para acomodar el tokenizador del adaptador y carga el adaptador con `PeftModel`. El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de investigación recién publicado y sin validación comunitaria.

Es relevante dentro del contexto de investigación sobre *reward hacking* e influencia, ya que proporciona una línea base ajustada por SFT de Pythia a 410M parámetros, barata de ejecutar, reproducible y adecuada para experimentos controlados. No obstante, no cuenta con licencia declarada, idiomas especificados ni resultados de benchmarks publicados, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia GPT-NeoX/Pythia) |
| Parametros totales | 410 millones (modelo base Pythia-410M); adaptador PEFT adicional no cuantificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Pythia-410M usa 2048 tokens, dato no confirmado por la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT compatible con safetensors; el modelo base se carga desde EleutherAI/pythia-410m |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT del checkpoint base EleutherAI/pythia-410m, un transformer causal decoder-only de 410 millones de parámetros de la suite Pythia. El adaptador se aplica sobre los pesos del base y se carga con `PeftModel.from_pretrained`, lo que sugiere un entrenamiento con LoRA u otra técnica PEFT, aunque la model card no especifica el método exacto ni los hiperparámetros (rango, alpha, tasa de aprendizaje, pasos).

Los datos de entrenamiento corresponden a la partición SFT de AlpacaFarm (`tatsu-lab/alpaca_farm`, `alpaca_instructions/sft.json`), un conjunto de instrucciones y respuestas generado y filtrado para investigación en RLHF. La model card no documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon etapas de RLHF o DPO adicionales. Tampoco describe innovaciones técnicas como decodificación especulativa o atención lineal. La carga recomienda `dtype=torch.bfloat16` y `resize_token_embeddings(len(tokenizer), pad_to_multiple_of=8)`, lo que implica que el adaptador puede incluir tokenizador propio y embeddings redimensionados.

## Capacidades

- Generación de texto autoregresiva a partir de instrucciones en formato SFT (estilo Alpaca: instrucción, entrada, respuesta).
- Seguimiento básico de instrucciones para el tamaño de 410 millones de parámetros.
- Razonamiento elemental, matemáticas sencillas y generación de código de baja complejidad, limitado por la capacidad del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte específico de agentes ni razonamiento multi-paso estructurado.
- Multilingüismo no disponible: la model card no lista idiomas; AlpacaFarm está predominantemente en inglés.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Experimentos de investigación en *reward hacking* e influencia: el adaptador permite reproducir una línea base SFT a 410M parámetros y comparar la respuesta del modelo frente a variaciones de recompensa o de datos de preferencia, con un coste computacional muy bajo.
- Estudio de metodologías PEFT: al distribuirse como adaptador, permite analizar cómo el ajuste fino por SFT modifica el modelo base y sirve para validar pipelines de carga con `PeftModel` y redimensionado de embeddings.
- Generación de respuestas sintéticas para conjuntos de evaluación: el modelo puede producir respuestas de referencia rápidas en entornos de bajo presupuesto para construir datasets de comparación.
- Pruebas de reproducibilidad en entornos docentes: su tamaño (410M) y formato de adaptador facilitan demostraciones en aula o laboratorio sobre SFT y alineamiento, ejecutables en una única GPU consumer.
- Evaluación de seguridad y alucinación a pequeña escala: sirve como modelo controlado para medir tasas de alucinación o sesgo tras SFT antes de escalar a modelos mayores.
- Prototipado de asistentes de instrucciones de baja criticidad: para tareas internas de generación de texto corto, borradores o resúmenes, en entornos de investigación sin requisitos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en bf16/fp16 para el modelo base de 410M parámetros, más la sobrecarga del adaptador (no cuantificada en la model card). En cuantización de 4 u 8 bits el consumo sería aún menor, aunque no se documentan cuantizaciones disponibles.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090); también cabe en CPU para inferencia lenta.
- Cabe en GPU consumer: sí, en todas las gamas actuales con 4 GB o más de VRAM.
- Opciones de despliegue: Hugging Face Transformers con PEFT (método documentado en la model card); llama.cpp, Ollama, TGI o vLLM no están documentados para este adaptador y requerirían conversión o fusión previa con el base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-410m-sft | 410M + adaptador PEFT | No disponible | SFT sobre AlpacaFarm | No disponible | Hugging Face, repositorio de 0.0 GB sin descargas |
| EleutherAI/pythia-410m | 410M | 2048 tokens (no confirmado en esta ficha) | Modelo base preentrenado | Apache 2.0 (según el repositorio upstream; no verificado aquí) | Ampliamente disponible en Hugging Face |
| Stanford Alpaca (7B) | 7B | 2048 tokens | SFT sobre instrucciones Alpaca | Uso no comercial (según el proyecto original; no verificado aquí) | Disponible en Hugging Face |
| Mistral-7B-Instruct | 7B | 8192 tokens | SFT + DPO | Apache 2.0 (según el repositorio original; no verificado aquí) | Ampliamente disponible |

La comparativa se limita a referencias de la misma categoría (instrucción-SFT) o del mismo modelo base; los datos de licencia y contexto de los modelos alternativos no proceden de la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica el régimen de uso, por lo que no puede asumirse uso comercial sin aclaración previa del autor.
- Idiomas no disponibles: no hay garantía de calidad fuera del inglés, idioma predominante en AlpacaFarm.
- Riesgo de alucinación: al ser un modelo de 410M ajustado sobre un dataset relativamente pequeño de instrucciones, es propenso a generar contenido incorrecto o incoherente.
- Sesgos: el modelo base Pythia y AlpacaFarm pueden arrastrar sesgos de los datos de preentrenamiento y de generación sintética; no hay evaluación documentada.
- Limitaciones de contexto: la model card no confirma la ventana de contexto; el tamaño efectivo dependerá del base Pythia-410M.
- Sin datos de rendimiento: no hay benchmarks, descargas ni validación comunitaria que permitan estimar calidad objetiva.
- Estado del repositorio: tamaño 0.0 GB y 0 descargas sugieren un artefacto de investigación reciente; conviene verificar la integridad de los archivos del adaptador antes de usarlo.
- Uso en producción no recomendado: pensado para investigación en alineamiento y *reward hacking*, no para despliegues con usuarios finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-410m-sft
- Dataset AlpacaFarm (split SFT): https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_instructions/sft.json
- Modelo base: https://huggingface.co/EleutherAI/pythia-410m
