# larql/llama-3.2-3b

## Resumen

`larql/llama-3.2-3b` es un contenedor VINDEX3 publicado por el usuario larql que empaqueta los pesos BF16 sin modificar de `meta-llama/Llama-3.2-3B` (Llama 3.2 base, 3.000 millones de parámetros) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No es un fine-tuning ni un modelo nuevo: es una recodificación del checkpoint original de Meta para el runtime LARQL.

El objetivo es habilitar inferencia en CPU (y en Apple Silicon mediante `--metal`) con capacidad de inspección y de intervención sobre el grafo del modelo a través de LQL. El repositorio ocupa 6,4 GB y requiere LARQL v0.7.0 o superior.

Su relevancia es acotada y de nicho: sirve para quien necesite ejecutar Llama 3.2 3B con trazabilidad estructural del grafo, no como modelo de uso general. Al ser el modelo base (no instruct), completa texto y carece de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3B (3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos BF16 sin modificar; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | VINDEX3 (contenedor de LARQL, pesos BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B de Meta: un transformer decoder-only de 3.000 millones de parámetros. Este repositorio no aporta entrenamiento propio; recodifica el checkpoint `meta-llama/Llama-3.2-3B` en el commit `13afe5124825b4f3751f836b40dafda64c1ed062` dentro del formato VINDEX3, que añade la estructura del modelo como grafo ejecutable e inspeccionable, manteniendo los pesos BF16 sin cambios.

La innovación técnica del contenedor es la capa de grafos de LARQL y el lenguaje LQL, que permite capturar activaciones y aplicar intervenciones sobre el modelo. Según la model card, la precisión de la recreación está medida: el error máximo de log-probabilidad en Metal es de 3,6e-04 y en CPU de 5,3e-04, ambos por debajo de 300 tokens. El backend `reference`, más lento y usado para diagnosis, no cumple su límite de precisión más estricto en este modelo (error máximo de 1,4e-03). La verificación y los resúmenes criptográficos están en `PROVENANCE.md`.

No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en modo completado (modelo base, sin plantilla de chat).
- Captura e inspección de activaciones mediante LQL.
- Intervenciones sobre el grafo del modelo con LQL.
- Ejecución en CPU y en Apple Silicon con `larql run --metal`.
- No dispone de plantilla de chat, por lo que no se le debe invocar como modelo instructivo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Análisis de mecanismos internos: el investigador puede capturar activaciones con LQL para estudiar qué componentes del transformer contribuyen a una predicción concreta, algo viable gracias a la representación del modelo como grafo inspeccionable.
- Experimentos de interpretabilidad con intervenciones: LQL permite modificar el grafo y observar el efecto en la salida, útil para pruebas de ablación controladas.
- Inferencia en entornos sin GPU: la ejecución en CPU documentada con error de log-probabilidad de 5,3e-04 permite desplegar el modelo en máquinas sin aceleradores.
- Despliegue en Apple Silicon: `--metal` ofrece ejecución acelerada en portátiles y estaciones Mac con un error ligeramente superior (3,6e-04).
- Diagnóstico de fidelidad del runtime: la comparación entre backend `reference` y el estándar permite validar la precisión de implementaciones de kernels.
- Completado de texto en herramientas de línea de comandos: con `larql run hf://larql/llama-3.2-3b "The capital of France is"` se obtiene un flujo de trabajo simple para prompts de completado en scripts.
- Reproducibilidad de pesos: al incluir digests y `PROVENANCE.md`, encaja en auditorías que requieran verificar que los pesos son los de Meta sin alterar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el repositorio pesa 6,4 GB en BF16, por lo que la inferencia completa en BF16 requiere al menos esa cantidad de memoria más el overhead del runtime.
- GPU recomendadas: no se documentan. El soporte mencionado es CPU y Apple Silicon con Metal; no se cita CUDA, A100, H100 ni RTX 4090.
- Consumer GPU: no se documenta compatibilidad; la vía oficial descrita es CPU y Apple Silicon, no tarjetas gráficas convencionales.
- Opciones de despliegue: exclusivamente LARQL v0.7.0 o superior. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el error de log-probabilidad (3,6e-04 en Metal y 5,3e-04 en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/llama-3.2-3b | 3B | No disponible | VINDEX3 (BF16) | Llama 3.2 Community License | Requiere LARQL v0.7.0; enfocado en inspección e intervención del grafo |
| meta-llama/Llama-3.2-3B | 3B | No disponible en la informacion proporcionada | Safetensors/BF16 | Llama 3.2 Community License | Modelo base original de Meta |
| Otros contenedores de Llama 3.2 3B | 3B | No disponible | GGUF u otros | Llama 3.2 Community License | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat, por lo que no está pensado para instrucciones conversacionales.
- Depende de una librería específica y reciente: LARQL v0.7.0 o superior. No se puede cargar con runtimes estándar como llama.cpp o vLLM.
- El backend `reference`, destinado a diagnóstico, no cumple su límite de precisión en este modelo (error máximo de 1,4e-03).
- La precisión de la reescritura tiene un techo medido (3,6e-04 en Metal y 5,3e-04 en CPU); no es una reproducción exacta bit a bit de la inferencia original.
- Licencia Llama 3.2 Community License: incorpora la Acceptable Use Policy de Meta y condiciones de uso para empresas; redistribuir el contenedor implica aceptar dichos términos.
- El repositorio no tiene descargas ni likes públicos en el momento de redactar la ficha (0 descargas, 0 likes).
- No se documentan idiomas soportados, longitud de contexto ni sesgos específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/llama-3.2-3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- VINDEX3: https://vindex3.org
- LARQL (GitHub): https://github.com/chrishayuk/larql
- Documentación de procedencia: `PROVENANCE.md` (en el repositorio)
- Licencia: `LICENSE.txt` (en el repositorio)
- Aviso: `NOTICE.txt` (en el repositorio)
- Acceptable Use Policy de Meta: `USE_POLICY.md` (en el repositorio)
