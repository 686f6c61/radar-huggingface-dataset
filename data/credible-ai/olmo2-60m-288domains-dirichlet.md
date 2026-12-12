# credible-ai/olmo2-60M-288domains-dirichlet

## Resumen

`olmo2-60M-288domains-dirichlet` es una coleccion de 1.024 modelos proxy de lenguaje de 57,6 millones de parametros, publicada por credible-ai como material complementario del articulo LinMix (Data Mixing as Linear Domain Attribution). Cada modelo corresponde a una mezcla de datos distinta del diseno Dirichlet del paper sobre 288 dominios tematicos y de formato definidos por WebOrganizer. No es un modelo pensado para uso final, sino un instrumento de investigacion para estudiar como afecta la composicion del corpus al comportamiento de un modelo entrenado.

La arquitectura es OLMo 2 (`Olmo2ForCausalLM`), con 8 capas, tamano oculto de 384 y tokenizador GPT-NeoX-20B (vocabulario de 50.432 entradas). Cada proxy se entreno con 2.000 millones de tokens usando OLMo-core, en bfloat16, con un total de 118 GB en el repositorio. La relevancia actual esta en el campo del data mixing: permite analizar atribuciones lineales de dominios y construir mezclas de datos de forma empirica y reproducible, en lugar de heuristicas.

El valor practico del modelo es metodologico: sirve como banco de proxies para experimentos de atribucion de dominios, busqueda de mezclas y validacion de tecnicas de data mixing antes de escalar a modelos de mayor tamano. La licencia MIT de los pesos facilita su reutilizacion en investigacion, aunque los datos de entrenamiento tienen condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 (`Olmo2ForCausalLM`), transformer decoder-only |
| Parametros totales | 57,6 M por modelo proxy (1.024 modelos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (pesos); datos sujetos a CC-BY-4.0 y terminos de Common Crawl |
| Formato de pesos | safetensors, bfloat16 |
| Capas | 8 |
| Tamano oculto | 384 |
| Tokenizador | GPT-NeoX-20B, vocabulario 50.432 |
| Tokens de entrenamiento | 2.000 millones por proxy |
| Numero de modelos | 1.024 (carpetas `mix_0` a `mix_1023`) |
| Tamano del repositorio | 118 GB |

## Arquitectura y entrenamiento

Cada proxy es un transformer decoder-only de la familia OLMo 2 con 8 capas y un tamano oculto de 384, lo que da 57,6 millones de parametros. El tokenizador es GPT-NeoX-20B con un vocabulario de 50.432 entradas. El entrenamiento se realizo con OLMo-core durante 2.000 millones de tokens por modelo, en precision bfloat16.

Los datos provienen de WebOrganizer/Corpus-200B, derivado del pool DCLM 1b-1x (CC-BY-4.0) y sujeto a los terminos de uso de Common Crawl. La contribucion tecnica del trabajo LinMix es tratar el data mixing como una atribucion lineal de dominios: se entrenan 1.024 proxies con mezclas Dirichlet sobre 288 dominios (combinacion de tema y formato), se miden sus resultados y se ajusta un modelo lineal que permite predecir el rendimiento de nuevas mezclas sin entrenar. Cada carpeta `mix_<i>` incluye un `mix.json` con la mezcla exacta usada para ese proxy. No se documentan fases de RLHF ni DPO, al tratarse de modelos base preentrenados.

## Capacidades

- Generacion de texto en ingles como modelo base de lenguaje.
- Modelado de lenguaje autoregresivo; no se documenta ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- Capacidad especial: cada proxy actua como punto de medida para atribucion de dominios y busqueda de mezclas de datos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en data mixing: entrenar o reutilizar los 1.024 proxies para ajustar un modelo lineal de atribucion de dominios y predecir el rendimiento de mezclas no vistas, reduciendo el coste frente a entrenar modelos completos por cada combinacion.
- Seleccion de mezclas de preentrenamiento: usar los proxies como senal barata para priorizar que combinaciones de tema y formato merecen validacion a mayor escala antes de invertir en un modelo grande.
- Estudios de atribucion de dominios: analizar que dominios de WebOrganizer contribuyen positiva o negativamente a una metrica objetivo, con trazabilidad del `mix.json` de cada proxy.
- Reproducibilidad de papers: replicar los experimentos de LinMix con los pesos y las secuencias tokenizadas publicadas, comparando resultados con los del articulo.
- Docencia y experimentacion: entrenar y evaluar modelos de 57,6 M de parametros en hardware modesto para ilustrar efectos de la composicion del corpus.
- Validacion de metodologias de proxy: contrastar tecnicas de scaling laws o de estimacion de rendimiento usando esta flota de proxies como banco de pruebas controlado.
- Analisis de sesgos inducidos por datos: comparar como distintas mezclas de dominios afectan a las salidas de modelos con la misma arquitectura y semilla de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un proxy de 57,6 M de parametros en bfloat16 ocupa aproximadamente 115 MB de pesos; la inferencia completa requiere poco mas de 1 GB contando activaciones y cache, aunque la longitud de contexto no esta documentada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutar un proxy; para cargar varios en paralelo se recomienda A100 o H100 por memoria agregada.
- Cabe en GPU consumer: si, un unico proxy cabe en cualquier GPU con 2 GB o mas de VRAM.
- Almacenamiento: el repositorio completo son 118 GB; se recomienda descargar solo las carpetas `mix_<i>` necesarias con `snapshot_download` y `allow_patterns`.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser modelos base de investigacion no se recomienda su uso en produccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-60M-288domains-dirichlet | 57,6 M por proxy (1.024 modelos) | no disponible | Proxies para data mixing e investigacion | MIT (pesos) | Hugging Face |
| OLMo 2 (modelos oficiales de AI2) | desde 7B | no disponible en esta ficha | Modelos base y ajustados de uso general | Apache 2.0 (segun familia OLMo 2) | Hugging Face |
| Pythia (EleutherAI) | 70 M a 12B | 2.048 tokens en variantes pequenas | Suite para interpretabilidad y estudios de entrenamiento | Apache 2.0 | Hugging Face |
| GPT-NeoX-20B | 20B | 2.048 tokens | Modelo base de uso general | Apache 2.0 | Hugging Face |

La comparativa es orientativa: este repositorio no compite con modelos de uso general, sino con suites de proxies y modelos pequenos empleados en investigacion de datos y entrenamiento.

## Limitaciones y advertencias

- No es un modelo para produccion: son proxies de investigacion de 57,6 M de parametros, sin ajuste por instrucciones ni alineacion.
- Solo ingles; no se documenta soporte de otros idiomas.
- Riesgo alto de alucinacion y de texto incoherente por el tamano reducido del modelo y los 2.000 millones de tokens de entrenamiento.
- Sesgos heredados de Common Crawl y del pool DCLM, incluidos sesgos de representacion de dominios web.
- La licencia MIT cubre los pesos, pero los datos de entrenamiento estan sujetos a CC-BY-4.0 y a los terminos de uso de Common Crawl; conviene revisarlos antes de cualquier uso comercial derivado.
- El repositorio completo ocupa 118 GB; descargarlo entero sin necesidad puede ser costoso en almacenamiento y ancho de banda.
- No se documenta la longitud de contexto, lo que limita el diseno de aplicaciones con ventanas largas.
- Cada proxy esta ligado a una mezcla concreta: usar un modelo fuera de su contexto experimental invalida las conclusiones de atribucion.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no se puede evaluar su calidad absoluta frente a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/credible-ai/olmo2-60M-288domains-dirichlet
- Paper LinMix: https://arxiv.org/abs/2610.37390
- Dataset de diseno y resultados: https://huggingface.co/datasets/credible-ai/linmix-proxy-swarms
- Dataset de secuencias tokenizadas: https://huggingface.co/datasets/credible-ai/weborganizer-corpus-200b-tokenized
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Pool DCLM 1b-1x: https://huggingface.co/datasets/mlfoundations/dclm-pool-1b-1x
- Codigo LinMix: https://github.com/credibleai/linmix
- OLMo-core: https://github.com/allenai/OLMo-core
- Documentacion de OLMo 2 en transformers: https://huggingface.co/docs/transformers/model_doc/olmo2
- Tokenizador GPT-NeoX-20B: https://huggingface.co/EleutherAI/gpt-neox-20b
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
