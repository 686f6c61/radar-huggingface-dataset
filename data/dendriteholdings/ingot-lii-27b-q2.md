# dendriteholdings/Ingot-LII-27B-Q2

## Resumen

Ingot-LII-27B-Q2 es un modelo de lenguaje de 26.900 millones de parámetros distribuido en formato GGUF cuantizado a niveles extremos (1,75 y 2,125 bits por peso). No es un modelo entrenado desde cero, sino un refinamiento del modelo Ternary Bonsai 2 27B de Prism ML, producido por el minero `5HboZvxhT2THUy9wUoWrMXkHjMzKWFL9aeHrs1neoVhrWNz3` (uid 22) en la subred Ingot de Bittensor, un entorno donde los mineros compiten por cuantizar un modelo profesor fijo y el validador premia la copia que más se le aproxima. Este modelo fue coronado como ganador.

La propuesta es relevante porque demuestra que es posible mantener pesos ternarios (códigos de -1, 0 y +1) con escalas fp16 por bloque de 128 pesos y, al mismo tiempo, reajustar el resto de pesos para acercarse al modelo profesor Qwen3.8-27B. El resultado es un modelo de ~27B que ocupa 5,95 GB en su repack PTQ1_0 y 7,21 GB en el contenedor PQ2_0, lo que permite ejecutarlo en GPUs de consumo con velocidades de decodificación de 137-145 tok/s en una RTX PRO 6000 Blackwell.

La arquitectura subyacente hereda las innovaciones de Ternary Bonsai 2, incluyendo atención lineal y rotación de Hadamard, y requiere un fork específico de llama.cpp (DendriteLabs) para su ejecución. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y rotación de Hadamard (heredada de Ternary Bonsai 2) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bpw), PQ2_0 (2,125 bpw, mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 27B de Prism ML, un transformer que emplea pesos ternarios (códigos de -1, 0 y +1) con escalas fp16 por bloque de 128 pesos, junto con atención lineal y rotación de Hadamard. El proceso de Ingot no reentrena el modelo desde cero: el minero conserva los códigos ternarios originales de Bonsai 2 y reajusta el resto de pesos (los que no son ternarios) para minimizar la divergencia respecto al modelo profesor Qwen3.8-27B. La métrica de selección es la divergencia KL entre las distribuciones del siguiente token del profesor y del candidato, promediada sobre los tokens de respuesta de cada dominio y ponderada por la proporción de muestras de cada dominio.

El modelo ganador alcanzó un KL de 0,07586 frente a 0,07704 del rey anterior en la misma evaluación. El archivo PTQ1_0 es un repack sin pérdida del archivo del minero al formato PTQ1_0 de Prism: cada bloque de 128 pesos conserva sus códigos y su escala fp16, y cada peso decodifica al mismo valor. El mismo repack del archivo PQ2_0 de Bonsai 2 reproduce byte a byte el archivo PTQ1_0 publicado por Prism. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el refinamiento.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y `text-generation`, orientado a diálogo multi-turno.
- Razonamiento y generación de código: hereda las capacidades del profesor Qwen3.8-27B, aunque no se detallan evaluaciones específicas.
- Soporte de tool calling: no confirmado explícitamente en la información disponible; el uso de `--jinja` en llama-server sugiere compatibilidad con plantillas de chat que podrían incluir herramientas, pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: el modelo base Bonsai 2 incluye una torre de visión (mmproj) que puede añadirse como proyector, aunque el archivo principal es solo texto y la calidad de imagen no está probada para estos pesos.
- Decodificación especulativa: compatible con el drafter DFlash 2 de Dendrite, que acelera la generación ~1,8x en greedy y ~1,3-1,4x con sampling.

## Casos de uso

- Despliegue en GPUs de consumo: con 5,95 GB (PTQ1_0) o 7,21 GB (PQ2_0), el modelo cabe en GPUs con 8-12 GB de VRAM, permitiendo inferencia local de un modelo de ~27B en hardware asequible.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un coste de memoria muy reducido, adecuado para entornos con recursos limitados donde no se puede desplegar un modelo de 27B en BF16.
- Generación de código en producción: aunque no se confirma tool calling, el modelo puede integrarse en pipelines de generación de código donde el espacio de VRAM es crítico, gracias a su reducido tamaño en disco y memoria.
- Investigación en cuantización extrema: sirve como caso de estudio para evaluar la calidad de modelos ternarios refinados mediante divergencia KL, comparando el rendimiento de PTQ1_0 frente a PQ2_0 en tareas reales.
- Prototipado rápido en Mac: con el fork de Dendrite y el parche Metal, se alcanzan 56,4 tok/s en decodificación en un Mac Studio M3 Ultra, lo que permite iterar en entornos de desarrollo sin GPU dedicada.
- Evaluación de modelos en la subred Ingot: el modelo puede reproducirse y compararse con otros reyes de la subred para estudiar la dinámica de competición y la fidelidad al profesor.
- Despliegue con decodificación especulativa: usando el drafter DFlash 2, se puede acelerar la generación en ~1,8x en modo greedy, adecuado para aplicaciones de chat en tiempo real con presupuesto de VRAM adicional (~6 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad reportada es la divergencia KL respecto al profesor:

| Métrica | Este modelo | Rey anterior |
|---|---|---|
| KL (teacher ‖ model) | 0,07586 | 0,07704 |

Rendimiento de inferencia medido con `llama-bench`:

| Hardware | Archivo | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB) | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB) | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU) | PQ2_0 (fork stock) | 44,5 | 432 |
| Mac Studio M3 Ultra (80-core GPU) | PTQ1_0 (fork stock) | 43,1 | 368 |
| Mac Studio M3 Ultra (80-core GPU) | PQ2_0 (Dendrite fork) | 56,4 | 432 |
| Mac Studio M3 Ultra (80-core GPU) | PTQ1_0 (Dendrite fork) | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6 GB para PTQ1_0 y ~7,2 GB para PQ2_0 (más overhead de contexto y KV cache).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para máximo rendimiento; RTX 5090 reportada por PrismML; cualquier GPU con ≥8 GB de VRAM para el archivo PTQ1_0.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070, etc.), siempre que se use el fork de Dendrite.
- Opciones de despliegue: llama.cpp (fork de DendriteLabs en el commit `40e2018`), llama-server con `-ngl 99 -fa on --jinja`. No es compatible con llama.cpp estándar.
- Latencia y throughput: 137-145 tok/s en RTX PRO 6000 Blackwell; 44-56 tok/s en Mac Studio M3 Ultra; ~142 tok/s en RTX 5090 según PrismML.
- Decodificación especulativa: añadir el drafter DFlash 2 (~6 GB adicionales de VRAM) para ~1,8x de aceleración en greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LII-27B-Q2 | ~26,9B | no disponible | 1,75-2,125 bpw | no disponible | Hugging Face (GGUF) |
| Ternary Bonsai 2 27B (Prism ML) | ~27B | no disponible | ternario (PQ2_0/PTQ1_0) | no disponible | Hugging Face (GGUF) |
| Qwen3.8-27B (profesor) | ~27B | no disponible | BF16 (referencia) | no disponible | no disponible en la información |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); no funciona con llama.cpp estándar.
- Licencia no declarada: no se puede confirmar el uso comercial sin verificar la licencia del modelo base y del refinamiento.
- Idiomas no declarados: no se puede garantizar soporte multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin datos.
- La calidad de imagen con la torre de visión no está probada para estos pesos; el mmproj fue creado para genesis, no para este modelo.
- Riesgo de alucinación inherente a modelos de ~27B cuantizados a 1,75-2,125 bpw; la divergencia KL de 0,07586 respecto al profesor indica una fidelidad razonable pero no perfecta.
- El modelo fue seleccionado por una métrica de divergencia KL, no por benchmarks de tareas; su rendimiento en tareas específicas (código, matemáticas, razonamiento) no está validado.
- El uso de decodificación especulativa añade ~6 GB de VRAM y requiere el mismo fork.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- [Hugging Face: dendriteholdings/Ingot-LII-27B-Q2](https://huggingface.co/dendriteholdings/Ingot-LII-27B-Q2)
- [Modelo base: prism-ml/Ternary-Bonsai-2-27B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf)
- [Repositorio del fork: DendriteLabs/llama.cpp](https://github.com/DendriteLabs/llama.cpp)
- [Commit específico: 40e2018879d328e41cb0695ecaa862755172612c](https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c)
- [Drafter especulativo: dendriteholdings/Ingot-27B-DFlash2](https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2)
- [Modelo genesis: dendriteholdings/Ingot-genesis-27B-Q2](https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2)
- [Proyector de visión: Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf)
- [Proyector de visión BF16: Ternary-Bonsai-2-27B-mmproj-BF16.gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf)
