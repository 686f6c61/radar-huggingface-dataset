# dendriteholdings/Ingot-XLVII-27B-Q2

## Resumen

Ingot-XLVII-27B-Q2 es un modelo de lenguaje de 26.896 millones de parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que mas se le aproxima. El modelo parte de Prism ML Ternary Bonsai 2 27B y conserva sus codigos ternarios, mientras que el resto de pesos han sido reajustados por el minero para acercarlos a Qwen3.8-27B.

La relevancia del modelo es doble: por un lado demuestra un pipeline de cuantizacion competitiva verificable mediante divergencia KL contra el profesor en BF16; por otro, ofrece un artefacto de 27B en formato GGUF que ocupa entre 5,95 GB y 7,21 GB segun el empaquetado, lo que permite ejecutarlo en GPUs de consumo alto con velocidades de decodificacion superiores a 130 tokens por segundo en hardware profesional Blackwell.

El modelo se distribuye exclusivamente en formato GGUF y requiere un fork especifico de llama.cpp (el fork de DendriteLabs sobre el fork de PrismML) en un commit concreto; no funciona con llama.cpp estandar. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (codigos ternarios de Ternary Bonsai 2), atencion lineal y rotacion de Hadamard integrada; detalles completos no disponibles |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bits por peso, 5,95 GB) y PQ2_0 (2,125 bits por peso en contenedor de 2 bits, 7,21 GB); ambos contienen los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-gguf |
| Tamano del repositorio | 13,2 GB |
| Fecha de publicacion | 9 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Ternary Bonsai 2 27B de Prism ML. La model card indica que conserva los codigos ternarios del modelo base y que el minero reajusto el resto de pesos para acercarlos a Qwen3.8-27B. La arquitectura emplea atencion lineal y una rotacion de Hadamard aplicada sobre los pesos, rasgo que el fork de llama.cpp de DendriteLabs fusiona con la actualizacion de estado de la atencion lineal en Metal para acelerar la inferencia. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El proceso de seleccion es la innovacion principal: Ingot evalua cada submission midiendo la divergencia KL entre la distribucion de siguiente token del candidato y la del profesor en BF16, sobre los tokens de respuesta de cada dominio ponderados por su cuota en la muestra. El modelo ganador obtuvo una KL de 0,08213 frente a 0,08378 del rey al que destrono en la misma evaluacion. El empaquetado PTQ1_0 es un reempaquetado sin perdida del archivo del minero: cada bloque de 128 pesos conserva sus codigos y su escala fp16, de modo que cada peso decodifica al mismo valor. El mismo proceso aplicado al archivo PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas especificas, pero la model card menciona el ajuste hacia Qwen3.8-27B como referencia de calidad.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Vision opcional: se puede acoplar la torre visual de Ternary Bonsai 2 27B como proyector multimodal, aunque no fue entrenada para estos pesos y la calidad de imagen no esta verificada.
- Decodificacion especulativa mediante el drafter DFlash 2 (dendriteholdings/Ingot-27B-DFlash2), que acelera la generacion en modo greedy y con muestreo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo alto: con 5,95 GB en PTQ1_0 o 7,21 GB en PQ2_0, el modelo cabe en tarjetas de 8-12 GB de VRAM y permite ejecutar un 27B en hardware de gama alta domestica, algo inviable con pesos BF16.
- Servicio de chat de baja latencia: en una RTX PRO 6000 Blackwell alcanza 137-145 tokens por segundo en decodificacion y 3.865 tokens por segundo de prefill, adecuado para atender conversaciones concurrentes con un solo servidor llama-server.
- Inferencia en estaciones Mac: en un Mac Studio M3 Ultra con el fork de Dendrite se obtienen 56,4 tok/s de decodificacion y 432 tok/s de prefill con PQ2_0, lo que permite prototipado local sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el par de archivos PTQ1_0 y PQ2_0 con identicos pesos ternarios sirve para comparar el impacto del empaquetado en velocidad y memoria manteniendo la calidad constante.
- Investigacion sobre destilacion y alineamiento: la metrica KL contra el profesor permite estudiar cuanto se desvia un fine-tune ternario del modelo de referencia, util para experimentos de compresion extrema.
- Generacion aumentada con recuperacion en entornos con VRAM limitada: el modelo puede actuar como generador en pipelines RAG donde el presupuesto de memoria impide cargar un 27B en BF16, dejando espacio para el indice y el resto del stack.
- Aceleracion con decodificacion especulativa: el drafter DFlash 2 aporta un factor de 1,8x en greedy y 1,3-1,4x con muestreo a cambio de unos 6 GB adicionales de VRAM, util en entornos con GPU de 24 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL contra el profesor:

| Metrica | Ingot-XLVII-27B-Q2 | Rey anterior (misma evaluacion) |
|---|---|---|
| KL(profesor ‖ modelo) | 0,08213 | 0,08378 |

Rendimiento de inferencia medido con llama-bench (tg128 y pp512):

| Hardware | Archivo | Decodificacion (tok/s) | Prefill (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; no se han medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para PTQ1_0 y 7,2 GB para PQ2_0, mas overhead de contexto y KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) como referencia medida; RTX 5090 segun datos de PrismML; cualquier GPU con al menos 8-10 GB de VRAM para el archivo PTQ1_0.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con PTQ1_0, y en 12 GB o mas con PQ2_0, siempre que se use el fork correcto de llama.cpp.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018` (o el fork de PrismML para el modelo base); llama.cpp estandar no ejecuta estos archivos. Se usa `llama-server` con `-ngl 99 -fa on --jinja`.
- Aceleracion opcional: drafter DFlash 2 en Q8_0, que anade unos 6 GB de VRAM y multiplica la velocidad por 1,8 en greedy y 1,3-1,4 con muestreo.
- Latencia y throughput: 137-145 tok/s de decodificacion en RTX PRO 6000 Blackwell; 44-56 tok/s en Mac Studio M3 Ultra segun fork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-XLVII-27B-Q2 | 26,9B | no disponible | GGUF PTQ1_0/PQ2_0 | no disponible | Fine-tune ternario ganador de subnet; requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B | 27B | no disponible | GGUF | no disponible | Modelo base ternario; 142 tok/s en RTX 5090 segun PrismML |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B | no disponible | GGUF | no disponible | Mismo layout y tokenizer; referencia de compatibilidad del fork |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp en un commit concreto; no funciona con llama.cpp estandar ni con la mayoria de runtimes de inferencia habituales (vLLM, TGI, Ollama), lo que limita su integracion en produccion.
- La licencia no esta declarada, por lo que no puede confirmarse el uso comercial.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- La longitud de contexto no esta documentada.
- La cuantizacion ternaria a 1,75-2,125 bits por peso implica una perdida de calidad respecto al profesor BF16; la KL de 0,08213 cuantifica esa brecha pero no se traduce en benchmarks estandar.
- La vision es experimental: el proyector pertenece al modelo genesis y no fue entrenado para estos pesos; la calidad de imagen no esta verificada.
- El modelo procede de una submission de minero en una subnet de Bittensor; no hay garantia de auditoria externa mas alla de la evaluacion KL del validador.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVII-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter especulativo: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit requerido: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector visual Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector visual BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
