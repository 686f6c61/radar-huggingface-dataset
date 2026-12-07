# enzinol/Qwen4-35B-A3B-qwen4exp-GGUF

## Resumen

Qwen4-35B-A3B-qwen4exp-GGUF es una conversión a formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario enzinol. Se trata de una cuantización orientada a un motor de inferencia específico: el motor Qwen4 escrito en Rust puro del proyecto plank. No es una conversión al layout estándar de llama.cpp, por lo que otros runtimes habituales no podrán cargarla. El modelo base es un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales; el repositorio safetensors reporta 56.376.690.560 parámetros totales.

La relevancia de esta ficha es doble. Por un lado, documenta una de las primeras conversiones GGUF de la familia Qwen4 en un layout propietario, lo que la hace útil solo dentro del ecosistema plank. Por otro, el repositorio incluye dos ficheros cuantizados con hashes SHA-256 verificables: Q4_K (63.017.779.200 bytes) y Q8_0 (79.526.559.744 bytes), lo que permite reproducibilidad en la descarga.

El modelo hereda la licencia Apache 2.0 del modelo base. La información pública disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base no se ha incluido en la model card de esta conversión, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3.000 millones activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K y Q8_0 (layout qwen4exp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en layout qwen4exp (no compatible con llama.cpp mainline) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, segun se deduce del sufijo A3B del nombre y de la nomenclatura de la familia Qwen. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo base en la información disponible.

La conversión en sí introduce un detalle técnico relevante: el layout de tensores `qwen4exp` está diseñado para el motor Qwen4 del proyecto plank, escrito en Rust puro. Según la model card, la tabla de embeddings de n-gramas con hash permanece mapeada en memoria desde disco (memory-mapped), de modo que la memoria residente durante la inferencia es muy inferior al tamaño del fichero. Esa es la razón por la que un fichero Q8_0 de casi 80 GB puede ejecutarse en equipos con menos RAM/VRAM que el tamaño nominal del archivo.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica uso previsto para diálogo multi-turno.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas de forma específica en esta conversión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de endpoints de Hugging Face, si bien el layout propietario limita su uso a plank.

## Casos de uso

- Inferencia local con el motor plank: el caso de uso principal y prácticamente exclusivo. El usuario descarga los ficheros mediante plank, que verifica el SHA-256 y elige el motor `qwen4fast` (Q4_K) o `qwen4` (Q8_0) en su menú.
- Despliegue en equipos con memoria limitada: gracias al memory-mapping de la tabla de embeddings, el modelo puede ejecutarse en máquinas cuya RAM/VRAM sea inferior al tamaño del fichero, lo que facilita su uso en estaciones de trabajo sin GPU de gran capacidad.
- Evaluación de la familia Qwen4 en Rust: útil para desarrolladores que quieran probar el modelo base dentro de un stack Rust sin depender de llama.cpp ni de Python.
- Reproducibilidad de experimentos: los hashes SHA-256 publicados permiten verificar la integridad de los pesos en pipelines de CI o en entornos de investigación.
- Prototipado de asistentes conversacionales: el tag `conversational` y el formato GGUF lo hacen adecuado para pruebas de diálogo multi-turno en local.
- Comparación de cuantizaciones Q4_K frente a Q8_0: disponer de ambas versiones permite medir el impacto de la cuantización en calidad y velocidad dentro del mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K ocupa 63,0 GB y el Q8_0 79,5 GB en disco; sin embargo, la memoria residente es muy inferior gracias al memory-mapping de la tabla de embeddings, según la model card. No se especifica una cifra concreta de memoria residente.
- GPU recomendadas: no disponible. El motor plank es una implementación en Rust puro y la model card no detalla requisitos de GPU.
- ¿Cabe en GPU de consumo? No disponible con los datos aportados; el tamaño de los ficheros supera la VRAM de cualquier GPU de consumo actual en su totalidad, aunque el memory-mapping podría permitir ejecución parcial en CPU.
- Opciones de despliegue: exclusivamente el motor Qwen4 de plank (`qwen4fast` para Q4_K, `qwen4` para Q8_0). No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-qwen4exp-GGUF (esta ficha) | 56,4 B totales | no disponible | Apache 2.0 | GGUF qwen4exp | plank (Rust) |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales | no disponible | Apache 2.0 | safetensors | transformers, vLLM, etc. |
| Conversiones GGUF mainline de Qwen4 | no disponible | no disponible | Apache 2.0 | GGUF llama.cpp | llama.cpp, Ollama |

La comparativa se limita al modelo base y a hipotéticas conversiones mainline, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de runtime: el layout `qwen4exp` no es el de llama.cpp mainline; otros runtimes no cargarán estos ficheros. El uso queda restringido a plank.
- Trazabilidad limitada: el repositorio tiene 0 descargas y 0 likes, y el autor no documenta el proceso de conversión ni la procedencia exacta de los pesos más allá del modelo base.
- Idiomas no documentados: no se puede garantizar cobertura multilingüe sin consultar la model card del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo genérico de los modelos generativos.
- Sesgos: no documentados.
- Licencia: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, ya que la conversión hereda su licencia.
- Memoria: aunque el memory-mapping reduce la memoria residente, el rendimiento dependerá del almacenamiento (disco) y de la caché del sistema; no se han publicado cifras de latencia.
- Fecha de creación: el repositorio data de diciembre de 2026, lo que puede implicar que el ecosistema de herramientas en torno a Qwen4 y plank aún esté madurando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enzinol/Qwen4-35B-A3B-qwen4exp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto plank: https://github.com/aovestdipaperino/plank
