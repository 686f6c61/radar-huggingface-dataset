# mradermacher/sedweave-7b-synthetic-v2-GGUF

## Resumen

Sedweave 7B Synthetic v2 es un modelo de generacion de codigo basado en la familia Qwen, desarrollado por asterbraid y publicado en Hugging Face bajo licencia Apache 2.0. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF elaborada por mradermacher, que permite ejecutar el modelo en equipos locales mediante llama.cpp, Ollama y otros runners compatibles con GGUF.

El modelo esta orientado a la generacion de codigo a partir de texto (text-to-code) y se ha entrenado o ajustado con el dataset asterbraid/sedweave-data, con enfasis en la verificacion de ejecucion de las soluciones generadas. Cuenta con 7.615.616.512 parametros y esta etiquetado como modelo conversacional en ingles.

Esta ficha es relevante para desarrolladores que necesitan un modelo de 7B ligero, desplegable en GPU de consumo, con cuantizaciones que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), lo que permite ajustar calidad y requisitos de memoria segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen (no se detalla la variante exacta) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y pesos originales en formato transformers en el modelo base |

## Arquitectura y entrenamiento

El modelo base es asterbraid/sedweave-7b-synthetic-v2, una variante de 7B basada en Qwen, tal como indican las etiquetas del repositorio. La model card de la version GGUF no detalla la arquitectura interna (numero de capas, dimension oculta, mecanismo de atencion ni tipo de tokenizador), por lo que estos datos no estan disponibles.

Por las etiquetas disponibles (sed, code-generation, text-to-code, execution-verified) y el dataset referenciado (asterbraid/sedweave-data), el entrenamiento se ha centrado en la generacion de codigo verificada mediante ejecucion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version publicada por mradermacher es una cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1) con conversion de tipo hf a GGUF; el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar.

## Capacidades

- Generacion de codigo a partir de descripciones en lenguaje natural (text-to-code).
- Modelo conversacional con soporte para dialogos multirrunda.
- Capacidades orientadas a la generacion de codigo con verificación de ejecucion durante el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Autocompletado de codigo en IDE local: el modelo puede integrarse mediante un servidor compatible con GGUF para sugerir funciones o corregir fragmentos en editores como VS Code, con cuantizaciones Q4_K_M (4,8 GB) para caber en GPU de consumo.
- Generacion de funciones a partir de especificaciones: dada una descripcion en ingles de la logica deseada, el modelo produce implementaciones completas que pueden ejecutarse y verificarse en el pipeline de desarrollo.
- Pruebas unitarias automatizadas: el modelo puede generar casos de prueba para funciones existentes, aprovechando su enfasis en codigo verificado por ejecucion.
- Prototipado rapido de utilidades de linea de comandos: los scripts generados pueden revisarse y ejecutarse localmente sin dependencia de servicios en la nube.
- Conversion de pseudocodigo a codigo real: el modelo traduce descripciones estructuradas o pseudocodigo a implementaciones en lenguajes de programacion habituales.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten ejecutar el modelo en equipos con poca memoria, para tareas simples de generacion de codigo.
- Generacion de documentacion de codigo: el modelo puede explicar fragmentos de codigo y producir comentarios o documentacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): de aproximadamente 3,5 GB en Q2_K hasta 15,3 GB en f16, mas el overhead de contexto y el runtime.
- GPU recomendadas: para las cuantizaciones Q4_K_M/Q5_K_M, GPU de consumo con 8-12 GB de VRAM (RTX 3060, RTX 4070, RTX 4090); para f16, GPU profesional de 24 GB o superior (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 (8,2 GB) en GPU con 12 GB o mas; Q2_K y Q3_K caben en GPU con 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con OpenAI endpoints (endpoints_compatible), y otras herramientas que soporten GGUF; la model card recomienda consultar los README de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sedweave-7b-synthetic-v2 GGUF (este) | 7,6 B | no disponible | Apache 2.0 | GGUF | Modelo de generacion de codigo en ingles, cuantizado por mradermacher |
| asterbraid/sedweave-7b-synthetic-v2 | 7,6 B | no disponible | Apache 2.0 | Transformers safetensors | Modelo base original |
| Qwen 7B (familia) | ~7 B | no disponible | Apache 2.0 | Transformers, GGUF | Familia de referencia en la que se basa el modelo |
| No disponible | - | - | - | - | No se ha identificado un modelo comparable adicional en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y con datos sinteticos, los sesgos del dataset asterbraid/sedweave-data son desconocidos.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, fragmentos funcionando solo parcialmente o resultados erroneos no verificados; se recomienda ejecutar y validar el codigo generado.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta publicada, por lo que el comportamiento con entradas largas debe validarse.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial; debe conservarse el aviso de licencia y las atribuciones del modelo base y del cuantizador.
- Caveats para produccion: el modelo cuantizado no incluye cuantizaciones ponderadas/imatrix segun la model card; las cuantizaciones Q2_K y Q3_K tienen perdida de calidad documentada; el repositorio tiene 68,1 GB porque agrupa todas las variantes GGUF.
- Como modelo de 7B orientado a codigo, no debe usarse como unico mecanismo de validacion de seguridad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/sedweave-7b-synthetic-v2-GGUF
- Modelo base: https://huggingface.co/asterbraid/sedweave-7b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#sedweave-7b-synthetic-v2-GGUF
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
