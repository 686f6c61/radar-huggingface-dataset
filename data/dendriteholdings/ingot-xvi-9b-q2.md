# dendriteholdings/Ingot-XVI-9B-Q2

## Resumen

Ingot-XVI-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) distribuido en formato GGUF y derivado por fine-tuning de Prism ML Ternary Bonsai 2 9B. Lo publica dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más próxima a él. El modelo conserva los códigos ternarios del modelo base y reajusta el resto de pesos para acercarse al profesor Qwen3.5-9B.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización extrema: los pesos se empaquetan a 1,75 y 2,125 bits por peso, con ficheros de 2,00 GB y 2,42 GB respectivamente, lo que permite ejecutar un modelo de 9B en hardware muy modesto. Por otro lado, expone un ecosistema de inferencia no estándar: requiere un fork específico de llama.cpp (DendriteLabs) en un commit concreto, porque el formato incorpora una rotación de Hadamard y un layout propios.

El modelo se publica como text-generation conversacional, con soporte opcional de entrada de imagen mediante un proyector multimodal externo. La model card no declara licencia ni idiomas soportados, lo que limita su adopción comercial sin una verificación adicional por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Prism ML Ternary Bonsai 2 9B), pesos ternarios con escalas fp16 por bloque de 128 pesos |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 a 1,75 bits por peso (2,00 GB); PQ2_0 a 2,125 bits por peso en contenedor de 2 bits (2,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también disponible un pack MLX de 2 bits en otro repositorio |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-gguf (fine-tuning) |
| Tamaño del repositorio | 4,4 GB |
| Bits por peso | 1,75 (PTQ1_0) y 2,125 (PQ2_0) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 9B de Prism ML, un transformer cuyos pesos se representan en códigos ternarios con una escala fp16 por cada bloque de 128 pesos. Sobre esa base, el minero de Ingot reajusta los pesos no ternarios para minimizar la divergencia respecto al profesor Qwen3.5-9B. El resultado conserva los códigos ternarios originales y modifica el resto de parámetros, de modo que el fichero final sigue siendo decodificable con el mismo esquema de bloques.

El proceso de selección es competitivo: el validador del subnet mide la KL(teacher ‖ model) de las distribuciones del siguiente token sobre los tokens de respuesta de cada dominio, ponderando los dominios por su peso en las muestras. El modelo ganador obtiene una KL de 0,06978 frente a 0,07253 del modelo que quedó segundo en la misma evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el empaquetado: el fichero PTQ1_0 es un reempaquetado sin pérdida del fichero del minero, y el mismo reempaquetado aplicado al PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

## Capacidades

- Generación de texto conversacional y de respuesta a instrucciones, heredada del modelo base y refinada contra el profesor Qwen3.5-9B.
- Razonamiento y matemáticas: no hay datos específicos publicados en la información disponible; la capacidad queda supeditada al modelo base.
- Generación de código: no verificada de forma independiente en la información disponible.
- Tool calling y function calling: la model card no lo documenta explícitamente; el servidor de llama.cpp se lanza con `--jinja`, lo que habilita plantillas de chat con soporte de herramientas si la plantilla del modelo las define.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no disponible; la model card no declara idiomas.
- Visión: opcional, añadiendo el proyector `Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf` o `Ternary-Bonsai-2-9B-mmproj-BF16.gguf` del modelo base. La calidad de imagen no está probada y el proyector se creó para genesis, no para estos pesos.
- Despliegue en Apple Silicon mediante el pack MLX de 2 bits del mismo autor.

## Casos de uso

- Inferencia en hardware de gama baja: con 2,00 GB en PTQ1_0 o 2,42 GB en PQ2_0, el modelo cabe en GPUs consumer con 4 GB o menos de VRAM y en CPUs con suficiente RAM, lo que permite desplegar un 9B en entornos donde un modelo de ese tamaño en fp16 sería inviable.
- Experimentación con cuantización ternaria: útil para investigadores que quieran medir la degradación de calidad de un 9B a 1,75 bits por peso frente al profesor BF16, usando la métrica KL publicada como referencia.
- Reproducción de evaluaciones de Bittensor/Ingot: el repositorio permite reconstruir el pipeline de validación (fork de llama.cpp en el commit `61c84bc`, ficheros PTQ1_0 y PQ2_0) y comparar la KL obtenida.
- Prototipado de asistentes conversacionales: el modelo se sirve con `llama-server --jinja`, de modo que se puede exponer una API compatible con OpenAI para pruebas de chat multi-turno antes de invertir en un modelo mayor.
- Pruebas de concepto multimodales: añadiendo el proyector del modelo base se puede experimentar con entrada de imagen en un entorno de 9B cuantizado, asumiendo que la calidad no está validada.
- Despliegue en Apple Silicon: el pack MLX de 2 bits permite ejecutar el modelo en portátiles y equipos de sobremesa con chip M-series, útil para demos locales y desarrollo offline.
- Evaluación comparativa de formatos de cuantización: comparar el rendimiento de decodificación del fichero de 1,75 bpw frente al de 2,125 bpw en GPU, dado que la model card indica que el de 2 bits decodifica más rápido en GPU.

## Benchmarks y rendimiento

La única métrica publicada es la divergencia KL respecto al profesor BF16, medida sobre los tokens de respuesta y ponderada por dominio.

| Métrica | Ingot-XVI-9B-Q2 | Modelo que quedó segundo en la misma evaluación |
|---|---|---|
| KL(teacher ‖ model) | 0,06978 | 0,07253 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para el fichero PTQ1_0 (1,75 bpw) y 2,4 GB para el PQ2_0 (2,125 bpw), más el overhead de contexto y del servidor de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo en solitario; para uso con contexto largo o con el proyector de visión conviene disponer de 6-8 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM, dado el tamaño de los ficheros.
- Opciones de despliegue: llama.cpp, pero exclusivamente el fork de DendriteLabs en el commit `61c84bc9aed0f84a59abdedf13bc964fef36b22b`; llama.cpp estándar no ejecuta estos ficheros. Compilación con `-DGGML_CUDA=ON` y ejecución con `llama-server -m <fichero> -ngl 99 -fa on --jinja`. Para Apple Silicon, pack MLX de 2 bits.
- Latencia y throughput estimados: no disponibles. La model card solo señala cualitativamente que el fichero de 2 bits decodifica más rápido en GPU que el de 1,75 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVI-9B-Q2 | 8,95B | no disponible | 1,75 y 2,125 bpw (GGUF) | no disponible | Hugging Face, requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-gguf (modelo base) | ~9B | no disponible | ternaria (PQ2_0/PTQ1_0) | no disponible | Hugging Face, formato propio de Prism |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9B | no disponible | 2 bits (GGUF) | no disponible | Hugging Face, mismo fork |
| dendriteholdings/Ingot-XVI-9B-MLX-2bit | ~9B | no disponible | 2 bits (MLX) | no disponible | Hugging Face, Apple Silicon |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar los términos con el autor y con el modelo base.
- Idiomas no declarados: se desconoce el soporte multilingüe real; la evaluación de Ingot se centra en la fidelidad al profesor, no en cobertura lingüística.
- Longitud de contexto no documentada: no se puede planificar un caso de uso con contexto largo sin medirla empíricamente.
- Compatibilidad restringida: llama.cpp estándar no ejecuta los ficheros; es obligatorio el fork de DendriteLabs en el commit indicado, lo que añade deuda de mantenimiento y riesgo de rotura en producción.
- Calidad multimodal no validada: el proyector de visión procede del modelo base y se creó para genesis; Ingot solo evalúa el modelo de texto.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 1,75 bits por peso puede degradar la fidelidad en tareas de razonamiento largo.
- Sesgos: no documentados; al derivar de un profesor y de un proceso de selección por KL, los sesgos del profesor y del dataset de evaluación se heredan sin análisis publicado.
- Procedencia competitiva: el modelo es una submission de un subnet con incentivos económicos; conviene auditar los ficheros y el proceso de evaluación antes de confiar en las métricas declaradas.
- Fecha de creación futura (2026-12-07) en los metadatos del repositorio, lo que puede indicar artefactos de publicación o de reloj; verificar la integridad de los ficheros descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVI-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XVI-9B-MLX-2bit
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
