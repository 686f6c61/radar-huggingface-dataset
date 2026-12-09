# dendriteholdings/Ingot-XX-9B-Q2

## Resumen

Ingot-XX-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de Prism ML Ternary Bonsai 2 9B y conserva sus codigos ternarios, mientras que el resto de pesos ha sido reajustado por el minero para acercar la distribucion de salida a la de Qwen3.5-9B, el profesor de referencia.

La relevancia es doble. Por un lado, demuestra una via de compresion extrema: los pesos se empaquetan a 1,75 bits por peso en el fichero PTQ1_0 (2,00 GB) y a 2,125 bits por peso en el contenedor PQ2_0 (2,42 GB), manteniendo los mismos codigos ternarios. Por otro, ilustra un circuito de evaluacion descentralizada basado en divergencia KL respecto al profesor (0,06133 en su evaluacion ganadora frente a 0,06341 del modelo que desbanca).

El resultado es un modelo conversacional de ~9B con licencia no disponible, idiomas no disponibles y un requisito de tooling muy especifico: no funciona con llama.cpp estandar, sino con el fork de Dendrite de llama.cpp de PrismML en un commit concreto. Es, por tanto, una pieza interesante para investigacion sobre cuantizacion ternaria y para evaluar mecanismos de subasta de modelos, no un modelo listo para produccion generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Prism ML Ternary Bonsai 2 9B), pesos ternarios con escalas fp16 por bloque de 128 pesos |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 a 1,75 bits por peso (2,00 GB) y PQ2_0 a 2,125 bits por peso (2,42 GB); misma codificacion ternaria en ambos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); tambien disponible un pack MLX de 2 bits en dendriteholdings/Ingot-XX-9B-MLX-2bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Prism ML Ternary Bonsai 2 9B, un transformer de ~9B con pesos ternarios organizados en bloques de 128 pesos, cada uno con su propia escala fp16. Sobre esa base, el minero conserva los codigos ternarios originales y reajusta el resto de pesos (las escalas y componentes no ternarios) mediante un proceso de refinamiento orientado a minimizar la divergencia KL entre las distribuciones de siguiente token del modelo y las del profesor BF16 Qwen3.5-9B sobre los tokens de respuesta de cada dominio.

La evaluacion de Ingot mide exactamente eso: KL(profesor || modelo) por token de respuesta, agregando dominios ponderados por su cuota de muestras. El modelo obtuvo 0,06133 frente a 0,06341 del modelo reinante en la misma evaluacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF o DPO; la model card solo documenta el proceso de cuantizacion y refinamiento y la submission de origen (identificador fb958ed1-54ee-4e2c-b21f-0a9e172acb42, hotkey del minero 5ExzWZLebZcjEFL3jQVtBGVs8qNHLRycKhJqPBZaXLQ74ECQ, uid 192).

Un detalle tecnico relevante es la rotacion de Hadamard aplicada en el layout, heredada de dendriteholdings/Ingot-genesis-9B-Q2, y el uso del tokenizer de ese mismo modelo. El repack PTQ1_0 es sin perdida: cada bloque de 128 pesos conserva sus codigos y su escala fp16, y cada peso decodifica al mismo valor que en el fichero PQ2_0 original del minero (el mismo repack aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta multi-turno, presumiblemente heredados de la base Bonsai 2 y del ajuste hacia Qwen3.5-9B, aunque no se documentan evaluaciones especificas.
- Entrada de imagenes opcional: requiere anadir como proyector el vision tower de prism-ml/Ternary-Bonsai-2-9B-gguf (Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf o BF16). La model card advierte que el proyector se hizo para genesis, no para estos pesos, y que la calidad de imagen no esta probada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en cuantizacion ternaria extrema: usar el par PTQ1_0/PQ2_0 para estudiar la perdida de calidad al comprimir a 1,75 y 2,125 bits por peso, comparando la divergencia KL frente al profesor BF16 en dominios controlados.
- Evaluacion de mecanismos de subasta descentralizada: reproducir el pipeline de Ingot (minero cuantiza, validador mide KL) para analizar incentivos, colusion y robustez del sistema con este modelo como referencia ganadora.
- Despliegue en hardware muy limitado: con 2,00 GB en PTQ1_0 y 2,42 GB en PQ2_0, cabe en GPUs de consumo con poca VRAM y en placas integradas, lo que permite experimentar con un modelo de ~9B en entornos donde un BF16 equivalente no entraria.
- Pruebas de inferencia con llama.cpp modificado: validar el fork de Dendrite en el commit 40e2018, medir throughput y latencia con -ngl 99 y --fa on, y comparar el rendimiento de decodificacion entre PTQ1_0 (mas pequeno) y PQ2_0 (mas rapido en GPU).
- Estudio de destilacion hacia un profesor concreto: analizar como el reajuste de pesos no ternarios acerca las distribuciones a Qwen3.5-9B y que dominios mejoran o empeoran respecto a la base Bonsai 2.
- Prototipos conversacionales off-line en Apple Silicon: el pack MLX de 2 bits permite ejecutar el modelo en Macs sin GPU dedicada para demos y pruebas de concepto.
- Analisis de seguridad y alineamiento en modelos derivados: comprobar si el refinamiento hacia el profesor altera sesgos o comportamientos respecto a la base original.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL frente al profesor BF16 en la evaluacion de Ingot:

| Metrica | Este modelo | Modelo reinante que desbanca |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, dominios ponderados | 0,06133 | 0,06341 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para PTQ1_0 y 2,4 GB para PQ2_0 solo en pesos; anadir overhead de contexto KV y buffers de llama.cpp (del orden de 1-3 GB adicionales segun longitud de contexto y batch).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo de texto; el vision tower mmproj anade requisitos adicionales. Para throughput alto, A100 o H100 con -ngl 99 y flash attention.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; tambien en Apple Silicon via el pack MLX de 2 bits.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp de PrismML en el commit 40e2018879d328e41cb0695ecaa862755172612c, compilado con -DGGML_CUDA=ON y ejecutado con llama-server -m ... -ngl 99 -fa on --jinja. llama.cpp estandar no lo ejecuta. vLLM, TGI y Ollama no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que el fichero de 2 bits decodifica mas rapido en GPU que el de 1,75 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits por peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XX-9B-Q2 (este) | ~8,95B | no disponible | GGUF ternario, 1,75-2,125 bpw | no disponible | Hugging Face, requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-gguf (base) | ~9B | no disponible | GGUF ternario (PQ2_0 y PTQ1_0 publicados) | no disponible | Hugging Face, tooling de PrismML |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9B | no disponible | GGUF ternario, mismo layout y tokenizer | no disponible | Hugging Face, mismo fork de llama.cpp |
| Qwen3.5-9B (profesor de referencia) | ~9B | no disponible | BF16 y cuantizaciones estandar | no disponible | Referenciado como profesor en la model card |

La comparacion cuantitativa entre estos modelos solo esta disponible en terminos de KL frente al profesor en la evaluacion de Ingot (0,06133 para este modelo). No hay datos publicados de benchmarks estandar que permitan comparar calidad tarea a tarea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia de la base Prism ML Ternary Bonsai 2 9B.
- Idiomas no documentados: no hay garantia de calidad fuera del idioma o idiomas con los que se entreno la base y el profesor.
- Tooling fragil: depende de un fork concreto de llama.cpp en un commit fijo; actualizaciones del fork o del formato GGUF pueden romper la compatibilidad.
- Vision no validada: el proyector mmproj procede de genesis y la calidad de imagen no esta probada; Ingot solo evalua el modelo de texto.
- Riesgo de alucinacion: al ser un modelo de ~9B con cuantizacion ternaria extrema, la fidelidad factologica puede degradarse respecto al profesor; la metrica KL mide proximidad distribucional, no correccion factual.
- Sesgos: no documentados; heredados potencialmente de la base y del profesor Qwen3.5-9B, sin evaluaciones de sesgo publicadas.
- Sin benchmarks estandar: no hay MMLU, HumanEval ni GSM8K, lo que impide estimar su calidad absoluta en tareas concretas.
- Procedencia: es un espejo de una submission de un minero anonimo en un subnet; la trazabilidad del entrenamiento y de los datos no esta documentada.
- Contexto desconocido: no se especifica la ventana de contexto, lo que complica planificar cargas de trabajo con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XX-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Modelo genesis con el mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XX-9B-MLX-2bit
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
