# jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF

## Resumen

Kitten-TTS 2 Cantonese QAT en formato GGUF es un modelo de sintesis de voz (text-to-speech) para cantonés de Hong Kong, publicado por el usuario jmtl y derivado de KittenML/kitten-tts-2. El modelo integra un ajuste con entrenamiento consciente de cuantizacion (QAT, quantization-aware training) en el que los pesos del transformer se entrenaron directamente en ternario (-1, 0, +1) en lugar de redondearse tras un fine-tuning convencional, lo que segun el autor permite conservar la ganancia en cantonés que el redondeo posterior no manteniene.

La relevancia practica esta en el tamano y el despliegue: el archivo TQ1_0 ocupa 1,26 GB e incluye el decodificador, y funciona en CPU x86-64 o en GPU NVIDIA mediante el runtime ggtts, sin compilacion ni Python en tiempo de inferencia. El modelo clona voces a partir de un clip de referencia de 5 a 30 segundos con su transcripcion exacta, y se entreno unicamente con grabaciones de Common Voice de dominio publico (CC0).

El autor advierte de que el arranque de cada llamada por linea de comandos es en frio y de que el modelo Qwen3-TTS Cantonese del mismo autor suena mas natural; este modelo se orienta a escenarios donde prima el tamano reducido y la clonacion de voz en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos entrenados en ternario (QAT) y decodificador incluido (kitten-s3gen.gguf); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (ternaria); el repositorio ofrece tres layouts, de los cuales se detalla el TQ1_0 |
| Idiomas soportados | yue (cantonés de Hong Kong), zh |
| Licencia | stellon-labs-community-license (license: other) |
| Formato de pesos | GGUF (modelo + decodificador s3gen), con archivo SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de KittenML/kitten-tts-2 y se ajusto sobre el dataset JackyHoCL/common_voice_22_yue, compuesto exclusivamente por grabaciones de Common Voice 22 en cantonés de dominio publico (CC0). La innovacion declarada es el entrenamiento ternario: cada peso del transformer se optimiza como -1, 0 o +1 durante el entrenamiento, en lugar de aplicar una cuantizacion ternaria post-hoc sobre un fine-tuning clasico. Segun el autor, ese atajo de redondeo posterior conservaba casi ninguna de las mejoras obtenidas en cantonés.

El paquete GGUF incluye el modelo principal y un decodificador de codigo de audio (kitten-s3gen.gguf), junto con el runtime ggtts v1.1.6. Se documentan tres layouts de cuantizacion y un flujo de clonacion de voz que requiere un clip de 5 a 30 segundos de un mismo hablante y su transcripcion literal. No se detallan el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en cantonés de Hong Kong, con soporte adicional de chino (zh).
- Clonacion de voz a partir de un clip de referencia de 5 a 30 segundos y su transcripcion exacta.
- Inferencia offline en CPU x86-64 o GPU NVIDIA mediante el runtime ggtts, sin compilacion y sin Python en tiempo de renderizado.
- Exportacion de audio a FLAC; el ejemplo de la model card genera `cantonese.flac`.
- Control de reproducibilidad mediante semilla (`--seed`).
- Verificacion de integridad con SHA256SUMS y SHA-256 publicado del runtime.
- Distribucion en tres layouts GGUF con decodificador incluido.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Locucion de contenido en cantonés para productos digitales:** generacion de avisos de voz, menus telefonicos o narraciones de interfaz para mercados de Hong Kong, ejecutando el modelo en local con el runtime ggtts y un archivo de 1,26 GB.
- **Clonacion de voz para locutores autorizados:** a partir de una grabacion de 5 a 30 segundos con transcripcion exacta, el modelo permite producir nuevas locuciones con la misma voz en un flujo reproducible con semilla fija.
- **Prototipado en equipos sin GPU:** al funcionar en CPU x86-64 con un runtime precompilado, permite validar voces y guiones en portatiles o maquinas de desarrollo sin dependencias de Python ni CUDA.
- **Generacion de datos sinteticos de audio para evaluacion:** util para crear corpus controlados de voz en cantonés con los que probar sistemas de reconocimiento de voz, respetando la verificacion de integidad de pesos y runtime.
- **Integracion en pipelines de CI:** las comprobaciones SHA-256 del runtime y de los GGUF, junto con la ejecucion sin compilacion, permiten automatizar pruebas de regresion de audio en entornos Linux.
- **Accesibilidad y lectura de textos en cantonés:** conversion de textos escritos en yue a audio mediante el renderizador de linea de comandos, con la advertencia de latencia de unos 27 segundos por linea corta en CPU de escritorio.
- **Investigacion sobre cuantizacion ternaria en TTS:** el repositorio incluye evaluacion y muestras que permiten reproducir comparativas frente a Kitten-TTS 2 sin entrenar, con errores de reconocimiento de caracteres de 9 a 12% frente a 34 a 37% del modelo sin entrenar.

## Benchmarks y rendimiento

| Metrica | Este modelo (TQ1_0, ggtts) | Kitten-TTS 2 sin entrenar (mismo runtime) |
|---|---|---|
| Error de reconocimiento de caracteres en lineas cortas en cantonés | 9-12% | 34-37% |
| Prueba de escucha a ciegas | No percibido como peor que el original en PyTorch | Referencia |
| Latencia en CPU de escritorio | Aproximadamente 27 s por linea corta (arranque en frio por llamada) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores provienen de la evaluacion del autor con el runtime y los archivos TQ1_0.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explicita; el modelo TQ1_0 ocupa 1,26 GB en disco y puede ejecutarse en CPU, por lo que la huella de memoria deberia ser del mismo orden, aunque el autor no publica la cifra exacta.
- **GPU recomendadas:** se menciona ejecucion en GPU NVIDIA sin modelos concretos; no se publica lista de GPUs validadas.
- **Cabe en GPU de consumo:** si, segun el autor funciona en GPU NVIDIA, pero no se especifican modelos; el despliegue de referencia se ejecuto en CPU x86-64.
- **Opciones de despliegue:** runtime ggtts v1.1.6 (archivos Linux x86-64 CPU y Windows x86-64 CPU, con variante GPU para Linux); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** aproximadamente 27 segundos por linea corta en CPU de escritorio para cada invocacion de linea de comandos, que arranca en frio; no se publica throughput en GPU.
- **Almacenamiento:** unos 3 GB libres para un layout y 5 GB para probar los tres.
- **Requisitos adicionales:** maquina de 64 bits (Linux o Windows) y la CLI de Hugging Face solo para la descarga; no se necesita inicio de sesion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kitten-TTS 2 Cantonese QAT (modelo base, pesos PyTorch) | TTS con QAT ternaria | no disponible | yue, zh | stellon-labs-community-license | Incluye evaluacion y muestras; el GGUF es su cuantizacion para ggtts |
| Qwen3-TTS Cantonese | TTS | no disponible | yue | no disponible | El autor indica que suena mas natural |
| Qwen3-TTS Cantonese GGUF | TTS en GGUF | no disponible | yue | no disponible | Version GGUF del anterior |
| KittenML/kitten-tts-2 | TTS base | no disponible | zh de origen | no disponible | Modelo original sin entrenamiento especifico en cantonés |

No se dispone de datos de parametros, contexto ni benchmarks para una comparativa numerica con alternativas de la misma categoria fuera de las cifras de reconocimiento de caracteres citadas.

## Limitaciones y advertencias

- **Naturalidad:** el autor senala que su modelo Qwen3-TTS Cantonese suena mas natural; este modelo prioriza tamano y clonacion de voz en local.
- **Latencia:** cada invocacion arranca en frio y tarda unos 27 segundos por linea corta en CPU de escritorio, lo que limita su uso interactivo por linea de comandos.
- **Alucinacion y calidad de sintesis:** no se publican tasas de error en produccion; la evaluacion se basa en reconocedores automaticos sobre lineas cortas y en una prueba de escucha a ciegas.
- **Idiomas limitados:** solo yue y zh; no se documenta soporte multilingue adicional.
- **Clonacion de voz:** requiere un clip de 5 a 30 segundos de un hablante unico con transcripcion exacta; es obligatorio tener derecho de uso sobre la grabacion.
- **Licencia:** stellon-labs-community-license. Debe revisarse el LICENSE.md para evaluar restricciones de uso comercial y redistribucion antes de produccion.
- **Formato de ejecucion:** depende del runtime ggtts; la documentacion no garantiza compatibilidad con otros motores GGUF.
- **Plataformas demostradas:** Linux x86-64 ejecutado con ggtts v1.1.6; el bloque de Windows se ejecuto por ultima vez con v0.1.0-rc.11, que ya no esta publicado.
- **Datos de entrenamiento:** solo Common Voice 22 en cantonés (CC0), lo que limita la diversidad acustica y de registro frente a datasets mas amplios.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Modelo base con pesos y evaluacion: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Qwen3-TTS Cantonese: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Qwen3-TTS Cantonese GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo original KittenML/kitten-tts-2: https://huggingface.co/KittenML/kitten-tts-2
- Dataset: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
- Runtime ggtts v1.1.6: https://github.com/dandelion-love/ggtts/releases/tag/v1.1.6
- Repositorio ggtts: https://github.com/dandelion-love/ggtts
- Licencia: LICENSE.md en el repositorio del modelo
