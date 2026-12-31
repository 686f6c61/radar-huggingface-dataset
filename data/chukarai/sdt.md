# ChukarAI/SDT

## Resumen

SDT (Surgical Dual-Ternary) es una técnica de cuantización post-entrenamiento (PTQ) desarrollada por ChukarAI para modelos de lenguaje pequeños, aplicada en esta ficha sobre la familia Qwen3 (1.7B, 4B y 8B) y sobre Tucy A Chat 4B. El método mantiene la mayor parte de los pesos en un plano ternario de 1,58 bits y añade un segundo plano ternario de forma selectiva ("quirúrgica") en las matrices más sensibles, de modo que la inferencia sigue siendo libre de multiplicaciones: se ejecuta con sumas y restas en lugar de productos.

El interés del trabajo está en el método de asignación de precisión: la cobertura ternaria dual completa se quedaba en KLD 0,32450 y no cruzaba el umbral de 0,3 que se habían fijado como criterio de calidad. La asignación elástica de precisión —que promociona solo las matrices más sensibles a INT4 con GPTQ bajo contabilidad exacta de bytes— cruzó ese umbral con 8 matrices INT4 (KLD 0,29283) y, combinada con lotes elásticos condicionados y destilación de conocimiento validada en sesión nueva, llegó a un archivo final de 866.497.621 bytes con KLD 0,11878 en Qwen3-1.7B, por debajo del Q3_K_S de llama.cpp (867.252.800 bytes, KLD 0,19350).

Es relevante como referencia de ingeniería de cuantización en el extremo de baja precisión para despliegue en dispositivo, pero conviene señalar que el repositorio todavía no publica ningún modelo: contiene el método, las mediciones y las figuras. Además, en el propio informe el SDT queda por detrás de Q3_K_S en velocidad de decodificación en móvil (7,8 tok/s sostenidos frente a 8,7) y en las variantes de 8B (KLD 0,14299 frente a 0,10231 del control en la misma sesión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers de la familia Qwen3 (1.7B, 4B, 8B) y Tucy A Chat 4B cuantizados con SDT (pesos ternarios 1,58 bits + planos duales ternarios + matrices GPTQ INT4) |
| Parametros totales | 1.700M / 4.000M / 8.000M segun el modelo base cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits) con doble plano ternario selectivo, matriz INT4 GPTQ para las matrices sensibles, codificacion entropica rANS sin perdidas y vocabulario comprimido |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo propio empaquetado con rANS; no se indica safetensors ni GGUF. No hay pesos publicados en el repositorio |

## Arquitectura y entrenamiento

SDT es una técnica de cuantizacion post-entrenamiento que no requiere reentrenar el modelo. Sobre un checkpoint ya entrenado se asignan los pesos a un plano ternario (1,58 bits), se añade un segundo plano ternario en las matrices donde la sensibilidad lo exige y, en una tercera fase, se promocionan a INT4 (cuantizado con GPTQ) las matrices seleccionadas por una asignacion elastica bajo contabilidad exacta de bytes ocupados. La decodificacion rANS se emplea como capa sin perdidas para reducir el tamaño de archivo sin alterar pesos ni KLD: el archivo intermedio solo-entropia mantuvo exactamente KLD 0,17190 mientras pasaba de 862.725.635 a 841.791.187 bytes.

El proceso de recuperacion de calidad combina entrenamiento de escalas y normas on-policy, destilacion de conocimiento condicionada por sesion y seleccion de checkpoint sobre datos held-out. En Qwen3-1.7B el archivo final contiene 75 matrices dual-ternarias y 121 matrices INT4. Los datos de entrenamiento del modelo base, el numero de tokens empleados y cualquier fase de RLHF o DPO no se documentan en la informacion disponible. Se descartaron explicitamente, por no aportar mejoras, la correccion de sesgo, la modulacion CAT-Q, la rotacion, Dynamic KL, Stage B STE, la calibracion AYOT, el Hessian de deriva, GPTAQ one-shot, Qronos one-shot y la colocacion de escalas RoleQ.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base cuantizado (Qwen3 o Tucy A Chat).
- Resolucion de preguntas de conocimiento, medida en MMLU sobre 1.140 preguntas.
- Razonamiento matematico de nivel escolar, medido en GSM8K (250 preguntas en la evaluacion de Tucy).
- Inferencia libre de multiplicaciones: las operaciones de peso se reducen a sumas y restas, lo que reduce el coste aritmetico en CPU y movil.
- Despliegue en dispositivo con superficies de decodificacion y prefill medidas (7,8 tok/s y 14/18 tok/s respectivamente en Qwen3-1.7B sobre movil).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el repositorio declara unicamente ingles.

## Casos de uso

- Despliegue de un asistente de texto en telefono o dispositivo: Qwen3-1.7B SDT ocupa 866.497.621 bytes, lo que cabe en memoria de un movil y se ejecuta a 7,8 tok/s sostenidos en decodificacion y 14-18 tok/s en prefill, segun las mediciones del autor.
- Evaluacion de tecnicas de cuantizacion extrema en investigacion: el repositorio documenta el historial completo de KLD (de 0,69633 en las primeras iteraciones a 0,11878 en el archivo final), lo que permite reproducir la curva metodo a metodo con los controles correspondientes.
- Punto de comparacion frente a Q3_K_S en pipelines de llama.cpp: el archivo SDT es 755.179 bytes mas pequeño que el Q3_K_S de 867.252.800 bytes y ofrece menor KLD (0,11878 frente a 0,19350) en Qwen3-1.7B, aunque con menor velocidad de decodificacion en dispositivo.
- Integracion en pipelines de inferencia con CPU y sin unidad de multiplicacion: la naturaleza libre de multiplicaciones del plano ternario permite usar los mismo pesos en hardware modesto, si bien falta publicar el formato de pesos y el runtime.
- Seleccion de checkpoint con metricas held-out: la metodologia descrita (gates de perplejidad y MMLU sobre datos held-out, en sesion nueva) sirve como plantilla de evaluacion para cuantizaciones propias de modelos Qwen3.
- Reduccion de tamaño de artefacto mediante codificacion entropica: la capa rANS recorta 20,9 MB de archivo en el intermedio sin modificar KLD, tecnica reutilizable sobre otros formatos de pesos ya cuantizados.
- Rechazo justificado de variantes de menor KLD: los candidatos de Qwen3-4B con KLD 0,11218 y 0,10998 fueron descartados por los gates de perplejidad y MMLU, lo que documenta que no se debe seleccionar por KLD aislado.

## Benchmarks y rendimiento

| Modelo | Bytes de archivo | KLD desde archivo | Perplejidad (SDT / profesor) | MMLU | Notas |
|---|---:|---:|---|---|---|
| Qwen3-1.7B SDT final | 866.497.621 | 0,11878391880078414 | 23,1654 / 21,1796 | 546/1.140 | 75 duales y 121 INT4; 755.179 bytes por debajo de Q3_K_S (867.252.800 bytes, KLD 0,19350) |
| Qwen3-4B SDT | "firm record file" (sin cifra) | 0,11422 | no disponible | no disponible | Candidatos posteriores con KLD 0,11218 y 0,10998 rechazados por perplejidad y MMLU |
| Qwen3-8B SDT | 3.768.983.619 | 0,14299 | 18,6065 | 740/1.140 | Control Q3_K_S en la misma sesion: KLD 0,10231, perplejidad 11,7603, MMLU 806/1.140 |
| Tucy A Chat 4B SDT | 1.999.928.518 | 0,1538685912854361 (loop2) / 0,14777730145464932 (loop4) | no disponible | 762/1.140 (loop2, frente a profesor 791; retencion 96,33 %) | GSM8K 213/250 frente a 215 del profesor (99,07 %); sin velocidad en movil ni paridad MLX medidas |

| Metrica de despliegue (Qwen3-1.7B) | SDT | Q3_K_S |
|---|---:|---:|
| Decodificacion en movil, sostenida | 7,8 tok/s | 8,7 tok/s |
| Decodificacion en movil, mejor ronda | 9,0 tok/s | 9,8 tok/s |
| Prefill | 14 y 18 tok/s | 12 y 15 tok/s |

Progresion historica de KLD solo con doble plano ternario: 0,69633, 0,43345, 0,40526, 0,38282, 0,38144, 0,35844, piloto GSQ 0,33130 y GSQ completo 0,32450, todos por encima del umbral de 0,3 en 1.7B. La asignacion elastica con 8 matrices INT4 llego a 0,29283.

## Requisitos de hardware

- VRAM estimada para Qwen3-1.7B SDT: ~866 MB de pesos (0,87 GB) segun el tamaño de archivo reportado, mas activaciones y estado KV que la informacion no detalla.
- Qwen3-4B SDT (Tucy A Chat 4B): ~1,999 GB de archivo en disco, con requisito de memoria aproximado de ese orden mas el overhead del runtime.
- Qwen3-8B SDT: ~3,769 GB de archivo.
- GPU recomendadas: no disponible en la informacion proporcionada; las mediciones publicadas son de telefono (decodificacion) y no especifican GPU ni modelo de dispositivo.
- Cabe en GPU de consumo: no confirmado por datos; por tamaño de archivo, las variantes de 1.7B, 4B y 8B quedan por debajo de las capacidades de tarjetas de 4, 8 y 12 GB respectivamente, pero no hay medicion que lo verifique.
- Opciones de despliegue: el repositorio no publica runtime ni pesos; la comparativa de referencia se hace contra llama.cpp/Q3_K_S y se menciona paridad MLX aun no medida para Tucy. vLLM, TGI y Ollama no aparecen en la informacion.
- Latencia y throughput: Qwen3-1.7B en movil, 7,8 tok/s sostenidos y 9,0 tok/s en la mejor ronda en decodificacion; prefill de 14 y 18 tok/s. Tucy: sin medicion de velocidad.

## Comparativa con modelos similares

| Modelo (Qwen3-1.7B) | Bytes de archivo | KLD | Decodificacion en movil | MMLU | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| SDT final | 866.497.621 | 0,11878 | 7,8 sostenido / 9,0 mejor | 546/1.140 | Apache-2.0 (repositorio) | No publicado |
| Q3_K_S | 867.252.800 | 0,19350 | 8,7 sostenido / 9,8 mejor | no disponible | no disponible | Formato GGUF de llama.cpp |

| Modelo (Qwen3-8B) | Bytes de archivo | KLD | Perplejidad | MMLU | Disponibilidad |
|---|---:|---:|---:|---|---|
| SDT | 3.768.983.619 | 0,14299 | 18,6065 | 740/1.140 | No publicado |
| Q3_K_S (control misma sesion) | no disponible | 0,10231 | 11,7603 | 806/1.140 | Formato GGUF de llama.cpp |

Otros metodos de cuantizacion ternaria o de bajos bits que aparecen mencionados en el informe (IQ3_S, GPTAQ, Qronos, GSQ, RoleQ) se citan sin resultados comparables que permitan construir una tabla con numeros: no disponible.

## Limitaciones y advertencias

- No hay modelos publicados en el repositorio: el README declara explicitamente "No model is released in this repository yet". Todo lo disponible son metricas, figuras e historial de experimentos.
- El objetivo de KLD a largo plazo de 0,09 no se ha alcanzado; el mejor registro publicado es 0,11878 en Qwen3-1.7B.
- En Qwen3-8B el SDT queda por detras del control Q3_K_S en todas las metricas comparadas (KLD 0,14299 frente a 0,10231, perplejidad 18,6065 frente a 11,7603, MMLU 740 frente a 806).
- En decodificacion en movil, el SDT es mas lento que Q3_K_S (7,8 frente a 8,7 tok/s sostenidos); solo gana en prefill.
- Varios candidatos con KLD inferior fueron rechazados por los gates de perplejidad y MMLU, lo que indica que KLD por si solo es un criterio de seleccion insuficiente.
- Para Tucy A Chat 4B no se han medido ni la velocidad en telefono ni la paridad con MLX; tampoco se reclama un porcentaje global de inteligencia retenida.
- La codificacion entropica es sin perdidas y solo cambia el tamaño del archivo, no los pesos ni el KLD; no debe presentarse como fuente de mejora de calidad.
- El repositorio no documenta formato de pesos desplegable, runtime de inferencia ni versiones/conversiones a GGUF, safetensors o MLX, lo que bloquea una integracion real.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto: no disponible en la informacion proporcionada; el modelo base (Qwen3 o Tucy) conserva las suyas.
- La licencia del repositorio es Apache-2.0, pero al no haber pesos publicados no se puede verificar bajo que terminos se distribuirian los artefactos derivados.
- El idioma declarado es solo ingles; no se garantiza comportamiento en castellano u otros idiomas.
- El tamaño de repo reportado es 0,0 GB, coherente con la ausencia de pesos; no confundir las cifras de bytes del informe con archivos descargables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChukarAI/SDT
- Figuras referenciadas en el repositorio (rutas relativas a la model card): fig1_kld_progression.png, fig2_vocab_sweep.png, fig3_closed_paths.png, fig4_phase1_pareto.png, fig5_gptaq_medqat.png, fig6_entropy_saving.png, fig7_gsq_pilot.png, fig8_gsq_full.png, fig9_qwen17_size_kld.png, fig10_8b_tucy.png, fig11_tucy_intelligence.png, fig12_phone_speed.png
- Paper, blog, demo o repositorio de codigo adicionales: no disponible en la informacion proporcionada (el README menciona un borrador de paper, sin enlace)
