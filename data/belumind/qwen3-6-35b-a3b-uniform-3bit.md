# belumind/Qwen3.6-35B-A3B-Uniform-3bit

## Resumen

Qwen3.6-35B-A3B-Uniform-3bit es una cuantización GGUF de 3 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario belumind. Se trata de la variante de pesos completos MoE (34.660.610.688 parámetros totales) del modelo base de la familia Qwen, con 3B de parámetros activos por token y una longitud de contexto de 262.144 tokens en el modelo original. El autor la orienta de forma explícita a generación de código y tool calling, que son las tareas que ha evaluado.

El problema que resuelve es el de desplegar un MoE de 35B en hardware de gama alta doméstica o una GPU de 24 GB. La cuantización uniforme a 3 bits (Q3_K) de todos los expertos enrutados reduce el archivo a 16,52 GB frente a los 36,9 GB del GGUF de 8 bits, sin eliminar expertos ni reentrenar el modelo. Según las mediciones del autor, ese recorte no degrada de forma estadísticamente apreciable la capacidad de código y tool calling.

Es relevante porque demuestra que un MoE con 256 expertos por capa puede cuantizarse de forma agresiva y mantenerse operativo en llama.cpp con alrededor de 24 GB de memoria unificada o VRAM. No obstante, es una build independiente, sin afiliación con Qwen ni con Unsloth, y no se ha validado en contexto largo, modo thinking ni otros idiomas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (transformer MoE), 40 capas, 256 expertos por capa (8 enrutados + 1 compartido por token) |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | 3B (aproximadamente; 8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 262.144 tokens en el modelo base; en este GGUF la ventana depende de la configuración de llama.cpp (el ejemplo del autor usa 32.768) |
| Tipos de cuantizacion | Expertos enrutados en Q3_K uniforme (3 bits); resto de tensores cuantizados en Q8_0 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único: Qwen3.6-35B-A3B-Uniform-Q3_K.gguf, 16,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 40 capas y 256 expertos por capa, de los que 8 se enrutan por token más 1 experto compartido, lo que da 35B de parámetros totales y unos 3B activos. La ventana de contexto del modelo original es de 262.144 tokens. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo fases de RLHF o DPO.

La build de belumind no incluye entrenamiento adicional. Es una cuantización realizada con la herramienta estándar `llama-quantize` de llama.cpp partiendo de un GGUF de 8 bits ya existente de Unsloth, no de los pesos en precisión completa. El autor indica que no se empleó matriz de importancia (imatrix) al cuantizar los expertos a 3 bits, y que no se eliminó ningún experto: los 256 por capa se conservan. La denominación "uniforme" alude precisamente a esa precisión idéntica de 3 bits en todos los expertos enrutados, con el resto de tensores cuantizados en Q8_0.

Como innovación destacable, la propia ficha reporta que el resultado del pipeline de cuantización queda al mismo nivel que la variante UD-Q3_K_M de Unsloth en tareas de código y tool calling, con divergencia KL equivalente en muestras de código (0,0158 en ambas) y ligeramente peor en tool calling (0,0995 frente a 0,0947). No se han documentado innovaciones propias del modelo base en este material.

## Capacidades

- Generación de texto en el dominio de código y tool calling, que es el uso declarado y evaluado por el autor.
- Soporte de tool calling y function calling: el autor ha medido 234 aciertos sobre 270 tareas del Berkeley Function Calling Leaderboard v3.
- Capacidad de agente de programación en un solo paso o multi-paso, con 25 aciertos sobre 68 tareas de BigCodeBench-Hard.
- Modo thinking en el modelo base (etiquetas think); el autor indica que las pruebas se hicieron con thinking desactivado y que ese modo no se ha medido en esta cuantización.
- Capacidad multilingüe: no disponible en esta ficha; no se ha medido.
- Visión, audio e imagen: no incluidas; la build es solo de texto.
- Modo conversacional, según los tags del repositorio.
- Compatible con llama.cpp y con endpoints tipo servidor mediante `llama-server`.

## Casos de uso

- Agentes de programación locales: el modelo puede ejecutarse con `llama-server` y `--jinja` en una GPU de 24 GB, encadenando llamadas a herramientas para editar archivos, ejecutar tests y corregir errores, gracias a que el MoE activa solo unos 3B de parámetros por token.
- Asistentes de desarrollo integrados en el IDE: con la plantilla de chat del modelo base y una ventana ajustada a 16K o 32K, puede autocompletar funciones, generar tests unitarios y explicar código dentro de máquinas de desarrollo con GPU de consumo.
- Servidores MCP y automatización de tareas: su rendimiento en el BFCL v3 permite enrutar funciones o APIs desde lenguaje natural en pipelines internos, por ejemplo para consultar bases de datos o lanzar despliegues.
- Entornos con memoria unificada limitada: con 16,52 GB de archivo puede hospedarse en equipos de 24 GB o más y, si hace falta, desplazar expertos de algunas capas a RAM con `--n-cpu-moe`, lo que permite usarlo en estaciones de trabajo sin GPU dedicada de gran capacidad.
- Evaluación de codebases heredados: el contexto del modelo base (262.144 tokens nominales) permitiría en teoría analizar módulos extensos, aunque el autor advierte que no ha medido el comportamiento en contexto largo.
- Prototipado de herramientas de análisis estático: se puede integrar en una CLI de revisión de código con salida estructurada, validando el soporte de JSON/function calling en la propia infraestructura antes de pasar a un modelo mayor.
- Servicios internos de bajo coste: al ser Apache 2.0 y con solo 16,52 GB en disco, se puede levantar una instancia por usuario o por equipo para tareas repetitivas de generación y clasificación de código.

## Benchmarks y rendimiento

Resultados publicados por el autor con llama.cpp, decodificación greedy y thinking desactivado. Las tareas son subconjuntos graduados con su propio verificador, por lo que no son comparables con las puntuaciones oficiales de los leaderboards.

| Test | Original 8 bits (36,9 GB) | Unsloth UD-Q3_K_M (16,60 GB) | Este modelo (16,52 GB) |
|---|---|---|---|
| Código: 68 tareas de BigCodeBench-Hard | 22 | 23 | 25 |
| Tool calling: 270 tareas de BFCL v3 | 235 | 237 | 234 |
| Total: 338 tareas | 257 | 260 | 259 |

Divergencia KL respecto al original de 8 bits (menor es más cercano), sobre muestras pequeñas de código y tool calling:

| Muestra | Unsloth UD-Q3_K_M | Este modelo |
|---|---|---|
| Código | 0,0158 | 0,0158 |
| Tool calling | 0,0947 | 0,0995 |

El autor señala que las diferencias están dentro del ruido estadístico (p = 0,84 frente al original de 8 bits; p = 1,00 frente a UD-Q3_K_M). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de los benchmarks generales del modelo base en la información disponible. Velocidad: aproximadamente 63 tokens por segundo en una NVIDIA L4 (24 GB) con los expertos de 4 capas en CPU.

## Requisitos de hardware

- VRAM o memoria unificada: 24 GB o más recomendados, según el autor, a partir de un archivo de 15,4 GiB al que hay que sumar contexto, runtime y sistema operativo.
- Equipos de 16 a 18 GB (por ejemplo, un MacBook de 18 GB): expresamente no recomendados, porque no queda margen útil para el contexto y el sistema.
- GPU con menos memoria: pueden mantener los expertos de algunas capas en RAM del sistema (por ejemplo, `--n-cpu-moe 4`), a costa de velocidad.
- GPU utilizada en las pruebas del autor: NVIDIA L4 de 24 GB, con resultado de unos 63 tokens por segundo por petición.
- No se proporcionan estimaciones para A100, H100, RTX 4090 ni otros modelos concretos. Por tamaño de archivo, cabe en cualquier GPU de 24 GB o más y quedaría muy holgada en 48 GB o 80 GB.
- Opciones de despliegue: llama.cpp y llama-server son la vía indicada por el autor. No se mencionan vLLM, TGI ni Ollama. El repositorio está etiquetado como compatible con endpoints.
- Latencia: no disponible salvo el dato de throughput anterior.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resultado en las 338 tareas del autor | Tamaño | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (GGUF 8 bits, Unsloth) | MoE cuantizado 8 bits | 35B totales / 3B activos | 262.144 | 257 | 36,9 GB | Apache 2.0 |
| Unsloth UD-Q3_K_M | MoE cuantizado 3 bits (dinámico) | 35B totales / 3B activos | 262.144 | 260 | 16,60 GB | Apache 2.0 |
| Este modelo (Uniform-3bit) | MoE cuantizado 3 bits (uniforme) | 35B totales / 3B activos | 262.144 (modelo base) | 259 | 16,52 GB | Apache 2.0 |

La comparación con alternativas de otros desarrolladores (por ejemplo, otros MoE abiertos de tamaño parecido) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits cambia la distribución de salida respecto a los pesos originales; el autor recomienda probar la build en las tareas propias antes de depender de ella.
- Las pruebas solo cubren código y tool calling. Contexto largo, modo thinking, otros idiomas y conocimiento general no se han evaluado.
- Las diferencias en los benchmarks publicados están dentro del ruido estadístico; no debe concluirse que esta build sea mejor que el original de 8 bits ni que la de Unsloth.
- Es una build solo de texto: no incluye entrada de imagen ni vídeo.
- Hereda los sesgos y limitaciones del modelo base Qwen3.6-35B-A3B, que no vienen detallados en la información disponible.
- No se usó imatrix al cuantizar, lo que puede penalizar la calidad en dominios distintos de los medidos.
- La versión de llama.cpp debe soportar la arquitectura del modelo base y el flag `--jinja` para aplicar la plantilla de chat correctamente.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor aclara que la build es independiente y no está respaldada por Qwen ni por Unsloth.
- No hay trabajos de validación externos ni métricas de terceros: el repositorio tiene 0 descargas y 0 likes en el momento de consulta.
- La ventana de 262.144 tokens es la del modelo base; en esta cuantización la memoria disponible puede impedir acercarse a ese máximo en hardware de 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/belumind/Qwen3.6-35B-A3B-Uniform-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF de 8 bits de origen (Unsloth): no disponible
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada
