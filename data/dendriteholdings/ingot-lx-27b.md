# dendriteholdings/Ingot-LX-27B

## Resumen

Ingot-LX-27B es un modelo de lenguaje de 27.000 millones de parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 27B (version GGUF) como base y se distribuye como un unico fichero GGUF afinado para inferencia en llama.cpp.

Su relevancia es metodologica mas que de rendimiento bruto: demuestra que una cuantizacion agresiva de tipo ternario puede mantenerse a una divergencia KL de 0,03149 frente al profesor en BF16, ligeramente mejor que la del rey anterior (0,03210) en la misma evaluacion. El modelo no es un lanzamiento de proposito general con documentacion exhaustiva, sino un artefacto de competicion con pesos subidos byte a byte por el minero.

La arquitectura subyacente es la de Ternary Bonsai 2 27B de Prism ML, con atencion lineal y rotacion de Hadamard segun las referencias del propio repositorio, aunque la model card no detalla la configuracion interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Prism ML Ternary Bonsai 2 27B; la model card menciona atencion lineal y rotacion de Hadamard) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2 (fichero unico `Ingot-LX-27B.gguf`, repositorio de 10,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. Lo que si se documenta es que el modelo es un finetune de `prism-ml/Ternary-Bonsai-2-27B-gguf` y que su proceso de generacion consistio en una competicion de cuantizacion en el subnet Ingot de Bittensor: los mineros producen copias cuantizadas del profesor y el validador mide la divergencia KL por token de respuesta frente al profesor en BF16, ponderando dominios por su cuota de muestras.

La metrica reportada de fidelidad es KL(profesor ‖ modelo) = 0,03149 en la evaluacion ganadora, frente a 0,03210 del rey al que supero. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla si la cuantizacion ternaria se aplico con tecnicas de calibracion especificas.

Como innovaciones tecnicas documentadas, el repositorio menciona un fork de llama.cpp de DendriteLabs con un parche Metal que fusiona la rotacion de Hadamard y la actualizacion de estado de atencion lineal para esta familia de modelos, y un drafter de decodificacion especulativa DFlash 2 entrenado para la familia.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion en dominios generales, inferidos de la evaluacion por dominios del subnet, aunque no se detallan cuales.
- Capacidad multimodal opcional mediante el tower de vision de `prism-ml/Ternary-Bonsai-2-27B-gguf` como proyector (`mmproj`), no entrenado para estos pesos y sin calidad verificada.
- Decodificacion especulativa con el drafter `dendriteholdings/Ingot-27B-DFlash2`, que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo.
- Soporte de tool calling y agentes: no disponible en la documentacion.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion ternaria: el modelo sirve como referencia publica de una cuantizacion Q2 que mantiene KL de 0,03149 frente al profesor BF16, util para comparar metodos de compresion en un mismo layout de fichero.
- Inferencia local en GPU de consumo: con 10 GB de repositorio y un unico GGUF, puede desplegarse en tarjetas de 12-16 GB de VRAM mediante el fork de llama.cpp de DendriteLabs, que es el unico que ejecuta el layout.
- Despliegue en estaciones de trabajo Apple Silicon: en un Mac Studio M3 Ultra con parche Metal se miden 56,4 tok/s de decodificacion y 432 tok/s de prompt, adecuado para chat interactivo local.
- Servicio de chat de un solo flujo con baja latencia: en una RTX PRO 6000 Blackwell se alcanzan 137 tok/s de decodificacion a batch 1, suficiente para atencion conversacional en tiempo real.
- Aceleracion mediante decodificacion especulativa: combinado con el drafter DFlash 2 Q8_0 y unos 6 GB adicionales de VRAM, reduce la latencia de generacion en produccion de un solo flujo.
- Entrada de imagenes en prototipos: cargando el `mmproj` de Ternary Bonsai 2 se puede experimentar con entrada visual, aunque la calidad no esta validada y no debe usarse en produccion sin evaluacion previa.
- Investigacion sobre subnets de Bittensor: el modelo documenta un caso real de competicion de cuantizacion con metrica KL, util como estudio de caso de evaluacion descentralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad y fidelidad:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,03149 |
| KL(profesor ‖ modelo), rey anterior | 0,03210 |
| Decodificacion, RTX PRO 6000 Blackwell 96 GB, `tg128` | 137 tok/s |
| Prompt, RTX PRO 6000 Blackwell 96 GB, `pp512` | 3.865 tok/s |
| Decodificacion, Mac Studio M3 Ultra, fork stock | 44,5 tok/s |
| Decodificacion, Mac Studio M3 Ultra, parche Metal Dendrite | 56,4 tok/s |
| Prompt, Mac Studio M3 Ultra | 432 tok/s |
| Decodificacion, Bonsai 2 PQ2_0 en RTX 5090 (dato de PrismML) | 142 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa aproximadamente 10 GB, por lo que se necesita del orden de 10-12 GB de VRAM para cargarlo completo con `-ngl 99`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) con 137 tok/s de decodificacion; PrismML reporta 142 tok/s para el modelo base en una RTX 5090.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM, siempre que se use el fork de llama.cpp de DendriteLabs.
- Opciones de despliegue: llama.cpp mediante el fork `DendriteLabs/llama.cpp` en el commit `40e2018`; llama.cpp estandar no ejecuta el modelo. No se documenta soporte en vLLM, Ollama ni TGI.
- Decodificacion especulativa: el drafter `Ingot-27B-DFlash2-Q8_0.gguf` anade unos 6 GB de VRAM y acelera la generacion 1,8x en greedy y 1,3-1,4x con muestreo.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores, medidos a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LX-27B | 26.896 M | no disponible | KL 0,03149 frente al profesor | no disponible | GGUF en Hugging Face |
| prism-ml/Ternary-Bonsai-2-27B-gguf | no disponible | no disponible | 142 tok/s en RTX 5090 (PQ2_0) | no disponible | GGUF en Hugging Face |
| dendriteholdings/Ingot-genesis-27B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para ninguno de los tres, por lo que la comparativa se limita a fidelidad frente al profesor y velocidad de inferencia.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos conocidos ni riesgo de alucinacion; al ser un finetune de cuantizacion, hereda las limitaciones del modelo base sin evaluacion adicional publicada.
- No se especifican idiomas soportados ni longitud de contexto.
- El modelo solo se ejecuta con el fork de llama.cpp de DendriteLabs en el commit `40e2018`; llama.cpp estandar no lo carga.
- La calidad multimodal no esta verificada: el `mmproj` se creo para el modelo genesis, no para estos pesos, y el subnet solo evalua el modelo de texto.
- El modelo procede de una competicion con cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- El rendimiento en tarjetas distintas de la RTX PRO 6000 Blackwell y el Mac Studio M3 Ultra no esta medido por el autor.
- La fecha de creacion del repositorio es 2026-12-17, posterior a la mayoria de referencias publicas, lo que debe tenerse en cuenta al verificar su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LX-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio genesis: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
