# DonKon/zero-kl-recirculation-organs

## Resumen

Zero-KL Latent Recirculation Organs es un conjunto de modulos compactos publicados por el usuario DonKon para modelos hibridos Gated-DeltaNet (GDN) y Query-Sparse Attention (QSA) congelados: `Qwen/Qwen4-35B-A3B-FP8` y `Qwen/Qwen3.5-4B`. No es un modelo completo, sino una coleccion de organos de recirculacion latente entrenados con RLVR/GRPO sobre politica, junto con compresiones factorizadas SVD de rango 8, residuales temporales sin matrices y routers Zero-KL.

La propuesta tecnica consiste en inyectar estado latente procedente de capas profundas (por ejemplo, L35 hacia L11 en el modelo de 35B) en capas intermedias sin modificar ningun peso base, de modo que la ganancia se obtiene solo con modulos de entre 5,25 KB y 4,15 MB. El autor reporta mejoras sustanciales en `MATH-500` en modo directo sin razonamiento explicito, asi como reduccion de tokens generados, manteniendo un KL colateral de 0,000000 bits en dominios fuera de distribucion mediante routers que activan los modulos unicamente cuando conviene.

Su relevancia actual es de investigacion en interpretabilidad mecanica y reutilizacion de estado latente: demuestra que el estado profundo de un modelo hibrido puede recuperarse y reinyectarse con coste minimo y sin reentrenar los pesos base, aunque la evidencia se limita a conjuntos de evaluacion pequenos y a un repositorio sin descargas ni validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo: modulos plug-in (organos de recirculacion latente entrenados con RLVR/GRPO, residuales temporales sin matrices y routers Zero-KL) sobre modelos base hibridos GDN + QSA (`Qwen/Qwen4-35B-A3B-FP8` y `Qwen/Qwen3.5-4B`) |
| Parametros totales | Base declarada: `Qwen4-35B-A3B-FP8` y `Qwen3.5-4B`. Modulos: de 4,0 KB a 5,2 MB (organo RLVR de 4,15 MB en 35B; 5,2 MB en BF16 o 207 KB SVD rango 8 en 4B; residual temporal de 5,25 KB; compresiones SVD de 169 KB y 207 KB) |
| Parametros activos | Base con notacion A3B (no disponible el desglose de parametros activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los modelos base se citan en FP8 y los modulos en BF16 y SVD de bajo rango) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio ocupa 0,0 GB y no se detallan ficheros) |

## Arquitectura y entrenamiento

Los modelos base pertenecen a una familia hibrida que combina Gated-DeltaNet (GDN), un mecanismo de estado recurrente con compuerta, y Query-Sparse Attention (QSA). Sobre esos modelos congelados el autor construye organos de recirculacion latente: el estado oculto de una capa profunda (L35 hacia L11 en el 35B, con los cuatro flujos Hyper-Connection) se reinyecta en una capa intermedia mediante una transformacion parametrizada con dos escalares alpha y beta y un presupuesto K de recirculacion. Los organos se entrenan con RLVR mediante GRPO sobre politica, con recompensas de verificacion sobre problemas de matematicas, y tambien se publican versiones sin reentrenamiento obtenidas por compresion SVD de rango 8 del operador aprendido.

La pieza de control es un router Zero-KL de 4,0 KB (L23-S3) que decide si activar la recirculacion segun la tarea, de forma que en dominios fuera de distribucion el KL colateral medido es de 0,000000 bits, frente a 1,200 bits cuando el organo se aplica sin compuerta. El autor reporta una activacion de 664 sobre 664 casos correcta con AUROC de 1,00000 (100 casos de MATH y 100 de MMLU activados y desactivados respectivamente, mas HumanEval e IFBench sin activacion). Se publica asimismo un residual temporal sin matrices (Pure-TR) de 5,25 KB y un router de cuatro clases de 20 KB para el modelo de 4B. El repositorio incluye etiquetas de interpretabilidad mecanica y un analisis de descomposicion causal en cinco vias, que compara el organo entrenado con identidad de recirculacion, ruido gaussiano, inicializacion sin actualizar, estado cero y estado de otro problema, y que atribuye la ganancia de 51 por ciento a un manifold matematico compartido en L35 (eRank de 12,19 en `out.weight`) mas 4 puntos de estado especifico de instancia.

## Capacidades

- Eleva el rendimiento en razonamiento matematico en modo directo con el razonamiento extendido desactivado: en `Qwen4-35B-A3B-FP8` reporta 55 por ciento frente a 29 por ciento en `MATH-500` nivel 4-5 con presupuesto de 640 tokens, y 85 por ciento frente a 80 por ciento sin truncar, con una reduccion del 21,1 por ciento en tokens medios y del 35,8 por ciento en mediana.
- Recupera el nivel de un modelo que razona de forma explicita sin emitir un bloque think: 85,0 por ciento en `MATH-500` nivel 4-5 con la misma precision que la linea base con razonamiento xhigh, con un 35,1 por ciento menos de tokens medios y sin bloque de pensamiento; las etiquetas think explicitas se omiten en modo directo.
- Modulos especificos para el modelo de 4B que pasan de 38,0 a 81,0 por ciento en `MATH-500` con presupuesto de 512 tokens en modo sin razonamiento, superando un LoRA RLVR sin MLP de 55 MB (76,0 por ciento).
- Enrutado selectivo por dominio para evitar degradacion fuera de distribucion: router de 4,0 KB con 100 por ciento de acierto en el enrutado y AUROC de 1,00000, y router de cuatro clases de 20 KB con 95,93 por ciento de precision.
- Mejora simultanea en cuatro dominios (matematicas, generacion de codigo, seguimiento de instrucciones y conocimiento general) con el residual temporal ortogonal de 5,25 KB, sin compuerta.
- Rendimiento neutral en precision cuando el modelo base ya razona de forma explicita: 86,0 frente a 85,0 por ciento en `MATH-500` y 53,3 frente a 53,3 por ciento en `AIME 24+25`, con un 6 a 7 por ciento menos de tokens de pensamiento.
- Soporte de tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.
- Los modelos base pertenecen a la familia Qwen, pero no se detallan en esta ficha capacidades adicionales especificas de ellos.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el repositorio permite estudiar como el estado latente de capas profundas afecta a capas intermedias en arquitecturas hibridas GDN + QSA, con una descomposicion causal de cinco vias y un espacio interactivo de exploracion (qwen-xray-observatory) para inspeccionar la anatomia de pesos y la tomografia de neuronas.
- Razonamiento matematico en produccion con latencia baja: en escenarios donde no se puede pagar un bloque de razonamiento explicito, el organo RLVR de 4,15 MB lleva al modelo de 35B a 55 por ciento en `MATH-500` nivel 4-5 con presupuesto de 640 tokens, frente a 29 por ciento de la linea base, con menos truncamientos.
- Optimizacion de coste por token en inferencia matematica: el modulo reduce un 21,1 por ciento los tokens medios y un 35,8 por ciento la mediana en `MATH-500` sin truncar, por lo que puede desplegarse en la misma GPU para bajar factura de generacion manteniendo o mejorando la precision.
- Puerta de seguridad por dominio en pipelines de LLM: con el router Zero-KL de 4,0 KB se evita aplicar la recirculacion en tareas de conocimiento general, codigo o seguimiento de instrucciones, logrando un KL colateral de 0,000000 bits en MMLU-50 y sin cambios de precision en MMLU-Pro.
- Mejora de modelos pequenos en despliegues locales: en `Qwen3.5-4B`, la compresion SVD de rango 8 (207 KB, sin reentrenamiento) alcanza 80,0 por ciento en `MATH-500` con 512 tokens, adecuada para portatiles y entornos con VRAM limitada.
- Ablacion y validacion de tecnicas de inyeccion de estado: el Pure-TR de 5,25 KB, sin matrices, permite experimentar con residuales temporales en laboratorios de investigacion y comparar contra variantes SVD y RLVR.
- Investigacion reproducible de RLVR/GRPO en modelos congelados: el repositorio ofrece routers y modulos de bajo peso y evaluation con pruebas de McNemar emparejadas, util como base para reproducir o criticar los resultados.

## Benchmarks y rendimiento

Resultados para `Qwen4-35B-A3B-FP8` en modo directo (sin razonamiento explicito), GPU NVIDIA RTX PRO 6000 Blackwell, con lineas de evaluacion ciegas declaradas sin solapamiento (0/500):

| Benchmark | Base 35B | Organo RLVR (4,15 MB) | SVD rango 8 (169 KB) | Prueba emparejada |
|---|---:|---:|---:|---|
| `MATH-500` nivel 4-5, presupuesto 640, n=100 | 29,0 por ciento (570,0 tokens, 71 truncados) | 55,0 por ciento (506,7 tokens, 46 truncados) | 50,0 por ciento (516,4 tokens) | +26/-0 (p = 3,0e-8); SVD +21/-0 (p = 9,5e-7) |
| `MATH-500` nivel 4-5, presupuesto 1536, n=100 | 80,0 por ciento (879,7 medios / 864,5 mediana) | 85,0 por ciento (694,5 / 555,0) | no evaluado | +5,0 puntos, -21,1 por ciento medios y -35,8 por ciento mediana |
| `MMLU-Pro`, presupuesto 640, n=100 | 73,0 por ciento | 73,0 por ciento (routed Zero-KL) | no evaluado | +3/-3 (p = 1,000) |
| `MMLU-50`, KL colateral | 0,000000 bits | 0,000000 bits (routed); 1,200 bits sin compuerta | no aplica | router 664/664 (100 por ciento), AUROC 1,00000 |

Resultados para `Qwen3.5-4B` sin razonamiento explicito (`enable_thinking=False`), `MATH-500`, n=100 (50 de niveles 2-3 y 50 de nivel 4-5):

| Condicion | Base | Organo RLVR (5,2 MB BF16) | SVD rango 8 (207 KB) | Pure-TR (5,25 KB) |
|---|---:|---:|---:|---:|
| Presupuesto 512 | 38,0 por ciento | 81,0 por ciento | 80,0 por ciento | 56,0 por ciento |
| Presupuesto 1536 sin truncar | 88,0 por ciento (725,3 tokens) | 91,0 por ciento (376,1 tokens, -48,1 por ciento) | no evaluado | 92,0 por ciento (nivel 4-5: 86,0 por ciento) |

En la comparacion a cuatro dominios con 664 casos (`MATH`, `HumanEval`, `IFBench`, `MMLU`), con router de cuatro clases de 20 KB (95,93 por ciento) y conexion en caliente de tres modulos, el autor reporta una media macro de 60,11 por ciento (+66/-14, p = 3,0e-9), y el residual temporal ortogonal de 5,25 KB mejora los 4 de 4 benchmarks simultaneamente (+39/-22, p = 0,0396, sin compuerta).

Prueba de estres con razonamiento explicito activado en `Qwen4-35B-A3B-FP8` con `reasoning_effort` en xhigh:

| Benchmark | Base 35B | Organo lr-028 (zero-shot) | McNemar |
|---|---:|---:|---|
| `MATH-500` nivel 4-5, presupuesto 2048, n=100 | 85,0 por ciento | 86,0 por ciento | +4/-3 (p = 1,00) |
| `AIME 24+25`, presupuesto 3584, n=60 | 53,3 por ciento | 53,3 por ciento | +2/-2 (p = 1,00) |

Estas cifras proceden de una unica cuenta y una unica GPU, con un numero reducido de casos, y no constan replicaciones independientes.

## Requisitos de hardware

- Los modulos son plug-in sobre los modelos base, por lo que los requisitos reales de VRAM los marca el modelo base y no el organo: `Qwen4-35B-A3B-FP8` necesita pesos FP8 del orden de decenas de GB y `Qwen3.5-4B` puede ejecutarse en GPU de consumo. No se proporcionan cifras de VRAM en la informacion disponible.
- GPU usada en los experimentos reportados: NVIDIA RTX PRO 6000 Blackwell (G4). No se mencionan A100, H100 ni RTX 4090; se puede inferir que el modelo de 4B es apto para GPU de consumo, pero no hay datos que lo confirmen.
- El organo grande (4,15 MB), las compresiones SVD (169 KB y 207 KB) y los residuales (5,25 KB) tienen un coste de memoria despreciable frente a los pesos base.
- Opciones de despliegue: no disponible. El autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; los datos de coste se expresan en tokens generados, no en tiempo.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Los unicos puntos de referencia son los propios modelos base y un LoRA RLVR sin MLP de 55 MB citado para `Qwen3.5-4B`, que alcanza 76,0 por ciento en `MATH-500` con presupuesto 512 frente a 81,0 por ciento del organo RLVR de 5,2 MB, 80,0 por ciento del SVD de 207 KB y 56,0 por ciento del Pure-TR de 5,25 KB.

| Tecnica de adaptacion sobre `Qwen3.5-4B` | Tamano | `MATH-500` presupuesto 512 | Reentrenamiento de pesos base |
|---|---:|---:|---|
| Base sin adaptacion | modelo completo | 38,0 por ciento | no aplica |
| Organo RLVR | 5,2 MB BF16 | 81,0 por ciento | ninguno |
| SVD rango 8 | 207 KB | 80,0 por ciento | ninguno (compresion) |
| Pure-TR (residual temporal sin matrices) | 5,25 KB | 56,0 por ciento | ninguno |
| LoRA RLVR sin MLP | 55 MB | 76,0 por ciento | ninguno |

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable: no contiene pesos completos, ocupa 0,0 GB y no detalla pipeline ni ficheros. Cualquier uso exige descargar por separado los modelos base de Qwen.
- Inconsistencia documentada: la metadana de Hugging Face declara `base_model: Qwen/Qwen3.5-4B`, mientras que la model card lista tambien `Qwen/Qwen4-35B-A3B-FP8`; conviene verificar que modelo base corresponde a cada modulo antes de integrarlo.
- Los resultados provienen de evaluaciones internas del autor, con muestras de 60 a 100 casos en matematicas y 664 en la prueba a cuatro dominios, en una sola GPU y sin replicacion externa. El repositorio registra 0 descargas y 0 likes en el momento del analisis, por lo que no hay validacion de terceros.
- Los routers Zero-KL declaran un enrutado del 100 por ciento en 664 casos, pero esa cifra mide la separacion de dominios de la evaluacion, no su comportamiento en trafico real ni ante dominios mixtos. El propio autor reporta que sin compuerta el KL colateral sube a 1,200 bits, de modo que la puerta es imprescindible.
- Con razonamiento explicito activado, los modulos no aportan ganancia estadisticamente significativa (p = 1,00 en `MATH-500` y `AIME`); su utilidad se limita sobre todo a la reduccion de tokens.
- La licencia Apache 2.0 cubre el repositorio de modulos, pero el uso comercial de los modelos base hereda las condiciones de la licencia de Qwen, que no se detallan en la informacion disponible.
- No se han publicado datos de sesgos, idiomas soportados, riesgo de alucinacion, cuantizaciones disponibles ni formato de pesos; tamanos de contexto y latencias quedan sin documentar.
- Los resultados en `MMLU-Pro` con el enrutado muestran un efecto nulo (+0,00 puntos, p = 1,000), lo que indica que el modulo no aporta mejora en conocimiento general.
- Las afirmaciones sobre manipulacion de estado interno y su interpretacion causal proceden de un analisis mecanistico del propio autor, no de literatura revisada por pares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DonKon/zero-kl-recirculation-organs
- Espacio interactivo de exploracion (qwen-xray-observatory): https://huggingface.co/spaces/DonKon/qwen-xray-observatory
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base adicional citado en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Papers, blogs, codigo o demos adicionales: no disponible
