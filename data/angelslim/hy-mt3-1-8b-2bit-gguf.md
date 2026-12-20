# AngelSlim/Hy-MT3-1.8B-2bit-GGUF

## Resumen

Hy-MT3-1.8B-2bit-GGUF es una cuantizacion GGUF de aproximadamente 2,66 bits por peso (bpw) del checkpoint de traduccion Hy-MT3 1.8B en 2 bits de AngelSlim, a su vez derivado del modelo base `tencent/Hy-MT3-1.8B` de Tencent Hunyuan. Hy-MT3 es la tercera generacion de la familia de modelos de traduccion multilingue de Tencent (junto con variantes de 7B y 30B-A3B-MoE), que amplia la cobertura de 38 a 102 idiomas respecto a Hy-MT2 e incorpora dialectos y lenguas minoritarias chinas.

El modelo emplea la arquitectura `hunyuan_v1_dense` con 32 capas y tamano oculto de 2048, con 1.791.080.448 parametros totales. El objetivo de esta publicacion es ofrecer una version extremadamente comprimida (0,6 GB de repositorio) para ejecucion en CPU y entornos con memoria muy limitada, manteniendo una calidad de traduccion cercana a la del modelo en bf16 segun las metricas declaradas por el autor.

Su relevancia actual radica en que permite desplegar traduccion de 102 idiomas en hardware de consumo o incluso en CPU, con una perdida moderada de calidad (por ejemplo, 80,12 en FLORES-200 frente a 82,15 en bf16) y licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso, 32 capas, hidden size 2048) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ~2,66 bpw (tipo `Q2_0C`); existen variantes Q8, Q4_K_M, 2bit y 1.25bit en la familia |
| Idiomas soportados | 102 idiomas (33 heredados de Hy-MT2, 5 lenguas minoritarias/dialectos chinos y 64 nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos BF16 previos al empaquetado en `AngelSlim/Hy-MT3-1.8B-2bit`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `hunyuan_v1_dense`, un transformer denso de 32 capas con tamano oculto de 2048 y 1,79 mil millones de parametros. Esta publicacion concreta es una cuantizacion GGUF de ~2,66 bpw generada con el tipo de cuantizacion `Q2_0C`, portado desde el PR #19357 de `ggml-org/llama.cpp` (solo el codigo portable de formato de datos: cuantizacion/descuantizacion y un `vec_dot` escalar, sin las modificaciones de sistema de build KleidiAI/CMake).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que Hy-MT3 es la tercera generacion de la familia de traduccion multilingue de Tencent y que amplia la cobertura linguistica de 38 a 102 idiomas respecto a Hy-MT2; los detalles completos de entrenamiento se remiten al informe tecnico en arXiv (2611.27673).

## Capacidades

- Traduccion multilingue entre 102 idiomas, incluyendo 33 idiomas heredados de Hy-MT2, 5 lenguas minoritarias y dialectos chinos (tibetano, mongol tradicional, cantonés, kazajo en alfabeto arabe, uigur) y 64 idiomas nuevos (griego, rumano, catalan, gallego, euskera, etc.).
- Traduccion de segmentos de texto con instrucciones en lenguaje natural (por ejemplo, "Translate the following segment into Chinese, without additional explanation").
- Capacidad conversacional segun los tags del repositorio (`conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio o modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Traduccion en tiempo real en aplicaciones de mensajeria: el modelo puede traducir mensajes entre usuarios de distintos idiomas con un footprint de 0,6 GB, lo que permite ejecutarlo en servidores modestos o incluso en dispositivos.
- Localizacion de contenido web y documentacion: al cubrir 102 idiomas y mantener puntuaciones FLORES-200 de 80,12, es adecuado para traducir paginas de producto, articulos y documentacion tecnica hacia idiomas europeos y asiaticos.
- Traduccion de soporte al cliente multilingue: puede integrarse en pipelines de atencion al cliente para traducir conversaciones entre agentes y usuarios en idiomas como espanol, ingles, chino, arabe o hindi.
- Procesamiento por lotes en CPU: gracias a su tamano reducido y a la compatibilidad con llama.cpp, puede ejecutarse en servidores sin GPU para traducir grandes volumenes de texto de forma asincrona.
- Traduccion de contenido para comunidades linguisticas minoritarias: el modelo incluye tibetano, uigur, cantonés, euskera, catalan y gallego, lo que permite cubrir casos habitualmente desatendidos por otros modelos.
- Integracion en herramientas de desarrollo: puede usarse en scripts de linea de comandos con `llama-cli` para traducir cadenas de recursos (i18n) en pipelines de CI/CD.
- Traduccion de subtitulos y transcripciones: con una ventana de contexto no especificada pero orientada a segmentos, puede traducir lineas de subtitulos en lote.

## Benchmarks y rendimiento

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82,15 | 73,21 | 70,39 | 60,88 | 71,66 | 68,34 |
| Hy-MT3-1.8B Q8 | 82,00 | 73,26 | 70,42 | 60,60 | 71,57 | 66,74 |
| Hy-MT3-1.8B Q4_K_M | 81,10 | 70,94 | 68,83 | 58,35 | 69,81 | 66,01 |
| Hy-MT3-1.8B 2bit | 80,12 | 64,08 | 67,42 | 63,68 | 68,86 | 60,96 |
| Hy-MT3-1.8B 1.25bit | 80,06 | 63,08 | 67,11 | 62,74 | 68,25 | no disponible |

Rendimiento medido en un Mac con Apple Silicon (8 hilos, ruta CPU, `vec_dot` escalar `Q2_0C` sin aceleracion KleidiAI SME2):

| Test | Throughput |
|---|---|
| pp512 | 281,70 ± 11,68 t/s |
| tg128 | 13,48 ± 0,37 t/s |

El autor senala que el throughput de generacion es notablemente inferior al de la variante de 1,25 bits (`STQ1_0`) porque el fallback generico de `Q2_0C` es un bucle escalar simple, y que en hardware Arm con el kernel KleidiAI del PR #19357 deberia ser sustancialmente mas rapido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para los pesos en GGUF ~2,66 bpw; el consumo total depende del contexto y del backend.
- GPU recomendadas: no se especifican; al ser un modelo de 1,8B en cuantizacion 2 bits, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM disponible (por ejemplo, RTX 3060, RTX 4090) y tambien en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere build con el tipo `Q2_0C` del PR #19357 de `ggml-org/llama.cpp`); no se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: en Apple Silicon con 8 hilos y ruta CPU, pp512 = 281,70 t/s y tg128 = 13,48 t/s; en Arm con KleidiAI se espera una mejora sustancial no cuantificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-2bit-GGUF (este) | 1,79B | no disponible | 80,12 | Apache 2.0 | Hugging Face |
| Hy-MT3-1.8B bf16 | 1,79B | no disponible | 82,15 | Apache 2.0 | Hugging Face |
| Hy-MT3-1.8B Q4_K_M | 1,79B | no disponible | 81,10 | Apache 2.0 | Hugging Face |
| Hy-MT3-1.8B 1.25bit | 1,79B | no disponible | 80,06 | Apache 2.0 | Hugging Face |

La comparativa natural es con las otras variantes de cuantizacion del mismo modelo base: la version 2bit GGUF sacrifica 2,03 puntos en FLORES-200 respecto a bf16 y 0,98 puntos respecto a Q4_K_M, a cambio de reducir el tamano del repositorio a 0,6 GB. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se dispone de datos especificos; como modelo de traduccion, puede producir traducciones incorrectas o inventar contenido en idiomas de bajos recursos.
- La cuantizacion a 2 bits reduce la calidad respecto a bf16 (FLORES-200: 80,12 frente a 82,15; IFMTBench: 60,96 frente a 68,34), con una caida especialmente marcada en NewLang (64,08 frente a 73,21).
- Requiere una build especifica de llama.cpp con el tipo de cuantizacion `Q2_0C` (PR #19357); no funciona con versiones estandar sin ese soporte.
- El rendimiento en CPU con el `vec_dot` escalar es bajo para generacion (13,48 t/s en el test citado); en Arm sin KleidiAI no se aprovecha la aceleracion SME2.
- La longitud de contexto no esta especificada en la informacion disponible, lo que limita la planificacion de casos de uso con documentos largos.
- No se dispone de informacion sobre sesgos conocidos ni sobre restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Los idiomas minoritarios y de bajos recursos pueden tener una calidad inferior a la de los idiomas principales; la metrica Minority (63,68) es la mas baja del conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Pesos BF16 previos al empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Variante 1.25bit: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27673
- GitHub Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- GitHub AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- PR de llama.cpp con `Q2_0C`: https://github.com/ggml-org/llama.cpp/pull/19357
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
