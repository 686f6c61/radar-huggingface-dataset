# dendriteholdings/Ingot-LIV-27B

## Resumen

Ingot-LIV-27B es un modelo de generacion de texto de 26.895.998.464 parametros, distribuido en formato GGUF y publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que mas se aproxima a el. El modelo base (Genesis de la competicion) es prism-ml/Ternary-Bonsai-2-27B-gguf, y los pesos de Ingot-LIV-27B son la subida del minero, byte a byte, sin modificaciones por parte del publicador.

Su relevancia es doble: por un lado, documenta un caso real de cuantizacion competitiva con metrica objetiva de fidelidad (divergencia KL frente al profesor en BF16, 0.06471 frente a 0.07008 del "king" anterior); por otro, sirve como referencia de despliegue de un modelo ternario de ~27B con atencion lineal y rotacion de Hadamard, que requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp, commit 40e2018) y no funciona con llama.cpp estandar.

El modelo esta orientado a generacion conversacional y se distribuye como un unico fichero GGUF de aproximadamente 10 GB, con soporte opcional de decodificacion especulativa mediante un drafter DFlash 2 y de entrada de imagenes mediante un proyector multimodal heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo base de la familia Ternary-Bonsai-2; la model card menciona atencion lineal y rotacion de Hadamard) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (formato Q2 segun la model card: "every q2 king has the same file sizes and layout"); no se detalla la variante exacta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `Ingot-LIV-27B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura completa del modelo base Ternary-Bonsai-2-27B en la informacion proporcionada. La model card indica que la familia emplea atencion lineal y una rotacion de Hadamard fusionada con la actualizacion de estado en el parche de Metal del fork de Dendrite, lo que sugiere un transformer hibrido con mecanismos de atencion lineal y pesos de baja precision (ternarios en el modelo base). El modelo se distribuye en un unico GGUF de ~10 GB con el layout y el tokenizer de dendriteholdings/Ingot-genesis-27B-Q2.

El entrenamiento de Ingot-LIV-27B no es un entrenamiento clasico: es el resultado de un proceso de cuantizacion competitiva en la subred Ingot de Bittensor. Los mineros cuantizan el profesor fijo (Prism ML Ternary Bonsai 2 27B) y el validador selecciona la copia con menor KL(teacher ‖ model) por token de respuesta, ponderando dominios por su cuota de muestras. La submission ganadora (97cfd36a-f46b-4093-9f6e-e69b51dad579, hotkey 5DA3PixpPxdkr172czyw9jthpgVdxiJSzkktjZTtE2vPRYYw, uid 30) obtuvo KL 0.06471 frente a 0.07008 del rey anterior en la misma evaluacion. No se documentan datos de RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades no verificadas de forma independiente en la informacion disponible; el modelo hereda las del profesor Ternary-Bonsai-2-27B.
- Soporte de tool calling / function calling: no disponible explicitamente; el servidor se lanza con `--jinja` para habilitar plantillas de chat.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados en el Hub).
- Entrada de imagenes opcional: si se anade el proyector multimodal `Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `-BF16.gguf` del modelo base, aunque la model card advierte que el proyector se hizo para Genesis y la calidad de imagen no esta probada.
- Decodificacion especulativa opcional con el drafter `dendriteholdings/Ingot-27B-DFlash2` (Q8_0), que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo, a cambio de ~6 GB adicionales de VRAM.
- Compatibilidad con endpoints: tag `endpoints_compatible`.

## Casos de uso

- Despliegue conversacional en local con llama.cpp: el modelo cabe en un unico GGUF de ~10 GB y se sirve con `llama-server`, lo que permite ejecutar un modelo de ~27B en una GPU de consumo alta o en un Mac con memoria unificada, siempre que se use el fork de Dendrite en el commit 40e2018.
- Evaluacion de tecnicas de cuantizacion: al publicarse junto a la metrica KL frente al profesor BF16, sirve como referencia reproducible para comparar esquemas de cuantizacion ternaria y medir la deriva de distribucion de siguiente token.
- Investigacion sobre subredes de Bittensor: documenta el flujo completo de una competicion Ingot (profesor fijo, submission del minero, evaluacion por KL, coronacion del rey) y permite reproducir la evaluacion con el mismo fork y commit.
- Generacion de texto con decodificacion especulativa: integrando el drafter DFlash 2 se obtiene un pipeline de inferencia acelerado (~1,8x en greedy) util para servir chat interactivo de baja latencia en una sola GPU.
- Prototipado multimodal ligero: anadiendo el mmproj de Ternary-Bonsai-2-27B se puede experimentar con entrada de imagenes en llama.cpp, aceptando que la calidad no esta validada para estos pesos.
- Banco de pruebas de parches de inferencia en Apple Silicon: la model card reporta 56,4 tok/s de decode en un Mac Studio M3 Ultra con el parche de Metal de Dendrite frente a 44,5 tok/s con el fork stock, lo que lo convierte en un caso de prueba concreto para optimizaciones de atencion lineal y Hadamard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son la fidelidad al profesor y las mediciones de velocidad:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), evaluacion ganadora | 0,06471 |
| KL del rey anterior, misma evaluacion | 0,07008 |

Rendimiento de inferencia (batch 1, `llama-bench`, `-ngl 99 -fa 1`):

| Plataforma | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | `Ingot-LIV-27B.gguf` | 137 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB), fork PrismML stock | `Ingot-LIV-27B.gguf` | 44,5 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | `Ingot-LIV-27B.gguf` | 56,4 | 432 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa ~10 GB, por lo que se necesita aproximadamente esa cantidad mas overhead de contexto KV. Con el drafter DFlash 2 Q8_0 se anaden ~6 GB adicionales (~16 GB en total).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s de decode; RTX 5090 reportada por PrismML a 142 tok/s para el modelo base equivalente.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas de VRAM para el modelo solo, y 16-24 GB si se usa el drafter especulativo. No se han medido cifras concretas en RTX 4090 u otras consumer.
- Apple Silicon: Mac Studio M3 Ultra (80-core GPU, 512 GB) medido a 44,5-56,4 tok/s de decode segun build.
- Opciones de despliegue: llama.cpp exclusivamente mediante el fork DendriteLabs/llama.cpp en el commit 40e2018879d328e41cb0695ecaa862755172612c (llama.cpp estandar no ejecuta el modelo). Compilacion con `-DGGML_CUDA=ON` y arranque con `llama-server -m Ingot-LIV-27B.gguf -ngl 99 -fa on --jinja`. No hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: ver tabla de benchmarks. El drafter DFlash 2 mejora el decode ~1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LIV-27B | 26.895.998.464 | no disponible | KL 0,06471 frente al profesor; 137 tok/s en RTX PRO 6000 Blackwell | no disponible | GGUF en Hugging Face, requiere fork Dendrite de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor / Genesis) | ~27B (no confirmado en detalle) | no disponible | 142 tok/s en RTX 5090 (PQ2_0, reportado por PrismML) | no disponible | GGUF en Hugging Face |
| dendriteholdings/Ingot-genesis-27B-Q2 | ~27B | no disponible | no disponible | no disponible | GGUF en Hugging Face, mismo layout y tokenizer |
| dendriteholdings/Ingot-27B-DFlash2 (drafter) | no disponible | no disponible | Acelera el decode ~1,8x en greedy | no disponible | GGUF Q8_0 en Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica permiso de uso comercial ni condiciones de redistribucion; hay que contactar con el autor antes de usarlo en produccion.
- Idiomas no declarados: se desconoce la cobertura multilingue real.
- Requiere un fork no estandar de llama.cpp (DendriteLabs, commit 40e2018); llama.cpp stock no ejecuta el modelo, lo que limita su integracion en pipelines que dependan de versiones oficiales.
- El proyector multimodal disponible se entreno para Genesis, no para estos pesos; la calidad de imagen no esta probada y la evaluacion de Ingot solo puntua el modelo de texto.
- La metrica de calidad publicada es unicamente la divergencia KL frente al profesor; no hay evaluaciones independientes de razonamiento, codigo o matematicas, por lo que el riesgo de alucinacion y los sesgos no estan caracterizados.
- Los pesos son una cuantizacion Q2 (baja precision) de un modelo ternario: cabe esperar degradacion frente al profesor BF16, aunque no se cuantifica por tarea.
- El modelo es un espejo de una submission de minero sin curaduria editorial ni soporte del autor; no hay historial de mantenimiento (0 descargas, 0 likes en el momento de la consulta).
- La decodificacion especulativa anade ~6 GB de VRAM y su ganancia depende del modo de muestreo (1,8x en greedy frente a 1,3-1,4x con sampling).
- No se documentan longitudes de contexto soportadas ni limites de la atencion lineal, dato critico para planificar despliegues con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LIV-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Layout y tokenizer de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificacion especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
