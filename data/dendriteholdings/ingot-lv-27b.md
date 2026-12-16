# dendriteholdings/Ingot-LV-27B

## Resumen

Ingot-LV-27B es un modelo de generacion de texto en formato GGUF de 27.000 millones de parametros, publicado por dendriteholdings como espejo publico del modelo ganador de la subred Ingot de Bittensor, una competicion en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia mas fiel al original. El punto de partida (Genesis) es Prism ML Ternary Bonsai 2 27B, un modelo de arquitectura hibrida con componentes de atencion lineal y pesos ternarios.

El modelo es un fine-tune cuantizado (etiquetado como Q2 en la model card) de 26.895.998.464 parametros, con un repositorio de 10,0 GB. Su relevancia practica radica en que demuestra que una cuantizacion de 2 bits puede mantener una divergencia KL de 0,03740 frente al profesor BF16, aproximadamente la mitad que la del modelo que vencio en la misma evaluacion (0,06576), lo que permite ejecutar un modelo de 27B en GPU de consumo con velocidades de decodificacion de 137 tokens/s en una RTX PRO 6000 Blackwell.

No se dispone de informacion sobre licencia, idiomas soportados ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con atencion lineal y rotacion de Hadamard (heredada de Ternary Bonsai 2); detalles completos no disponibles |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2 (etiquetado como "q2 king" en la model card); drafter especulativo Q8_0 opcional; mmproj Q8_0 y BF16 para vision |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-LV-27B.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Prism ML Ternary Bonsai 2 27B, que la model card describe como una familia con atencion lineal y rotacion de Hadamard; el fork de llama.cpp de Dendrite incluye un parche Metal que fusiona la rotacion de Hadamard con la actualizacion de estado de la atencion lineal, lo que confirma la presencia de esos dos componentes. Los pesos son ternarios/cuantizados a 2 bits, con un layout de fichero identico al de los demas modelos "q2 king" de la competicion.

El entrenamiento no fue un preentrenamiento desde cero, sino una cuantizacion optimizada dentro de la subred Ingot: los mineros compiten por producir la cuantizacion cuya distribucion de siguiente token se acerque mas a la del profesor BF16, medido como KL(teacher ‖ model) sobre los tokens de respuesta, ponderada por dominio. La submission ganadora (uid 141) obtuvo KL 0,03740 frente a 0,06576 del rey anterior. No se dispone de informacion sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO. La model card menciona un drafter de decodificacion especulativa DFlash 2 entrenado para esta familia, que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Ternary Bonsai 2, aunque no se documentan resultados especificos.
- Soporte de tool calling y function calling: no documentado explicitamente; el servidor se lanza con `--jinja`, lo que habilita plantillas de chat con herramientas en llama.cpp.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.
- Vision: no es nativa del fichero; puede anadirse el tower de vision de Ternary Bonsai 2 como proyector (`mmproj`), aunque la model card advierte que la calidad de imagen no esta probada para estos pesos.
- Decodificacion especulativa con el drafter DFlash 2 (`--spec-type draft-dflash`).

## Casos de uso

- Despliegue en GPU de consumo: con 10 GB de pesos Q2, el modelo cabe en tarjetas de 16 GB o superiores, permitiendo servir un modelo de 27B en hardware domestico o estaciones de trabajo pequenas, algo inviable con pesos BF16 (mas de 50 GB).
- Generacion de codigo asistida en local: el modelo puede integrarse en un servidor `llama-server` con `--jinja` para exponer una API compatible con OpenAI y usarse como asistente de autocompletado o chat de programacion sin depender de la nube.
- Chat conversacional de baja latencia: los 137 tokens/s de decodificacion en RTX PRO 6000 Blackwell y los 56,4 tokens/s en Mac Studio M3 Ultra permiten conversaciones interactivas fluidas en un unico flujo.
- Servicio de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la infraestructura, y el modelo mantiene una fidelidad alta al profesor BF16 segun la metrica KL.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para investigar cuantizacion extrema (2 bits) y comparar divergencias KL frente a pesos BF16 en tareas de generacion.
- Pipeline con vision opcional: anadiendo el `mmproj` de Ternary Bonsai 2 se puede experimentar con entrada de imagenes en el mismo servidor, aunque la calidad no esta validada.
- Aceleracion mediante decodificacion especulativa: en entornos con VRAM disponible (unos 6 GB extra), el drafter DFlash 2 reduce la latencia percibida en chat de un solo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL frente al profesor BF16:

| Metrica | Ingot-LV-27B | Rey anterior |
|---|---|---|
| KL(teacher ‖ model), evaluacion ganadora | 0,03740 | 0,06576 |

Rendimiento medido con `llama-bench` (`tg128`, `pp512`, `-ngl 99 -fa 1`):

| Hardware | Decode tok/s | Prompt tok/s |
|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | 137 | 3.865 |
| Mac Studio M3 Ultra, fork stock de PrismML (Metal) | 44,5 | 432 |
| Mac Studio M3 Ultra, fork Dendrite con parche Metal | 56,4 | 432 |

La model card cita ademas 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090, dato de Prism ML no medido por los autores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para los pesos Q2; unos 16 GB si se anade el drafter DFlash 2 Q8_0 (unos 6 GB adicionales); el `mmproj` de vision anade espacio segun la variante (Q8_0 o BF16).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, 137 tok/s medidos); RTX 5090 segun el dato de Prism ML para Bonsai 2 (142 tok/s). No se han medido otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM al usar solo el modelo Q2; con drafter o vision conviene disponer de 24 GB.
- Opciones de despliegue: llama.cpp, concretamente el fork de Dendrite de llama.cpp en el commit `40e2018` (el llama.cpp estandar no ejecuta el modelo); `llama-server` con `-ngl 99 -fa on --jinja`. En Mac, el parche Metal del fork mejora la decodificacion de 44,5 a 56,4 tok/s.
- Latencia y throughput: 137 tok/s de decodificacion y 3.865 tok/s de procesamiento de prompt en RTX PRO 6000 Blackwell; con el drafter DFlash 2 la decodificacion mejora aproximadamente 1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LV-27B | 26,9B | no disponible | KL 0,03740 frente al profesor | no disponible | GGUF en Hugging Face |
| Ingot-genesis-27B-Q2 | 27B (mismo layout) | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Prism ML Ternary Bonsai 2 27B | 27B | no disponible | modelo profesor de la comparativa | no disponible | GGUF en Hugging Face |
| Rey anterior de Ingot | 27B (mismo layout) | no disponible | KL 0,06576 | no disponible | no disponible |

Los tres primeros comparten arquitectura y layout de fichero, por lo que las cifras de velocidad son intercambiables dentro del ruido de ejecucion. Ingot-LV-27B se distingue por su menor KL frente al profesor BF16 en la evaluacion de la subred.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar con el autor antes de desplegarlo en produccion.
- No funciona con llama.cpp estandar: requiere el fork de Dendrite en el commit `40e2018`, lo que anade dependencia de un repositorio externo.
- Cuantizacion de 2 bits: aunque la fidelidad al profesor es alta segun la KL, la cuantizacion extrema puede degradar tareas especificas no cubiertas por los dominios de evaluacion de Ingot.
- La evaluacion de Ingot puntua solo el modelo de texto; la calidad con vision (anadiendo el `mmproj` de Ternary Bonsai 2) no esta probada y el proyector se diseno para el modelo genesis, no para estos pesos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion.
- Idiomas y contexto: no se dispone de datos sobre cobertura linguistica ni longitud de contexto, por lo que no se recomienda asumir capacidades multilingues o ventanas largas sin validacion previa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe comunidad ni soporte documentado, lo que reduce la fiabilidad de cara a produccion.
- El drafter especulativo consume unos 6 GB adicionales de VRAM y solo acelera la decodificacion en un unico flujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LV-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Genesis de la competicion: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
