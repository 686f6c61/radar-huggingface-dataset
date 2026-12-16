# Denovarix/Meera-DNX-1-Medium

## Resumen

Meera-DNX-1-Medium (tambien referido como Radha DNX-1 Medium) es un modelo de lenguaje de tipo transformer derivado de openai/gpt-oss-20b, publicado por Denovarix bajo licencia Apache 2.0. No introduce pesos nuevos: segun la model card, reutiliza los mismos pesos que el modelo base archivo por archivo y solo modifica la plantilla de chat (`chat_template.jinja`), donde coloca la raiz de instrucciones del desarrollador en primer lugar, cambia la linea de identidad a "Radha" y fija el nivel de razonamiento en alto por defecto.

El modelo se distribuye en formato safetensors con cuantizacion de 8 bits en mxfp4, con un tamano de repositorio de 13,8 GB, y declara soporte para ingles, hindi y bengali. Su relevancia es limitada: se trata de una personalizacion de plantilla sobre un modelo base ya disponible, con 5 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente. Es util para quien quiera una variante del gpt-oss-20b con identidad y comportamiento de razonamiento preconfigurados sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openai/gpt-oss-20b; detalles especificos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 |
| Idiomas soportados | Ingles (en), hindi (hi), bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); existe variante GGUF en Denovarix/Radha-DNX-1-Medium-GGUF |

## Arquitectura y entrenamiento

La model card indica que los pesos son identicos a los de openai/gpt-oss-20b, archivo por archivo. Por tanto, la arquitectura, el proceso de entrenamiento, la composicion del dataset y las tecnicas de alineacion (RLHF, DPO u otras) corresponden al modelo base y no se detallan en la informacion proporcionada. No hay datos disponibles sobre numero de tokens de entrenamiento, innovaciones tecnicas especificas ni metodos de decodificacion.

La unica modificacion documentada es la plantilla de chat: el modelo se presenta como "Radha", la raiz de las instrucciones del desarrollador se coloca primero y el razonamiento se establece en nivel alto por defecto. No se menciona ningun ajuste fino adicional.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y bengali.
- Razonamiento en modo alto por defecto, segun la configuracion de la plantilla de chat.
- Hereda las capacidades del modelo base openai/gpt-oss-20b (no detalladas en la informacion disponible).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Chat conversacional multilingue en ingles, hindi y bengali: el modelo declara soporte para estos tres idiomas y una plantilla de chat preconfigurada, adecuada para asistentes conversacionales en esos mercados linguisticos.
- Prototipado rapido de asistentes con razonamiento activado por defecto: al fijar el nivel de razonamiento en alto, sirve para experimentar con respuestas mas elaboradas sin configurar manualmente la plantilla.
- Evaluacion comparativa frente a openai/gpt-oss-20b: al compartir pesos, permite aislar el efecto de la plantilla de chat en el comportamiento del modelo.
- Despliegue en entornos con requisitos de cuantizacion 8-bit/mxfp4: la distribucion cuantizada facilita la inferencia en hardware con memoria limitada.
- Integracion via transformers: la libreria declarada es transformers, lo que permite cargarlo en pipelines estandar de Python.
- Uso con llama.cpp u Ollama mediante la variante GGUF publicada en Denovarix/Radha-DNX-1-Medium-GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 13,8 GB en safetensors con cuantizacion 8-bit/mxfp4, lo que da una referencia del orden de magnitud de memoria necesaria, pero el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante la variante GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Meera-DNX-1-Medium | No disponible | No disponible | Apache 2.0 | Hugging Face (5 descargas) |
| openai/gpt-oss-20b | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Radha-DNX-1-Medium-GGUF | No disponible | No disponible | No disponible en la informacion | Hugging Face (variante GGUF) |

La comparativa se limita al modelo base y a su variante GGUF, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Al reutilizar los pesos de openai/gpt-oss-20b, hereda los sesgos, riesgos de alucinacion y limitaciones del modelo base, que no se detallan en la informacion disponible.
- Solo se declaran tres idiomas (en, hi, bn); el rendimiento en castellano no esta documentado.
- La identidad "Radha" y el razonamiento en nivel alto por defecto pueden alterar el comportamiento respecto al modelo base y no han sido evaluados con benchmarks publicados.
- El recuento de parametros no esta verificado, por lo que las estimaciones de VRAM deben tratarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openai/gpt-oss-20b.
- El modelo tiene un uso muy bajo (5 descargas, 0 likes), lo que reduce la evidencia de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Denovarix/Meera-DNX-1-Medium
- Variante GGUF: https://huggingface.co/Denovarix/Radha-DNX-1-Medium-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Codigo: https://github.com/Denovarix/radha
