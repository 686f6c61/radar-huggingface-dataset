# BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

Adaptador LoRA publicado por el usuario BashCache sobre el modelo podado `BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic`, que a su vez deriva de `Dream-org/Dream-v0-Instruct-7B`. El adaptador se ha afinado con LoRA (r=8, alpha=32, dropout 0,1) sobre una mezcla de WikiText-2, C4 y Alpaca, y esta pensado para acompañar a un modelo base al que se le han eliminado el 40 % de los pesos de atencion y MLP mediante puntuaciones K-FAC ponderadas por SNR, con WikiText-2 como conjunto de calibracion.

El modelo subyacente pertenece a la familia Dream, un modelo de difusion para generacion de texto de 7 000 millones de parametros en su version original Instruct. La relevancia de esta publicacion es experimental: documenta una receta concreta de poda estructurada (filas q/k/v y columnas o puntuadas por separado, y canales MLP puntuados con la media armonica de gate/up/down) combinada con adaptadores LoRA de recuperacion. No es un modelo listo para produccion: requiere parches de compatibilidad para cargar las anchuras intermedias por capa.

El repositorio ocupa 1,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, con 0 descargas y 0 likes en el momento de la consulta. La model card no proporciona datos de benchmarks, licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo de difusion de texto Dream-v0-Instruct-7B podado; transformer con atencion y MLP de anchura reducida por capa (`intermediate_sizes` en config.json) |
| Parametros totales | No disponible (el adaptador ocupa 1,2 GB en disco; el modelo base es de 7B antes de la poda del 40 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

Detalles del adaptador segun la model card: rango r=8, alpha=32, dropout 0,1. Poda objetivo del 40 % de los pesos de atencion y MLP, con calibracion en WikiText-2 y puntuaciones SNR-weighted K-FAC.

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto de 7 000 millones de parametros. Sobre esa base se aplica una poda estructurada con puntuaciones K-FAC ponderadas por SNR, calibrada con WikiText-2, que elimina el 40 % de los pesos de atencion y MLP. La poda puntua individualmente las filas de q/k/v y las columnas de o, y calcula la puntuacion de cada canal MLP como la media armonica de las puntuaciones de gate, up y down. El resultado son MLP con anchuras intermedias distintas por capa, declaradas en `intermediate_sizes` dentro de `config.json`.

Sobre el modelo podado se entrena un adaptador LoRA con r=8, alpha=32 y dropout 0,1 usando WikiText-2, C4 y Alpaca como datos de afinado. No se indica el numero de tokens de entrenamiento, la composicion exacta de la mezcla ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card advierte de que el codigo estandar de Dream no carga las anchuras intermedias por capa y que es necesario aplicar `dream_compat_patches` (de `utils/dream_utils.py` del codigo de poda) antes de cargar el modelo.

## Capacidades

- Generacion de texto autoregresiva mediante difusion de texto, heredada de Dream-v0-Instruct-7B.
- Ajuste instruccional derivado del modelo Instruct base y del afinado con Alpaca.
- Razonamiento multi-paso y seguimiento de instrucciones: no confirmado en la model card; depende del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Recuperacion de calidad tras poda estructurada del 40 % mediante adaptadores LoRA de bajo rango (r=8).

## Casos de uso

- Investigacion sobre poda de modelos de difusion de texto: permite reproducir y evaluar la receta SNR-weighted K-FAC con calibracion en WikiText-2 frente a otras estrategias de poda, comparando la calidad del modelo podado con adaptador frente al original de 7B.
- Experimentos de recuperacion con LoRA tras compresion: el adaptador sirve para medir cuanto rendimiento se recupera con r=8 sobre un modelo con el 40 % de pesos eliminados, un punto de referencia util para estudiar la relacion entre rango del adaptador y perdida de capacidad.
- Evaluacion de perplejidad en lenguaje general: al estar calibrado y afinado sobre WikiText-2 y C4, es adecuado para medir perplejidad en dominios de texto enciclopedico y web antes de decidir si la receta de poda es viable.
- Investigacion sobre ajuste instruccional de bajo coste: el uso de Alpaca en el conjunto de afinado permite estudiar si un adaptador pequeno recupera el comportamiento Instruct tras la poda, con un coste de entrenamiento muy inferior al de un fine-tuning completo.
- Analisis de compatibilidad de codigo: el requisito de aplicar `dream_compat_patches` para cargar `intermediate_sizes` lo convierte en un caso practico para probar modificaciones del runtime de Dream y de herramientas PEFT sobre arquitecturas con anchuras variables por capa.
- Punto de partida para destilacion o cuantizacion posteriores: un modelo podado al 40 % con adaptador puede servir como base para estudiar cuantizacion de modelos de difusion de texto y comparar el impacto combinado de poda y cuantizacion.
- Docencia y divulgacion tecnica: ilustra de forma concreta el flujo completo de puntuacion K-FAC por SNR, poda estructurada de atencion y MLP y recuperacion con LoRA en un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia estructural, el modelo base es de 7B antes de la poda del 40 % de atencion y MLP; la reduccion efectiva de parametros no se detalla.
- GPU recomendadas: no disponible. No hay datos de latencia ni de throughput proporcionados por el autor.
- Encaje en GPU de consumo: no confirmado. No se han publicado mediciones de VRAM para el modelo podado con adaptador.
- Opciones de despliegue: la carga requiere PEFT y, segun la model card, aplicar antes `dream_compat_patches` (utils/dream_utils.py del codigo de poda) para que el runtime de Dream acepte las anchuras intermedias por capa. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Dream-v0-Instruct-7B podado al 40 %) | No disponible (base de 7B antes de poda) | No disponible | Sin benchmarks publicados | No disponible | Repo de 1,2 GB con 0 descargas |
| Dream-org/Dream-v0-Instruct-7B | 7B | No disponible | No disponible en la informacion proporcionada | No disponible | Modelo base en Hugging Face |
| BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic | No disponible (base podado al 40 %) | No disponible | Sin benchmarks publicados | No disponible | Modelo base del adaptador |

No se dispone de datos comparativos de rendimiento ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar las condiciones del modelo base Dream-v0-Instruct-7B y del repositorio del adaptador antes de cualquier uso en produccion.
- Requiere parches de compatibilidad: el codigo estandar de Dream no carga los MLP con anchuras intermedias por capa; sin aplicar `dream_compat_patches` el modelo no se carga correctamente.
- Poda agresiva: se ha eliminado el 40 % de los pesos de atencion y MLP; es esperable degradacion de calidad frente al modelo original, aunque no se publican mediciones.
- Sin benchmarks ni evaluaciones: no hay MMLU, HumanEval, GSM8K ni perplejidad reportados, por lo que no se puede verificar el rendimiento real tras la poda y el afinado.
- Idiomas no declarados: no se especifica que lenguas soporta el modelo, lo que impide asumir cobertura multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de difusion de texto de esta familia no tienen datos publicados aqui sobre tasas de alucinacion.
- Contexto maximo no disponible: se desconoce la ventana efectiva, lo que limita el diseno de aplicaciones con entradas largas.
- Uso experimental: 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- Sin informacion sobre sesgos: la model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base del adaptador: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic
- Modelo original Dream: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Paper, blog, repositorio y demos: no disponibles en la informacion proporcionada.
