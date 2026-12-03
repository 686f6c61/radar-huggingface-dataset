# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G MTP es una cuantizacion GGUF en formato IQ3_S de un modelo de lenguaje de aproximadamente 26.100 millones de parametros derivado de la familia Qwen3.8. Lo publica el usuario AlGe como derivado del modelo base de UkisAI, y su rasgo diferencial no es el entrenamiento sino la ingenieria de inferencia: incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa y una politica de vocabulario denominada P1G, que poda y reorganiza el vocabulario para reducir el coste de tokens poco frecuentes.

La build esta pensada para cargas de trabajo de coding agentico y knowledge work, con un vocabulario de 130.020 tokens que incluye glifos griegos, dibujo de cajas, simbolos de estado, unidades y moneda, evitando fallbacks de 2 a 4 bytes en esos caracteres. El archivo pesa 11,579 GB y contiene 866 tensores, de los cuales 864 no pertenecen al vocabulario y son byte-identicos a la fuente IQ3_S.

Es relevante porque demuestra un patron practico de despliegue local: cuantizacion agresiva a 3 bits, poda de vocabulario orientada a dominios concretos y decodificacion especulativa con cabeza MTP embebida, todo en un unico archivo GGUF compatible con Ollama, llama.cpp y Unsloth Studio. La licencia es Swift Open License v1.0, con la base Qwen bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 26.109.305.856 (26,1 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens configurados por defecto en Ollama (`num_ctx 16384`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_S (este archivo); el repo base ofrece otras variantes no detalladas |
| Idiomas soportados | Ingles (declarado); capacidades multilingues del base no verificadas |
| Licencia | Swift Open License v1.0 (modelo); Apache 2.0 (base Qwen) |
| Formato de pesos | GGUF (un unico archivo, 11.578.975.968 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de unos 26.100 millones de parametros, heredado de la linea Qwen3.8, sobre el que se han aplicado dos modificaciones principales. La primera es la politica de vocabulario P1G, que parte de P1M y anade glifos griegos, caracteres de dibujo de cajas, simbolos de estado, unidades y simbolos de moneda, con un coste de 748 tokens adicionales (unos 3,4 MB) y evitando codificaciones de fallback de 2 a 4 bytes para esos caracteres. La segunda es la cabeza MTP stock de UkisAI, compuesta por 15 tensores `blk.64.nextn.*`, que habilita decodificacion especulativa con hasta 4 tokens de borrador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card tampoco documenta innovaciones de atencion mas alla de la cabeza MTP. La verificacion tecnica indica que los 864 tensores no pertenecientes al vocabulario son byte-identicos a la fuente IQ3_S y que se preserva `qwen35.nextn_predict_layers`, lo que confirma que la cuantizacion no altera los pesos del modelo mas alla del vocabulario y la cabeza especulativa.

## Capacidades

- Generacion de texto conversacional y de conocimiento general, con pipeline declarado `text-generation`.
- Coding agentico: la model card lo posiciona explicitamente para tareas de agente y trabajo de conocimiento.
- Salida estructurada con dibujo de cajas y arboles, util para representar jerarquias y diagramas en texto.
- Manejo nativo de identificadores en griego, simbolos de estado, unidades y moneda sin fallbacks de bytes.
- Decodificacion especulativa integrada mediante cabeza MTP, con `draft_num_predict 4` por defecto.
- Compatibilidad con tool calling y function calling: no documentada en la informacion disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues: solo se declara ingles; el resto no esta verificado.

## Casos de uso

- Coding agentico en local: el modelo puede ejecutar bucles de razonamiento y edicion de codigo en un unico archivo GGUF de 11,6 GB, adecuado para estaciones de trabajo con una sola GPU de 16-24 GB.
- Generacion de documentacion tecnica con diagramas: la politica P1G incluye dibujo de cajas y arboles, de modo que el modelo puede producir arboles de directorios, diagramas ASCII y tablas de estado sin caracteres corruptos.
- Asistentes de terminal y CLI: los simbolos de estado y los glifos de progreso se renderizan de forma nativa, lo que mejora la legibilidad de salidas de agentes en herramientas de linea de comandos.
- Trabajo con identificadores cientificos y matematicos: el soporte de letras griegas permite nombrar variables, constantes y unidades sin escapes ni secuencias de bytes.
- Procesamiento de informes financieros: el vocabulario incluye simbolos de moneda, lo que reduce la fragmentacion de cifras y facilita la extraccion de importes.
- Despliegue en Ollama para prototipado: el repositorio incluye un archivo `params` con `num_ctx 16384` y `draft_num_predict 4`, lo que permite arrancar el modelo con decodificacion especulativa sin configuracion manual.
- Evaluacion de tecnicas de poda de vocabulario: util como banco de pruebas para medir el impacto de P1G frente a P1M en latencia y calidad de salida.

## Benchmarks y rendimiento

La model card solo reporta una medida de throughput en GPU para la comparacion de cabezas: 80,8 tok/s con la cabeza MTP stock frente a 82,4 tok/s con la cabeza reentrenada, sobre el prompt de agente. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Cabeza MTP stock | Cabeza MTP1 reentrenada |
|---|---|---|
| Throughput en prompt de agente (tok/s) | 80,8 | 82,4 |
| Comportamiento con borradores greedy | Empate | Empate |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ3_S ocupa 11,579 GB, por lo que se necesita al menos 12 GB de VRAM para cargarlo completo en GPU, mas overhead de contexto y cache KV; con 16.384 tokens de contexto conviene reservar 14-16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) y A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas; en 12 GB puede requerir offload parcial a CPU o reducir el contexto.
- Opciones de despliegue: Ollama (`ollama run hf.co/AlGe/...`), llama.cpp con `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`, y Unsloth Studio, que activa MTP y decodificacion especulativa por defecto al detectar la cabeza.
- Latencia y throughput: 80,8 tok/s medidos en GPU con la cabeza stock en el prompt de agente; no se documentan latencias de primer token ni throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G MTP | 26,1 mil millones | 16.384 configurado | GGUF IQ3_S | Swift Open License v1.0 | Cabeza MTP stock, vocabulario P1G |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G-MTP1 | 26,1 mil millones | 16.384 configurado | GGUF IQ3_S | Swift Open License v1.0 | Cabeza MTP reentrenada, 82,4 tok/s |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M | 26,1 mil millones | 16.384 configurado | GGUF IQ3_S | Swift Open License v1.0 | Vocabulario P1M sin glifos griegos ni simbolos de moneda |
| Modelos Qwen3.8 de 27B en precision completa | ~26-27 mil millones | No disponible | Safetensors | Apache 2.0 | Referencia de calidad sin cuantizar; datos no disponibles |

No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_S a 3 bits puede degradar la calidad en tareas de razonamiento complejo frente a cuantizaciones de 4 o 5 bits; no se han publicado evaluaciones de calidad para esta build.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La ventana de contexto practica queda fijada en 16.384 tokens por el archivo `params` de Ollama; superarla requiere ajuste manual y mas VRAM.
- La cabeza MTP stock empata con la reentrenada en borradores greedy pero es mas lenta con muestreo probabilistico; conviene probar ambas configuraciones.
- No es un lanzamiento oficial de UkisAI; la build la mantiene un tercero (AlGe), lo que implica menor garantia de soporte y actualizaciones.
- La licencia Swift Open License v1.0 no es una licencia estandar; es necesario revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo de este tamano sin evaluacion publicada.
- El rendimiento de decodificacion especulativa depende de la compatibilidad del runtime; `draft_num_predict 0` desactiva la especulacion y reduce el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio de variantes completo: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Variante con cabeza reentrenada: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
