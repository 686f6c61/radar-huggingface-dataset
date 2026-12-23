# ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw

## Resumen

SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw es una copia cuantizada de Qwen/Qwen3.5-9B, un modelo de generacion de texto de aproximadamente 9B parametros con arquitectura hibrida de atencion (24 capas de atencion lineal y 8 capas de atencion completa). Lo desarrolla ahrazzle (Moissanite Labs / Foundation-0) como parte de su coleccion de cuantizaciones personalizadas, y aplica un formato propio de cuantizacion en red de Gosset E_8 a 4,5 bits por peso sobre 200 matrices de proyeccion.

El interes de esta ficha es que no es una cuantizacion estandar: introduce un formato de empaquetado propio (`SQ4_E8Y`, 144 bytes por cada 256 pesos) con decodificacion directa a registros sin tablas de busqueda, junto con tecnicas de calibracion como amortiguacion Wishart ridge, realimentacion de error por superbloques ordenados por importancia (act-order) y una guarda AWQ basada en error realizado. El checkpoint pasa de 16,68 GiB en BF16 a 7,43 GiB, con un coste de perplejidad medido de +0,0584 en WikiText-2 y +0,1570 en C4.

Su relevancia practica es doble: permite ejecutar un modelo de 9B en GPUs de gama media o en CPU moderna (hay backend C11 para AVX-512F y AVX2), pero exige un runtime propio, no es compatible con llama.cpp, vLLM ni Ollama sin adaptacion, y el kernel Triton v1 rinde a 11,19 tok/s en H200 hasta que se anada tiling para Tensor Cores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas de atencion lineal + 8 capas de atencion completa |
| Parametros totales | 5.930.791.424 (metadatos del Hub); 6.912.212.992 pesos cuantizables en 200 proyecciones segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SQ4_E8Y (red de Gosset E_8, 144 B / 256 pesos, 4,5000 bpw de payload, 4,5025 bpw efectivos con escalas inversas por canal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors empaquetados en formato SQ4_E8Y propio; requiere runtime incluido (no es BF16 estandar) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del checkpoint | 7,43 GiB (7.973.535.744 bytes) frente a 16,68 GiB en BF16 |
| Compresion | 2,25x sobre el modelo completo; 3,55x en las capas lineales cuantizadas |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | transformers, safetensors, qwen3_5_text, moissanite-labs, pc-wsc, e8-lattice, sq4-e8y, wishart-ridge, awq-guard, gptq, hadamard, qwen3_5, conversational |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5-9B: 24 capas con atencion lineal y 8 capas con atencion completa, lo que reduce el coste de atencion en contextos largos respecto a un transformer denso convencional. La model card cifra en 6.912.212.992 los pesos contenidos en las 200 proyecciones bidimensionales que se cuantizan, y en 864.026.624 el numero total de bloques de red E_8 generados (con 0 violaciones de paridad verificadas).

No hay datos de entrenamiento en la informacion disponible: este checkpoint no se entrena, se cuantiza. El proceso parte de tensores maestros en FP32 y aplica varias tecnicas combinadas: empaquetado en la red de Gosset E_8 (la red mas densa en 8 dimensiones, que agrupa ocho pesos por punto legal y desperdicia menos que redondear peso a peso); coset de suma par con mascara de paridad; amortiguacion Wishart ridge sobre la matriz de calibracion para evitar que las direcciones casi nulas amplifiquen el error fuera de distribucion; realimentacion de error entre superbloques procesados en orden de importancia (act-order), con reordenacion posterior de columnas sin coste de metadatos; y una guarda AWQ que mide el error real de salida de cada capa para varios exponentes de escala en lugar de fiarse de un proxy. El layout de 144 bytes por 256 pesos imita `block_q4_K` para que el decodificador lea bytes directamente a registros, lo que segun la model card reduce la latencia de decodificacion un 56,98% en matrices de 4096x4096 con el backend C11 AVX2.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas think heredadas del modelo base para modos de razonamiento.
- Razonamiento y conocimiento STEM: la model card reporta 72,50% en MMLU STEM (120 preguntas) frente a 70,83% del BF16.
- Recuperacion en contexto largo: 100% (9/9) en Needle-in-a-Haystack segun la model card.
- Capacidad multilingue limitada: la etiqueta de idioma es solo `en`; no hay evidencia de rendimiento en castellano.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documenta vision, audio ni otras modalidades: el pipeline es text-generation.
- Inferencia en GPU (kernel Triton fusionado) y en CPU (backend C11 para AVX-512F y AVX2).

## Casos de uso

- Investigacion sobre cuantizacion de precision reducida: el checkpoint sirve como referencia reproducible para comparar redes E_8 frente a RTN, GPTQ sin amortiguar y AWQ sin guarda, con perplejidades publicadas en WikiText-2 y C4 y splits disjuntos.
- Despliegue en GPU de gama media: con 7,522 GiB asignados y 8,112 GiB de pico en H200, el modelo cabe en tarjetas de 12 GB o 16 GB, lo que permite servir un 9B donde un BF16 de 16,68 GiB no entra.
- Inferencia en CPU de servidor: el backend C11 con AVX-512F y AVX2 permite ejecutar el modelo en maquinas sin GPU, util para entornos de desarrollo o validacion offline.
- Evaluacion de formatos de pesos personalizados: util para equipos que disenan sus propios formatos y quieren un caso real con verificacion de paridad (0 violaciones en 864 millones de bloques) y metricas de latencia.
- Prototipado de asistentes conversacionales en ingles: el pipeline text-generation con etiquetas conversacionales permite montar demos de chat multi-turno, aunque sin garantias de tool calling.
- Analisis de deriva fuera de distribucion: los datos de C4 (13,4363 frente a 13,2793 en BF16) permiten estudiar cuanto degrada una cuantizacion agresiva en dominios distintos al de calibracion.

## Benchmarks y rendimiento

| Metrica | SQ4_E8Y 4.5bpw | BF16 (Qwen3.5-9B) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 8,6010 | 8,5426 | +0,0584 |
| C4 OOD PPL | 13,4363 | 13,2793 | +0,1570 |
| MMLU STEM (120) | 72,50% (87/120) | 70,83% | +1,67 pp |
| Needle-in-a-Haystack | 100% (9/9) | no disponible | no disponible |
| Violaciones de paridad E_8 | 0 de 864.026.624 bloques | no aplica | no aplica |

La model card afirma que la degradacion OOD se reduce un 57,7% frente a GPTQ sin amortiguar y un 76,6% frente a RTN, aunque no se publican las cifras absolutas de esos dos metodos en la informacion disponible. En latencia, el kernel Triton v1 alcanza 11,19 tok/s en H200 hasta que se anada tiling para Tensor Cores; el backend C11 AVX2 reduce la latencia de decodificacion un 56,98% en matrices de 4096x4096 respecto a la implementacion con tablas de busqueda.

## Requisitos de hardware

- VRAM en GPU: 7,522 GiB asignados y 8,112 GiB de pico con el runtime fusionado en Triton sobre H200.
- GPU recomendadas: H200 (medido); por el pico de memoria, cabe en tarjetas de 12 GB o mas, aunque no hay mediciones publicadas en RTX 4090, A100 ni otras.
- GPU de consumo: si, en principio cabe en cualquier GPU con 12 GB o mas de VRAM; no hay datos de rendimiento en consumer GPU.
- CPU: backend C11 incluido para maquinas con AVX-512F y AVX2.
- Opciones de despliegue: runtime propio de Moissanite Labs (kernel Triton fusionado y backend C11); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan empaquetados en SQ4_E8Y y no en BF16 ni GGUF.
- Throughput: 11,19 tok/s en H200 con el kernel Triton v1, pendiente de tiling para Tensor Cores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw | 5,93B (metadatos Hub) | no disponible | SQ4_E8Y propio, 7,43 GiB | Apache 2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.5-9B (BF16) | 9B (nominal) | no disponible | safetensors BF16, 16,68 GiB | Apache 2.0 | Hugging Face, transformers |
| Cuantizaciones GPTQ/AWQ 4-bit de Qwen3.5-9B | 9B (nominal) | no disponible | GPTQ/AWQ, ~5-6 GiB estimado | Apache 2.0 | Hugging Face, vLLM/transformers |
| Cuantizaciones GGUF Q4_K_M de Qwen3.5-9B | 9B (nominal) | no disponible | GGUF, ~5-6 GiB estimado | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

La ventaja de este checkpoint es el control fino del error (amortiguacion Wishart, act-order, guarda AWQ) y un formato orientado a decodificacion directa a registros; la desventaja es la falta de compatibilidad con el ecosistema estandar de inferencia y un throughput GPU todavia bajo en la version v1 del kernel.

## Limitaciones y advertencias

- Requiere el runtime propio de Moissanite Labs: los pesos estan empaquetados en SQ4_E8Y y no se cargan con transformers, llama.cpp, vLLM u Ollama sin adaptacion.
- Throughput GPU limitado: 11,19 tok/s en H200 con el kernel Triton v1, muy por debajo de lo esperable en un modelo de 9B cuantizado con kernels maduros, hasta que se implemente el tiling para Tensor Cores.
- Coste de calidad medible: +0,0584 de perplejidad en WikiText-2 y +0,1570 en C4 respecto a BF16; el modelo no es equivalente al original.
- Solo ingles: la etiqueta de idioma es `en` y no hay evaluaciones en castellano ni en otros idiomas.
- Sin datos de tool calling, agentes ni contexto maximo: no se debe asumir soporte de function calling ni una ventana de contexto concreta.
- Riesgo de alucinacion no evaluado: no hay benchmarks de veracidad ni de tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los terminos de Qwen/Qwen3.5-9B y las obligaciones de atribucion.
- Modelo de bajo uso (135 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria extensa ni issues conocidos documentados.
- Las cifras de parametros no coinciden entre metadatos del Hub (5.930.791.424) y la model card (6.912.212.992 pesos cuantizables); conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw
- Variante relacionada: https://huggingface.co/ahrazzle/Qwen3.5-9B-E8Y-PCWSC-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio Moissanite Quant: https://github.com/Moissanite-Labs/quant
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
