# baicai1145/g2pS

## Resumen

g2pS es un sistema de desambiguación de polifónicos (polyphone disambiguation) para mandarín, desarrollado por el usuario baicai1145, que convierte grafemas en fonemas (G2P) con soporte conjunto de chino moderno y chino clásico. Su rasgo diferencial es que la inferencia se ejecuta en NumPy puro sobre CPU, sin dependencias de PyTorch, ONNX Runtime ni Transformers, lo que permite desplegarlo en entornos con recursos mínimos.

El repositorio publica dos modelos: g2pS-1M (1,01 M de parámetros desplegables, binario fp16 de 2,07 MB) y g2pS-Pro (3,69 M de parámetros, 7,37 MB), ambos con una arquitectura de mezcla de expertos a nivel de token denominada Register-MoE. También incluye codificadores fonéticos preentrenados, código completo de entrenamiento, destilación, evaluación y exportación, y un léxico binario compacto de 2,0 MB.

Es relevante porque cubre un vocabulario abierto (MCP-Unseen) con un 80,04 % de precisión en g2pS-1M, donde la referencia g2pW obtiene un 0,00 %, y mantiene una precisión del 91,57 % en chino clásico con un modelo de poco más de un millón de parámetros. La licencia Apache-2.0 facilita su integración en pipelines de TTS y procesamiento fonológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con mezcla de expertos a nivel de token (Register-MoE); detalles de capas y atención no disponibles |
| Parametros totales | 1,01 M (g2pS-1M) y 3,69 M (g2pS-Pro) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en fp16 en formato binario plano (.bin); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Chino mandarín (moderno y clásico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario fp16 plano (.bin) para inferencia en NumPy; checkpoints PyTorch (best_ema.pt, encoder .pt) para ajuste fino |

## Arquitectura y entrenamiento

g2pS emplea una arquitectura con mezcla de expertos a nivel de token (Token-Level Register-MoE) que distingue registros lingüísticos, lo que le permite tratar de forma diferenciada el chino moderno y el chino clásico dentro del mismo modelo. El repositorio incluye el código de preentrenamiento, destilación y exportación en `training/v3/`, así como un codificador fonético preentrenado (`encoder_step15000.pt` para g2pS-1M y `encoder_init.pt` para g2pS-Pro) pensado para ajuste fino en dominios personalizados. El proceso de destilación hace referencia a un fichero `kd.pkl` y a un léxico `repro_g2po.pkl`.

La evaluación se realizó bajo controles estrictos de cero fugas (zero-leakage) sobre tres conjuntos: CPP Test (10.254 posiciones de chino moderno), MCP-Unseen (pares no vistos en vocabulario abierto) y Guwen (17.513 posiciones de 12.700 textos de chino clásico). Los binarios exportados en NumPy puro alcanzan una paridad del 100,0 % con las predicciones de PyTorch (diferencia absoluta máxima <= 0,004). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Conversión grafema-fonema (G2P) para mandarín con desambiguación de polifónicos (por ejemplo, 银行行长 o 朝辞白帝彩云间).
- Cobertura conjunta de chino moderno y chino clásico en un único modelo.
- Vocabulario abierto: generaliza a pares no vistos durante el entrenamiento (MCP-Unseen).
- Descomposición fonológica en inicial, final y tono mediante el módulo `phonology.py`.
- Coincidencia contra un léxico binario compacto de 2,0 MB (`lexicon_compact.npz`).
- Inferencia en CPU con NumPy puro como única dependencia en tiempo de ejecución.
- Ajuste fino y adaptación de dominio mediante checkpoints PyTorch y codificadores preentrenados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Síntesis de voz (TTS) en producción: el modelo proporciona la transcripción fonética con tonos que necesita el front-end de un sistema TTS; su inferencia en NumPy puro permite incrustarlo en servidores CPU sin GPU.
- Lectura de textos clásicos: con un 92,26 % de precisión en chino clásico (g2pS-Pro), es adecuado para generar pronunciaciones de poesía y prosa clásica en aplicaciones educativas o de audiolibros.
- Diccionarios y asistentes de aprendizaje de chino: la descomposición en inicial, final y tono facilita mostrar la pronunciación correcta de caracteres polifónicos en herramientas de estudio.
- Procesamiento de nombres propios y términos fuera de vocabulario: el rendimiento en MCP-Unseen (80,04 % en g2pS-1M) lo hace útil para lectura automática de entidades no presentes en léxicos cerrados.
- Adaptación a dominios especializados: los codificadores preentrenados y los checkpoints `best_ema.pt` permiten ajuste fino en terminología médica, dialectos o corpus literarios propios.
- Despliegue en dispositivos con recursos limitados: con 2,07 MB en fp16 para g2pS-1M, cabe en entornos embebidos o contenedores mínimos donde no es viable instalar PyTorch.
- Normalización fonética en pipelines de datos: puede procesar grandes corpus de texto chino en CPU para anotar pronunciaciones antes de entrenar otros modelos.

## Benchmarks y rendimiento

| Modelo | Parametros | Binario FP16 | CPP Test (%) | Pair Macro (%) | MCP-Unseen (%) | Chino clasico (%) | Runtime |
|---|---:|---:|---:|---:|---:|---:|---|
| g2pS-1M | 1,01 M | 2,07 MB | 98,23 | 94,84 | 80,04 | 91,57 | NumPy puro |
| g2pS-Pro | 3,69 M | 7,37 MB | 98,08 | 94,72 | 77,16 | 92,26 | NumPy puro |
| g2pW (referencia oficial) | 107,6 M | 610,2 MB | 99,08 | no disponible | 0,00 | 89,25 | PyTorch |
| g2pM (referencia) | 0,48 M | 1,99 MB | 97,31 | no disponible | 0,00 | 84,06 | NumPy |

La paridad entre la implementación NumPy puro y PyTorch es del 100,0 % (diferencia absoluta máxima <= 0,004). Las métricas corresponden a CPP Test (10.254 posiciones), MCP-Unseen y Guwen (17.513 posiciones de 12.700 textos).

## Requisitos de hardware

- Inferencia en CPU con NumPy puro; no requiere GPU ni aceleradores.
- Huella de pesos: 2,07 MB (g2pS-1M) y 7,37 MB (g2pS-Pro) en fp16, más un léxico de 2,0 MB.
- La VRAM necesaria es prácticamente nula al ejecutarse en CPU; no se han publicado cifras de memoria RAM.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla; el despliegue previsto es en CPU.
- Opciones de despliegue: paquete `g2ps` con NumPy como única dependencia; para ajuste fino se requiere PyTorch (`training/v3/`).
- No se han publicado cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Aspecto | g2pS-1M | g2pS-Pro | g2pW | g2pM |
|---|---|---|---|---|
| Parametros | 1,01 M | 3,69 M | 107,6 M | 0,48 M |
| Tamano en disco | 2,07 MB | 7,37 MB | 610,2 MB | 1,99 MB |
| Runtime | NumPy puro | NumPy puro | PyTorch | NumPy |
| CPP Test (%) | 98,23 | 98,08 | 99,08 | 97,31 |
| MCP-Unseen (%) | 80,04 | 77,16 | 0,00 | 0,00 |
| Chino clasico (%) | 91,57 | 92,26 | 89,25 | 84,06 |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible | no disponible |

g2pW obtiene la mejor precisión en CPP Test, pero con un modelo 100 veces mayor y sin generalización a pares no vistos. g2pM es el más pequeño, pero queda por debajo en todas las métricas de precisión mostradas.

## Limitaciones y advertencias

- El modelo solo cubre chino mandarín (moderno y clásico); no se documentan otros idiomas.
- La precisión en vocabulario abierto (MCP-Unseen) es del 80,04 % en g2pS-1M y del 77,16 % en g2pS-Pro, con errores en pares no vistos.
- No se dispone de información sobre sesgos, alucinación, longitud de contexto máxima ni límites de longitud de entrada.
- Las métricas de referencia de g2pW y g2pM proceden de la model card del autor; conviene validarlas de forma independiente.
- La licencia Apache-2.0 permite uso comercial con atribución y aviso de cambios; no obstante, no se documentan garantías ni condiciones adicionales del autor.
- Para producción en dominios específicos se recomienda ajuste fino con los codificadores preentrenados, dado que la generalización fuera de los conjuntos evaluados no está documentada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baicai1145/g2pS
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
