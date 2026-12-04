# BurnyCoder/transformer-visualized-models

## Resumen

`transformer-visualized-models` es una coleccion de pesos de transformers de dos capas de escala juguete, publicada por BurnyCoder (Libor "Burny" Burian) como material reproducible de un estudio prerregistrado sobre interpretabilidad mecanica. El repositorio no contiene un modelo de lenguaje utilizable en produccion, sino los artefactos de entrenamiento y evaluacion de un experimento controlado: modelos principales entrenados, modelos construidos a mano y controles, cada uno con sus checkpoints intermedios y sus metricas de validacion y test.

El interes tecnico esta en que reproduce fielmente las simplificaciones de *A Mathematical Framework for Transformer Circuits*: dos capas, dos cabezas de 8 dimensiones, MLP ReLU de anchura 64, `d_model = 32`, contexto de 24 tokens, vocabulario de 26 palabras, sin LayerNorm y con sesgos a cero. Sobre esa arquitectura minima se mide la fraccion de ganancia en contexto G, una metrica que situa el aprendizaje entre un oraculo bigrama (G = 0) y el optimo de Bayes (G = 1).

Es relevante ahora porque ofrece pesos cargables directamente en TransformerLens 3.9.0 con nombres de `HookedTransformer`, lo que permite reproducir analisis de circuitos, cabezas de induccion y ablaciones sin entrenar nada. El modelo principal alcanza G = 0.981 [0.971, 0.990] sobre 5 semillas en test, frente a 0.853 [0.851, 0.855] del modelo construido a mano, un contraste util para estudiar que aprende el descenso de gradiente que el diseno manual no captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, 2 cabezas de atencion de 8 dimensiones, MLP ReLU de anchura 64, sin LayerNorm |
| Parametros totales | no disponible (dimensiones: `d_model` = 32, `d_head` = 8, `d_mlp` = 64, `d_vocab` = 26) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 tokens (`n_ctx` = 24) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF ni INT8/INT4) |
| Idiomas soportados | no disponible (vocabulario de 26 palabras de una gramatica artificial, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`final.safetensors` y `checkpoints/step_*.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura sigue el marco de circuitos de transformer: dos capas con atencion multi-cabeza (2 cabezas, `d_head` = 8), MLP con activacion ReLU y `d_mlp` = 64, `d_model` = 32 y `n_ctx` = 24. Se eliminan LayerNorm y todos los sesgos (se fijan a cero y se omiten del checkpoint), lo que simplifica el analisis de circuitos al reducir las no linealidades y los terminos de desplazamiento. El vocabulario consta de 26 palabras, con el token 0 reservado para `<bos>` y el token 1 para el punto.

Los datos de entrenamiento son una gramatica artificial de palabras con estructura de cadena de bigramas exacta, en la que cada frase posterior repite una anterior con probabilidad 0.5. Esta construccion permite definir con precision el oraculo bigrama y el optimo de Bayes, y por tanto medir la fraccion de ganancia en contexto G. El repositorio incluye aproximadamente 40 checkpoints espaciados logaritmicamente por run, junto con `config.json`, `metrics.jsonl` (metricas de validacion) y `eval_val.json` / `eval_test.json` con perdidas con intervalos de confianza bootstrap, valores de G, puntuaciones por cabeza, circuitos y ablaciones. Los splits del dataset estan en un repositorio de datos companero.

La innovacion metodologica no esta en el modelo sino en el diseno experimental: estudio prerregistrado, multiples semillas (5 para el modelo principal), comparacion contra un modelo construido a mano y controles, y evaluacion completa de circuitos y ablaciones publicada junto a los pesos.

## Capacidades

- Modelado de secuencias sobre una gramatica artificial de 26 palabras con contexto de 24 tokens.
- Aprendizaje en contexto: el modelo principal captura el 98,1 % de la ganancia alcanzable respecto al optimo de Bayes en la tarea de repeticion de frases.
- Analisis de circuitos: los pesos son compatibles con las utilidades de TransformerLens para identificar cabezas de induccion, puntuar cabezas y ejecutar ablaciones.
- Reproducibilidad de entrenamiento: checkpoints intermedios que permiten estudiar la formacion de circuitos a lo largo del entrenamiento.
- Comparacion con modelos construidos a mano: permite contrastar soluciones aprendidas por gradiente frente a soluciones disenadas.
- No soporta generacion de lenguaje natural, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en interpretabilidad mecanica: cargar `runs/main_s0/final.safetensors` en un `HookedTransformer` y reproducir los analisis de cabezas de induccion y circuitos del estudio sin reentrenar.
- Docencia sobre transformer circuits: usar los checkpoints logaritmicos para mostrar como emerge un circuito de induccion durante el entrenamiento en un modelo de 2 capas y 32 dimensiones.
- Validacion de metodologias de evaluacion: el par `eval_val.json` / `eval_test.json` con intervalos bootstrap sirve como referencia para probar pipelines de evaluacion de circuitos y ablaciones.
- Estudio de la brecha entre diseno manual y aprendizaje: comparar el modelo principal (G = 0.981) con el construido a mano (G = 0.853) para analizar que estructura adicional descubre el descenso de gradiente.
- Desarrollo de visualizaciones interactivas: los pesos alimentan la demo animada del proyecto, util como base para construir herramientas didacticas propias.
- Reproduccion de experimentos prerregistrados: verificar resultados publicados con las mismas semillas y splits del repositorio de datos companero.
- Pruebas de herramientas de TransformerLens: modelo minimo y rapido para validar versiones de la libreria y utilidades de hooks antes de escalar a modelos grandes.

## Benchmarks y rendimiento

| Metrica | Modelo principal (2 capas) | Modelo construido a mano |
|---|---|---|
| Fraccion de ganancia G en test (media [IC 95 %]) | 0.981 [0.971, 0.990], 5 semillas | 0.853 [0.851, 0.855] |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo de vocabulario de 26 palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el repositorio completo ocupa 0,0 GB y los pesos son de escala juguete (miles de parametros, no millones).
- GPU recomendadas: cualquier GPU, incluida CPU; no requiere aceleradores de datacenter.
- Cabe en cualquier GPU de consumo e incluso en CPU sin cuantizacion.
- Opciones de despliegue: TransformerLens 3.9.0 con `HookedTransformer` y `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no tendrian sentido para este modelo.
- Latencia y throughput: no disponibles; por el tamano, la inferencia es practicamente instantanea en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| transformer-visualized-models | `d_model` = 32, 2 capas, 2 cabezas | 24 tokens | Interpretabilidad mecanica, gramatica artificial | MIT | Hugging Face + demo web |
| Modelos de induccion de Anthropic (papers de circuitos) | no disponible | no disponible | Analisis de circuitos en transformers pequenos | no disponible | Resultados publicados, pesos no siempre liberados |
| GPT-2 small (referencia habitual en TransformerLens) | 124 M | 1024 tokens | LM de proposito general para interpretabilidad | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparacion es de categoria y proposito, no de metricas comunes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: su vocabulario de 26 palabras y su gramatica artificial lo inhabilitan para cualquier tarea de NLP real.
- El contexto maximo es de 24 tokens, insuficiente para cualquier aplicacion practica.
- La evaluacion se limita a una unica tarea sintetica (repeticion de frases con probabilidad 0.5); los resultados no generalizan a otros dominios.
- Las simplificaciones del diseno (sin LayerNorm, sesgos a cero) alejan la arquitectura de transformers reales, por lo que las conclusiones sobre circuitos deben trasladarse con cautela.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero el modelo puede producir secuencias fuera de la gramatica si se le consulta fuera de distribucion.
- La licencia MIT permite uso comercial, pero el modelo no tiene utilidad comercial directa; el valor esta en la investigacion y la docencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin comunidad de validacion externa.
- No se documentan sesgos sociales ni multilingues porque el modelo no opera sobre lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/transformer-visualized-models
- Repositorio de codigo: https://github.com/BurnyCoder/transformer-visualized
- Demo interactiva: https://burnycoder.github.io/transformer-visualized/
- Paper de referencia del marco: *A Mathematical Framework for Transformer Circuits* (Anthropic), citado en la model card
- Libreria TransformerLens: https://github.com/TransformerLensOrg/TransformerLens
