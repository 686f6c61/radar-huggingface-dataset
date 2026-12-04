# luvette/Qwen3-0.6B-PLM-Research-Preview

## Resumen

Qwen3-0.6B-PLM-Research-Preview es un experimento de investigacion publicado por el usuario luvette que investiga si un modelo autorregresivo preentrenado puede convertirse en un Parallel Language Model (PLM). El modelo parte de Qwen3-0.6B-Base congelado y anade adaptadores LoRA (r=8) sobre las proyecciones q/k/v/o de las 28 capas, junto con un mapa de alineacion lineal. La idea central es sustituir la generacion token a token por una decodificacion en bloques paralelos mediada por una variable latente auxiliar.

El modelo no es un producto funcional ni una conversion completada: es un registro reproducible de un intento parcialmente exitoso. Segun la propia model card, la capacidad de decodificacion paralela no emerge a esta escala. La version v0.2 reporta una mejora en la reconstruccion R de 1.00 a 1.31, pero una ablacion auxiliar demuestra colapso posterior: el decodificador lee el prefijo, no la variable latente, cuya contribucion a R es de +0.002 con K=2 y queda dentro del ruido con K=8.

La relevancia es metodologica: implementa y verifica el objetivo variacional de PLM (arXiv:2610.26693), la construccion de variables latentes mediante transporte optimo con capacidades exactas y la evaluacion sobre gsm8k test. Todo el entrenamiento cabe en una unica RTX 3070 de 8 GB, lo que lo convierte en un banco de pruebas accesible para estudiar por que la decodificacion paralela no emerge en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA y variable latente auxiliar para decodificacion en bloques |
| Parametros totales | 596 M (modelo base congelado) |
| Parametros activos | no disponible (no es MoE); 3.343.360 parametros entrenables (0,56 %) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 96 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | adaptadores LoRA (15,6 MB) sobre Qwen/Qwen3-0.6B-Base; safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

El modelo implementa el objetivo PLM descrito en arXiv:2610.26693 (ecuaciones 8-9), que descompone la perdida en un termino de encoder equivalente a la perdida autorregresiva, un termino de decoder que reconstruye bloques en paralelo y un termino de alineacion de representaciones (lambda_align con similitud coseno). El encoder es el propio Qwen3 sin modificar ejecutado de forma causal, con la distribucion next-token calculada por chunks de vocabulario para no materializar tensores de 151.943 dimensiones. Los auxiliares son 512 vectores unitarios aleatorios fijos (mas una fila de mascara cero) con asignacion optima bajo restricciones de capacidad mediante `scipy.optimize.linear_sum_assignment`, y offsets ajustados para que la asignacion sea el argmax del score de diagrama de potencias (ecuacion 10).

El decoder reutiliza los mismos pesos de Qwen3 sobre la concatenacion del prefijo y las representaciones latentes, aprovechando la mascara causal estandar de `transformers` para el enmascaramiento por bloques, sin atencion personalizada ni reimplementacion de RMSNorm/RoPE/GQA. El entrenamiento usa LoRA r=8, alpha=16 en q/k/v/o de las 28 capas, fp32 con gradient checkpointing, AdamW con lr 1e-4 a 1e-5 coseno, 200 pasos, batch 2 x 96 tokens y 6 bloques por secuencia. Los datos son gsm8k train (7.473 secuencias), mbpp y hendrycks_math/algebra, totalizando 13.440 secuencias de 96 tokens. El bloque es K=2 en lugar de K=16 del paper para que el objetivo quepa en 8 GB de VRAM. El entrenamiento completo tarda 737 segundos (3,4 s/paso) en una RTX 3070.

## Capacidades

- Generacion de texto autorregresiva mediante el modelo base Qwen3-0.6B-Base subyacente.
- Reconstruccion de bloques de dos tokens condicionada por variable latente (objetivo experimental, no genera en paralelo de forma funcional).
- Razonamiento matematico basico heredado del entrenamiento en gsm8k y hendrycks_math/algebra.
- Generacion de codigo Python a partir de mbpp.
- Calculo de distribuciones next-token con gestion por chunks de vocabulario.
- Asignacion optima con restricciones de capacidad (transporte optimo) como componente interno.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion sobre decodificacion paralela: sirve como banco de pruebas reproducible para estudiar por que la decodificacion en bloques no emerge en modelos de 0,6 B, con scripts de reproduccion y resultados crudos incluidos.
- Estudio de colapso posterior en modelos variacionales: la ablacion auxiliar documentada (contribucion del latente de +0.002 con K=2) permite analizar cuando el decoder ignora la variable latente y recurre al prefijo.
- Experimentacion en hardware de consumo: el entrenamiento completo cabe en una RTX 3070 de 8 GB en 737 segundos, lo que facilita iterar sobre variantes del objetivo sin acceso a clusters.
- Docencia sobre objetivos variacionales: la implementacion explicita de la cota ELBO descompuesta en terminos de encoder, decoder y alineacion sirve como material didactico verificable.
- Evaluacion de metodos de asignacion con capacidades: el uso de `linear_sum_assignment` con redondeo de resto mayor para repartir 512 auxiliares entre los top-128 tokens es reutilizable en otros experimentos de variables discretas.
- Reproduccion de resultados de paper: los tests, tablas auxiliares fijas y scripts permiten verificar las cifras reportadas (R=1.31, ganancia latente 0.000) de forma independiente.
- Analisis de coste de verificacion integrada: la documentacion de v0.3 cuantifica el sobrecoste (0,5 tokens por invocacion, 0,44x de velocidad, 2,3x de ralentizacion) como caso de estudio de compromisos entre verificacion y rendimiento.

## Benchmarks y rendimiento

| Metrica | v0.1 | v0.2 | v0.3 | Referencia |
|---|---|---|---|---|
| Reconstruccion R | 1.00 | 1.31 | no disponible | baseline AR = 1.00 |
| Ganancia latente (K=2) | no disponible | +0.002 | 0.000 | ruido |
| Ganancia latente (K=8) | no disponible | dentro del ruido | no disponible | ruido |
| Velocidad de generacion | sin speedup | sin speedup | 0,44x (2,3x mas lento) | 1x AR |
| Desviacion de asignacion optima | no disponible | 6-27 % | no disponible | optimo geometrico |
| Tiempo de entrenamiento | no disponible | 737 s (200 pasos) | no disponible | 3,4 s/paso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para entrenamiento: 8 GB (una RTX 3070, fp32 con gradient checkpointing).
- VRAM para inferencia: no disponible de forma explicita; el modelo base Qwen3-0.6B-Base en fp16 requiere aproximadamente 1,2 GB, mas overhead de activaciones.
- GPU recomendadas: RTX 3070 o superior para entrenamiento; cualquier GPU con al menos 4 GB para inferencia del modelo base.
- Cabe en GPU de consumo: si, en RTX 3070, RTX 4060 Ti, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (libreria declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica explicitamente que no hay speedup y que la verificacion integrada de v0.3 impone una ralentizacion de 2,3x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-0.6B-PLM-Research-Preview | 596 M (0,56 % entrenable) | no disponible | PLM con latentes y LoRA | apache-2.0 | research preview, sin v1.0 |
| Qwen3-0.6B-Base | 596 M | no disponible | Transformer autorregresivo estandar | apache-2.0 | modelo base estable |
| PLM del paper (arXiv:2610.26693) | no disponible | no disponible | PLM con K=16 | no disponible | referencia academica |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No entrega decodificacion paralela: la capacidad que el metodo deberia producir no emerge a esta escala.
- No entrega ningun speedup de inferencia; la verificacion integrada de v0.3 ralentiza 2,3x.
- Colapso posterior documentado: el decoder lee el prefijo y no la variable latente (ganancia de +0.002 con K=2, dentro del ruido con K=8).
- La metrica "R por encima del baseline" de v0.2 corresponde al nivel de auxiliar constante del paper (R=1.443), por lo que la ganancia latente real es 0.000.
- La asignacion con capacidades exactas se desvia un 6-27 % del optimo geometrico.
- No hay version v1.0 ni se anuncia.
- Entrenado unicamente en ingles; sin capacidades multilingues.
- Entrenado con secuencias de 96 tokens; contexto efectivo muy limitado.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion heredado del modelo base Qwen3-0.6B, agravado por el tamano reducido.
- Licencia apache-2.0 permite uso comercial, pero el estado de research preview desaconseja produccion.
- Solo se publican adaptadores LoRA (15,6 MB); requiere descargar el modelo base por separado.
- No apto para uso en produccion bajo ninguna configuracion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/luvette/Qwen3-0.6B-PLM-Research-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Paper de referencia: https://arxiv.org/abs/2610.26693
- Documentacion de actualizacion v0.2: docs/UPDATE_V0_2.md (en el repositorio)
- Documentacion de actualizacion v0.3: docs/UPDATE_V0_3.md (en el repositorio)
