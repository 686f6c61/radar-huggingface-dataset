# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-7B-Instruct-DbyD-35W-3to5 es una cuantizacion multi-precisión del modelo Qwen2.5-7B-Instruct desarrollada por Drop-by-Drop. Se trata de un checkpoint unico que puede ejecutarse a 3, 4 o 5 bits por peso, donde las precisiones inferiores son prefijos de las superiores, permitiendo cambiar el nivel de cuantizacion en tiempo de ejecucion sin recuantizar el modelo.

El metodo subyacente, Drop-by-Drop (DbyD), emplea codebooks aditivos con codigos de 8 bits, rotacion Block-Hadamard y calibracion por capas, y esta respaldado por el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" aceptado en ICLR 2027. Su relevancia actual radica en que ofrece una alternativa de despliegue flexible que reduce el uso de memoria y los requisitos de VRAM manteniendo una degradacion controlada de la perplejidad, sobre una base instructiva de 7B ampliamente utilizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (Qwen2), cuantizacion aditiva multi-bitwidth |
| Parametros totales | 7B (5.173.163.520 pesos en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (evaluado a esa longitud) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (configurable en un mismo checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decodificador de 7B parametros, y le aplica cuantizacion DbyD: 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, con rotacion Block-Hadamard (bloques de 256 con signos aleatorios). La estructuracion aditiva hace que las representaciones de menor precision sean prefijos de las de mayor, lo que permite operar a 3, 4 o 5 bits sobre un unico archivo de pesos.

La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), de forma capa por capa, sin ajuste fino extremo a extremo. No se dispone de informacion sobre el proceso de instruccion o alineamiento del modelo base en los datos proporcionados.

## Capacidades

- Generacion de texto conversacional en el modelo base instructivo.
- Razonamiento, generacion de codigo y matematicas heredados de Qwen2.5-7B-Instruct (capacidades del modelo base, no verificadas especificamente en esta cuantizacion).
- Cambio dinamico de precision en tiempo de ejecucion (3, 4 o 5 bits) sin recargar pesos, mediante `set_bits`.
- Compatible con `text-generation-inference` y endpoints compatibles.
- Soporte multilingue: no disponible en los datos proporcionados.
- Capacidades especiales (tool calling, agentes, vision, thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs con VRAM limitada: ejecutar a 3 o 4 bits reduce el espacio de pesos y permite servir el modelo en tarjetas donde la version FP16 de 7B no cabe.
- Servidores con presupuesto de memoria variable: el cambio de precision en caliente permite adaptar el modelo a la carga y a la memoria disponible sin recuantizar.
- Investigacion en cuantizacion: punto de partida reproducible para comparar la degradacion de perplejidad entre 3, 4 y 5 bits frente a FP16.
- Prototipado rapido en entornos academicos: el checkpoint puede cargarse con el codebase de DbyD y ejecutarse con cambios minimos.
- Evaluacion de cuantizacion any-precision: util para equipos que estudian el compromiso entre precision, latencia y calidad en una sola familia de pesos.
- Aplicaciones de generacion de texto a bajo coste: cuando el requisito de calidad admite perplejidad ligeramente superior, la variante de 3 bits ofrece menor huella de memoria.

## Benchmarks y rendimiento

| Bits | Bits/weight medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6.86 | 10.40 |
| 5 | 5.01 | 6.93 | 10.50 |
| 4 | 4.01 | 7.27 | 10.91 |
| 3 | 3.01 | 8.44 | 12.38 |

Los datos son de una unica ejecucion; el articulo referenciado contiene la varianza entre ejecuciones, mas metricas y comparativas con metodos del estado del arte. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB de pesos a 3 bits, 4,2 GB a 4 bits y 5,2 GB a 5 bits, mas overhead de activaciones y KV cache para contexto de 4096.
- GPU recomendadas: no disponibles de forma especifica; por consumo de memoria, cabe en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060/4060/4070) en las variantes de 3 y 4 bits.
- Despliegue: transformers con el codebase de Drop-by-Drop (`load_dbyd`), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DbyD-35W-3to5 | 7B | 4096 evaluado | 3/4/5 bits en un checkpoint | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Alternativas de cuantizacion (GPTQ, AWQ, GGUF) | 7B | depende de contexto base | fija por archivo | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad se degrada de forma apreciable a 3 bits (8.44 frente a 6.86 en FP16 en WikiText-2).
- Los resultados proceden de una sola ejecucion; no se ha cuantificado la varianza.
- Las evaluaciones se limitan a contexto de 4096 tokens; el comportamiento a longitudes mayores no esta documentado.
- Requiere el codebase especifico de Drop-by-Drop para la carga; no es un checkpoint plug-and-play con transformers estandar.
- No se documentan sesgos, riesgo de alucinacion ni capacidades multilingues en los datos proporcionados.
- El modelo base puede tener limitaciones propias de Qwen2.5-7B-Instruct no recogidas aqui.
- Licencia Apache 2.0, igual que el modelo base; los pesos han sido modificados por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo: https://arxiv.org/abs/2606.12876
