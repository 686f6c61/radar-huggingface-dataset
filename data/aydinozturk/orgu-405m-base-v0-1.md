# aydinozturk/Orgu-405M-Base-v0.1

## Resumen

Örgü-405M Base v0.1 es un modelo de lenguaje causal de 405.387.520 parámetros entrenado desde cero por Aydın Öztürk para generar texto en turco. Se trata de un checkpoint temprano de preentrenamiento: el modelo ha procesado 1.580.466.176 tokens (el 17,3 % de los 9,14 mil millones de tokens preparados) y no ha recibido instruction tuning ni entrenamiento de tool calling. Su objetivo declarado es la predicción de continuación de texto en turco, no la conversación ni el seguimiento de instrucciones.

La arquitectura es un transformer tipo Llama (`LlamaForCausalLM`) con 18 capas, dimensión oculta de 1280, GQA con 20 cabezas de atención y 5 cabezas KV, RoPE, RMSNorm y SwiGLU. El contexto máximo es de 2048 tokens y el vocabulario es de 88.000 entradas mediante un tokenizador propio denominado Örgü-88K v2, que no es compatible con `AutoTokenizer` estándar. El modelo se distribuye en BF16 con safetensors (810.793.720 bytes) bajo licencia MIT.

Su relevancia es acotada pero clara: es un ejemplo reproducible de preentrenamiento monolingüe en turco, con código de entrenamiento, tokenizer y pruebas publicadas, útil para investigar tokenización turca y como línea base para modelos pequeños de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (`LlamaForCausalLM`), GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 405.387.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (solo pesos BF16 publicados) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (código y pesos); `models/lemmas.json` bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors, BF16 (810.793.720 bytes) |

Otros datos de configuración: `num_hidden_layers` 18, `hidden_size` 1280, `intermediate_size` 3168, `num_attention_heads` 20, `num_key_value_heads` 5, `vocab_size` 88000, `tie_word_embeddings` true, `bos_token_id` 87997, `eos_token_id` 87998, `pad_token_id` 87999.

## Arquitectura y entrenamiento

El modelo sigue el diseño Llama con atención por grupos de consultas (20 cabezas Q frente a 5 cabezas KV), codificación posicional rotatoria (RoPE), normalización RMSNorm y activación SwiGLU. Los embeddings de entrada y salida están atados (`tie_word_embeddings` true), lo que reduce el número de parámetros dado el vocabulario de 88.000 tokens. No se emplean pesos preentrenados de Llama ni de Bilge: el entrenamiento parte de inicialización aleatoria.

El entrenamiento utilizó AdamW durante 12.058 pasos con 131.072 tokens por paso, lo que suma 1.580.466.176 tokens. El corpus proviene de los conjuntos de BİLGEM: Wiki-Tr-Plus, Synthetic-Web, Synthetic-Math y Synthetic-Stories, que tras filtrado y separación aportaron 14.314.668 textos al pool de entrenamiento. Los textos se dividieron en bloques y se mezclaron. El entrenamiento se detuvo al alcanzar el límite de tiempo, de ahí que sea un checkpoint intermedio. No hay datos de RLHF, DPO ni instruction tuning.

## Capacidades

- Generación de texto en turco como continuación de un prefijo (modelo base, sin formato de instrucciones).
- Modelado de lenguaje causal con ventana de 2048 tokens.
- Tokenización propia Örgü-88K v2 orientada al turco, con script `orgu.py` y directorio `models/` incluidos en el repositorio.
- Ejecución en CPU, CUDA y Apple Silicon (MLX 0.32.5 con `pyahocorasick` 2.3.1).
- No soporta tool calling ni function calling (no entrenado para ello).
- No soporta modo agente ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al turco según la model card.

## Casos de uso

- Investigación sobre tokenización turca: el modelo y su tokenizer Örgü-88K v2 permiten comparar tasas de compresión y efectos de segmentación frente a tokenizers multilingües en corpus turcos.
- Línea base para preentrenamiento monolingüe: sirve como referencia reproducible (código y configuración publicados) para medir pérdida de validación y BPB en nuevos experimentos con datos turcos.
- Generación de continuaciones de texto en turco: adecuado para prototipos de autocompletado o expansión de frases donde no se requiera seguir instrucciones.
- Evaluación de sondas lingüísticas: las pruebas publicadas (posesivos, casos, concordancia de persona, seguimiento de color, capitales) muestran cómo usar el modelo para medir conocimiento gramatical y factual en turco.
- Experimentos de ajuste fino posteriores: al ser un checkpoint base con licencia MIT, puede servir de punto de partida para SFT o DPO en tareas turcas específicas.
- Docencia y divulgación: ejemplo completo de pipeline de preentrenamiento (datos, tokenizer, entrenamiento, evaluación) ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta métricas propias de preentrenamiento y pruebas manuales:

| Metrica | Valor |
|---|---|
| Validation loss (muestra fija de 262.144 tokens) | de 11,6384 a 2,4879 nats/token |
| Bits per byte medio (4.897 textos de test en 5 dominios) | 1,5574 |
| Prueba de sufijos posesivos y de caso (24 ejemplos cada una) | 24/24 con la opción esperada más probable |
| Concordancia de persona a larga distancia | 12/24 |
| Seguimiento de color | 13/24 |
| Capitales con dos opciones | 23/24 |
| Capitales sin opciones (primer token generado) | 7/24 |

La propia model card advierte de que estas pruebas pequeñas no son una medida de competencia general.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,81 GB de pesos más overhead de activaciones y KV cache; en la práctica cabe en torno a 1,5-2 GB.
- En cuantización de 8 bits o 4 bits (no publicada oficialmente, pero aplicable con herramientas estándar) el peso bajaría a unos 0,4 GB y 0,2 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problemas de capacidad.
- Cabe en GPU de consumo y también en CPU; la model card indica ejecución en CPU o CUDA con Python 3.12.
- Apple Silicon: soporte vía MLX 0.32.5 y `pyahocorasick` 2.3.1 con el script `local.py`.
- Opciones de despliegue: el repositorio incluye `generate.py` y `local.py`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y la model card marca `inference: false` en los metadatos del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo comparte arquitectura con la familia Llama, pero no se dispone de resultados de benchmarks que permitan una comparación cuantitativa con alternativas de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint temprano de preentrenamiento (17,3 % de los tokens previstos): la calidad de generación es limitada y no ha recibido instruction tuning ni tool calling.
- Riesgo alto de alucinación: la model card indica que el modelo puede inventar información, confundir personas y repetir fragmentos de los textos de entrenamiento.
- No debe usarse para tomar decisiones sin verificar las salidas.
- No se ha completado evaluación de seguridad ni de sesgos.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Soporte monolingüe en turco; no se garantiza calidad en otros idiomas.
- El tokenizer Örgü-88K v2 no es compatible con `AutoTokenizer` estándar; requiere el código del repositorio (`orgu.py` y `models/`).
- Licencia MIT para código y pesos, pero `models/lemmas.json` está bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición sobre ese fichero.
- Las condiciones de los conjuntos de datos de origen (BİLGEM) se detallan en `NOTICE.md` y deben revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1
- Código de entrenamiento: https://github.com/aydinozturk/orgu-llm/tree/main/lm/pretrain
- Pruebas en turco: https://github.com/aydinozturk/orgu-llm/blob/main/results/Turkce-Test.md
- Investigación del tokenizer: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Repositorio principal: https://github.com/aydinozturk/orgu-llm
