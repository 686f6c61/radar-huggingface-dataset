# Animateus/gemma-3-1b-pt-pl-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es una version oficial: se trata de una conversion a llama.cpp con una modificacion estructural relevante, la poda del vocabulario del modelo de 262.144 tokens a 45.491, conservando unicamente los tokens que aparecen con frecuencia en texto polaco (mas los tokens de control, bytes y ASCII imprimible). El objetivo declarado es el uso en sugerencias de texto en dispositivo para TypeSeer.

El modelo conserva intactas las capas y los pesos del checkpoint original; solo se eliminan filas de la matriz de embeddings `token_embd` y las entradas correspondientes del tokenizer, con renumeracion de IDs y remapeo de tokens especiales. El resultado es un archivo de 0,74 GB frente a los 1,01 GB de la version sin poda, con un rendimiento en polaco practicamente identico y una degradacion notable en otros idiomas.

Es relevante para desarrolladores que necesiten un modelo de lenguaje muy pequeno (750 millones de parametros reales en safetensors, aunque el nombre comercial indica 1B) que quepa en dispositivos con recursos limitados y que opere offline con latencia baja. La model card reporta 1,6 s y 236 MB de pico de memoria para 120 pulsaciones en CPU, frente a 2,1 s y 334 MB del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), segun el checkpoint base |
| Parametros totales | 750.301.696 (safetensors); el nombre comercial indica 1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | Polaco (optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google. No se ha realizado ningun ajuste fino ni entrenamiento adicional: la unica transformacion es la poda del vocabulario. Se convirtio el checkpoint original a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se recortaron las filas de `token_embd` y las entradas del tokenizer, y se cuantizo a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

El criterio de poda conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens que el tokenizer necesita para construirlos y todos los tokens de control, byte y ASCII imprimible. Los IDs de token se renumeran y los IDs de tokens especiales se remapean. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generacion de texto por continuacion: es un checkpoint base, no instruction-tuned, por lo que debe usarse con texto crudo, no con formato de chat.
- Prediccion de siguiente token optimizada para polaco: mantiene el 100,0% de tokens identicos en la tokenizacion de prueba en polaco y el 91,1% de sugerencias identicas respecto al modelo completo.
- Sugerencias de texto en dispositivo: disenado para autocompletado de teclado con latencia baja en CPU.
- Soporte de otros idiomas: funciona con ingles y otras lenguas, pero con peor calidad (en ingles solo el 15,7% de tokens identicos y el 50,5% de sugerencias identicas).
- No incluye tool calling, function calling, modo thinking, vision ni audio: es un modelo base de 1B sin capacidades de agente.
- No dispone de capacidades multilingues equilibradas: el vocabulario podado penaliza idiomas distintos del polaco.

## Casos de uso

- Autocompletado de teclado en dispositivo: el modelo predice continuaciones de texto en polaco con 236 MB de pico de memoria y 1,6 s para 120 pulsaciones en CPU, lo que lo hace apto para integrarse en aplicaciones de escritorio o moviles sin conexion.
- Correctores ortograficos y de estilo en polaco: al conservar el 91,1% de sugerencias identicas respecto al modelo completo, puede usarse para sugerir palabras y frases en editores de texto con recursos limitados.
- Procesamiento de texto embebido en navegador o electronica de bajo consumo: el formato GGUF Q6_K de 0,74 GB permite ejecucion con llama.cpp en dispositivos sin GPU dedicada.
- Generacion de texto offline para aplicaciones de privacidad: al no requerir conexion, es adecuado para procesar texto sensible en local.
- Prototipado rapido de pipelines de generacion de texto en polaco: sirve como modelo de referencia para validar integraciones con llama.cpp antes de escalar a modelos mayores.
- Filtrado y clasificacion de texto en polaco: la prediccion de siguiente token puede emplearse para puntuar la fluidez de frases en tareas de limpieza de corpus.
- Educacion y demostraciones: util para ensenar el funcionamiento de modelos de lenguaje pequenos y de la poda de vocabulario en entornos con hardware modesto.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son mediciones internas de TypeSeer comparando el modelo podado con el completo:

| Idioma | Podado para | Tokens identicos | Sugerencia identica | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 91,1% | 1,27 → 1,26 | 35,9% → 35,7% |
| en | no | 15,7% | 50,5% | 2,26 → 2,09 | 55,3% → 51,8% |

Rendimiento en CPU para 120 pulsaciones: modelo completo 2,1 s, 0,7 s de CPU, 334 MB de pico; modelo podado 1,6 s, 0,3 s de CPU, 236 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 0,74 GB; con overhead de llama.cpp se puede ejecutar en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (probado con build b11115), llama-cli, y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que acepten el formato).
- Latencia y throughput estimados: 1,6 s para 120 pulsaciones en CPU con 236 MB de pico, segun la model card; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pl-GGUF | 750 M | no disponible | Gemma Terms | GGUF Q6_K | Vocabulario podado a polaco, 0,74 GB |
| Animateus/gemma-3-1b-pt-GGUF | 750 M | no disponible | Gemma Terms | GGUF Q6_K | Vocabulario completo, 1,01 GB |
| google/gemma-3-1b-pt | 750 M | no disponible | Gemma Terms | safetensors | Checkpoint original de Google |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no responde a instrucciones en formato chat; debe usarse con texto crudo para continuacion.
- El vocabulario podado degrada gravemente el rendimiento en idiomas distintos del polaco: en ingles solo el 15,7% de tokens coinciden con el modelo completo y la primera palabra correcta baja del 55,3% al 51,8%.
- Riesgo de alucinacion inherente a un modelo de 750 M de parametros sin ajuste por RLHF; no es adecuado para tareas que requieran precision factual.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y una politica de usos prohibidos (Gemma Prohibited Use Policy); es necesario revisar ambas antes de desplegar en produccion.
- No es una version oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto ni composicion del dataset de entrenamiento original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version sin poda: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
