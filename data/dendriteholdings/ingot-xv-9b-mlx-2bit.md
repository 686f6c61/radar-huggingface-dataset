# dendriteholdings/Ingot-XV-9B-MLX-2bit

## Resumen

Ingot-XV-9B-MLX-2bit es un modelo de generación de texto derivado de Prism ML Ternary Bonsai 2 9B, un modelo ternario de 9.410.903.280 parámetros totales. Lo publica el usuario dendriteholdings como espejo público de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más próxima a él. No es por tanto un modelo entrenado desde cero, sino un ajuste fino de cuantización sobre Ternary Bonsai 2 cuyo objetivo es acercar la distribución de salida del modelo ternario a la del profesor BF16 Qwen3.5-9B.

El modelo conserva los códigos ternarios del modelo base y reajusta el resto de pesos para reducir la divergencia respecto al profesor. Se distribuye exclusivamente en formato MLX con cuantización afín de 2 bits (códigos ternarios con escala fp16 y sesgo por cada bloque de 128 pesos), lo que da 2,25 bits por peso y un repositorio de 3,46 GB. Está pensado para Apple Silicon y requiere un runtime específico, MTPLX, porque el layout `prism_hadamard_qwen35` no lo carga mlx-lm.

Su relevancia es doble: por un lado documenta un experimento de compresión extrema (2 bits por peso) con métricas de fidelidad frente al profesor; por otro, es un artefacto de un mecanismo de competición descentralizada (Bittensor) en el que la calidad se mide por KL divergence contra un profesor, no por benchmarks convencionales. La información pública disponible es muy limitada: no hay licencia declarada, no se listan idiomas y no se publican resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B vía Ternary Bonsai 2); layout `prism_hadamard_qwen35` con transformada de Hadamard |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits afín MLX: códigos ternarios con escala fp16 y sesgo (-d) por bloque de 128 pesos; 2,25 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 3,46 GB |

## Arquitectura y entrenamiento

El modelo parte de Prism ML Ternary Bonsai 2 9B, que a su vez es una versión ternaria de Qwen3.5-9B. La arquitectura subyacente es un transformer de 9.410.903.280 parámetros, con una torre de visión, config, tokenizer y vectores de signo de Hadamard heredados de Prism ML (`prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`), que la competición no modifica. La innovación técnica central es la cuantización ternaria por bloques: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso decodifica al mismo valor que usa el kernel GGUF del modelo gemelo.

El "entrenamiento" en este caso es el proceso de la subnet Ingot: un minero (hotkey `5Coe42bVMofTRzS518Bj5vNHyrzQ6xSzGeg6wbioMf7TsDmT`, uid 8) reajusta los pesos no ternarios del modelo base para acercarlo al profesor Qwen3.5-9B en BF16. La submission ganadora se convirtió sin pérdida al formato MLX: los códigos ternarios y las escalas se preservan íntegramente. No se dispone de información sobre el volumen de datos de ajuste, la composición del dataset ni si hubo RLHF o DPO; el criterio de selección fue la KL divergence por token de respuesta frente al profesor, ponderada por dominio.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generación de código heredados del profesor Qwen3.5-9B, sujetos a la degradación propia de una cuantización de 2 bits.
- Capacidades multimodales potenciales: el repositorio incluye una torre de visión heredada de Prism ML, aunque la model card no documenta su funcionamiento ni su fidelidad tras la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking: no disponible.

## Casos de uso

- Experimentación con cuantización extrema en Apple Silicon: el modelo permite estudiar el comportamiento de un transformer de 9B a 2,25 bits por peso en hardware de consumo, comparando su salida con el profesor BF16 mediante KL divergence.
- Investigación en competiciones descentralizadas: sirve como referencia reproducible de una submission ganadora de la subnet Ingot, útil para analizar cómo se optimiza la fidelidad a un profesor bajo restricciones de cuantización.
- Evaluación de fidelidad de distribuciones: al publicarse la métrica KL frente al profesor (0,06979 en su evaluación ganadora), puede usarse como banco de pruebas para metodologías de medición de divergencia entre modelos cuantizados y originales.
- Despliegue local en Mac con API compatible con OpenAI: mediante `mtplx serve` se puede levantar un endpoint local para prototipos de generación de texto en equipos Apple Silicon con memoria unificada limitada, gracias a los 3,46 GB de pesos.
- Estudio de la transformada de Hadamard en cuantización: el layout `prism_hadamard_qwen35` y los vectores de signo heredados permiten investigar el efecto de las rotaciones Hadamard en la preservación de información a 2 bits.
- Comparación de runtimes MLX frente a GGUF: el gemelo `Ingot-XV-9B-Q2` corre en el fork de llama.cpp de Dendrite, lo que permite contrastar latencia y fidelidad entre ambas implementaciones sobre los mismos pesos ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica publicada es la KL divergence por token de respuesta frente al profesor BF16, ponderada por dominio:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ este modelo), evaluacion ganadora | 0,06979 |
| KL(profesor ‖ rey anterior), misma evaluacion | 0,07254 |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 3,46 GB en safetensors MLX; el overhead de runtime (activaciones, KV cache) depende de la longitud de contexto, que no se documenta.
- Hardware objetivo: Apple Silicon (tags `apple-silicon`, librería `mlx`); no está pensado para GPU NVIDIA.
- GPU de consumo: cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior, gracias a los 2,25 bits por peso.
- Despliegue: MTPLX (`pip install mtplx`; `mtplx serve --model dendriteholdings/Ingot-XV-9B-MLX-2bit --generation-mode ar --port 8080 --no-auth --yes`), que expone una API compatible con OpenAI. mlx-lm no carga este layout. El gemelo GGUF requiere el fork de llama.cpp de Dendrite.
- Latencia y throughput: no disponibles. El repositorio no incluye cabeza draft MTP, por lo que MTPLX decodifica un token por paso (sin decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XV-9B-MLX-2bit | 9,41 B | no disponible | 2 bits ternario MLX (2,25 bpw) | no disponible | MLX vía MTPLX |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (base) | 9,41 B | no disponible | 2 bits ternario MLX | no disponible | MLX vía MTPLX |
| dendriteholdings/Ingot-XV-9B-Q2 (gemelo GGUF) | 9,41 B | no disponible | 2 bits ternario GGUF | no disponible | llama.cpp fork de Dendrite |
| Qwen3.5-9B (profesor, BF16) | ~9 B | no disponible | BF16 | no disponible | ecosistema estándar |

## Limitaciones y advertencias

- La cuantización a 2,25 bits por peso implica una degradación medible frente al profesor BF16: la KL publicada (0,06979) no es cero y se acumula en generaciones largas.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto y probablemente degradado respecto al profesor.
- No se publica longitud de contexto, por lo que no puede planificarse su uso en tareas de contexto largo sin validación empírica.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni evaluaciones de sesgo.
- Dependencia de un runtime no estándar (MTPLX) y de un layout propietario (`prism_hadamard_qwen35`) no soportado por mlx-lm, lo que limita la portabilidad y el soporte de la comunidad.
- Sin cabeza draft MTP, la decodificación es de un token por paso, con throughput potencialmente bajo en comparación con modelos que usan decodificación especulativa.
- Es un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- La torre de visión se hereda del modelo base pero no se documenta su fidelidad tras el reajuste de pesos del minero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XV-9B-MLX-2bit
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Gemelo GGUF de esta submission: https://huggingface.co/dendriteholdings/Ingot-XV-9B-Q2
- Runtime MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
