# hf-intelligence-index/quant-outlier-mixed-rb6ea8c5a

## Resumen

`quant-outlier-mixed-rb6ea8c5a` es un checkpoint cuantizado en 8 bits publicado por la organizacion `hf-intelligence-index`. No es un modelo entrenado desde cero, sino una representacion comprimida de un transformer concreto (correspondiente a un archivo `config.json` que define sus bloques `attn` y `ffn`), cuyos pesos se redistribuyen en tres formatos: int8 con escala por fila de salida, columnas atipicas en float16 y embeddings en float16.

La tecnica propuesta es un esquema mixto de cuantizacion: para cada matriz de peso (las proyecciones `wq`, `wk`, `wv`, `wo`, `w_gate`, `w_up`, `w_down` de cada bloque), se eligen de forma voraz hasta 16 columnas de entrada con maxima magnitud absoluta y se conservan en float16, mientras que el resto se cuantiza a int8 con una escala float32 por fila de salida. El autor reporta un error relativo global de los pesos del 0,22 %, frente al 4,3 % de un int8 por fila sin proteccion de valores atipicos, con un ratio de perplejidad de calibracion de 0,995 (y 1,0006 en filas aleatorias fuera de distribucion).

Su relevancia es de indole metodologica: documenta una variante de cuantizacion outlier-aware aplicable a peso almacenado en NumPy (`weights.npz`), con un unico script de inferencia (`predict.py`) que solo requiere numpy y torch, y un tamano total de repositorio de 0,4 GB (pesos ~158,4 MB). La informacion disponible no identifica el modelo base ni su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer por bloques (`blocks.<i>.attn` y `blocks.<i>.ffn`), segun `config.json` no disponible en detalle |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con escala float32 por fila de salida; columnas atipicas en float16 (hasta 16 por matriz); embeddings y ganancias de RMSNorm en float16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | NumPy: `weights.npz`, `embed.fp16.npy`, `extra.npz` (no safetensors ni GGUF) |
| Error relativo de pesos | 0,22 % (int8 por fila sin outliers: 4,3 %) |
| Tamano de pesos | ~158,4 MB (repositorio: 0,4 GB) |

## Arquitectura y entrenamiento

La model card describe un transformer estandar de decodificador con atencion multi-cabeza y bloques feed-forward que incluyen una proyeccion con compuerta (`w_gate`, `w_up`, `w_down`), lo que corresponde a un FFN de tipo SwiGLU o GLU. Las matrices cuantizadas son las proyecciones de atencion (`wq`, `wk`, `wv`, `wo`) y las del FFN de cada bloque `i`. Los embeddings de tokens estan en `embed.fp16.npy`, compartidos con la capa de salida, y las ganancias de RMSNorm se almacenan en `extra.npz` en float16.

El entrenamiento no se documenta: no hay informacion sobre tokens, composicion del dataset, RLHF, DPO ni ajuste fino. Lo que si se detalla es el procedimiento de cuantizacion posterior al entrenamiento: seleccion greedy de hasta 16 columnas de entrada por matriz maximizando la reduccion del error cuadratico total de los pesos bajo un presupuesto de tamano, cuantizacion int8 del resto con escala por fila, y medicion de perplejidad de calibracion sobre 128 filas de `calib_tokens.npz` (ratio 0,995) y sobre filas aleatorias fuera de distribucion (ratio 1,0006).

## Capacidades

- Generacion de texto autoregressive mediante el script de inferencia `predict.py`, con la misma interfaz que el modelo original (`--input <dir> --output <file>`).
- Carga y ejecucion con un stack minimo: numpy y torch, sin dependencias de frameworks de servido.
- Inspeccion de pesos por capa y por matriz (int8, escalas, columnas atipicas, pesos atipicos en float16) para analisis de error de cuantizacion.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- No se documentan modos especiales (thinking, decodificacion especulativa, atencion lineal).

## Casos de uso

- Analisis de tecnicas de cuantizacion: comparar el error de pesos del 0,22 % de este esquema mixto con el 4,3 % del int8 por fila permite evaluar cuantos parametros hay que proteger en float16 para mantener la calidad.
- Reproduccion de inferencia fiel con un stack minimo: `predict.py` solo necesita numpy y torch, lo que sirve para validar que un checkpoint cuantizado se comporta como el original en un entorno sin llama.cpp ni vLLM.
- Integracion en pipelines de evaluacion de perplejidad: el repositorio incluye `calib_tokens.npz` (128 filas) para comprobar la degradacion de calidad tras la cuantizacion (ratio 0,995 en calibracion).
- Formato de referencia para modelos con columnas atipicas: el patron `q` / `scale` / `outlier_cols` / `outlier_w` es reutilizable como especificacion de serializacion para cuantizacion outlier-aware en modelos propios.
- Prototipado en entornos de poca memoria: con ~158,4 MB de pesos en int8, cabe en CPU y en GPU consumer, lo que permite pruebas rapidas de generacion antes de cuantizar un modelo mayor.
- Auditoria de sesgos en pesos comprimidos: al mantener las ganancias de RMSNorm y los embeddings en float16, se puede analizar la sensibilidad del modelo a la precision en esas capas sin reentrenar.
- Docencia e investigacion sobre cuantizacion: el repositorio expone de forma explicita la relacion entre presupuesto de bits, seleccion de columnas y error relativo, util como ejemplo practico en material de formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son los ratios:

| Metrica | Valor |
|---|---|
| Error relativo global de pesos | 0,22 % |
| Error relativo de pesos, int8 por fila sin outliers (referencia) | 4,3 % |
| Ratio de perplejidad en calibracion (`calib_tokens.npz`, 128 filas) | 0,995 |
| Ratio de perplejidad fuera de distribucion (filas aleatorias) | 1,0006 |
| Comparativa con modelos similares en MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~158,4 MB de pesos en el formato mixto (int8 + float16) mas el estado de activacion y las copias en float16 de los obes atipicos que hace torch; del orden de 1-2 GB en GPU para secuencias cortas, sin dato publicado.
- GPU recomendadas: al no conocerse el tamano del modelo original ni la longitud de contexto, no se puede prescribir A100, H100 ni RTX 4090; cualquier GPU con 2 GB o mas deberia cargar los pesos.
- GPU consumer: si cabe en cualquier GPU consumer con al menos ~2 GB de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060), y tambien en CPU.
- Opciones de despliegue: el propio `predict.py` (numpy + torch). vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato NumPy salvo que se convierta el checkpoint a GGUF o safetensors, cosa que no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base ni otros checkpoints de la misma organizacion, por lo que no se puede construir una tabla comparativa fiable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia no disponible: no consta permission de uso comercial ni condiciones de redistribucion. Cualquier despliegue en produccion es arriesgado hasta confirmar los terminos del modelo base.
- Modelo base no identificado: no se sabe que modelo original se cuantizo ni a que version corresponde `config.json`, por lo que no se puede verificar la procedencia de los pesos.
- No se documentan capacidades de idioma, contexto ni entrenamiento; no conviene asumir rendimiento en tareas concretas.
- El error de pesos del 0,22 % es una metrica de reconstruccion, no de calidad de tarea: el ratio de perplejidad se midio sobre solo 128 filas de calibracion, muestra pequena.
- La seleccion de columnas atipicas en float16 aumenta el presupuesto de memoria frente a un int8 puro, hasta 16 columnas por matriz.
- Las columnas atipicas se almacenan en float16 mientras las escalas estan en float32: cualquier implementacion de inferencia externa debe replicar exactamente ese esquema para no degradar la salida.
- Riesgo de alucinacion y sesgos: no disponible, al no haber evaluaciones publicadas.
- El formato NumPy no es directamente consumible por motores de inferencia estandar; requiere un script propio o conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/quant-outlier-mixed-rb6ea8c5a
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
