# Animateus/gemma-3-1b-pt-pl-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-en-GGUF` es una cuantizacion GGUF derivada de `google/gemma-3-1b-pt`, el checkpoint base (no ajustado por instrucciones) de la familia Gemma 3 de Google con aproximadamente 813 millones de parametros. El autor, Animateus, ha recortado el vocabulario original de 262.144 tokens a 100.143, conservando unicamente los tokens relevantes para polaco e ingles (britanico y americano), con el objetivo de reducir el tamano del modelo para sugerencias de texto en dispositivo dentro de su producto TypeSeer.

El resultado son dos ficheros GGUF (Q6_K de 0,81 GB y Q5_K_M de 0,65 GB) listos para llama.cpp, con un ahorro de aproximadamente el 20% respecto al GGUF completo de 1,01 GB. La reduccion afecta exclusivamente a la matriz `token_embd` y al tokenizador; las capas y el resto de pesos permanecen identicos al modelo original.

Es relevante porque demuestra una tecnica practica de poda de vocabulario para modelos pequenos multilingues: mantiene practicamente intacto el rendimiento en los idiomas objetivo (100% de coincidencia de tokens en polaco e ingles) a costa de degradar el resto de idiomas, algo util cuando se despliega en dispositivos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), checkpoint base |
| Parametros totales | 813.260.800 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Entrenado para polaco e ingles (britanico y americano); otros idiomas degradados |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 1B, en version base (preentrenada, sin ajuste por instrucciones). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion del checkpoint original en la informacion proporcionada.

La modificacion principal respecto al checkpoint original es la poda del vocabulario: de los 262.144 tokens de `google/gemma-3-1b-pt` se conservan 100.143. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizador, reenumerando los ids y remapeando los ids de tokens especiales. La conversion a bf16 se hizo con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, seguida de poda y cuantizacion con una importance matrix compartida con el GGUF completo de Animateus.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruccional): debe usarse con texto plano, no con plantillas de chat.
- Continuacion de texto y sugerencias de escritura en polaco e ingles.
- Prediccion de siguiente token y autocompletado en aplicaciones de teclado o escritura asistida.
- Capacidad multilingue limitada: otros idiomas siguen funcionando mediante tokens mas cortos o bytes, pero con calidad notablemente inferior.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado de teclado): el modelo esta disenado para TypeSeer, donde con 120 pulsaciones de tecla consume 0,4 s de CPU y 256 MB de pico en la version recortada, lo que permite ejecutarlo en movil o escritorio sin GPU.
- Generacion de texto en polaco o ingles en entornos sin conexion: el GGUF Q5_K_M de 0,65 GB cabe en dispositivos con poca memoria y puede ejecutarse con llama.cpp en CPU.
- Prototipado de aplicaciones de continuacion de texto: util para experimentar con un modelo base pequeno antes de pasar a variantes instruccionales o de mayor tamano.
- Filtrado o clasificacion ligera de texto: al ser un modelo base, puede usarse para puntuar continuaciones o completar frases en pipelines sencillos en polaco e ingles.
- Educacion e investigacion sobre poda de vocabulario: sirve como caso reproducible de reduccion de matriz de embeddings con scripts propios y comparativa de metricas antes/despues.
- Integracion en herramientas de escritura asistida para idiomas especificos: al conservar el 100% de coincidencia de tokens en polaco e ingles, es adecuado para aplicaciones que solo operan en esos dos idiomas y necesitan minimizar huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones propias de continuacion de texto comparando el modelo recortado con el GGUF completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 93,0% | 1,27 → 1,26 | 35,9% → 35,8% |
| en | si | 100,0% | 76,7% | 2,26 → 2,29 | 55,3% → 55,2% |
| de | no | 0,0% | 25,5% | 1,82 → 1,12 | 50,4% → 35,8% |

Para Q5_K_M frente al modelo completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 66,2% | 1,27 → 1,32 | 35,9% → 36,3% |
| en | si | 100,0% | 59,3% | 2,26 → 2,26 | 55,3% → 54,8% |
| de | no | 0,0% | 18,2% | 1,82 → 1,06 | 50,4% → 35,3% |

Mediciones de ejecucion (120 pulsaciones de tecla): modelo completo 1,9 s, 0,6 s de CPU, 335 MB de pico; modelo recortado 1,6 s, 0,4 s de CPU, 256 MB de pico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el Q6_K ocupa 0,81 GB y el Q5_K_M 0,65 GB en disco y en memoria al cargarse.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con memoria compartida).
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli -hf`), y por formato GGUF es compatible con Ollama y otros runners basados en llama.cpp; no se documenta soporte para vLLM o TGI.
- Latencia y throughput: en el test del autor, 120 pulsaciones de tecla en 1,6 s con 0,4 s de CPU y 256 MB de pico (version recortada Q6_K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pl-en-GGUF | 813 M | no disponible | Mediciones propias en pl/en; degradado en otros idiomas | Gemma Terms of Use | GGUF en Hugging Face |
| Animateus/gemma-3-1b-pt-GGUF | 813 M (vocabulario completo, 262.144 tokens) | no disponible | Referencia de comparacion del autor; mejor en idiomas distintos de pl/en | Gemma Terms of Use | GGUF en Hugging Face |
| google/gemma-3-1b-pt | 813 M | no disponible | Checkpoint base oficial | Gemma Terms of Use | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado por instrucciones, por lo que no debe usarse con plantillas de chat ni para seguir ordenes.
- La poda del vocabulario degrada notablemente el rendimiento en idiomas distintos del polaco y el ingles (en aleman, la tasa de primera palabra correcta cae del 50,4% al 35,8%).
- Riesgo de alucinacion propio de un modelo base de 1B sin alineacion; no es adecuado para tareas factuales sin verificacion.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; es obligatorio revisar ambas antes de uso comercial.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- La cuantizacion Q5_K_M reduce la coincidencia de sugerencias frente a Q6_K (66,2% en polaco y 59,3% en ingles), aunque el autor no midio perdida en caracteres ahorrados en sus idiomas.
- No se dispone de informacion sobre la longitud de contexto soportada en la documentacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
