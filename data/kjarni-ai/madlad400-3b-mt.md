# kjarni-ai/madlad400-3b-mt

## Resumen

`kjarni-ai/madlad400-3b-mt` es un paquete de inferencia local del modelo de traduccion `google/madlad400-3b-mt`, un transformer T5 de 2.940.374.016 parametros (unos 2,94 mil millones) entrenado para traducir entre aproximadamente 400 idiomas. No es un modelo nuevo: el repositorio solo cambia el empaquetado, almacenando los pesos en bfloat16 (5,9 GB en lugar de 11,8 GB en float32) y manteniendo el tokenizador, la configuracion y la configuracion de generacion originales de Google.

El modelo resuelve la traduccion multilingue de alta cobertura, incluidos pares de idiomas para los que no existe un modelo dedicado Opus-MT. En el ecosistema Kjarni, la libreria selecciona automaticamente este modelo para esos pares y se encarga de anteponer el token `<2xx>` de MADLAD al texto de entrada, de modo que el usuario solo indica el codigo o el nombre del idioma destino (`is`, `de`, `zh`, `sr_Latn`, `Icelandic`).

Su relevancia practica radica en que se distribuye como una libreria nativa sin runtime de Python, servidor ni servicio en la nube, con enlaces para Python, Rust, C#, C++23 y Go. Funciona en CPU o en GPU con unos 8 GB de memoria libre, lo que permite desplegar traduccion multilingue en entornos locales y con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer T5 (encoder-decoder), familia MADLAD-400 |
| Parametros totales | 2.940.374.016 (aproximadamente 2,94 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el original en float32) |
| Idiomas soportados | multilingue, aproximadamente 400 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/madlad400-3b-mt`, un T5 de 3B de parametros descrito en el articulo *MADLAD-400: A Multilingual And Document-Level Large Audited Dataset* (Kudugunta et al., 2023, arXiv:2309.04662). La arquitectura es un transformer encoder-decoder de la familia T5, con la particularidad de que la seleccion del idioma destino se realiza mediante un token especial `<2xx>` antepuesto al texto de entrada.

El repositorio de `kjarni-ai` no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos detalles corresponden a la model card original de Google, que no se incluye en la informacion disponible. La unica modificacion documentada respecto al original es el almacenamiento de los pesos en bfloat16 con redondeo al mas cercano: segun el autor, sobre un conjunto de frases de prueba en varios alfabetos, `transformers` produce las mismas traducciones con estos pesos que con los originales en float32.

## Capacidades

- Traduccion automatica entre aproximadamente 400 idiomas, incluidos pares sin modelo dedicado Opus-MT.
- Seleccion de idioma destino mediante codigo ISO (`is`, `de`, `zh`, `sr_Latn`) o nombre del idioma (`Icelandic`); Kjarni inserta el token `<2xx>` de MADLAD automaticamente.
- Traduccion de texto en multiples alfabetos y sistemas de escritura (el autor menciona pruebas en varios scripts).
- Inferencia local sin Python, servidor ni nube, mediante libreria nativa.
- Integracion mediante API en Python, Rust, C#, C++23 y Go, y linea de comandos (`kjarni translate`).
- Ejecucion en CPU o en GPU con aproximadamente 8 GB de memoria libre.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica a idiomas de baja cobertura: el modelo cubre unos 400 idiomas, por lo que puede traducir guias y manuales a lenguas sin modelo dedicado Opus-MT, invocando `kjarni translate -m madlad400-3b --src en --dst <codigo>`.
- Localizacion de interfaces y cadenas de aplicaciones: al ejecutarse como libreria nativa en CPU o GPU con 8 GB, puede integrarse en el pipeline de build para traducir ficheros de recursos sin depender de una API externa.
- Traduccion de contenido en entornos con requisitos de privacidad: al no necesitar servicio en la nube ni runtime de Python, el texto no sale de la maquina, lo que encaja en entornos sanitarios, juridicos o industriales.
- Atencion al cliente multilingue en aplicaciones de escritorio o embebidas: la API de `Translator` en Rust, C#, C++ o Go permite traducir mensajes entrantes y salientes dentro de la propia aplicacion.
- Procesamiento por lotes de corpus multilingues: la CLI con la opcion `-q` y la API permiten traducir grandes volumenes de frases en local, por ejemplo para construir conjuntos de datos paralelos o evaluar cobertura linguistica.
- Traduccion en dispositivos con GPU de consumo: con unos 8 GB de memoria libre, el modelo cabe en tarjetas de gama media-alta y permite traduccion en tiempo casi interactivo sin infraestructura de servidor.
- Normalizacion de texto multilingue en pipelines de analisis: traduccion previa al analisis de sentimiento, clasificacion o indexacion de documentos en cientos de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la model card original de `google/madlad400-3b-mt` para lenguajes, benchmarks y limitaciones, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB de memoria libre en GPU segun la model card; el modelo pesa 5,9 GB en bfloat16.
- Ejecucion en CPU: soportada explicitamente por Kjarni, sin GPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el requisito de unos 8 GB de memoria libre, encajan tarjetas de gama media-alta con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GB o superiores). No se mencionan A100, H100 ni otros aceleradores de datacenter.
- Cabe en GPU de consumo: si, en aquellas con al menos 8 GB de memoria libre.
- Opciones de despliegue: libreria nativa Kjarni (0.9.5 o posterior) con API en Python, Rust, C#, C++23 y Go, y CLI `kjarni translate`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/madlad400-3b-mt | 2,94 mil millones | no disponible | aproximadamente 400 | Apache 2.0 | Hugging Face, via Kjarni |
| google/madlad400-3b-mt | 2,94 mil millones | no disponible | aproximadamente 400 | Apache 2.0 | Hugging Face, via transformers |
| Modelos Opus-MT | no disponible | no disponible | pares de idiomas concretos | no disponible | mencionados en la model card como alternativa para pares con modelo dedicado |

La diferencia entre `kjarni-ai/madlad400-3b-mt` y `google/madlad400-3b-mt` es exclusivamente de empaquetado: mismo modelo, mismos parametros y misma licencia, con pesos en bfloat16 (5,9 GB frente a 11,8 GB) y soporte de la libreria Kjarni. Los modelos Opus-MT se citan en la model card como la opcion dedicada para pares de idiomas concretos; este modelo se usa en Kjarni para los pares que carecen de modelo Opus-MT. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; la model card remite a la del modelo original de Google.
- Riesgo de alucinacion: no se documenta para traduccion en la informacion disponible; al ser un modelo generativo encoder-decoder, la calidad depende del par de idiomas y del dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; la cobertura es de aproximadamente 400 idiomas, pero no se detalla la calidad por idioma.
- Restricciones de licencia: Apache 2.0, la misma que el modelo original, por lo que permite uso comercial con las obligaciones de la licencia (incluida la atribucion).
- Caveats para produccion: el paquete requiere Kjarni 0.9.5 o posterior; la libreria `kjarni` y el empaquetado no estan afiliados ni respaldados por Google; el modelo se descarga en el primer uso (unos 5,9 GB); la cuantizacion a bfloat16 fue validada por el autor en un conjunto de frases de prueba, no en una evaluacion exhaustiva publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de adopcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/madlad400-3b-mt
- Modelo original: https://huggingface.co/google/madlad400-3b-mt
- Articulo MADLAD-400: https://arxiv.org/abs/2309.04662
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
