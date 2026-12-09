# dendriteholdings/Ingot-XXII-9B-Q2

## Resumen

Ingot-XXII-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que mas se aproxima a el. El modelo parte de prism-ml/Ternary-Bonsai-2-9B-gguf (un modelo ternario de Prism ML) y el minero ha reajustado los pesos no ternarios para acercar la salida del modelo a Qwen3.5-9B, que actua como profesor de referencia.

La relevancia del modelo es doble. Por un lado, demuestra un pipeline de destilacion por cuantizacion competitiva: los codigos ternarios se mantienen y el resto de pesos se reentrena para minimizar la divergencia respecto al profesor. Por otro, ofrece un empaquetado extremadamente compacto: 2,00 GB a 1,75 bits por peso (PTQ1_0) y 2,42 GB a 2,125 bits por peso (PQ2_0), ambos con los mismos pesos ternarios.

El modelo es de proposito general para generacion de texto, con soporte opcional de entrada de imagen mediante la torre de vision de Ternary-Bonsai-2-9B, y esta pensado para ejecutarse en llama.cpp. No es un modelo de proposito comercial listo para produccion sin validacion previa: la licencia no esta declarada, el formato requiere un fork especifico de llama.cpp y no se han publicado benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (derivado de Ternary-Bonsai-2-9B), pesos ternarios con escalas fp16 por bloque de 128 pesos |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bits por peso), PQ2_0 (2,125 bits por peso en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); tambien disponible en MLX 2-bit para Apple Silicon |
| Tamano del repositorio | 4,4 GB |
| Bits por peso | 1,75 (PTQ1_0) / 2,125 (PQ2_0) |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-gguf |
| Profesor de destilacion | Qwen3.5-9B (segun la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary-Bonsai-2-9B: un transformer con pesos ternarios (valores en {-1, 0, +1}) y escalas fp16 por bloque de 128 pesos, con rotacion de Hadamard aplicada a las activaciones. El minero de Ingot no modifica los codigos ternarios, sino que reajusta el resto de pesos (escalas y parametros no ternarios) para acercar la distribucion de salida del modelo a la del profesor Qwen3.5-9B.

El criterio de seleccion en Ingot es la divergencia KL entre las distribuciones de siguiente token del profesor BF16 y del modelo candidato, medida sobre los tokens de respuesta de cada dominio y ponderada por la proporcion de muestras de cada dominio. El modelo ganador obtuvo KL = 0,05654 frente a 0,05840 del rey al que destrono en la misma evaluacion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El empaquetado PTQ1_0 es un reempaquetado sin perdida del archivo original del minero: cada bloque de 128 pesos conserva sus codigos y su escala fp16, y cada peso decodifica al mismo valor.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno: el modelo esta disenado para conversacion, aunque no se detalla el soporte de modo thinking.
- Entrada de imagen opcional: se puede anadir la torre de vision de Ternary-Bonsai-2-9B como proyector (mmproj en Q8_0 o BF16) para entrada multimodal. La calidad de imagen no esta validada para estos pesos.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales: pesos ternarios de muy bajo coste de almacenamiento (1,75-2,125 bits por peso) y ejecucion en llama.cpp con fork especifico.

## Casos de uso

- Despliegue en hardware muy limitado: con 2,00-2,42 GB de pesos, el modelo cabe en GPUs de gama baja y en sistemas con poca VRAM, lo que permite servir generacion de texto en entornos edge o en portatiles con GPU integrada.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar la relacion entre bits por peso, divergencia KL respecto a un profesor BF16 y calidad percibida, gracias a la metrica KL publicada.
- Experimentacion con Bittensor e Ingot: util para mineros y validadores que quieran inspeccionar una submission ganadora, comparar empaquetados PTQ1_0 y PQ2_0 o reproducir la evaluacion con el commit exacto de llama.cpp.
- Prototipado de asistentes conversacionales de bajo coste: el modelo puede gestionar dialogos multi-turno en entornos de desarrollo donde el coste de GPU es critico, siempre que se valide la calidad en el dominio concreto.
- Pruebas de pipelines multimodales ligeros: anadiendo el mmproj de Ternary-Bonsai-2-9B se puede experimentar con entrada de imagen en llama.cpp, aunque la calidad no esta garantizada para estos pesos.
- Educacion y demos: el reducido tamano del archivo facilita distribuirlo en talleres, demos y entornos docentes donde no hay acceso a GPUs de datacenter.
- Benchmarking de forks de llama.cpp: permite evaluar el rendimiento del fork de DendriteLabs frente a llama.cpp estandar en tareas de decodificacion ternaria.

## Benchmarks y rendimiento

La model card solo publica la metrica de divergencia KL frente al profesor, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Ingot-XXII-9B-Q2 | Rey anterior (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) | 0,05654 | 0,05840 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para el archivo PTQ1_0 y 2,4 GB para el PQ2_0, mas overhead de contexto y del servidor llama.cpp (tipicamente 1-3 GB adicionales segun longitud de contexto y batch).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo en solitario; para el modo multimodal hay que sumar el proyector de vision.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090, etc.), asi como en Apple Silicon mediante el paquete MLX 2-bit.
- Opciones de despliegue: llama.cpp con el fork de DendriteLabs (commit 40e2018), compilado con -DGGML_CUDA=ON; llama-server con -ngl 99 -fa on --jinja. No funciona con llama.cpp estandar. Para Apple Silicon, MLX.
- Latencia y throughput estimados: no disponibles. El archivo PQ2_0 decodifica mas rapido en GPU que el PTQ1_0 segun la model card, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XXII-9B-Q2 | 8,95 B | no disponible | GGUF, 1,75-2,125 bpw | no disponible | Hugging Face (dendriteholdings) |
| prism-ml/Ternary-Bonsai-2-9B | 9 B (aproximado) | no disponible | GGUF ternario (PTQ1_0, PQ2_0) | no disponible | Hugging Face (prism-ml) |
| dendriteholdings/Ingot-genesis-9B-Q2 | 9 B (aproximado) | no disponible | GGUF, mismo layout | no disponible | Hugging Face (dendriteholdings) |

La comparacion con modelos de pesos completos de 9B (por ejemplo, familias tipo Qwen o Llama) no es directa: Ingot-XXII-9B-Q2 opera a 1,75-2,125 bits por peso, un regimen de cuantizacion extrema que prioriza tamano y coste de inferencia sobre calidad absoluta. No se dispone de datos de rendimiento comparables en benchmarks estandar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base antes de usarlo en produccion.
- Requiere un fork especifico de llama.cpp (DendriteLabs, commit 40e2018); no funciona con llama.cpp estandar, lo que complica el mantenimiento y la integracion en pipelines existentes.
- La evaluacion se limita a una metrica de divergencia KL frente al profesor; no hay benchmarks de calidad (razonamiento, codigo, matematicas) publicados, por lo que el rendimiento real en tareas concretas es incierto.
- Riesgo de alucinacion: al ser una destilacion por cuantizacion de un modelo ternario, la fidelidad factual puede degradarse respecto al profesor BF16; no hay datos sobre tasas de alucinacion.
- Idiomas no declarados: no se garantiza un rendimiento multilingue solido; hay que validar el idioma objetivo.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin medirla empiricamente.
- La entrada de imagen usa un proyector disenado para otro modelo (genesis) y no esta validada para estos pesos; la calidad multimodal es desconocida.
- El modelo base es un modelo ternario de un autor externo (Prism ML); los sesgos heredados del dataset de entrenamiento original no estan documentados.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni senales de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXII-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Version MLX 2-bit: https://huggingface.co/dendriteholdings/Ingot-XXII-9B-MLX-2bit
- Modelo predecesor (Ingot-genesis-9B-Q2): https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
