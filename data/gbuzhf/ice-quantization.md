# gbuzhf/ICE-quantization

## Resumen

ICE (Isolation of Compounding Error) es un método de asignación de bits para cuantización de checkpoints de modelos Mixture-of-Experts (MoE) dispersos, publicado como informe técnico y repositorio de evidencias por Gökhan Buz (gbuzhf). No se trata de un modelo de lenguaje entrenado, sino de una metodología de cuantización orientada al ecosistema GGUF y a llama.cpp, que clasifica cada tensor según cómo se propaga su error en lugar de minimizar una única métrica de error ponderado por matriz de importancia para todos los tensores por igual.

La aportación central es una taxonomía en cuatro clases: DISCRETE (el error invierte un argmax y cambia el cómputo), RECURRENT (el error entra en un estado con decaimiento y se compone a lo largo de la secuencia), CACHED (el error se escribe en la caché KV y lo releen todos los tokens posteriores) e INSTANT (el error afecta solo al token actual). Las tres primeras clases representan el 0,14 % de los parámetros del modelo de referencia, por lo que se congelan en F32 o F16 y el presupuesto de bits se concentra en la cuarta.

El trabajo se valida sobre Ornith-1.5-35B-A3B, un MoE disperso de 35 000 millones de parámetros totales, con resultados medidos en divergencia KL frente al checkpoint bf16 sobre WikiText-2. El repositorio incluye el informe técnico, las recetas de cuantización por tier (12G a 25G), los registros crudos de llama-perplexity y sumas de verificación SHA-256. La licencia es Apache 2.0 y el repositorio es de documentación, sin pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Método de cuantización (asignación de bits por clase de propagación de error) para modelos transformer MoE dispersos; no es un modelo |
| Parametros totales | No aplica al método; modelo de referencia Ornith-1.5-35B-A3B con 35 000 millones (aproximado por nomenclatura) |
| Parametros activos | No disponible (MoE disperso; ratio de activación no especificado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tiers ICE de 12G, 15G, 19G, 21G, 23G y 25G; tensores congelados en F32 (DISCRETE, RECURRENT) y F16 (CACHED); resto en cuantización de biblioteca GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (recetas de tipos de tensor para llama.cpp); sin pesos publicados en el repositorio |

## Arquitectura y entrenamiento

El método opera sobre checkpoints MoE dispersos y parte de una observación sobre los cuantizadores GGUF existentes: todos minimizan el error de salida de cada tensor ponderado por la matriz de importancia para el token actual. ICE sostiene que ese objetivo es correcto solo para tensores cuyo error muere con el token (clase INSTANT) y erróneo para los otros tres tipos. La clasificación se aplica tensor a tensor y determina un tratamiento diferenciado: precisión exacta en F32 para tensores DISCRETE y RECURRENT, casi exacta en F16 para CACHED, y el presupuesto restante para los INSTANT.

El informe formula cuatro leyes empíricas. La ley de dispersión establece que un bit en el núcleo siempre activo equivale a E/k bits en el banco de expertos, con valor medido de 31,8 frente a 32 predicho. La ley de convexidad indica que el error cae como 4^-b, lo que limita la ganancia de la asignación inteligente a +0,139 bpw y aconseja elegir el intervalo de tipos más estrecho a igualdad de media (penalizaciones medidas de +16,6 % y +7,0 % al ensanchar). La ley de colocación cuantifica el criterio shallow-first en aproximadamente −8,5 % de KLD por bpw de diferencia, con inversión por debajo de 0,47 bpw, y perfil de profundidad en U medido como g(t) ≈ exp(−t/9,95). La ley del suelo es epistémica: el límite se ajusta en k₀ = 0,0205 y 0,0219 con dos arneses independientes y se confirma con una sonda directa en 0,018297.

La versión ICE 2.0 añade reparación de expertos preservando el formato y una imatrix emparejada al dominio (Sangreal), con recetas ICE 1.6 y una escalera de 12G a 25G. Frente a ICE 1.6, la comparación emparejada reporta reducciones de KLD en código de entre −4,5 % y −17,5 % en todos los tiers. No se documenta entrenamiento del modelo de referencia ni datos de RLHF o DPO, ya que el objeto del informe es el procedimiento de cuantización.

## Capacidades

- Asignación de bits por tensor según clase de propagación de error (DISCRETE, RECURRENT, CACHED, INSTANT).
- Generación de recetas de tipos de tensor compatibles con llama.cpp para un checkpoint MoE dado.
- Congelación selectiva en F32 y F16 de los tensores que propagan error, con coste medido del 0,14 % de los parámetros.
- Producción de una escalera de tiers de tamaño (12G, 15G, 19G, 21G, 23G, 25G) con objetivos de KLD medidos.
- Reparación de expertos preservando el formato en ICE 2.0, con imatrix emparejada al dominio.
- Protocolo de medición reproducible mediante llama-perplexity con divergencia KL sobre WikiText-2.
- Evidencia auditable: registros crudos de medición y sumas SHA-256 de todos los ficheros del repositorio.
- No incluye capacidades de generación de texto, visión, audio, tool calling ni razonamiento de agente, al no ser un modelo.

## Casos de uso

- Cuantización de un MoE disperso para despliegue en llama.cpp: se aplica la receta ICE correspondiente al tier objetivo y se obtiene un GGUF con KLD medido frente al bf16, útil cuando se necesita un tamaño concreto de fichero con garantía de calidad.
- Selección de tier en función del presupuesto de memoria: la escalera de 12G a 25G permite elegir el fichero que cabe en la VRAM o RAM disponible y conocer de antemano su divergencia KL media (por ejemplo, 0,0608 en 19G o 0,0303 en 25G).
- Comparación de cuantizadores en un pipeline de evaluación: el arnés único de llama-perplexity con divergencia KL permite contrastar ICE contra tiers publicados como UD-Q4_K_XL o APEX-I-Quality con el mismo protocolo y el mismo corpus.
- Auditoría de artefactos de cuantización: el repositorio aporta registros crudos y checksums que permiten verificar que las cifras citadas corresponden a las ejecuciones reales, útil en entornos con requisitos de trazabilidad.
- Investigación sobre propagación de error en MoE: las cuatro leyes y los perfiles de profundidad medidos sirven como base para estudiar asignación de bits en arquitecturas con banco de expertos.
- Ajuste de recetas para modelos derivados: la metodología de clasificación tensor a tensor es reutilizable sobre otros checkpoints MoE, aunque las recetas publicadas están atadas a Ornith-1.5-35B-A3B.
- Documentación de decisiones de ingeniería: el informe explica explícitamente los casos en que ICE no gana (UD-Q5_K_S y UD-Q6_K son los dos mejores ficheros medidos), lo que resulta útil para justificar la elección de un tier superior en lugar de uno optimizado.

## Benchmarks y rendimiento

Divergencia KL media frente al checkpoint bf16, medida sobre WikiText-2 con un único arnés para todos los ficheros.

| Tier ICE | Tamano | KLD media | Tier publicado mas cercano | Resultado |
|---|---:|---:|---|---|
| `23G-ICE` | 22,83 GB | 0,0361 | `UD-Q4_K_XL` 23,21 GB / 0,0380 | 0,38 GB más pequeño, 5,0 % mejor |
| `23G-ICE` | 22,83 GB | 0,0361 | `APEX-I-Quality` 23,84 GB / 0,0415 | 1,01 GB más pequeño, 13,0 % mejor |
| `25G-ICE` | 24,84 GB | 0,0303 | `APEX-I-Balanced` 26,28 GB / 0,0345 | 1,44 GB más pequeño, 12,2 % mejor |
| `19G-ICE` | 18,82 GB | 0,0608 | `UD-IQ4_XS` 18,68 GB / 0,0723 | 15,8 % mejor con +0,14 GB |

En la comparación de doce tiers, nueve resultan Pareto-óptimos y tres están estrictamente dominados. El método no supera a los mejores ficheros en la parte alta de la escalera: `UD-Q5_K_S` y `UD-Q6_K` son los dos mejores medidos, hecho que el informe atribuye a la ley 4. El mejor fichero medido queda un 8 % por encima del suelo epistémico ajustado en k₀ = 0,0205 y 0,0219.

## Requisitos de hardware

- El repositorio no contiene pesos: el tamaño del repo es de 0,0 GB y solo aloja documentación, recetas y registros de medición.
- Los requisitos de VRAM dependen del tier elegido para el modelo de referencia: de 12 GB a 25 GB de fichero GGUF, más overhead de contexto y caché KV.
- Para el tier de 19G (18,82 GB) se requiere una GPU de 24 GB o superior, o bien descarga parcial a CPU; los tiers de 12G y 15G son los únicos candidatos realistas para GPU de consumo de 16 GB con cuantización agresiva.
- GPU recomendadas para los tiers altos: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el tier de 19G en adelante.
- Despliegue mediante llama.cpp y llama-perplexity, que son las herramientas citadas en el protocolo de medición; no se documentan integraciones con vLLM, TGI u Ollama.
- No se publican datos de latencia ni throughput en la información disponible.
- El coste de cómputo del método es el de una cuantización GGUF convencional más la clasificación de tensores; no se detalla en la información proporcionada.

## Comparativa con modelos similares

| Metodo | Enfoque | Tamano de referencia | KLD medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICE (este) | Clasificación por propagación de error, 4 clases | 22,83 GB (23G) | 0,0361 | Apache 2.0 | Recetas y evidencia; sin pesos |
| UD-Q4_K_XL | Cuantización Unsloth Dynamic | 23,21 GB | 0,0380 | No disponible | Ficheros GGUF publicados |
| APEX-I-Quality | Cuantización APEX | 23,84 GB | 0,0415 | No disponible | Ficheros GGUF publicados |
| APEX-I-Balanced | Cuantización APEX | 26,28 GB | 0,0345 | No disponible | Ficheros GGUF publicados |
| UD-IQ4_XS | Cuantización Unsloth Dynamic | 18,68 GB | 0,0723 | No disponible | Ficheros GGUF publicados |

La comparación es a igualdad de modelo de referencia (Ornith-1.5-35B-A3B) y de arnés de medición. ICE no compite en el extremo superior de la escalera: `UD-Q5_K_S` y `UD-Q6_K` obtienen mejor KLD que los tiers ICE medidos.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no soporta tool calling. Cualquier uso como modelo de lenguaje es un error de interpretación.
- El repositorio no publica pesos; solo contiene el informe, las recetas y los registros de medición. El tamaño de 0,0 GB lo confirma.
- Las recetas publicadas están atadas a Ornith-1.5-35B-A3B; su transferibilidad a otros MoE no está demostrada en la información disponible.
- ICE no gana en la parte alta de la escalera de tamaños: los tiers UD-Q5_K_S y UD-Q6_K son mejores en KLD, según reconoce el propio informe.
- Tres de los doce tiers comparados están estrictamente dominados y sus recetas no se conservan; solo quedan sus cifras en el informe.
- El suelo de error es epistémico según el autor: el mejor fichero medido está un 8 % por encima de k₀ ≈ 0,0205, de modo que aumentar bits no corrige un prior equivocado.
- Las mediciones se limitan a WikiText-2 con contexto de 2048 y 64 chunks; el comportamiento en otros dominios o longitudes de contexto no está cubierto.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta, lo que indica una validación externa muy limitada.
- No se especifican sesgos, idiomas soportados ni comportamiento multilingüe, al no tratarse de un modelo.
- La licencia Apache 2.0 cubre el material del repositorio; el uso comercial de los ficheros GGUF derivados depende además de la licencia del modelo de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gbuzhf/ICE-quantization
- Perfil del autor: https://huggingface.co/gbuzhf
- Informe técnico ICE v1: https://huggingface.co/gbuzhf/ICE-quantization/blob/main/paper/ICE_Technical_Report.md
- Informe técnico ICE 2.0: https://huggingface.co/gbuzhf/ICE-quantization/blob/main/paper/ICE2_Technical_Report.md
- DOI del informe: https://doi.org/10.57967/hf/11334
- Recetas ICE 1.0: https://huggingface.co/gbuzhf/ICE-quantization/tree/main/appendix/recipes/ICE-1.0
- Recetas ICE 1.6: https://huggingface.co/gbuzhf/ICE-quantization/tree/main/appendix/recipes/ICE-1.6
- Mediciones crudas: https://huggingface.co/gbuzhf/ICE-quantization/tree/main/appendix/measurements
- Sumas de verificación: https://huggingface.co/gbuzhf/ICE-quantization/blob/main/appendix/SHA256SUMS.txt
