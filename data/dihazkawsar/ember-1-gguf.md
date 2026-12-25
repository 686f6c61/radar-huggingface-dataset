# dihazkawsar/Ember-1-GGUF

## Resumen

Ember-1-GGUF es el repositorio de cuantizaciones GGUF de Ember-1, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por MD Hasnat Ibn Kawsar Dihaz (`dihazkawsar`) y orientado a inferencia en CPU y dispositivos de borde. El modelo base, `dihazkawsar/Ember-1`, sigue la arquitectura `deepseek41` y declara 462,49 millones de parametros en el modelo base; los metadatos del Hub reportan 504.075.292 parametros en los pesos completos de este repositorio. Ember-1 incorpora un mecanismo denominado Engram memory y una longitud de contexto de 262.144 tokens (256K).

La relevancia del repositorio reside en su empaquetado para `llama.cpp` y Ollama: incluye diez archivos de pesos desde `IQ1_S` (1,5 bits) hasta `BF16` (16 bits), una matriz de calibracion `imatrix.gguf`, un `Modelfile` para Ollama y un modelo borrador externo DSpark de 5 tokens para decodificacion especulativa. Con archivos que van de 164,9 MiB a 967,8 MiB, Ember-1 esta disenado para ejecutarse en hardware modesto, incluido CPU sin GPU dedicada, lo que lo posiciona como una alternativa de codigo abierto (licencia MIT) para asistentes locales de texto en ingles y despliegues en el borde.

La ficha se publica el 25 de diciembre de 2026; el repositorio se creo el 7 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026, con 2.770 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Engram memory (arquitectura base declarada `deepseek41`) |
| Parametros totales | 462,49 millones (modelo base); 504.075.292 en los pesos completos de este repositorio |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, MXFP4_MOE, Q4_K_M, Q3_K_M, Q2_K, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (con `imatrix.gguf` y borrador DSpark en GGUF) |
| Modo de inferencia | Texto generativo conversacional; libreria `gguf`, compatible con `llama.cpp` y Ollama |
| Decodificacion especulativa | Si, mediante modelo borrador externo DSpark (`Ember-1-DSpark-BF16.gguf`) |
| Dataset asociado | `dihazkawsar/Ember-1-Distill-5K` |
| Tamano del repositorio | 7,6 GB |

## Arquitectura y entrenamiento

Ember-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) que el autor vincula explicitamente con la arquitectura `deepseek41`. El modelo base declara 462,49 millones de parametros y una ventana de contexto de 262.144 tokens. La model card solo menciona dos componentes tecnicos adicionales: Engram memory, cuyo funcionamiento interno no se detalla, y la tag `dspark`, asociada a decodificacion especulativa y a un modelo borrador externo de 5 tokens (MTP) que se carga con la opcion `-md` de `llama.cpp`. No se proporciona informacion sobre numero de capas, dimension oculta, numero de expertos ni parametros activos.

Respecto al entrenamiento, la informacion disponible se limita a que el modelo deriva de `dihazkawsar/Ember-1` y que existe el dataset `dihazkawsar/Ember-1-Distill-5K`, que por su nomenclatura corresponde a un conjunto de destilacion de aproximadamente 5.000 ejemplos. No se documentan tokens totales de entrenamiento, composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco hay informacion sobre la creacion de la matriz `imatrix.gguf` mas alla de que calibra las cuantizaciones de baja precision (`Q3_K_M`, `Q2_K`, `IQ2_XXS`, `IQ1_M` e `IQ1_S`).

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat habilitada mediante `--jinja` en `llama.cpp`.
- Razonamiento multiturno con ventana de contexto larga: el modelo declara 262.144 tokens, aunque los ejemplos de la model card usan `-c 32768` por motivos practicos.
- Decodificacion especulativa con borrador externo DSpark de 5 tokens, seleccionable con `--spec-type draft-dspark`.
- Inferencia en CPU y dispositivos de borde gracias a las cuantizaciones de 1,5 a 8 bits (archivos de 164,9 a 517,4 MiB).
- Compatibilidad con servidor local OpenAI-compatible mediante `llama-server`.
- Integracion con Ollama mediante `ollama run hf.co/dihazkawsar/Ember-1-GGUF:<cuantizacion>` o un `Modelfile` incluido.
- No se documentan en la informacion disponible capacidades de vision, audio, generacion de codigo, tool calling ni soporte multilingue mas alla del ingles.

## Casos de uso

- Asistente de chat local en portatiles sin GPU dedicada: con `Q4_K_M` (313,8 MiB) o `Q8_0` (517,4 MiB) puede ejecutarse en `llama-server` o Ollama consumiendo poca memoria; la ventana configurable permite mantener conversaciones largas a 32.768 tokens.
- Despliegue en dispositivos de borde con memoria muy restringida: las variantes `IQ1_S` (164,9 MiB) e `IQ1_M` (171,6 MiB) caben en entornos con menos de 512 MiB disponibles, utiles para tareas de completado o clasificacion textual en ingles.
- Servidor de desarrollo compatible con la API de OpenAI: `llama-server` expone un endpoint local compatible con clientes OpenAI para prototipar agentes, pruebas de aplicaciones o integraciones offline sin depender de servicios en la nube.
- Destilacion y evaluacion comparativa: el dataset `Ember-1-Distill-5K` y las diez cuantizaciones permiten medir la perdida de calidad al bajar de precisión, de `BF16` (967,8 MiB) a `IQ1_S` (164,9 MiB), en tareas de generacion en ingles.
- Aceleracion de inferencia en CPU con decodificacion especulativa: al cargar `Ember-1-DSpark-BF16.gguf` junto al modelo principal (`--spec-type draft-dspark`), se reduce el numero de pasos del modelo grande en entornos donde la latencia por token es critica.
- Base para asistentes conversacionales de dominio en ingles en entornos de alta confidencialidad, donde no se puede enviar texto a APIs externas y la licencia MIT permite uso comercial sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun archivo GGUF: `IQ1_S` 164,9 MiB, `IQ1_M` 171,6 MiB, `IQ2_XXS` 182,6 MiB, `Q2_K` 220,6 MiB, `Q3_K_M` 259,6 MiB, `Q4_K_M` 313,8 MiB, `MXFP4_MOE` 366,8 MiB, `Q6_K` 416,4 MiB, `Q8_0` 517,4 MiB, `BF16` 967,8 MiB. Hay que sumar el overhead de la clave-valor para el contexto elegido (la model card usa 32.768 tokens en sus ejemplos).
- Modelo borrador DSpark: 52,0 MiB adicionales si se activa la decodificacion especulativa.
- GPU recomendadas: no se especifican; el repositorio esta orientado a CPU (`cpu-inference`) y edge AI. Cualquier GPU con al menos 1 GiB de VRAM puede alojar la version BF16.
- Encaje en GPU de consumo: si, cabe en cualquier GPU consumer actual (por ejemplo RTX 3060, 4060, 4090) e incluso en iGPU y dispositivos ARM, dado el tamano inferior a 1 GiB del archivo mayor.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-server`), Ollama (`ollama run hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M` o `Modelfile`), y endpoint compatible con OpenAI expuesto por `llama-server`.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones, y la decodificacion especulativa con DSpark se ofrece precisamente para mejorar la velocidad en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento publicado |
|---|---|---|---|---|---|
| Ember-1 GGUF (este modelo) | 462,49 M en el base; 504.075.292 en los pesos completos | 262.144 tokens | MIT | GGUF (1,5 a 16 bits), imatrix, borrador DSpark | No disponible |
| Alternativas de tipo SLM/MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de modelos comparables documentados con los que contrastar arquitectura, contexto, licencia y rendimiento.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles (`en`); no hay evidencia de comportamiento en castellano u otros idiomas.
- Sin benchmarks publicados: no existen datos de MMLU, HumanEval, GSM8K ni de evaluacion de calidad por cuantizacion, por lo que el impacto real de bajar a `Q2_K`, `IQ2_XXS`, `IQ1_M` o `IQ1_S` debe medirse por el usuario.
- Riesgo de alucinacion: como cualquier modelo generativo de este tamano, especialmente en cuantizaciones de 1,5 a 2 bits, no se han documentado evaluaciones de fidelidad factual ni mecanismos de mitigacion.
- Contexto: aunque se declara 262.144 tokens, los ejemplos de la model card usan 32.768; no se especifica el impacto en calidad ni el coste de memoria de usar el contexto completo.
- Capacidades no documentadas: no hay informacion sobre tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso formal.
- Fees y licencia: la licencia MIT no impone restricciones comerciales reseñables; el autor no incluye clausulas de uso aceptable adicionales en la informacion disponible.
- Documentacion limitada: no se detallan parametros activos de MoE, datos de entrenamiento, composicion del dataset ni detalles de Engram memory, lo que dificulta evaluar la reproducibilidad y el comportamiento en produccion.
- Dataset de calibracion: solo las cuantizaciones `Q3_K_M`, `Q2_K`, `IQ2_XXS`, `IQ1_M` e `IQ1_S` han sido generadas con matriz `imatrix.gguf`; las demas usan cuantizacion estandar.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Modelo base: https://huggingface.co/dihazkawsar/Ember-1
- Dataset de destilacion: https://huggingface.co/datasets/dihazkawsar/Ember-1-Distill-5K
- Libreria GGUF y `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper o blog tecnico del autor: no disponible en la informacion proporcionada.
