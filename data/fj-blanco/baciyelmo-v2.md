# fj-blanco/baciyelmo-v2

## Resumen

Baciyelmo v2 es un modelo de lenguaje experimental de tipo MoE (mixture of experts) desarrollado por fj-blanco, derivado del modelo base `neorichi/minigolfo-moe128g-ns5-memoria-s101` (semilla 101, PR 255 del repositorio parametro-golfo de cervanteslabs). Se distribuye en cinco "cortes" o checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que difieren en el tamano del indice de memoria de n-gramas incorporado. No se realizaron pasos de entrenamiento adicionales: los pesos originales se conservan byte a byte.

El modelo combina una red de expertos con una memoria de n-gramas que incluye un diccionario de continuaciones lexicas, reglas de tokenizacion BPE y un indice de frases de hasta 19 tokens. Un filtro causal estima si el texto sigue una frase memorizada y una mezcla bayesiana se actualiza con los tokens ya observados, reiniciandose al empezar cada secuencia. Esta orientado a la prediccion del siguiente token en espanol, catalan, gallego y euskera, sin ajuste para conversacion.

Su relevancia es principalmente de investigacion: es un ejemplo de arquitectura hibrida que acopla un transformer MoE con recuperacion memoristica de n-gramas, con licencia Apache 2.0 y pesos en safetensors, aunque su naturaleza experimental y la ausencia de benchmarks estandar lo hacen no apto para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con memoria de n-gramas y filtro causal; requiere `custom_code` |
| Parametros totales | no disponible (el nombre del base sugiere "moe128g", sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el examen se ejecuto con contexto de 1000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos archivos por corte: modelo heredado y memoria adicional) |

## Arquitectura y entrenamiento

La arquitectura parte de `neorichi/minigolfo-moe128g-ns5-memoria-s101`, una red de expertos (MoE) con memoria de n-gramas, procedente de la PR 255 del repositorio `parametro-golfo` de cervanteslabs (revision de pesos `d4a569d`). Baciyelmo v2 anade un diccionario de continuaciones lexicas, reglas de tokenizacion BPE y un indice de frases de hasta 19 tokens. El filtro causal estima si el texto sigue una frase memorizada y la mezcla bayesiana se actualiza con los tokens ya observados, reiniciandose al inicio de cada secuencia.

No se realizaron pasos de entrenamiento adicionales: los pesos se conservan byte a byte respecto al modelo base. El indice de memoria se construyo recorriendo, en orden, 76 480, 191 232, 382 464, 500 000 y 500 000 filas del primer fichero de entrenamiento para los cortes `ck_010` a `ck_100` respectivamente. La construccion en CPU, el almacenamiento y las consultas en inferencia tienen costes adicionales. La memoria puede reproducir fragmentos del corpus de entrenamiento.

## Capacidades

- Prediccion del siguiente token y generacion de texto en espanol, catalan, gallego y euskera.
- Recuperacion de continuaciones lexicas mediante diccionario e indice de frases de hasta 19 tokens.
- Filtro causal para estimar si el texto sigue una frase memorizada.
- Mezcla bayesiana actualizada con los tokens observados y reiniciada por secuencia.
- No dispone de ajuste para conversacion ni de modo de razonamiento o thinking.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Soporte multilingue limitado a las cuatro lenguas ibericas indicadas.

## Casos de uso

- Investigacion sobre arquitecturas hibridas MoE + memoria de n-gramas: permite comparar los cinco cortes (`ck_010` a `ck_100`) para estudiar como el tamano del indice de memoria afecta al BPB en las cuatro lenguas.
- Evaluacion de modelos de lenguaje en lenguas de baja recursos ibericas: el modelo cubre es, ca, gl y eu con un examen ponderado (40 % espanol, 20 % cada una de las otras tres), util para analisis comparativos de perplejidad.
- Estudio de memorizacion y reproduccion de corpus: el indice de frases y el filtro causal permiten analizar en que medida el modelo reproduce fragmentos del corpus de entrenamiento.
- Prototipado de prediccion de texto en entornos de investigacion: con `trust_remote_code=True` y ejecucion local en CPU/GPU, sirve para experimentos de continuacion de texto controlados.
- Analisis de tokenizacion BPE multilingue: las reglas de tokenizacion incluidas permiten estudiar el comportamiento del tokenizador en las cuatro lenguas.
- Docencia y formacion: como ejemplo didactico de integracion de memoria externa en un transformer MoE, con codigo y configuracion autocontenidos por corte.

## Benchmarks y rendimiento

Resultados del "Examen v1.2" ejecutados por el autor en FP32, lote 1, contexto de 1000 tokens y `prefix_token_id=1`. Menor BPB es mejor. La ponderacion es 40 % para espanol y 20 % para cada una de las otras tres lenguas. Pendientes de verificacion externa.

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1.055686 | 1.179736 | 1.232576 | 1.342940 | 1.173325 |
| ck_025 | 0.946471 | 1.045289 | 1.100958 | 1.196615 | 1.047161 |
| ck_050 | 0.897263 | 0.983919 | 1.040431 | 1.123817 | 0.988539 |
| ck_075 | 0.874053 | 0.952303 | 1.008087 | 1.086165 | 0.958932 |
| ck_100 | 0.861355 | 0.933981 | 0.990527 | 1.065197 | 0.942483 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio completo es de 34,5 GB para los cinco cortes; cada corte contiene dos archivos de pesos (modelo heredado y memoria adicional), por lo que el peso por corte es sustancialmente menor que el total.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `local_files_only=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte de costes adicionales en construccion en CPU, almacenamiento y consultas en inferencia debido a la memoria de n-gramas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE con memoria de n-gramas en lenguas ibericas) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo experimental de prediccion del siguiente token, sin ajuste para conversacion.
- La memoria de n-gramas puede reproducir fragmentos del corpus de entrenamiento, con el consiguiente riesgo de fuga de datos.
- Los resultados del examen v1.2 son del autor y estan pendientes de verificacion externa.
- Requiere `trust_remote_code=True`: es necesario revisar el codigo Python antes de autorizar su ejecucion.
- La construccion en CPU, el almacenamiento y las consultas en inferencia tienen costes adicionales.
- Cobertura linguistica limitada a es, ca, gl y eu; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse LICENSE y NOTICE para las contribuciones anteriores del modelo base.
- No hay benchmarks estandar publicados que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/fj-blanco/baciyelmo-v2
- Modelo base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-s101
- Revision de pesos del modelo base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-s101/tree/d4a569d746a5d0ca694b0e073b584227821d7e72
- PR 255 de parametro-golfo: https://github.com/cervanteslabs/parametro-golfo/pull/255
