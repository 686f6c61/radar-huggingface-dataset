# influence-reward-hacking/pythia-1b-sft

## Resumen

Pythia-1B SFT es un ajuste fino supervisado del modelo base EleutherAI/pythia-1b, publicado por el usuario influence-reward-hacking. El ajuste se ha realizado sobre el split de entrenamiento SFT del conjunto de datos AlpacaFarm (alpaca_instructions/sft.json), un dataset de instrucciones en inglés derivado de Alpaca. El modelo se distribuye como un adaptador LoRA (formato PEFT) que debe cargarse sobre los pesos originales de Pythia-1B.

Por su naturaleza de adaptador y su origen (un repositorio de investigación asociado a un experimento sobre reward hacking en influencia), conviene tratarlo como un artefacto experimental de reproducción de estudios, no como un modelo listo para producción. La model card es mínima y no documenta licencia, idiomas, contexto ni cuantizaciones. El repositorio tiene un tamaño de 0,0 GB, coherente con un adaptador pequeño en lugar de pesos completos.

La relevancia actual es acotada: sirve para investigar cómo el ajuste SFT de un modelo pequeño (~1B) afecta al comportamiento ante instrucciones, en el contexto de experimentos sobre influencia y reward hacking. No hay benchmarks ni evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pythia-1B) con adaptador LoRA (PEFT) |
| Parámetros totales | Base: 1,0 billion (Pythia-1B); adaptador: no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el modelo base Pythia-1B usa 2048 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (el dataset AlpacaFarm SFT está en inglés) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Pythia-1B, un transformer decoder-only autocausal de 1,0 billion de parámetros publicado por EleutherAI. Sobre él se aplica un ajuste fino supervisado (SFT) mediante LoRA, según se deduce del código de carga con `PeftModel` y `autocast_adapter_dtype=False`. El repo contiene el adaptador, no los pesos completos, por lo que es necesario descargar `EleutherAI/pythia-1b` y redimensionar los embeddings de tokens con `resize_token_embeddings(len(tokenizer), pad_to_multiple_of=8)` antes de cargar el adaptador.

Los datos de entrenamiento son el split SFT de AlpacaFarm, un conjunto de instrucciones y respuestas generadas automáticamente a partir de Alpaca (no se documenta el número exacto de ejemplos ni si hubo filtrado adicional). No se informa de uso de RLHF ni DPO; es un SFT puro. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), datos de composición del dataset ni innovaciones técnicas. No hay información sobre precisión de entrenamiento, duración ni datos de tokens.

## Capacidades

- Generación de texto e instrucciones en inglés, heredada del modelo base y del dataset SFT.
- Razonamiento básico y respuesta a prompts de estilo Alpaca (instrucción → respuesta).
- Generación de código y matemáticas de forma limitada, según lo que el modelo base Pythia-1B y el dataset AlpacaFarm permitan; no hay evaluación publicada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el dataset de entrenamiento es en inglés.
- Capacidades especiales (modo thinking, visión, audio): ninguna documentada.
- Etiquetas think: no se mencionan.

## Casos de uso

- Investigación en reward hacking e influencia: el modelo es un artefacto de un repositorio experimental (influence-reward-hacking), útil para reproducir estudios sobre cómo el SFT de modelos pequeños afecta a la conducta ante instrucciones. Su tamaño de 1B y su adaptador permiten iteraciones rápidas en entornos académicos.
- Experimentos de comparación base vs. SFT: el adaptador permite cargar sobre Pythia-1B y evaluar el delta de comportamiento entre el modelo base y el ajustado en tareas de instrucciones, sin necesidad de pesos completos adicionales.
- Prototipado de pipelines de evaluación de instrucciones: por su tamaño y facilidad de carga con `transformers` + `peft`, puede integrarse en scripts de benchmarking de bajo coste en GPU única.
- Reproducción de resultados de AlpacaFarm: útil para verificaciones rápidas de comportamiento en el split SFT de AlpacaFarm en un modelo 1B.
- Docencia y formación: como ejemplo práctico de carga de un adaptador LoRA sobre un modelo base con `resize_token_embeddings` y `PeftModel`, ilustra el flujo PEFT para investigadores.
- Evaluación de seguridad de adaptadores: por su origen en un repositorio de investigación sobre reward hacking, puede emplearse en pruebas de detección de comportamientos no deseados en modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1B parámetros en bfloat16 ocupa aproximadamente 2 GB de pesos; el adaptador añade una cantidad marginal (no disponible). Con cuantización de 8 bits o 4 bits (si se aplica mediante herramientas externas, no documentadas en la ficha) cabría en menos de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en bfloat16; GPUs de gama alta (A100, H100, RTX 4090) son más que suficientes y no son necesarias.
- GPU de consumo: cabe cómodamente en GPUs consumer como RTX 3060, RTX 4070, RTX 4090 o incluso GPUs con 4-8 GB de VRAM para inferencia con cuantización.
- Opciones de despliegue: carga mediante Hugging Face `transformers` + `peft` (según el ejemplo de la model card). Opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador, aunque podría convertirse a GGUF si se fusiona el adaptador con el modelo base (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-1b-sft | 1B (base) + LoRA | no disponible | no disponible | Hugging Face (adaptador PEFT) | SFT sobre AlpacaFarm; experimental |
| EleutherAI/pythia-1b | 1B | 2048 tokens | Apache 2.0 (según el modelo base original, no confirmado en esta ficha) | Hugging Face | Modelo base de referencia; sin SFT |
| Modelos SFT de 1B comparables | 1B | no disponible | no disponible | Hugging Face | No se dispone de datos de benchmarks en la información proporcionada |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a la mera existencia de alternativas de tamaño similar.

## Limitaciones y advertencias

- La model card no declara licencia; antes de cualquier uso comercial debe consultarse la licencia del modelo base (EleutherAI/pythia-1b) y del dataset AlpacaFarm, y aclararse la del adaptador con el autor.
- El repositorio no documenta idiomas; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo de 1B ajustado con SFT sobre AlpacaFarm, es previsible una fiabilidad limitada en hechos, matemáticas y código, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: heredados del modelo base Pythia y del dataset AlpacaFarm; no se documentan evaluaciones de sesgo ni de seguridad.
- Longitud de contexto: no se confirma en la ficha; el uso está condicionado por el modelo base y no se documentan pruebas de contexto largo.
- El modelo se distribuye como adaptador; es imprescindible cargar el base `EleutherAI/pythia-1b` y aplicar `resize_token_embeddings`, lo que introduce riesgo de errores de configuración en producción.
- El origen del repositorio (influence-reward-hacking) sugiere un uso experimental; no hay garantía de mantenimiento, soporte ni estabilidad de la API.
- No se han documentado opciones de cuantización ni compatibilidad con servidores de inferencia; el despliegue en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-1b-sft
- Modelo base: https://huggingface.co/EleutherAI/pythia-1b
- Dataset AlpacaFarm (split SFT): https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_instructions/sft.json
- Librería PEFT: https://huggingface.co/docs/peft
