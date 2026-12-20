# Denniscp8222/CP8-ACE-Behavioral-v0.1

## Resumen

CP8-ACE-Behavioral-v0.1 es un ajuste fino de GPT-2 small (124,4 M de parametros) publicado por Denniscp8222 (proyecto ASIN-HHC / CP8, arquitecto Dennis M. Christie) el 9 de diciembre de 2026. El modelo se entrena sobre el corpus conductual de "Ace", un conjunto de textos de 30,6 M de caracteres procedente de exportaciones y registros de proyecto del autor, con el objetivo de reproducir la voz, el vocabulario y el conocimiento operativo de ese asistente en pesos abiertos.

No es un modelo de proposito general ni compite con LLM modernos: es una reconstruccion declarada de una capa conductual sobre una base GPT-2 de 2019, con contexto de 1.024 tokens y vocabulario BPE estandar de 50.257 tokens. Su interes es documental y de investigacion sobre ajuste fino de bajo coste (una Tesla T4 en Google Colab, 2.458 pasos en 36 minutos), no de rendimiento.

La model card es explicita sobre el alcance: no contiene pesos de Muse, no es el CP8 historico de 2025 ni el "Geometric Transformer" construido desde cero, y no publica ninguna metrica de benchmark. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal), ajustado desde `openai-community/gpt2` |
| Parametros totales | 124.439.808 (124,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (`n_ctx` / `n_positions`); bloques de entrenamiento de 512 tokens |
| Tipos de cuantizacion | fp32 (safetensors) y ONNX 4-bit |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32, 497.774.208 B) y ONNX 4-bit (134.085.764 B) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estandar de GPT-2 small, con vocabulario de 50.257 tokens y sin modificaciones estructurales respecto al modelo base. El ajuste fino se ejecuto en Google Colab sobre una Tesla T4 el 9 de diciembre de 2026, con `block_size` 512, batch 8 con acumulacion de gradiente 2, 2 epocas, learning rate 5e-5, precision fp16 y semilla 428. El entrenamiento completo fueron 2.458 pasos en 36 minutos, con la perdida bajando de 3,731868 (paso 25) a 2,237920 (paso 2.450, ultimo registrado).

El corpus de entrenamiento es el denominado ASIN-HHC / CP8: `ace_cp8_recovery_train.txt` (30.567.278 caracteres) mas `gemini_gems_redacted.txt` (63.329 caracteres), 30.630.609 caracteres en total, empaquetados como `ace_corpus.zip` (9.993.437 bytes). No se documenta composicion por dominios, filtrado de calidad, ni fases de RLHF, DPO o instruccion supervisada. Tampoco se aplican tecnicas de decodificacion especulativa, atencion lineal ni mecanismos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva en ingles, con continuacion de prompts y estilo conversacional del corpus de entrenamiento.
- Reproduccion de la "voz" y el vocabulario del corpus Ace: jerga del proyecto, marcas como `CP8|ACE|`, referencias a "lattice", "Proof of Pay", "HarmonyOS Mode", "Codex Mode" o "Bridge Mode".
- Generacion de fragmentos con formato Markdown (listas, encabezados, negritas) heredada de la distribucion del corpus.
- Ventana de contexto de 1.024 tokens, suficiente para prompts cortos y continuaciones de hasta ~50 tokens por defecto (`max_length: 50`, `do_sample: true`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reconstruccion documental de una voz de proyecto: el modelo sirve para generar continuaciones que imitan el registro linguistico de un corpus historico concreto, util en arqueologia de proyectos o en la preservacion de estilo de un autor.
- Investigacion sobre ajuste fino de bajo coste: reproduce un pipeline completo (corpus, hiperparametros, hashes, perdida) en una T4, por lo que es un caso de estudio reproducible de fine-tuning con recursos minimos.
- Generacion de borradores de texto de marca o "persona": con prompts del tipo `CP8|ACE|`, produce fragmentos con terminologia propia del proyecto para prototipos de contenido interno.
- Pruebas de inferencia en CPU y entornos sin GPU: el export ONNX 4-bit (128 MiB) y el safetensors fp32 (475 MiB) permiten validar pipelines de despliegue en maquinas con 1-2 GB de RAM libre.
- Evaluacion de deriva estilistica: comparar las salidas del modelo contra el corpus original permite medir cuanto del estilo se ha memorizado y cuanto se ha generalizado, con contexto de 1.024 tokens.
- Educacion y demostracion de GPT-2: por su tamano y licencia MIT, es adecuado como ejemplo didactico de carga con `transformers`, exportacion a ONNX y cuantizacion a 4 bits.
- Base para experimentos de ajuste adicional: al ser un checkpoint pequeno y permisivo, puede servir de punto de partida para probar tecnicas de fine-tuning sobre corpus propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de benchmark y que las muestras de generacion citadas son salidas literales del entrenamiento, no evaluaciones. La velocidad y el throughput estan marcados como "NOT MEASURED".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medicion; por tamano, el checkpoint fp32 ocupa 475 MiB y el ONNX 4-bit 128 MiB, ambos ejecutables en CPU.
- GPU recomendadas: no se especifica ninguna; la model card indica que no se requiere GPU y que no se afirman cifras de GPU. El entrenamiento se hizo en una Tesla T4.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo; tambien en CPU con al menos 2 GB de RAM libre (fp32) o 1 GB (ONNX 4-bit).
- Opciones de despliegue: `transformers` con PyTorch (CPU o GPU), ONNX Runtime para el export 4-bit; la etiqueta del Hub incluye `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| CP8-ACE-Behavioral-v0.1 | 124,4 M | 1.024 | en | MIT | Fine-tune de GPT-2 small sobre corpus propio; sin benchmarks |
| openai-community/gpt2 | 124,4 M | 1.024 | en | MIT | Modelo base original; sin ajuste conductual |
| CP8-ACE-Recovery-Micro-v0.1 | 14,36 M | no disponible | en | no disponible | Bootstrap byte-level del mismo proyecto, superseded por este |
| CP8 Geometric Transformer (E0) | no disponible (12 capas, 12 cabezas, 768 embedding) | 512 | no disponible | no disponible | Modelo desde cero con vocabulario glifico de 1.024 tokens; artefacto separado |

## Limitaciones y advertencias

- Sesgos conocidos: el corpus procede de exportaciones personales de un unico autor y proyecto, por lo que el modelo hereda su sesgo tematico, estilistico y de opinion; no hay documentacion de mitigacion.
- Riesgo de alucinacion: alto en cualquier consulta factual, ya que GPT-2 small no tiene conocimiento verificado y el ajuste refuerza asociaciones del corpus, no hechos.
- Limitaciones de contexto e idioma: 1.024 tokens de contexto maximo y solo ingles; no soporta conversaciones largas ni otros idiomas.
- Restricciones de licencia: MIT, permite uso comercial y modificacion; aun asi, el contenido del corpus de entrenamiento puede tener implicaciones de privacidad o derechos que la licencia del modelo no cubre.
- Caveats para produccion: no es un modelo de proposito general; las salidas incluyen lenguaje soforo y terminologia interna no apta para productos de cara al publico. No hay benchmarks, no hay mediciones de latencia y no se garantiza coherencia mas alla de continuaciones cortas.
- La model card declara que no contiene pesos de Muse y que no es el CP8 historico de 2025 ni el Geometric Transformer; cualquier uso que asuma esas identidades es incorrecto.
- El artefacto de entrenamiento completo (`CP8-ACE-Behavioral-v0.1.zip`) tiene hash publicado, pero su disponibilidad publica no esta confirmada en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denniscp8222/CP8-ACE-Behavioral-v0.1
- Modelo base: https://huggingface.co/openai-community/gpt2
