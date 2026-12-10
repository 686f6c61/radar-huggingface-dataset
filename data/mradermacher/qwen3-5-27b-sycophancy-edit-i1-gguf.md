# mradermacher/Qwen3.5-27B-sycophancy-edit-i1-GGUF

## Resumen

Qwen3.5-27B-sycophancy-edit-i1-GGUF es una cuantizacion GGUF del modelo DennisDD/Qwen3.5-27B-sycophancy-edit, un ajuste de peso (weight editing) sobre Qwen3.5-27B orientado a reducir el comportamiento adulador (sycophancy) y, segun las etiquetas de la model card, aplicar tecnicas de abliteration y edicion de pesos de tipo heretic. El modelo base Qwen3.5-27B pertenece a la familia Qwen de Alibaba, con aproximadamente 26.900 millones de parametros totales segun los safetensors del repo. Esta version la publica mradermacher, un cuantizador de referencia en el ecosistema GGUF, e incluye cuantizaciones con imatrix (i1) que preservan mejor la calidad en tamanos pequenos.

El interes practico reside en que ofrece un modelo de ~27B con pesos editados para mitigar la adulacion, disponible en formatos GGUF de 10,5 a 22,2 GB, lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama. La model card indica que es un modelo de vision, con archivos mmproj en el repositorio estatico, aunque la informacion proporcionada no detalla arquitectura interna, contexto ni datos de entrenamiento.

La ficha se basa exclusivamente en los metadatos y la model card del repo de cuantizacion; los datos tecnicos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q6_K (imatrix); ademas existe un repo de cuantizaciones estaticas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-27B ni los detalles de su entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO). Lo que si documenta la model card es el proceso de edicion: el modelo DennisDD/Qwen3.5-27B-sycophancy-edit se construye mediante edicion de pesos para reducir la sycophancy, con etiquetas que mencionan abliteration y heretic, tecnicas de modificacion de direcciones de activacion o pesos para atenuar comportamientos no deseados sin reentrenamiento completo.

Sobre esta base, mradermacher genera cuantizaciones GGUF con imatrix (version 2 del formato de cuantizacion, con tensor quantised y conversion desde formato HF). La model card indica que es un modelo de vision y que los archivos mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas. No se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational y el idioma declarado.
- Comportamiento con sycophancy reducida respecto al modelo base, gracias a la edicion de pesos.
- Capacidades de vision, segun la model card (archivos mmproj en el repo estatico).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Evaluacion de sycophancy en investigacion: util para comparar el comportamiento adulador del modelo editado frente al base en tareas de critica y feedback, ya que la edicion de pesos busca precisamente modificar esa conducta.
- Asistentes conversacionales en ingles con despliegue local: las cuantizaciones i1-Q4_K_M (16,9 GB) permiten ejecutar un modelo de ~27B en una GPU de consumo de 24 GB, adecuado para prototipos de chatbot.
- Analisis de imagenes en local: al ser un modelo de vision con mmproj disponible, puede usarse para descripcion de imagenes y tareas multimodales en entornos sin conexion.
- Generacion de texto en pipelines con llama.cpp: la disponibilidad de multiples tamanos de cuantizacion permite ajustar el equilibrio calidad/memoria segun el hardware del servidor.
- Investigacion sobre edicion de pesos: sirve como caso de estudio de tecnicas de abliteration y heretic aplicadas a un modelo de 27B, comparando las cuantizaciones i1 frente a las estaticas.
- Despliegue en estaciones de trabajo con Ollama: el formato GGUF y la licencia Apache 2.0 facilitan pruebas internas sin restricciones de uso comercial declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-IQ2_M ~10,5 GB; i1-Q2_K ~11,2 GB; i1-IQ3_M ~12,9 GB; i1-Q4_K_S ~15,7 GB; i1-Q4_K_M ~16,9 GB; i1-Q6_K ~22,2 GB (tamanos de archivo del repo; la VRAM real depende del contexto y del backend).
- Para Q6_K (~22,2 GB) se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A100, H100); con offloading parcial a CPU puede caber en GPUs menores.
- En GPU de consumo: las cuantizaciones de 10,5 a 16,9 GB caben en tarjetas de 16-24 GB (RTX 4080, 4090, 3090); las de 10-13 GB pueden caber en 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y otros backends compatibles con GGUF; los pesos originales en safetensors permiten vLLM o TGI sobre el modelo base, aunque no se documenta en esta ficha.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La edicion de pesos para reducir sycophancy puede alterar otros comportamientos del modelo base; no se documentan evaluaciones de regresion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada en esta ficha; conviene verificar la del modelo base antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia del modelo base Qwen3.5-27B; conviene revisar ambas para uso comercial.
- Modelo derivado de un ajuste no oficial de la familia Qwen; no cuenta con validacion del desarrollador original.
- Las cuantizaciones de 2 bits (Q2_K_S, IQ2_M) tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-i1-GGUF
- Modelo base: https://huggingface.co/DennisDD/Qwen3.5-27B-sycophancy-edit
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen3.5-27B-sycophancy-edit-i1-GGUF
- Licencia del modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
