# Animateus/gemma-3-1b-pt-de-GGUF

## Resumen

Animateus/gemma-3-1b-pt-de-GGUF es una conversion a formato GGUF del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus y optimizada especificamente para el idioma aleman. El modelo original es un transformer decoder-only de 1.000 millones de parametros (759.810.304 segun el recuento de safetensors, que excluye la tabla de embeddings original) con una ventana de contexto de 32.000 tokens en su version original. Esta variante no es una version oficial de Google: se trata de un derivado comunitario con la tabla de embeddings recortada de 262.144 a 53.745 tokens, lo que reduce el peso del fichero de 1,01 GB a 0,75 GB.

La motivacion del autor es el despliegue en dispositivo (on-device) para TypeSeer, un sistema de sugerencias de texto en tiempo real. Al eliminar los tokens del vocabulario que no aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), el modelo conserva la calidad en aleman mientras reduce el consumo de memoria y el tiempo de inferencia. Segun las mediciones del autor, en aleman mantiene el 100% de coincidencia de tokenizacion y mejora ligeramente la calidad de continuacion, mientras que en ingles pierde aproximadamente un 4% de acierto en la primera palabra.

Es relevante ahora porque demuestra una tecnica practica de compresion de vocabulario para modelos pequenos orientados a produccion en el borde, un nicho creciente para asistentes de escritura, teclados predictivos y aplicaciones de baja latencia sin GPU dedicada. No obstante, la informacion publica disponible es limitada: no hay datos de benchmarks estandar ni una descripcion detallada de la arquitectura interna mas alla de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 759.810.304 (recuento safetensors; el modelo base declara 1.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 1B usa 32.000 tokens) |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Aleman (optimizado); otros idiomas funcionan con peor calidad segun el autor |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (fichero gemma-3-1b-pt-de.Q6_K.gguf, 0,75 GB) |

## Arquitectura y entrenamiento

El modelo es un derivado directo de google/gemma-3-1b-pt, un transformer decoder-only preentrenado por Google. No se ha realizado ningun ajuste fino ni entrenamiento adicional: el autor indica explicitamente que "todo lo demas es identico: mismas capas, mismos pesos". El proceso aplicado fue la conversion a bf16 con convert_hf_to_gguf.py de llama.cpp (build b11115), el recorte de la tabla de embeddings y la cuantizacion a Q6_K usando la misma importance matrix que Animateus/gemma-3-1b-pt-GGUF.

La innovacion tecnica principal es el recorte de vocabulario. Se conservan los 53.745 tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios por el tokenizador para construirlos y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas restantes de token_embd y las entradas correspondientes del tokenizador (y las fusiones cuando existen). Los identificadores de token se renumeran y los identificadores de tokens especiales se reasignan. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO, ya que es un checkpoint base (no instruction-tuned).

## Capacidades

- Generacion de texto por continuacion: al ser un checkpoint base, se le debe alimentar con texto sin formato para continuar, no con instrucciones en formato chat.
- Prediccion de siguiente token optimizada para aleman: el vocabulario recortado cubre el 100% de la tokenizacion de las lineas de prueba en aleman, con un 90,2% de coincidencia de sugerencia respecto al modelo completo.
- Soporte multilingue degradado: el texto en otros idiomas sigue funcionando porque las palabras ausentes se deletrean con tokens mas cortos o bytes, pero el modelo las predice notablemente peor (en ingles, 13,3% de coincidencia de tokenizacion y 48,2% de coincidencia de sugerencia).
- Sin soporte de tool calling ni function calling: no se menciona en la informacion disponible y, al ser un modelo base de 1B, no es esperable.
- Sin modo de razonamiento ni capacidades de agente: no disponible.
- Sin vision ni audio: no disponible.
- Inferencia en CPU: disenado para ejecutarse en llama.cpp en dispositivo, con un consumo medido de 242 MB de pico de memoria para 120 pulsaciones de tecla.

## Casos de uso

- Sugerencia de texto en teclados y asistentes de escritura en aleman: el modelo esta disenado para TypeSeer, un sistema de continuacion de texto en tiempo real; con 242 MB de pico de memoria y 1,4 s para 120 pulsaciones en CPU, es viable en portatiles y dispositivos sin GPU.
- Autocompletado en editores de codigo o texto en aleman: la ventana de contexto del modelo base (32.000 tokens) permite mantener el contexto de un documento largo, aunque la informacion proporcionada no confirma el contexto de esta variante.
- Aplicaciones de escritura offline con privacidad: al ejecutarse con llama.cpp en local, no requiere enviar texto a un servidor, lo que encaja en herramientas de dictado o redaccion con requisitos de privacidad.
- Prototipado rapido de generacion de texto en aleman: con un solo fichero GGUF de 0,75 GB y el comando llama-cli, se puede integrar en pipelines de prueba sin infraestructura de GPU.
- Generacion de texto en entornos con recursos limitados: el recorte de vocabulario reduce el peso y el consumo de memoria, lo que permite desplegarlo en contenedores pequenos o dispositivos embebidos con CPU.
- Investigacion sobre compresion de vocabulario: el modelo sirve como caso de estudio reproducible de como el recorte de embeddings afecta a la calidad por idioma, con mediciones comparativas incluidas en la model card.
- Educacion y demostraciones de modelos base: al ser un checkpoint base pequeno y ligero, es util para ensenar el funcionamiento de la generacion autorregresiva sin necesidad de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de su prueba de continuacion de texto (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | si | 100,0% | 90,2% | 1,82 → 1,83 | 50,4% → 50,9% |
| en | no | 13,3% | 48,2% | 2,26 → 2,01 | 55,3% → 51,2% |

Ademas, para 120 pulsaciones de tecla: el modelo completo tarda 2,0 s (0,6 s de CPU) con un pico de 334 MB; el recortado tarda 1,4 s (0,3 s de CPU) con un pico de 242 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,75 GB en disco y el pico de memoria medido en CPU es de 242 MB para la prueba de 120 pulsaciones.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU mediante llama.cpp. Cualquier GPU consumer con soporte de llama.cpp (por ejemplo, RTX 3060 o superior) podria ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque el uso previsto es CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque no se mencionan explicitamente en la informacion.
- Latencia y throughput estimados: 1,4 s para 120 pulsaciones de tecla en CPU (0,3 s de CPU), con 242 MB de pico de memoria; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-de-GGUF | 759.810.304 (recuento safetensors) | no disponible | Gemma Terms of Use | GGUF Q6_K | Vocabulario recortado a 53.745 tokens, optimizado para aleman |
| Animateus/gemma-3-1b-pt-GGUF | 1.000 millones (modelo base) | no disponible | Gemma Terms of Use | GGUF | Version completa sin recorte, 1,01 GB, referencia de comparacion del autor |
| google/gemma-3-1b-pt | 1.000 millones | 32.000 tokens (segun modelo base) | Gemma Terms of Use | safetensors | Checkpoint original de Google, sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato chat ni esperar que siga instrucciones; hay que alimentarlo con texto sin formato para continuar.
- Calidad degradada en idiomas distintos del aleman: en ingles la coincidencia de tokenizacion cae al 13,3% y la de sugerencia al 48,2%, con una perdida de 4,1 puntos en la primera palabra correcta.
- Riesgo de alucinacion: como cualquier modelo generativo de 1B sin ajuste, puede producir texto plausible pero incorrecto; no hay datos especificos de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de un modelo preentrenado con datos web, es esperable que herede sesgos de esos datos.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); es necesario revisar ambas antes de cualquier uso comercial.
- No es una release oficial de Google: "Gemma" es una marca de Google LLC y este repositorio no esta afiliado, respaldado ni patrocinado por Google.
- Vocabulario reducido: los tokens eliminados se sustituyen por tokens mas cortos o bytes, lo que puede afectar a la coherencia en textos con vocabulario especializado o multilingue.
- Sin datos de benchmarks estandar: no se puede comparar de forma objetiva con otros modelos en tareas como MMLU o HumanEval.
- Contexto no confirmado: la informacion proporcionada no especifica la longitud de contexto de esta variante; se asume la del modelo base, pero no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-de-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa sin recorte: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
