# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen

Bilge-9B-Talimat-GGUF es la distribucion en formato GGUF del modelo Bilge-9B-Talimat, un modelo de chat e instrucciones orientado al turco desarrollado por DenizDius sobre la base BILGEM-AI/Bilge-9B-base (familia Qwen3). El modelo resuelve la necesidad de un asistente conversacional de calidad en turco que, al mismo tiempo, mantenga un buen rendimiento en ingles y soporte tool calling, algo poco habitual en modelos abiertos de este tamano para ese idioma.

El repositorio publica cuantizaciones GGUF generadas con una matriz de importancia (imatrix) especifica para turco, con cada nivel de cuantizacion medido frente a BF16. Incluye variantes `compat` para Ollama, LM Studio, Jan y KoboldCpp, que usan un pre-tokenizador `llama-bpe` adaptado para preservar los sufijos turcos (por ejemplo, `Ankara'da`), y variantes normales para versiones recientes de llama.cpp, Ollama y LM Studio que ya leen el pre-tokenizador nativo `bilge`.

Con 9.031.693.312 parametros, ventana de contexto recomendada de 8.192 tokens y licencia comunitaria `bilge-community-1.0`, el modelo esta pensado para despliegue local en GPU de consumo (desde 6 GB de VRAM con IQ4_XS hasta 16 GB o mas con Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio y modelo base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (contexto recomendado; anadir ~1,2 GB de VRAM) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (variantes normales y `compat`) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia `other`, archivo LICENSE en el repo) |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |
| Tamano del repositorio | 318,9 GB |
| Plantilla de chat | ChatML con extensiones para tool calling y etiquetas think |
| Libreria | gguf (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo deriva de BILGEM-AI/Bilge-9B-base, un modelo de 9.031 millones de parametros de arquitectura transformer de la familia Qwen3, y ha sido ajustado mediante instrucciones (SFT) para convertirse en Bilge-9B-Talimat. La model card no detalla el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

El ajuste de instrucciones emplea una mezcla de datasets turcos e ingleses: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, barandinho/turkish-reasoning-distilled-sft e ituperceptron/turkish-math-186k para el lado turco, y allenai/tulu-3-sft-mixture y HuggingFaceTB/smoltalk2 para el lado ingles. La cuantizacion se realiza con una imatrix en turco y cada nivel se evalua frente al modelo en BF16, con desviaciones medias de entre -0,9 y +0,1 puntos segun la cuantizacion.

Dos innovaciones practicas destacan en la distribucion: la variante `compat` con un pre-tokenizador `llama-bpe` modificado que conserva los sufijos turcos (solo el 0,022 % de tokens difiere de la segmentacion oficial en 357.000 caracteres de Wikipedia turca, frente al 0,88 % de `llama-bpe` estandar y el 4,5 % de `qwen2`/`qwen35`), y una plantilla de chat que anade una nota breve de identidad y uso de herramientas al final del mensaje de sistema cuando la aplicacion envia una lista de herramientas, evitando que el modelo confunda su identidad en entornos agente como LM Studio Bionic.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con soporte de modo de razonamiento mediante etiquetas think.
- Razonamiento matematico reforzado por el dataset ituperceptron/turkish-math-186k y por datos de razonamiento destilado.
- Tool calling / function calling mediante plantilla ChatML extendida; la model card reporta 12/12 llamadas correctas en su prueba con lista de herramientas.
- Uso en agentes y razonamiento multi-paso, con preservacion de identidad cuando la aplicacion inyecta instrucciones de agente.
- Capacidades multilingues limitadas a turco e ingles.
- Salida de codigo y LaTeX, con advertencia de que un repeat penalty de 1,1 degrada numeros, simbolos LaTeX y palabras.
- Integracion directa con Ollama, LM Studio, Jan, KoboldCpp y llama.cpp mediante archivos GGUF listos para usar.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con 8.192 tokens de contexto, suficiente para historiales de soporte y consultas sobre pedidos o facturas, con la ventaja de una tokenizacion que respeta los sufijos turcos.
- Asistentes de escritorio locales para usuarios turcos: despliegue en Ollama o LM Studio con Q4_K_M (5,53 GB) en GPU de 8 GB, ofreciendo un chatbot privado sin conexion.
- Automatizacion de agentes con herramientas: el soporte de tool calling y la nota de identidad en la plantilla permiten integrar el modelo en flujos agente (busqueda, calculadora, APIs internas) en aplicaciones como LM Studio Bionic.
- Generacion y revision de codigo en entornos turcos: con 9.000 millones de parametros y datos SFT de tulu-3 y smoltalk2, el modelo puede asistir en tareas de programacion y explicar codigo en turco.
- Tutoria matematica en turco: el entrenamiento con 186.000 ejemplos de matematicas turcas lo hace adecuado para resolver y explicar ejercicios escolares o universitarios.
- Procesamiento de documentacion turca: resumen, extraccion de datos y reescritura de textos administrativos o legales con contexto de 8.000 tokens.
- Evaluacion y prototipado de investigacion en PLN turco: el repositorio publica metricas de degradacion por cuantizacion frente a BF16, lo que facilita estudios de compromiso precision/memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa publicada es la degradacion media de cada cuantizacion frente a BF16:

| Cuantizacion | Tamano (GB) | Diferencia media vs BF16 (puntos) |
|---|---:|---:|
| IQ4_XS | 5,00 | 0,0 ± 0,4 |
| Q4_K_S | 5,27 | -0,9 ± 0,4 |
| Q4_K_M | 5,53 | -0,4 ± 0,3 |
| Q5_K_S | 6,29 | +0,1 ± 0,3 |
| Q5_K_M | 6,44 | -0,4 ± 0,3 |
| Q6_K | 7,42 | -0,3 ± 0,3 |
| Q8_0 | 9,60 | +0,1 ± 0,2 |

## Requisitos de hardware

- VRAM para inferencia: de 5,00 GB (IQ4_XS) a 9,60 GB (Q8_0); anadir aproximadamente 1,2 GB para el contexto de 8.192 tokens.
- GPU recomendadas segun la model card: 6 GB para IQ4_XS; 8 GB para Q4_K_M o Q4_K_S; 12 GB para Q5_K_M (recomendada) o Q5_K_S; 16 GB para Q6_K; 16 GB o mas para Q8_0.
- Cabe en GPU de consumo: si, desde tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 4070) hasta 16 GB (RTX 4080, RTX 4090) para las cuantizaciones mayores.
- Opciones de despliegue: Ollama (`ollama run hf.co/DenizDius/Bilge-9B-Talimat-GGUF:Bilge-9B-Talimat-compat-Q4_K_M.gguf`), LM Studio (Hub `seafortune/bilge-9b-talimat`), llama.cpp b13209 o superior (`llama-server -hf DenizDius/Bilge-9B-Talimat-GGUF:Q5_K_M -c 8192 -ngl 99 --jinja`), Jan y KoboldCpp.
- Parametros de generacion recomendados: temperature 0,6, repeat penalty 1,0, top-p 0,9, top-k 40, min-p 0,05, maximo 4.096 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03 B | 8.192 | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | 9,03 B | no disponible | no disponible | no disponible | safetensors (modelo base) |
| DenizDius/Bilge-9B-Talimat | 9,03 B | no disponible | tr, en | bilge-community-1.0 | safetensors (modelo fuente de la cuantizacion) |
| Otros modelos Qwen3 de ~8-9 B | ~8-9 B | no disponible | multilingue | no disponible | safetensors, GGUF |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo de 9 B en tareas abiertas, conviene verificar afirmaciones factuales.
- Limitaciones de idioma: solo turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: `bilge-community-1.0` es una licencia `other`; deben revisarse las condiciones del archivo LICENSE antes de uso comercial.
- Repeat penalty: con valor 1,1 el modelo repite numeros, simbolos LaTeX y palabras (por ejemplo, "elmas" en lugar de "elma") y degrada las respuestas con etiquetas think; usar 1,0.
- Compatibilidad de tokenizador: las aplicaciones con llama.cpp antiguo (Ollama, LM Studio, Jan, KoboldCpp) rechazan el pre-tokenizador `bilge`; es obligatorio usar los archivos `compat` en esos casos.
- Correccion de BOS: los GGUF anteriores al 18 de diciembre de 2026 tienen `add_bos_token=true`, lo que provoca doble token BOS en Ollama y rompe las respuestas con etiquetas think; hay que volver a descargar los archivos actualizados.
- Entornos agente: LM Studio Bionic inyecta una instruccion de agente en ingles no desactivable; para chat normal se recomienda LM Studio clasico u Ollama.
- Contexto efectivo: la ventana recomendada es de 8.192 tokens; no se documenta soporte para contextos mayores.
- Tamano del repositorio: 318,9 GB en total, lo que exige descargar solo el archivo de cuantizacion deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo fuente en safetensors: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Pagina en LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Descarga de LM Studio: https://lmstudio.ai/download
- Repositorio GitHub del proyecto: https://github.com/Denizdius/bilge-9b-talimat
- Banner del modelo: https://raw.githubusercontent.com/Denizdius/bilge-9b-talimat/main/assets/banner.png
