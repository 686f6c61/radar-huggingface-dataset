# dendriteholdings/Ingot-XVIII-9B-Q2

## Resumen
Ingot-XVIII-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se le aproxima. El modelo parte de prism-ml/Ternary-Bonsai-2-9B-gguf, conserva sus códigos ternarios y reajusta el resto de pesos para acercarse al profesor Qwen3.5-9B.

La relevancia del modelo es doble: por un lado demuestra un pipeline de cuantización competitiva medido con divergencia KL frente al profesor (0,06901 en su evaluación ganadora, frente a 0,07117 del modelo que destronó); por otro, sirve como caso práctico de empaquetado ternario extremo (1,75-2,125 bits por peso) en formato GGUF para llama.cpp. No es un modelo entrenado desde cero, sino un refinamiento de pesos sobre una base ternaria existente.

El repositorio incluye dos ficheros GGUF: uno de 2,00 GB a 1,75 bits por peso (repack sin pérdida en formato PTQ1_0) y otro de 2,42 GB a 2,125 bits por peso (los mismos pesos ternarios en contenedor de 2 bits, más rápido de decodificar en GPU). Requiere un fork específico de llama.cpp, no funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ternary Bonsai 2 9B, pesos ternarios) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bits por peso) y PQ2_0 (2,125 bits por peso, contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también disponible un pack MLX 2-bit en repositorio separado |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Ternary Bonsai 2 9B de Prism ML, un transformer con pesos ternarios (códigos ternarios con escala fp16 por bloque de 128 pesos). El proceso de Ingot no reentrena desde cero: el minero conserva los códigos ternarios de Bonsai 2 y reajusta el resto de pesos para minimizar la divergencia respecto al profesor Qwen3.5-9B. La evaluación se realiza midiendo la KL(profesor ‖ modelo) de las distribuciones del siguiente token sobre los tokens de respuesta de cada dominio, ponderando los dominios por su cuota de muestras.

El fichero PTQ1_0 es un repack sin pérdida del fichero original del minero: cada bloque de 128 pesos mantiene sus códigos y su escala fp16, de modo que cada peso decodifica al mismo valor. El autor indica que el mismo repack aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno heredados del profesor Qwen3.5-9B, según la model card.
- Soporte de imágenes mediante el tower de visión de Ternary-Bonsai-2-9B añadido como proyector (mmproj Q8_0 o BF16); la calidad de imagen no está probada para estos pesos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Despliegue en hardware muy limitado: con 2,00 GB en disco y 1,75 bits por peso, el modelo cabe en GPUs de gama baja y en sistemas con poca VRAM, lo que permite servir generación de texto en entornos edge o en portátiles con GPU modesta.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar la degradación de un modelo ternario frente a su profesor mediante métricas KL, comparando los dos empaquetados (PTQ1_0 y PQ2_0) sobre los mismos pesos.
- Evaluación de pipelines de Bittensor/Ingot: útil para replicar la evaluación del validador y verificar que un modelo coronado mantiene la cercanía al profesor declarada (KL 0,06901).
- Prototipado de asistentes conversacionales: el tag conversational y la compatibilidad con endpoints permiten montar un servidor llama-server con `--jinja` para probar diálogos multi-turno sin infraestructura pesada.
- Pruebas de decodificación especulativa o comparativas de velocidad: al ofrecer dos ficheros con los mismos pesos pero distinto contenedor, permite medir el impacto del formato en throughput en GPU (el de 2 bits decodifica más rápido según el autor).
- Experimentos multimodales exploratorios: añadiendo el mmproj de Bonsai 2 se puede probar entrada de imágenes, aunque la calidad no está validada para estos pesos y debe tratarse como prototipo.
- Reproducción de investigación en eficiencia de memoria: el pack MLX 2-bit para Apple Silicon permite estudiar el comportamiento del modelo en hardware de Apple con cuantización de 2 bits.

## Benchmarks y rendimiento

| Metrica | Ingot-XVIII-9B-Q2 | Modelo destronado (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo), menor es mejor | 0,06901 | 0,07117 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica publicada es la divergencia KL frente al profesor Qwen3.5-9B en la evaluación de Ingot.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero PTQ1_0 ocupa 2,00 GB y el PQ2_0 2,42 GB en disco; la VRAM necesaria es del mismo orden más overhead de contexto y KV cache, por lo que cabe en GPUs consumer con 4-6 GB o más.
- GPU recomendadas: cualquier GPU compatible con el fork de llama.cpp con CUDA (`-DGGML_CUDA=ON`); el autor no especifica modelos concretos. Funciona en GPUs consumer modernas y en Apple Silicon vía el pack MLX.
- Cabe en GPU consumer: sí, dado el tamaño de 2,00-2,42 GB de pesos.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp de PrismML, en el commit `61c84bc`. llama.cpp estándar no ejecuta el modelo. Comando: `build/bin/llama-server -m Ingot-XVIII-9B-PQ2_0.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput estimados: no disponibles. El autor solo indica cualitativamente que el fichero de 2 bits decodifica más rápido en GPU que el de 1,75 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVIII-9B-Q2 | 8,95B | no disponible | 1,75 / 2,125 bpw | no disponible | GGUF (fork llama.cpp) y MLX |
| prism-ml/Ternary-Bonsai-2-9B-gguf | ~9B (base) | no disponible | ternario (PQ2_0, PTQ1_0) | no disponible | GGUF en Hugging Face |
| Qwen3.5-9B (profesor) | ~9B | no disponible | BF16 y otras | no disponible | no disponible en la información |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento estándar para comparar de forma cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- No funciona con llama.cpp estándar: requiere el fork de DendriteLabs en el commit exacto `61c84bc`, lo que limita la portabilidad y complica el mantenimiento en producción.
- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial sin consultar el repositorio original y el del modelo base.
- Los idiomas soportados no están documentados.
- La longitud de contexto no está documentada.
- La calidad de la entrada de imágenes no está probada: el mmproj fue creado para genesis, no para estos pesos, e Ingot solo evalúa el modelo de texto.
- Riesgo de alucinación inherente a un modelo de 9B cuantizado a 1,75-2,125 bits por peso; la cuantización ternaria extrema puede degradar la fidelidad en tareas de razonamiento o código.
- Solo se publica una métrica de cercanía al profesor (KL); no hay benchmarks de tareas que permitan estimar el rendimiento real en producción.
- El modelo es un espejo de una submission de minería; el crédito y la responsabilidad del ajuste recaen en el minero y en Prism ML, y no hay garantía de soporte o actualizaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVIII-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
- Pack MLX 2-bit: https://huggingface.co/dendriteholdings/Ingot-XVIII-9B-MLX-2bit
- Modelo de referencia genesis: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
