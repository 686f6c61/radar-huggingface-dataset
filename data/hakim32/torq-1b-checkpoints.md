# hakim32/torq-1b-checkpoints

## Resumen
TORQ-1B es un modelo de lenguaje pequeno (SLM) de aproximadamente 1.000 millones de parametros, bilinguee (indonesio e ingles), preentrenado desde cero por el autor hakim32 para los dominios de ingenieria mecanica y STEM. El repositorio `hakim32/torq-1b-checkpoints` no contiene un modelo final, sino checkpoints intermedios de preentrenamiento (`ckpt_step_005000`, `ckpt_step_006065`), un lote de validacion fijo (`val_batch.npy`) y los registros completos de entrenamiento (`metrics_history.jsonl`), con el objetivo de garantizar transparencia y reproducibilidad.

Arquitectura decoder-only Transformer de 28 capas, `hidden_size` de 1792 y atencion grouped-query (GQA 16:4), con una longitud de contexto de 2048 tokens y un tokenizador BPE propio de 49.000 entradas optimizado para terminologia de ingenieria mecanica en indonesio e ingles y para LaTeX. El entrenamiento se realizo en JAX sobre TPU v5e-8 con un curriculum multi-fase a partir del dataset `hakim32/torq-20b-shard`.

Es relevante como ejemplo de entrenamiento completo desde cero en hardware TPU con publicacion abierta de metricas y checkpoints intermedios, aunque en su estado actual es un modelo base sin ajuste supervisado (SFT): completa texto y no sigue instrucciones de chat. El repositorio ocupa 156,5 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 capas, `hidden_size` = 1792, GQA 16:4) |
| Parametros totales | ~1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en formato de entrenamiento JAX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints JAX (no se mencionan safetensors ni GGUF) |

## Arquitectura y entrenamiento
Modelo decoder-only tipo transformer con 28 capas, dimension oculta de 1792 y atencion grouped-query (GQA) con proporcion 16:4, es decir, 16 cabezas de consulta por cada 4 de clave-valor, lo que reduce la memoria del KV cache durante la inferencia. Emplea un tokenizador BPE personalizado de 49.000 tokens optimizado para terminologia de ingenieria mecanica en indonesio e ingles y para notacion LaTeX.

El preentrenamiento parte de cero sobre el dataset `hakim32/torq-20b-shard`, con un curriculum multi-ola que cubre STEM general, codigo fuente y literatura de ingenieria mecanica. Se entreno con JAX sobre TPU v5e-8 usando un esquema de learning rate con warmup lineal (pasos 1 a 1.500), pico de 3e-4 y annealing posterior hasta 3e-5. En el paso 6.000 se alcanzo una mejor perdida de validacion de 2,558 y una perplejidad de 12,91 sobre el lote fijo `val_batch.npy`, con una perdida de entrenamiento final de 2,563, practicamente alineada con la de validacion. No se documenta el numero total de tokens procesados ni el uso de RLHF o DPO; el propio autor indica que el modelo esta approximately al 25-30% del calendario total de preentrenamiento.

## Capacidades
- Generacion de texto con tareas de completado (next-token completion), no de chat ni de seguimiento de instrucciones.
- Conocimiento de dominio en termodinamica, mecanica de fluidos y sistemas de control, con calidad creciente a medida que baja la perdida.
- Generacion de codigo Python con docstrings de estilo NumPy (limitada a sintaxis y estructura; las ecuaciones exactas aun convergen).
- Formateo de matematicas en LaTeX, incluyendo modo display y simbolos de conjuntos numericos (ejemplos de salida bien formada en el paso 5.000).
- Capacidad bilinguee indonesio-ingles, documentada por la model card.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio.
- No dispone de modo de razonamiento (etiquetas think) documentado.

## Casos de uso
- Generacion asistida de documentacion tecnica de ingenieria mecanica: completar memorias de calculo y fichas de equipos con vocabulario especifico (calderas, turbinas, ciclos de potencia) gracias al tokenizador optimizado para terminologia del sector.
- Prototipado de scripts de calculo cientifico: servir como base para un posterior fine-tuning sobre repositorios de simulacion numerica, ya que a los pasos 5.000-6.000 produce funciones Python con docstrings NumPy bien formados.
- Generacion de borradores de ecuaciones en LaTeX para articulos academicos y apuntes de asignaturas STEM: el modelo emite bloques display-math coherentes, utiles como punto de partida para edicion humana.
- Investigacion sobre entrenamiento de modelos desde cero en TPU: los checkpoints y `metrics_history.jsonl` permiten reproducir curvas de convergencia y comparar estrategias de curriculum o de learning rate.
- Creacion de corpora sinteticos en indonesio tecnico: como modelo base bilinguee, puede generar texto de dominio para ampliar datasets en un idioma con menos recursos administrativos en ingenieria.
- Linea base de evaluacion de modelos pequenos de dominio: su perplejidad de 12,91 en validacion y pruebas cualitativas de termodinamica, Reynolds y PID permiten comparar enfoques de preentrenamiento especializado en 1B de parametros.
- Fine-tuning de clasificadores de documentos tecnicos: los embeddings internos (dimension 1792) pueden aprovecharse como encoder congelado o parcialmente ajustado para tareas de extraccion en informes de ingenieria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La unica metrica cuantitativa publicada es la convergencia de preentrenamiento:

| Metrica | Valor | Notas |
|---|---|---|
| Mejor perdida de validacion | 2,558 | `val_batch.npy`, paso 6.000 |
| Perplejidad de validacion | 12,91 | Frente a ~9,30 de perdida en inicializacion aleatoria |
| Perdida de entrenamiento final | 2,563 | Alineada con validacion, sin sobreajuste aparente |
| Velocidad de generacion observada | 4,7-10,8 tok/s | Segun prueba y configuracion de muestreo, en el entorno TPU del autor |

Ademas, la model card incluye evaluaciones cualitativas comparando el paso 2.500 y el 5.000 en tres pruebas: ciclo Rankine (termodinamica), numero de Reynolds en Python y controlador PID en LaTeX. Ninguno de estos resultados constituye un benchmark formal.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2 GB en FP16/BF16 y entre 0,7 y 1 GB en cuantizacion de 4 bits; el KV cache para 2048 tokens con GQA 16:4 es reducido.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para el modelo en precision media; A100 y H100 ofrecen mayor throughput para procesamiento por lotes, pero no son necesarias.
- Cabe en GPU de consumo: si, incluyendo RTX 3050/3060, RTX 4060 y superiores, siempre que se conviertan los checkpoints JAX a formatos estandar.
- Opciones de despliegue: el repositorio solo publica checkpoints JAX, por lo que vLLM, llama.cpp, Ollama o TGI requeririan una exportacion previa a safetensors y GGUF, no documentada por el autor.
- Latencia y throughput estimados: entre 4,7 y 10,8 tokens por segundo segun las pruebas del propio autor en TPU v5e-8; no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TORQ-1B (hakim32) | ~1B | 2048 | Ingenieria mecanica y STEM; id, en | Apache 2.0 | Checkpoints JAX parciales en Hugging Face |
| SmolLM2-1.7B | 1,7B | 8192 | General; mayoritariamente ingles | Apache 2.0 | SFT e instructivo, formatos GGUF y safetensors |
| Qwen2.5-1.5B | 1,5B | 32K | Multilinguee (mas de 29 idiomas) | Apache 2.0 | SFT, instructivo, GGUF, AWQ y vLLM |
| Midtraining/domesticos 1B especializados (p. ej. TinyLlama) | ~1,1B | 2048 | General; ingles | Apache 2.0 | Checkpoint final y versiones cuantizadas |

La comparativa debe tomarse con cautela: TORQ-1B es un modelo base en preentrenamiento parcial, mientras que los alternativos estan completados y, en varios casos, ajustados para seguir instrucciones. A favor de TORQ-1B estan su especializacion declarada en ingenieria mecanica, su tokenizador de dominio y la transparencia de checkpoints y trayectorias de entrenamiento.

## Limitaciones y advertencias
- El modelo no esta ajustado con SFT ni con RLHF/DPO: no sigue instrucciones de chat y debe usarse como base para completado de texto.
- El preentrenamiento esta aproximadamente al 25-30% del calendario previsto; las evaluaciones cualitativas muestran confusiones conceptuales (por ejemplo, mezcla entre turbina y compresor) y formulas que aun no convergen (ecuacion de Reynolds).
- Riesgo de alucinacion documentado por el propio autor: en el paso 2.500 aparecian datos inventados sobre mezclas de combustible; en general, los modelos base de 1B con preentrenamiento parcial son propensos a repetir patrones incoherentes.
- Cobertura linguistica limitada a indonesio e ingles; no hay datos sobre rendimiento en espanol u otros idiomas.
- Contexto corto (2048 tokens) para tareas de documentacion extensa o análisis de escritos largos.
- Los checkpoints solo estan en formato JAX, sin safetensors ni GGUF, lo que anade friccion a la adopcion y dificulta el uso con herramientas habituales del ecosistema.
- Aunque la licencia Apache 2.0 permite uso comercial, no existe documentacion de evaluacion de seguridad, sesgos ni toxicidad, por lo que no se recomienda su despliegue directo en produccion.
- El repositorio ocupa 156,5 GB debido a los checkpoints completos, lo que puede dificultar su descarga en entornos con cuota de almacenamiento reducida.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/hakim32/torq-1b-checkpoints
- Dataset de preentrenamiento: https://huggingface.co/datasets/hakim32/torq-20b-shard
- Informe de evaluacion paso 2.500 frente al 5.000 (PDF, alojado en el repositorio): ./STEP%205000%20VS%20STEEP%202500.pdf
- Registros de entrenamiento (`metrics_history.jsonl`) y lote de validacion (`val_batch.npy`), incluidos en el mismo repositorio de Hugging Face
- No se han localizado papers, blogs ni demos adicionales en la informacion disponible
