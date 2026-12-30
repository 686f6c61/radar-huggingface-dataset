# f1rediablo/minigolfo-diego-s101

## Resumen

diego es un modelo de lenguaje causal publicado por el usuario f1rediablo bajo el identificador `f1rediablo/minigolfo-diego-s101`. Se trata de un modelo MoE (mezcla de expertos) de escala pequena: 231,11 M de parametros totales con 31,76 M activos por token, perteneciente a la familia "Minigolfo" y etiquetado con la serie `spanislm`. La model card lo describe como un "Chinchilla MoE-32 extremo" entrenado sobre 1.500 M de tokens.

El modelo incorpora un diseno poco convencional: 12 capas con dimension 384, atencion GQA 6/3, capas MoE finas con dos expertos activos de 32, una memoria lexica dispersa de seis tablas coprimas y decodificacion especulativa nativa mediante un puntero neuronal de 4 cabezas. Esta orientado a generacion de texto autoregresiva y su evaluacion se reporta en bits por byte (BPB) sobre un conjunto ponderado multilingue que cubre espanol, catalan, gallego y euskera.

Su relevancia actual radica en que documenta tecnicas de eficiencia (MoE de grano fino, compilacion de `grouped_mm` en BF16, salida adaptativa multi-rama) aplicadas a un presupuesto de computo de ~2,9e17 FLOPs, con una licencia permisiva Apache 2.0 que facilita su reutilizacion experimental. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que se trata de un artefacto de investigacion sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE de 12 capas (d=384, GQA 6/3), con memoria lexica dispersa, Spline-KAN C1, ROSA 4-grama, Canon-A/C (k=4), Value Residual v0, U-Net skips, XSA, GatedAttn y salida adaptativa de 10 ramas |
| Parametros totales | 231,11 M |
| Parametros activos | 31,76 M |
| Longitud de contexto | no disponible (evaluado con `max_length=1000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; la evaluacion BPB cubre ES, CA, GL y EU |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

diego es un transformer causal de 12 capas con dimension de modelo 384 y atencion GQA con 6 cabezas de consulta y 3 de clave/valor. Las 12 capas son MoE de grano fino: un experto compartido de 512 y 32 expertos de 448 con routing top-2, mas un mecanismo de balanceo dual con `gamma=0,005` congelado al 90 % y `aux_loss=0,005`. La computacion de los expertos usa `F.grouped_mm` en BF16 compilado sin cortes de grafo.

Sobre esa base se anaden varios componentes: una memoria lexica dispersa `lex_v4` con seis tablas coprimas (`131k × 96`) que cubren bigrama crudo, bigrama/trigrama/4-grama canonicos, skip-bigrama `(t-2, t)`, bigrama de sufijo morfologico de 3 caracteres y una re-inyeccion gated en la capa `L/2`; un Spline-KAN cuadratico C1 de 7 nudos compartido por capa; ROSA 4-grama en la capa 0; Canon-A/C con `k=4`; Value Residual v0; skips U-Net por canal; XSA y GatedAttn. La salida es adaptativa v4 de 10 ramas, con un puntero neuronal de 4 cabezas (`4×32=128`) con temperaturas por cabeza, 32 buckets logaritmicos de distancia, frecuencia causal, bono lexico 1..3-grama y null-key, cinco ramas de sufijo (incluido `5-6g+1skip`) y seis estadisticas de coincidencia.

El entrenamiento usa el optimizador NorMuon V4 (`NS=5` en el tronco, `NS=3` quintico en los 32 expertos, `lr=0,016`), scheduling WSD con perfil `1-sqrt` al 40 %, EMA de 0,0025, batch `B=64` y 23.437 pasos. Los datos consisten en un prefijo secuencial estricto de 1.500 M de tokens (shards `0+1+2`) sin repetir ni barajar, normalizados con `global_rw_norm`. El coste computacional reportado es de 2,9343e17 FLOPs conservadores (frente a `6ND = 2,8587e17`). No se mencionan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en contexto corto (evaluacion a 1000 tokens).
- Modelado de lenguaje multilingue con evaluacion reportada para espanol, catalan, gallego y euskera.
- Decodificacion especulativa nativa integrada en la cabeza de salida (puntero neuronal de 4 cabezas).
- Mecanismo de copia/atencion a sufijos y n-gramas previos mediante la memoria lexica dispersa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking" o capacidades de vision/audio: no disponibles.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Modelado de lenguaje para investigacion en eficiencia: el modelo permite medir el efecto de MoE de grano fino, memoria lexica dispersa y decodificacion especulativa a una escala de 231 M de parametros totales, reproducible con recursos modestos.
- Experimentacion con tecnicas de routing: los detalles de balanceo dual (`gamma=0,005`, `aux_loss=0,005`) y el routing top-2 sobre 32 expertos lo hacen adecuado para estudiar colapso de expertos y estabilidad de entrenamiento.
- Evaluacion comparativa en lenguas ibericas: la metricas BPB desglosadas por ES (0,8660), CA (0,9410), GL (0,9961) y EU (1,0766) sirven como linea base para modelos pequenos multilingues.
- Prototipado de decodificacion especulativa: la cabeza de puntero neuronal de 4 cabezas y los 32 buckets de distancia ofrecen un banco de pruebas para comparar estrategias de prediccion de tokens futuros frente a decodificacion estandar.
- Investigacion sobre representaciones morfologicas: las tablas de sufijos de 3 caracteres y las ramas de sufijo 5-6g+1skip permiten analizar como un modelo pequeno captura morfologia sin tokenizacion compleja.
- Base para fine-tuning en tareas concretas de generacion de texto en espanol con presupuesto reducido de VRAM, gracias a su tamano de 31,76 M de parametros activos y licencia Apache 2.0.
- Estudio de normalizaciones y optimizadores: el uso de `global_rw_norm`, NorMuon V4 y EMA documentado con hiperparametros concretos facilita replicar y contrastar variantes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB ponderado v1.2 (`ck_100`) | 0,9491 |
| BPB espanol (ES) | 0,8660 |
| BPB catalan (CA) | 0,9410 |
| BPB gallego (GL) | 0,9961 |
| BPB euskera (EU) | 1,0766 |
| Tokens de entrenamiento | 1.500 M |
| FLOPs de entrenamiento | 2,9343e17 (conservador) / 2,8587e17 (`6ND`) |
| Pasos de entrenamiento | 23.437 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El creador reporta que la evaluacion se realiza a `max_length=1000`. No hay comparacion publicada con modelos similares en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 0,5 GB para los 231 M de parametros totales, mas overhead de KV cache dependiente de la longitud de contexto y de las estructuras MoE. No disponible cifra oficial.
- GPU recomendadas: no disponible. Por el tamano, cabe con holgura en cualquier GPU moderna, incluidas RTX 3060/4060/4090, A100, H100 y unidades integradas con suficiente memoria.
- Cabe en GPU de consumo: si. Cualquier GPU con ~2 GB de VRAM libre deberia poder ejecutarlo en BF16; en cuantizacion a 8 y 4 bits seria viable incluso en CPU con llama.cpp, aunque no se publican pesos GGUF.
- Opciones de despliegue: vLLM, TGI o transformers no tienen soporte documentado para las arquitecturas custom (ROSA, Canon, memoria lexica dispersa, salida adaptativa). llama.cpp y Ollama no tienen convertidores publicados para estas capas. La ejecucion practica requiere el codigo de entrenamiento del autor, no disponible enlazado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diego (`minigolfo-diego-s101`) | 231,11 M | 31,76 M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos de 200-300 M tipo GPT-2 medium / Pythia-410m | 355-410 M | 355-410 M | 1024-2048 | MIT / Apache 2.0 | Amplia, cuantizaciones GGUF disponibles |
| MoE pequenos tipo Switch Transformer o Mixtral de escala reducida | no disponible | no disponible | no disponible | variable | variable |

No hay comparaciones publicadas en la model card frente a alternativas concretas. No se dispone de datos para comparar BPB con modelos de la misma familia, por lo que el dato de 0,9491 de BPB no es directamente comparable sin conocer el conjunto de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no evaluado. La salida adaptativa con bono lexico puede favorecer la copia de n-gramas del contexto, con el consiguiente riesgo de repeticiones en contextos largos.
- Limitacion de contexto: no se documenta la ventana maxima; la evaluacion se hizo a `max_length=1000`. No hay garantias de generalizacion mas alla de esa longitud.
- Idiomas: la model card no declara la lista oficial de idiomas soportados; la evaluacion solo cubre ES, CA, GL y EU, con BPB notablemente peor en euskera (1,0766 frente a 0,8660 en espanol), lo que sugiere menor cobertura para lengua aglutinante no indoeuropea.
- Entrenamiento sin barajar: los datos se consumen como prefijo secuencial sin repeticion ni mezcla, lo que puede introducir sesgos de orden y distribucion.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, sin restricciones de atribucion especialmente onerosas, pero al ser un artefacto experimental sin validacion comunitaria se recomienda precaucion en produccion.
- Compatibilidad: las capas personalizadas (ROSA, Canon, memoria lexica dispersa, Spline-KAN, salida adaptativa) no estan soportadas por frameworks estandar de inferencia, lo que dificulta el despliegue productivo sin el codigo del autor.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin documentacion de licimiento adicional, sin ficha de evaluacion independiente y sin issues publicos.
- Preprocesado: `global_rw_norm` implica requisitos especificos de normalizacion que deben reproducirse para obtener la BPB reportada.

## Enlaces

- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-diego-s101
