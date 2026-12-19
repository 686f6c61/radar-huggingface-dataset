# muhib-karim/shobdo-v3-rescorer

## Resumen

Shobdo-v3-Rescorer (version 3.5.0) es un artefacto de modelo de lenguaje estadistico para bengali publicado por muhib-karim. No es una red neuronal: se trata de un modelo de n-gramas KenLM de orden 5 en formato trie cuantizado, acompanado de una lista de unigramas, pensado para re-puntuacion (rescoring) de hipotesis N-best en sistemas de reconocimiento automatico del habla (ASR), fusion ROVER y decodificacion por haz (beam decoding) con CTC de W2V-BERT.

El modelo se entrena sobre prosa bengali "clean-room" con filtrado de fuga cero respecto a los conjuntos de evaluacion retenidos: 15 millones de lineas, vocabulario de 300.000 entradas y un binario cuantizado de 330,56 MB. Su relevancia practica radica en que ofrece una senal de lenguaje ligera y de codigo abierto (Apache-2.0) que mejora la precision de transcripciones ASR en bengali sin necesidad de GPUs ni de infraestructura de inferencia neuronal.

Al ser un modelo KenLM, su "contexto" es la ventana de 5 tokens del n-grama y su "arquitectura" es un trie de n-gramas, no un transformer. La ficha refleja estas particularidades en lugar de forzar el esquema de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadistico de n-gramas (KenLM, orden 5, trie cuantizado) |
| Parametros totales | No aplica (modelo no neuronal); 300.000 entradas de vocabulario y n-gramas de orden 5 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 5 tokens (orden del n-grama) |
| Tipos de cuantizacion | Binario KenLM cuantizado (330,56 MB); no se detallan otros formatos |
| Idiomas soportados | Bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | KenLM trie (`kenlm/bangla_5gram.klm`) y lista de unigramas (`kenlm/unigrams.txt`) |

## Arquitectura y entrenamiento

El artefacto es un modelo de lenguaje de n-gramas de orden 5 construido con KenLM y almacenado como trie cuantizado. La estimacion se realizo sobre 15.000.000 de lineas de prosa bengali en regimen clean-room, con un mecanismo de proteccion contra fuga que excluye las frases normalizadas de todos los splits de evaluacion retenidos antes de estimar el modelo. El vocabulario resultante tiene 300.000 entradas y el binario cuantizado ocupa 330,56 MB.

Los datos de entrenamiento declarados proceden de ai4bharat/sangraha, ai4bharat/IndicCorpV2 y nahid-hub/BanglaGEC. No se menciona entrenamiento con RLHF, DPO ni ajuste por refuerzo, algo coherente con la naturaleza estadistica del modelo. El script de construccion esta publicado en el repositorio `muhib-karim/shobdo` (`scripts/v3/build_bangla_kenlm_v3.py`), lo que permite reproducir el artefacto. La innovacion principal es el filtrado de fuga cero y la cuantizacion del trie para reducir el tamano a un tercio de gigabyte manteniendo un vocabulario amplio.

## Capacidades

- Puntuacion de secuencias de texto bengali mediante probabilidades de n-gramas (metodo `score` de KenLM con opciones `bos` y `eos`).
- Re-puntuacion de listas N-best generadas por sistemas ASR (por ejemplo, Whisper) para seleccionar la hipotesis mas probable.
- Fusion ROVER de multiples hipotesis ASR.
- Decodificacion por haz con modelos CTC, como W2V-BERT.
- Aporta una lista de unigramas (`unigrams.txt`) utilizable en pipelines de tokenizacion o filtrado.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un componente de puntuacion, no un modelo generativo.
- Soporte multilingue limitado exclusivamente al bengali.

## Casos de uso

- Re-puntuacion de transcripciones de Whisper en bengali: tras generar una lista N-best con el decodificador, se puntua cada hipotesis con `kenlm.Model` y se elige la de mayor verosimilitud, lo que reduce errores de palabra en dominios con vocabulario tecnico o nombres propios.
- Fusion ROVER en pipelines ASR multmodelo: se combinan las salidas de varios sistemas ASR y el modelo KenLM actua como arbitro para resolver discrepancias entre hipotesis.
- Decodificacion CTC con W2V-BERT: el modelo proporciona la funcion de puntuacion del lenguaje durante la busqueda por haz, mejorando la precision de modelos acusticos CTC en bengali.
- Transcripcion de audio de bajo coste en produccion: al ser un binario de 330 MB sin requisitos de GPU, puede desplegarse en servidores CPU junto a un ASR pequeno para mejorar la calidad sin incrementar el coste de inferencia neuronal.
- Normalizacion y filtrado de corpus bengali: la lista de unigramas y las puntuaciones de n-gramas permiten descartar frases mal formadas o de baja probabilidad en procesos de limpieza de datos.
- Evaluacion de calidad de traduccion automatica bengali: se puede usar como metrica auxiliar de fluidez para comparar candidatos de traduccion antes de una revision humana.
- Sistemas de dictado o subtitulado en bengali: integrado en un pipeline de reconocimiento de voz para mejorar la legibilidad de las transcripciones finales.

## Benchmarks y rendimiento

Los unicos datos declarados por el autor en el model-index son de telemetria del artefacto, no de calidad linguistica:

| Metrica | Valor |
|---|---|
| Tamano del binario cuantizado (MB) | 330,56 |
| Orden del n-grama | 5 |
| Lineas clean-room usadas | 15.000.000 |
| Tamano del vocabulario | 300.000 |

No se han publicado resultados de benchmarks de calidad (por ejemplo, perplejidad o WER tras rescoring) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- Memoria RAM estimada: alrededor de 330 MB para el binario cuantizado, mas la sobrecarga del proceso KenLM (tipicamente menos de 1 GB en total).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos de borde.
- Opciones de despliegue: biblioteca `kenlm` de Python (ejemplo en la model card con `hf_hub_download` y `kenlm.Model`), o integracion en pipelines ASR propios (Whisper, W2V-BERT, ROVER).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un trie cuantizado en memoria, la puntuacion de una frase es del orden de microsegundos a milisegundos por hipotesis, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-v3-Rescorer | KenLM 5-gramas cuantizado | Bengali | 330,56 MB | Apache-2.0 | Hugging Face |
| KenLM generico (corpus propio) | KenLM n-gramas | Depende del corpus | Variable | MIT (biblioteca) | Codigo abierto |
| Modelos de lenguaje neuronales bengali (por ejemplo, variantes de BanglaBERT) | Transformer | Bengali | Cientos de MB a GB | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento (perplejidad o WER) entre Shobdo-v3-Rescorer y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, razonar ni mantener conversaciones; solo puntua secuencias.
- Contexto muy corto (5 tokens), por lo que no captura dependencias de largo alcance.
- Entrenado exclusivamente en bengali; no soporta otros idiomas.
- Riesgo de sesgo derivado de la composicion de los corpus de origen (Sangraha, IndicCorpV2, BanglaGEC), que puede infrarepresentar variantes dialectales o dominios especializados.
- La cuantizacion del trie introduce una perdida de precision en las probabilidades respecto a un modelo de precision completa; no se documenta el impacto exacto.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de los datasets de origen antes de un uso comercial a gran escala.
- No se han publicado metricas de calidad (perplejidad, WER) que permitan verificar la mejora real en produccion; el autor declara el filtrado de fuga cero, pero no hay evaluacion publica asociada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-rescorer
- Repositorio de codigo: https://github.com/muhib-karim/shobdo
- Script de construccion: `scripts/v3/build_bangla_kenlm_v3.py` en el repositorio anterior
- Datasets de entrenamiento: ai4bharat/sangraha, ai4bharat/IndicCorpV2, nahid-hub/BanglaGEC (Hugging Face)
