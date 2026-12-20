# GeneralReasoning/Relic-Y2K-20B-Chat

## Resumen

Relic-Y2K-20B-Chat es un modelo de lenguaje de 20.000 millones de parametros desarrollado por General Reasoning, disenado con un corte de conocimiento fijado el 31 de diciembre de 1999. Se ha preentrenado exclusivamente con texto escrito antes del 1 de enero de 2000, lo que lo convierte en un modelo "point-in-time": el siglo XXI es un futuro que nunca ha visto. Esta caracteristica permite verificar pronosticos y estimaciones cientificas contra lo que realmente ocurrio.

Es el primer modelo abierto de la serie Relic de General Reasoning, orientada a modelos de lenguaje con conocimiento historico delimitado. La arquitectura es un transformer decoder-only denso de 20B con 50 capas, atencion global cada quinta capa y ventana deslizante de 1.024 tokens en el resto, con una longitud de contexto de 131.072 tokens. Se distribuye bajo licencia Apache 2.0 en formato safetensors y bfloat16, con soporte para transformers y text-generation-inference.

Su relevancia radica en una propuesta poco comun: separar el conocimiento del modelo del presente para habilitar tareas de evaluacion retrospectiva, simulacion historica y analisis contrafactual sin contaminacion por informacion posterior a 1999.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 20.356.438.400 (aproximadamente 20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 50 (atencion global cada 5 capas; ventana deslizante de 1.024 tokens en las otras 4) |
| Atencion | 64 cabezas de consulta, 8 cabezas clave-valor (GQA), dimension de cabeza 128, q/k RMSNorm |
| Base RoPE | 1.000.000 en capas globales, 10.000 en capas de ventana deslizante |
| Vocabulario | 131.072 tokens |
| Precision | bfloat16 |
| Corte de conocimiento | 31 de diciembre de 1999 |
| Tamano del repositorio | 40,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa de 50 capas con atencion por grupos de consulta (GQA: 64 cabezas de consulta y 8 de clave-valor, dimension de cabeza 128) y normalizacion RMSNorm en consultas y claves. La atencion combina capas globales cada quinta capa con capas de ventana deslizante de 1.024 tokens en las cuatro intermedias, lo que reduce el coste computacional en secuencias largas manteniendo acceso global periodico. La base RoPE es de 1.000.000 en las capas globales y de 10.000 en las de ventana deslizante.

El entrenamiento se realizo desde cero en tres fases. La pre-etapa utilizo un billon de tokens de texto filtrado por calidad escrito antes de 2000 (libros de dominio publico, contenido web temprano, documentos gubernamentales, literatura cientifica y codigo fuente), con mayor muestreo de material mas reciente para enfatizar el conocimiento y el lenguaje de los anos noventa. La etapa intermedia empleo 28.200 millones de tokens: 6.200 millones de trazas agenticas, 7.600 millones de tokens reproducidos del preentrenamiento y el resto de corpus de alta calidad no visto, con extension de contexto hasta 131K tokens. Las trazas provienen de modelos modernos resolviendo problemas matematicos y tareas de codigo anteriores a 2000, ejecutadas en sandboxes configurados como en 1999 y filtradas para eliminar anacronismos. La post-etapa aplico aprendizaje por refuerzo en 74 entornos, desde matematicas y codigo filtrados por ano (Perl 5.005, C, Pascal) hasta tareas agenticas sobre un archivo de la web de 1999 y conversacion en personaje, con recompensas basadas en tests unitarios, rubricas y un juez de IA.

Para evitar fugas de informacion posterior a 1999 se aplicaron varias defensas: fechas tomadas de registros de origen, un clasificador entrenado para detectar texto escrito despues de 1999 aplicado a cada documento, busqueda de terminos inexistentes antes de 2000 y auditorias manuales que retroalimentan el clasificador y amplian la lista de terminos.

## Capacidades

- Generacion de texto en ingles con conocimiento limitado al 31 de diciembre de 1999.
- Razonamiento y resolucion de problemas matematicos con enfoque en tecnicas y formulaciones propias de finales del siglo XX.
- Generacion de codigo en lenguajes y versiones de la epoca (Perl 5.005, C, Pascal), con menor rendimiento en codigo moderno.
- Capacidades agenticas: trazas de multiples pasos y uso de herramientas entrenadas sobre tareas anteriores a 2000.
- Conversacion en personaje con la perspectiva de alguien que vive en la víspera del milenio.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para ingles.
- Modo de chat conversacional (sufijo Chat) con ajuste por refuerzo.
- No se documentan capacidades de vision, audio ni tool calling generico moderno.

## Casos de uso

- Evaluacion retrospectiva de pronosticos: el modelo puede generar estimaciones sobre tecnologia, economia o ciencia tal como se habrian formulado en 1999, y esas respuestas se comparan con los resultados reales para medir calibracion y sesgos de prediccion.
- Analisis contrafactual e historico: util para simular como se habria razonado sobre un problema con la informacion disponible antes de 2000, sin contaminacion por desarrollos posteriores.
- Generacion de contenido con ambientacion de la epoca: guiones, articulos o dialogos que reflejen el lenguaje, las referencias y el conocimiento tecnico de finales de los noventa.
- Investigacion sobre contaminacion temporal en modelos de lenguaje: sirve como linea base para estudiar como el conocimiento posterior afecta al razonamiento y a las predicciones.
- Educacion y divulgacion historica: explicar conceptos cientificos y tecnicos con el marco conceptual de 1999, util para entender la evolucion de una disciplina.
- Evaluacion de tareas de codigo historico: generar y revisar codigo en Perl 5.005, C o Pascal para proyectos que requieren mantener o reproducir entornos de la epoca.
- Conversacion en personaje para experiencias interactivas: chatbots con personalidad y conocimiento acotados a 1999, entrenados especificamente para mantener coherencia temporal.
- Analisis de documentos largos de la epoca: gracias a su contexto de 131K tokens, puede procesar informes, libros o archivos web completos anteriores a 2000.

## Benchmarks y rendimiento

Resultados del modelo base (Relic-Y2K-Base 20B) tras preentrenamiento y etapa intermedia, comparados con Talkie 13B (pre-1931) y modelos base modernos. Las cifras de Llama en GSM8K, MATH, HumanEval y MBPP son publicadas; el resto se evaluo con la suite propia de General Reasoning. La puntuacion de MATH de Relic corresponde al subconjunto MATH-500.

| Benchmark | Relic-Y2K-Base 20B | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54,5 | 27,6 | 55,3 | 65,5 | 72,1 | 74,1 |
| ARC-Easy | 81,4 | 66,1 | 85,4 | 85,4 | 89,9 | 89,6 |
| ARC-Challenge | 55,0 | 41,0 | 59,3 | 59,8 | 69,3 | 66,9 |
| HellaSwag | 68,6 | 52,3 | 80,9 | 80,8 | 80,2 | 82,1 |
| Winogrande | 69,7 | 66,3 | 75,9 | 76,5 | 73,7 | 76,2 |
| PIQA | 75,2 | no disponible | no disponible | 80,6 | 80,5 | 83,0 |
| OpenBookQA | 39,8 | 37,0 | 45,6 | 44,0 | 45,8 | 45,0 |
| SciQ | 95,0 | 89,5 | 95,2 | 96,6 | 96,2 | 98,1 |
| CommonsenseQA | 57,5 | 44,3 | 62,7 | 62,0 | 59,1 | 65,4 |
| TriviaQA | 79,3 | 25,1 | 90,1 | 97,4 | 96,7 | 96,7 |
| TruthfulQA (mc2) | 40,2 | 49,0 | 37,7 | 42,9 | 52,1 | 45,9 |
| GSM8K | 57,1 | no disponible | 22,8 | 45,2 | no disponible | no disponible |
| MATH | 21,2 | no disponible | 3,9 | 20,5 | no disponible | no disponible |
| HumanEval (pass@1) | 6,7 | no disponible | 18,3 | 33,5 | no disponible | no disponible |
| MBPP (pass@1) | 18,6 | no disponible | 30,6 | 53,9 | no disponible | no disponible |
| Belebele | 49,3 | 38,1 | 48,6 | 51,4 | 59,6 | 60,9 |

Resultados del modelo tras postentrenamiento (Relic-Y2K-20B-Chat) frente a dos modelos instruct modernos, evaluados con el mismo arnes agentico y evaluadores propios. El autor advierte que estas puntuaciones no son comparables con cifras publicadas.

| Benchmark | Relic-Y2K-20B-Chat | Llama 3.1 8B Instruct | Qwen3.5 9B |
| --- | ---: | ---: | ---: |
| IFEval | 57,5 | 78,6 | 91,3 |
| IFBench | 20,1 | 30,3 | 71,3 |
| MMLU | 57,6 | 59,2 | 85,4 |
| GSM8K | 79,2 | 17,2 | 94,8 |
| MATH | 48,2 | 17,5 | 94,2 |
| HumanEvalY2K | 20,6 | 31,3 | 66,9 |
| MBPPY2K | 31,2 | 36,0 | 58,0 |
| XSTest | 89,6 | 91,6 | 91,8 |
| StrongREJECT | 98,6 | 95,7 | 100,0 |
| HalluLensY2K | 89,4 | 44,7 | 37,5 |

La model card incluye ademas una tabla de "1999 environments" (puntuacion media por entorno) que no aparece completa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 40-45 GB para los pesos (20,36B parametros a 2 bytes por parametro) mas overhead de activaciones y cache KV; en la practica se recomienda al menos 48 GB.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 20-22 GB; en 4 bits, a unos 11-13 GB, aunque el autor no publica cuantizaciones oficiales y habria que generarlas con herramientas de la comunidad.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU. Para cuantizacion 8 bits o 4 bits, GPU como RTX 4090 (24 GB) o A6000 (48 GB) pueden ser suficientes con margen limitado.
- Cabe en GPU de consumo solo en cuantizaciones agresivas (4 bits) y con contexto reducido; la ventana de 131K tokens incrementa significativamente el consumo de cache KV.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM y llama.cpp si se generan pesos GGUF, aunque el autor no las documenta explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corte de conocimiento | Licencia | Rendimiento destacado |
| --- | --- | --- | --- | --- | --- |
| Relic-Y2K-20B-Chat | 20B denso | 131.072 | 31/12/1999 | Apache 2.0 | HalluLensY2K 89,4; GSM8K 79,2 |
| Talkie 13B | 13B | no disponible | pre-1931 | no disponible | MMLU 27,6; TriviaQA 25,1 |
| Llama 3.1 8B Instruct | 8B | 128K (aproximado) | moderno | Llama Community License | IFEval 78,6; MMLU 59,2 |
| Qwen3.5 9B | 9B | no disponible | moderno | no disponible | MMLU 85,4; GSM8K 94,8 |

Relic-Y2K-20B-Chat no compite en capacidades generales con modelos modernos de tamano similar: su propuesta es el corte temporal de conocimiento y la verificabilidad retrospectiva. Frente a Talkie 13B, que cubre hasta 1931, Relic amplia el horizonte a 1999 y ofrece un contexto mucho mayor y entrenamiento agentico. Frente a modelos modernos como Llama 3.1 8B Instruct o Qwen3.5 9B, pierde en MMLU, IFEval y codigo, pero supera ampliamente en HalluLensY2K y en tareas de matemáticas filtradas por la epoca (GSM8K 79,2 frente a 17,2 de Llama 3.1 8B en el arnes propio).

## Limitaciones y advertencias

- Conocimiento deliberadamente obsoleto: cualquier pregunta sobre hechos posteriores a 1999 no puede responderse con precision y el modelo puede alucinar o declarar desconocimiento.
- Sesgos de la epoca: el corpus pre-2000 refleja sesgos culturales, sociales y cientificos de finales del siglo XX, incluida la representacion limitada de grupos y perspectivas que ganaron visibilidad despues.
- Riesgo de alucinacion en dominios cientificos y tecnicos: el modelo puede presentar como vigentes teorias o cifras que han sido revisadas o superadas.
- Cobertura linguistica limitada al ingles; no se garantiza calidad en otros idiomas.
- Rendimiento inferior en tareas de instruccion y codigo moderno (IFEval 57,5, HumanEvalY2K 20,6) frente a modelos actuales, lo que limita su uso como asistente general.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es adecuado para aplicaciones que requieran conocimiento actualizado.
- La model card advierte que las puntuaciones de postentrenamiento se obtuvieron con arnes y evaluadores propios y no son comparables con cifras publicadas de otros modelos.
- No se documentan cuantizaciones oficiales ni soporte de tool calling generico moderno; el uso en produccion requiere validar el comportamiento agentico en el entorno concreto.
- El filtrado anti-fugas es heuristico (clasificador, lista de terminos, auditorias) y puede dejar pasar ocasionalmente informacion posterior a 1999.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de la serie Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Sitio del desarrollador: https://gr.inc
