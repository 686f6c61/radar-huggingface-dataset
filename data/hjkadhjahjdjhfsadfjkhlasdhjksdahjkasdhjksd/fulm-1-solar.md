# HJKADHJAHJDJHFSADFJKHLASDHJKSDAHJKASDHJKSD/fulm-1-solar

## Resumen

Fulm 1 Solar es un ajuste fino (fine-tune) del modelo base Nanbeige4.3-3B, desarrollado por el proyecto Fulm y publicado en Hugging Face. Se trata de un modelo de generacion de texto orientado a codigo fuente, entrenado mediante QLoRA sobre un corpus propio de codigo, y distribuido como el modelo por defecto de la aplicacion de escritorio Fulm y del chat de terminal `fulm`.

El modelo mantiene sin cambios la arquitectura, el tokenizador y el codigo del modelo respecto a Nanbeige4.3-3B (revision `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12`), y publica los pesos completos con el ajuste ya fusionado, por lo que no requiere cargar ningun adaptador. Su relevancia radica en ser un ejemplo de ajuste ligero de bajo coste (entrenado en una Google Colab T4) sobre un modelo de 3B, con licencia Apache-2.0 y pesos en safetensors.

No obstante, se trata de un ajuste fino pequeno y no evaluado: el propio autor indica que no se han ejecutado benchmarks y que el modelo puede generar codigo incorrecto o inseguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Nanbeige4.3-3B, sin cambios; codigo `modeling_nanbeige.py` y `configuration_nanbeige.py`) |
| Parametros totales | No disponible (recuento de parametros sin verificar; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (4-bit, usado durante el entrenamiento QLoRA y por la app Fulm en CUDA); pesos publicados en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en bf16) |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de Nanbeige4.3-3B: no se ha modificado ni la arquitectura, ni el tokenizador, ni el codigo del modelo. El ajuste se realizo con QLoRA: el modelo base se congelo en 4-bit NF4 y se entrenaron adaptadores LoRA de rango 8 y alpha 16 (11.984.896 parametros entrenables) sobre las siete proyecciones de cada capa. Posteriormente, los adaptadores se fusionaron en los pesos bf16 mediante la formula `W + (alpha / rank) * B @ A`.

Los datos de entrenamiento consistieron en el corpus de codigo Fulm 1: 3.165 archivos de codigo deduplicados, con un total de 1.280.202 tokens. El entrenamiento se ejecuto durante 313 pasos (una sola pasada), con longitud de secuencia 512, 4.096 tokens por paso, tasa de aprendizaje 2e-4, 20 pasos de calentamiento y decaimiento coseno, sobre una Google Colab T4. La perdida de validacion paso de 1.96561 (base) a 1.26813 (adaptador) y 1.26400 (fusionado, sin adaptador). Segun la model card, hay una segunda fase en entrenamiento sobre 95 repositorios de GitHub con licencias permisivas (22M tokens), que se fusionara en este repositorio cuando finalice.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta de pipeline `text-generation`.
- Generacion y asistencia sobre codigo fuente, gracias al ajuste fino sobre el corpus de codigo Fulm 1.
- Conversacion multi-turno (el tag `conversational` aparece en los metadatos del repositorio).
- Carga nativa en la aplicacion Fulm y en el chat de terminal `fulm`, con cuantizacion automatica a NF4 en CUDA.
- Compatibilidad con la libreria Transformers mediante `trust_remote_code=True`.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente de codigo en escritorio: integrado como modelo por defecto de la app Fulm, el modelo puede responder consultas de programacion y completar fragmentos de codigo en local, con cuantizacion NF4 en GPU CUDA.
- Chat de terminal para desarrolladores: el binario `fulm` lo utiliza para resolver dudas de sintaxis, explicar fragmentos de codigo o sugerir refactorizaciones directamente desde la linea de comandos.
- Generacion de codigo en pipelines de desarrollo: al cargarse con Transformers y pesos safetensors, puede integrarse en scripts de automatizacion para tareas de completado o generacion de codigo en ingles.
- Prototipado rapido de asistentes conversacionales: su tamano de 3B y licencia Apache-2.0 permiten desplegarlo como base para experimentos de conversacion tecnica en ingles sin coste de licencia.
- Educacion y aprendizaje de programacion: puede usarse como tutor conversacional que explique conceptos de codigo, siempre con supervision humana por el riesgo de errores.
- Evaluacion de tecnicas QLoRA: el repositorio documenta de forma detallada el proceso de ajuste (rango, alpha, pasos, perdidas), por lo que sirve como referencia reproducible para experimentos de ajuste ligero sobre modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han ejecutado benchmarks. El unico dato cuantitativo de rendimiento es la perdida de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (modelo base) | 1.96561 |
| Perdida de validacion (adaptador LoRA) | 1.26813 |
| Perdida de validacion (pesos fusionados) | 1.26400 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir del tamano del repositorio (8,4 GB).
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Google Colab T4, lo que sugiere que el ajuste cabe en GPUs de gama media, pero no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la app Fulm cuantiza a NF4 en CUDA, lo que reduce los requisitos de memoria.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (carga `modeling_nanbeige.py` y `configuration_nanbeige.py` del repositorio); aplicacion de escritorio Fulm y chat de terminal `fulm` con carga nativa y cuantizacion NF4 en CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulm 1 Solar | No disponible (base de 3B) | No disponible | Ajuste QLoRA sobre codigo | Apache-2.0 | Hugging Face, app Fulm, terminal `fulm` |
| Nanbeige4.3-3B | 3B (segun nombre del modelo base) | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es con su modelo base, Nanbeige4.3-3B, del que hereda arquitectura, tokenizador y codigo sin cambios, y sobre el que aplica el ajuste QLoRA descrito. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de codigo.

## Limitaciones y advertencias

- Ajuste fino pequeno y no evaluado: el autor advierte explicitamente de que no se han ejecutado benchmarks.
- Riesgo de codigo incorrecto o inseguro: la model card senala que el modelo puede producir codigo erroneo o con vulnerabilidades.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idioma: solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Longitud de contexto: no disponible; el entrenamiento uso secuencias de 512 tokens, lo que puede limitar el rendimiento en contextos largos.
- Licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo base.
- Dependencia de codigo remoto: la carga con Transformers requiere `trust_remote_code=True`, que ejecuta `modeling_nanbeige.py` y `configuration_nanbeige.py` del repositorio; el autor recomienda revisarlos antes de ejecutarlos.
- Estado del proyecto: hay una segunda fase de entrenamiento en curso (95 repositorios de GitHub, 22M tokens) que modificara los pesos publicados; el repositorio puede cambiar.
- Adopcion nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HJKADHJAHJDJHFSADFJKHLASDHJKSDAHJKASDHJKSD/fulm-1-solar
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
