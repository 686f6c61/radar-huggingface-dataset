# Luni/ACE-Music-V1-Flash-Studio

## Resumen

ACE-Music-V1-Flash-Studio es un conjunto de checkpoints derivados del modelo de generacion musical ACE-Music-V1-Flash, publicado por el usuario Luni en Hugging Face. No es un modelo generativo completo, sino un paquete de tres componentes auxiliares que anaden capacidades de inversion y refinado sobre los pesos base: un codificador espectral (`SpecEncoder-4096`) que convierte audio estereo a 48 kHz en latentes de 128 dimensiones a 25 Hz, un refinador armonico (`SpecRefiner-4096`) que aplica un pulido acotado de la banda superior por encima de 4,5 kHz, y un tokenizador semantico (`SemanticTokenizer-25Hz`) que produce tokens estructurales discretos con un codebook de 32.768 entradas.

El proyecto se presenta como una derivacion 100 % local y abierta, ejecutable en hardware propio, que permite inspeccionar, codificar, refinar y remezclar audio sin depender del servicio en la nube acemusic.ai. El repositorio ocupa 0,9 GB y contiene pesos en formato safetensors. Es relevante para quienes trabajan con generacion musical open source y necesitan flujos de restyling, inpainting o extension de pistas sin recurrir a VAEs externos.

La ficha se basa en la informacion disponible en la model card y en los metadatos de Hugging Face; no se han encontrado datos de benchmarks ni especificaciones de arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints auxiliares: codificador espectral con STFT Gabor de doble resolucion y RoPE bidireccional, refinador espectral, tokenizador semantico) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (latentes a 25 Hz; 128 dimensiones por frame) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los demos incluyen voces en EN, JA, RU, DE y bilingues EN/DE) |
| Licencia | ace-music-v1-flash-community-license (etiquetada como "other") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Modelo base | ACE-Music/ACE-Music-V1-Flash |
| Frecuencia de muestreo | 48 kHz estereo |
| Codebook del tokenizador | 32.768 tokens a 25 Hz |

## Arquitectura y entrenamiento

El paquete incluye tres checkpoints independientes. `spec_encoder_4096.safetensors` (clase `AceSpecEncoderV2`) mapea audio estereo a 48 kHz a latentes de 128 dimensiones a 25 Hz mediante un STFT de Gabor de doble resolucion: un flujo armonico con `n_fft=4096` y un flujo de transitorios con `n_fft=960` (20 ms), junto con activaciones periodicas `SnakeBeta` y RoPE bidireccional. `spec_refiner_4096.safetensors` (clase `SpecRefinerUniversal4096`) aplica una atenuacion acotada en la banda superior, en el rango [-15 dB, 0 dB] por encima de 4,5 kHz, con paso bit-exacto de 0,000 dB por debajo de esa frecuencia. `semantic_tokenizer_25hz.safetensors` (clase `AceSemanticTokenizerV2`) codifica audio de referencia a 48 kHz en tokens estructurales discretos a 25 Hz con un codebook de 32.768 entradas, destinados a condicionar estilo, ritmo y groove.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card indica que los tres checkpoints procesan una cancion de aproximadamente 3 minutos en menos de 0,5 segundos sobre una RTX 5090.

## Capacidades

- Inversion de audio estereo a 48 kHz en latentes de 128 dimensiones a 25 Hz sin VAEs externos.
- Restyling mediante `FlowEdit`, inpainting quirurgico y extension de pistas externas.
- Refinado armonico acotado de la banda superior (por encima de 4,5 kHz), con atenuacion limitada a [-15 dB, 0 dB].
- Tokenizacion semantica estructural a 25 Hz con codebook de 32.768 entradas para condicionar estilo, ritmo y groove.
- Generacion musical completa a traves del modelo base ACE-Music-V1-Flash (no incluido en este repositorio).
- Soporte multilingue en las demostraciones (ingles, japones, ruso, aleman y combinaciones bilingues).
- No se documentan capacidades de tool calling, agentes, vision ni audio a texto.

## Casos de uso

- Restyling de pistas existentes: el codificador espectral convierte una cancion a latentes de 128 dimensiones a 25 Hz, lo que permite aplicar `FlowEdit` para reestilizar el audio manteniendo la estructura original.
- Inpainting quirurgico de secciones: la representacion latente a 25 Hz permite sustituir fragmentos concretos de una pista (por ejemplo, un compas o un verso) sin regenerar la cancion completa.
- Extension de pistas externas: el codificador admite audio de entrada de cualquier origen y lo proyecta al espacio latente del modelo base para continuar la pista mas alla de su duracion original.
- Pulido de banda superior en postproduccion: el refinador aplica una atenuacion controlada por encima de 4,5 kHz, util para suavizar agudos excesivos en masters generados sin alterar la banda media ni los graves.
- Condicionamiento por referencia de estilo: el tokenizador semantico extrae tokens estructurales a 25 Hz que pueden usarse para guiar la generacion hacia un ritmo, groove o estilo determinados.
- Flujos creativos 100 % locales: al ejecutarse en hardware propio y sin dependencias de la nube, el paquete encaja en pipelines de estudio con requisitos de privacidad o de operacion offline.
- Prototipado de remezclas multilingues: los demos del repositorio muestran canciones completas en ingles, japones, ruso y aleman, lo que sirve de referencia para validar flujos de generacion vocal multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son los tiempos de procesamiento declarados en la model card: menos de 0,5 segundos para una cancion de aproximadamente 3 minutos sobre una RTX 5090 para cada uno de los tres checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,9 GB, lo que sugiere que los tres checkpoints caben holgadamente en GPUs de consumo, aunque no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: la model card cita una RTX 5090 como referencia para los tiempos declarados; no se detallan otras GPU.
- Cabe en GPU de consumo: si, segun el tamano del repositorio (0,9 GB), aunque no se confirma con datos de VRAM pico.
- Opciones de despliegue: el proyecto se distribuye con codigo fuente y CLI/UI de estudio local en `github.com/LumiWasTaken/ACE-Music-V1-Flash`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: menos de 0,5 segundos por cancion de aproximadamente 3 minutos en una RTX 5090 para cada checkpoint.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con alternativas de la misma categoria. El modelo base ACE-Music-V1-Flash es el unico punto de referencia directo, y no se han encontrado en la informacion proporcionada especificaciones de otros modelos de generacion musical open source comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Music-V1-Flash-Studio (este) | No disponible | No disponible | ace-music-v1-flash-community-license | Hugging Face |
| ACE-Music-V1-Flash (base) | No disponible | No disponible | ace-music-v1-flash-community-license | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere el modelo base ACE-Music-V1-Flash para la generacion musical; este repositorio solo aporta codificacion, refinado y tokenizacion.
- Licencia restrictiva: la ace-music-v1-flash-community-license es una licencia comunitaria de TimeDomain, Inc.; deben revisarse las condiciones de uso comercial antes de desplegar en produccion.
- Aviso de no afiliacion: el proyecto no esta afiliado, patrocinado ni respaldado por TimeDomain, Inc., y no es el servicio en la nube acemusic.ai.
- Refinador acotado: solo atenua la banda superior por encima de 4,5 kHz en el rango [-15 dB, 0 dB]; no puede realzar agudos ni modificar la banda media o grave.
- Sin datos de sesgos, alucinacion ni evaluacion de calidad objetiva: no se han publicado benchmarks ni analisis de sesgo en la informacion disponible.
- Idiomas: los metadatos no declaran idiomas soportados; los demos muestran EN, JA, RU, DE y bilingues EN/DE, pero no se garantiza cobertura mas alla de esos casos.
- Documentacion incompleta: faltan datos de arquitectura interna, numero de parametros, cuantizaciones disponibles y requisitos de VRAM pico.
- Popularidad muy baja: 74 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luni/ACE-Music-V1-Flash-Studio
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Codigo fuente y CLI/UI de estudio local: https://github.com/LumiWasTaken/ACE-Music-V1-Flash
- Demo interactiva en el navegador: https://huggingface.co/spaces/Luni/ACE-Music-Studio
- Sitio del modelo base: https://acemusic.ai
