# jucee/Amazon-Ergo-DSpark

## Resumen

Amazon Ergo DSpark es un modelo borrador (*drafter*) para decodificación especulativa sin pérdida, diseñado para acelerar la inferencia del modelo objetivo Amazon-FMR/Ergo. Lo desarrolla Amazon (bajo la organización Amazon-FMR) y esta versión concreta es una conversión a GGUF Q8_0 publicada por el usuario jucee para su uso dentro de Jucee, una aplicación de escritorio para macOS que ejecuta modelos grandes en Apple Silicon. El modelo resuelve un problema muy concreto: aumentar el throughput de generación del modelo objetivo proponiendo tokens candidatos que el modelo grande verifica, sin alterar la distribución de salida.

Técnicamente es un drafter de 5 capas con ventana deslizante de 32K, tamaño de bloque 8 y rango de Markov 256. Cuenta con 3.238.110.721 parámetros totales y se distribuye como un único fichero GGUF de 3,32 GiB (3.566.643.808 bytes). No es un modelo de propósito general: no se usa de forma autónoma, sino emparejado con Amazon-FMR/Ergo como verificador.

Su relevancia es práctica: permite acelerar la inferencia de un modelo mayor en hardware de consumo (Macs con Apple Silicon y Metal) sin sacrificar la fidelidad de las salidas, ya que el modelo objetivo valida cada token propuesto. La licencia es la Amazon Ergo Open-Weights License con su política de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (drafter de decodificacion especulativa), 5 capas, ventana deslizante 32K, block size 8, Markov rank 256 |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (ventana deslizante del drafter) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (incluye Exhibit A, politica de uso aceptable) |
| Formato de pesos | GGUF (`Ergo-DSpark-Q8.gguf`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa, no un transformer autoregresivo convencional de propósito general. La model card describe una estructura de 5 capas con ventana de atención deslizante de 32K, tamaño de bloque 8 y rango de Markov 256. El drafter propone secuencias de tokens candidatos que el modelo objetivo (Amazon-FMR/Ergo) verifica; la model card insiste en que la decodificación es sin pérdida porque el modelo objetivo valida cada token, de modo que la distribución final de salida coincide con la del verificador.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica el proceso de alineación del modelo base. La conversión a GGUF Q8_0 se realizó con la herramienta `dspark_convert.py --q8` del repositorio de Jucee, a partir de los pesos originales en Amazon-FMR/Ergo-dspark. La innovación técnica principal es precisamente el uso de decodificación especulativa con verificación del modelo objetivo para acelerar la generación manteniendo exactitud.

## Capacidades

- Aceleración de inferencia: propone tokens candidatos para que Amazon-FMR/Ergo los verifique, reduciendo el coste por token generado.
- Decodificación especulativa sin pérdida: la salida final es la del modelo objetivo, que valida cada token propuesto.
- Integración con Apple Silicon y Metal a través de la app Jucee.
- Ejecución en una sola máquina Mac o distribuida en varias Macs mediante Jucee.
- No es un modelo autónomo: no genera respuestas por sí mismo sin el modelo objetivo verificador.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible (no se documenta en la información proporcionada).

## Casos de uso

- Aceleración de inferencia local en Mac: emparejar este drafter con Amazon-FMR/Ergo en Jucee para reducir la latencia de generación en Apple Silicon sin cambiar las salidas del modelo objetivo.
- Despliegue en estaciones de trabajo macOS: usar la app Jucee para ejecutar el par drafter+verificador en un Mac con macOS 15 o superior, sin instalar toolchains de Python ni CLI adicionales.
- Inferencia distribuida en varias Macs: aprovechar la capacidad de Jucee de repartir el modelo entre varios equipos para servir cargas de generación de texto en un entorno de oficina o laboratorio.
- Evaluación de decodificación especulativa: usar este drafter como referencia para medir la ganancia de throughput frente a la generación sin drafter con el mismo modelo objetivo.
- Prototipado de asistentes conversacionales en local: montar un asistente sobre el par Ergo+DSpark en hardware de consumo, manteniendo la calidad del verificador.
- Reproducción de pipelines de conversión GGUF: servir como ejemplo práctico del flujo `dspark_convert.py --q8` para convertir drafters DSpark a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada para el drafter: aproximadamente 3,3 GiB en Q8_0 (tamaño del fichero GGUF), adicionales a la memoria que requiera el modelo objetivo Amazon-FMR/Ergo.
- GPU recomendadas: Apple Silicon con Metal (requisito de la app Jucee); no se documentan GPU NVIDIA o AMD para esta conversión concreta.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y memoria unificada suficiente para alojar también el modelo objetivo.
- Opciones de despliegue: app Jucee (instalación vía `install.sh` o DMG) y script `download_model.sh ergo-dspark` desde el checkout del código fuente; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Amazon Ergo DSpark (este) | 3.238.110.721 | 32K (ventana deslizante) | GGUF Q8_0 | amazon-ergo-open-weights-license | Drafter para Amazon-FMR/Ergo |
| Amazon-FMR/Ergo-dspark (original) | no disponible | no disponible | safetensors (presumible) | amazon-ergo-open-weights-license | Drafter para Amazon-FMR/Ergo |
| Amazon-FMR/Ergo (objetivo) | no disponible | no disponible | no disponible | amazon-ergo-open-weights-license | Modelo verificador |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Amazon-FMR/Ergo para funcionar; por sí solo no produce respuestas utilizables.
- Solo se publica una cuantización Q8_0; no hay variantes Q4, Q5 u otras en este repositorio.
- La licencia Amazon Ergo Open-Weights License incluye una política de uso aceptable (Exhibit A); es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial o redistribución.
- La información sobre idiomas soportados no está disponible.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad en la model card.
- El despliegue está orientado a macOS 15 o superior en Apple Silicon mediante Jucee; no se documenta soporte para otros entornos.
- El rendimiento real depende del modelo objetivo y del hardware; no hay cifras publicadas de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Amazon-Ergo-DSpark
- Modelo base (drafter original): https://huggingface.co/Amazon-FMR/Ergo-dspark
- Modelo objetivo: https://huggingface.co/Amazon-FMR/Ergo
- Versión GGUF de Amazon Ergo en Jucee: https://huggingface.co/jucee/Amazon-Ergo-GGUF
- Web de Jucee: https://jucee.ai
- Instalador de Jucee: https://jucee.ai/install.sh
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Script de conversión: https://github.com/bitnautlabs/jucee/blob/main/recipes/ergo-dspark/ergo-dspark-q8.sh
