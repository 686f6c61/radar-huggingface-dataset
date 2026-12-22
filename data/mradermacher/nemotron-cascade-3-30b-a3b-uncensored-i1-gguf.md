# mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante cuantizacion con imatrix, del modelo Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored. El modelo base pertenece a la familia Nemotron (arquitectura hibrida `nemotron_h` que combina capas Mamba con mezcla de expertos, MoE) y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, dando lugar a una variante sin censura orientada a razonamiento y conversacion en ingles.

El modelo cuenta con 31.577.940.288 parametros totales segun los metadatos del Hub y, por su sufijo A3B, activa aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un transformer denso de tamano equivalente. La relevancia actual radica en que ofrece una ventana de despliegue en hardware de consumo gracias a las cuantizaciones GGUF de baja precision (desde unos 18 GB en IQ1/IQ2 hasta 26,1 GB en Q5_K_M), manteniendo la arquitectura hibrida Mamba-MoE del original.

Esta ficha describe la publicacion GGUF de mradermacher; los datos de entrenamiento, contexto y benchmarks del modelo base no estan detallados en la informacion disponible y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h` con capas Mamba y mezcla de expertos (MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (tambien hay quants estaticos en el repo -GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas es `nemotron_h`, una familia hibrida que combina capas de espacio de estados (Mamba) con bloques de mezcla de expertos (MoE). Esta combinacion permite un coste de atencion lineal en la longitud de secuencia (frente al coste cuadratico de un transformer clasico) y un calculo por token reducido al activar solo una fraccion de los 31,6 mil millones de parametros totales.

El modelo base es Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored, una variante "abliterated/uncensored" de la familia Nemotron-Cascade orientada a razonamiento y conversacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del modelo base. La publicacion de mradermacher aplica cuantizacion GGUF con fichero imatrix (generado con `imatrix`) y etiqueta `output_tensor_quantised: 1`, lo que indica cuantizacion de tensores de salida; el repositorio incluye tambien un fichero imatrix de 0,2 GB para crear cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas think para modos de razonamiento (segun las etiquetas `reasoning` y `conversational`).
- Razonamiento multi-paso y cadenas de pensamiento, habilitado por el diseno del modelo base orientado a reasoning.
- Capacidades de codigo y matematicas: no disponibles como datos explicitos en la informacion proporcionada; el modelo base esta etiquetado como `reasoning`, lo que sugiere soporte, pero no se confirma con benchmarks.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`en` en metadatos).
- Variante sin censura ("abliterated/uncensored"): el modelo base ha sido modificado para eliminar los mecanismos de rechazo, lo que amplia el rango de respuestas generadas.
- Compatibilidad con endpoints (`endpoints_compatible` en etiquetas).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el impacto de la abliteration comparando sus respuestas con las del modelo original sin modificar, util para analisis de sesgos y comportamientos.
- Generacion de texto en ingles para prototipos: al ser GGUF, se puede ejecutar con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, lo que facilita pruebas rapidas de generacion conversacional.
- Razonamiento multi-paso en entornos de investigacion: las etiquetas `reasoning` y las etiquetas think indican que el modelo puede emplearse para tareas de cadena de pensamiento en ingles, aunque sin benchmarks publicados que confirmen su calidad.
- Despliegue en hardware limitado: las cuantizaciones IQ2/IQ3 (alrededor de 18 GB) permiten ejecutar un modelo MoE de 31,6 mil millones de parametros en GPUs de 24 GB (RTX 3090/4090) o en configuraciones con RAM del sistema, algo inviable con el modelo en precision completa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 20+ variantes GGUF con distintos tamanos (18,0-26,1 GB) para medir el impacto de la cuantizacion en calidad y velocidad de inferencia.
- Generacion de contenido sin restricciones para casos creativos o de investigacion: la naturaleza uncensored del modelo base lo hace adecuado para explorar dominios donde los filtros de rechazo limitan la generacion, siempre bajo responsabilidad del operador.
- Fine-tuning posterior: al estar disponible el modelo base en safetensors, se puede partir de el para ajuste fino y luego cuantizar a GGUF con el fichero imatrix incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde aproximadamente 18 GB (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS/IQ3_S/IQ3_XS, Q3_K_S) hasta 26,1 GB (Q5_K_M); la cuantizacion recomendada Q4_K_M ocupa 24,6 GB y Q4_K_S 22,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4_K_S/Q4_K_M con margen ajustado; A100 40/80 GB, H100 o L40S para cuantizaciones mayores (Q5_K_M, Q6_K) y contexto largo.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3 y posible offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si la arquitectura `nemotron_h`/Mamba esta soportada por esas herramientas (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con aproximadamente 3.000 millones de parametros activos, el throughput esperado es superior al de un modelo denso de 30 mil millones, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. A modo orientativo, se comparan caracteristicas estructurales con alternativas de la misma categoria (MoE de ~30B totales y ~3B activos, cuantizables en GGUF):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF | 31,58 B | ~3 B | no disponible | openmdw-1.1 | GGUF (i1/imatrix) y safetensors en base |
| Alternativas MoE ~30B (p. ej. familia Qwen3-MoE o Mixtral) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se han podido extraer datos concretos de modelos comparables de la informacion disponible; se recomienda consultar las fichas de los modelos candidatos antes de decidir.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": la eliminacion de mecanismos de rechazo puede incrementar la generacion de contenido sensible, ofensivo o inseguro; no es recomendable su despliegue en atencion al cliente o aplicaciones de cara al publico sin filtros adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado principalmente en ingles, es previsible un sesgo hacia el ingles y la cultura anglosajona.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido falso con aparente confianza.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: la licencia openmdw-1.1 se etiqueta como `other` en el Hub; es necesario revisar el fichero LICENSE del modelo base antes de uso comercial.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 (18 GB) tienen calidad reducida segun las notas del propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo es una cuantizacion de terceros (mradermacher) y no ha sido validado por el autor original.
- El repositorio ocupa 459,6 GB por incluir todas las variantes; descargar solo el fichero GGUF deseado.
- La arquitectura hibrida Mamba/MoE puede no estar soportada por todas las herramientas de inferencia; verificar compatibilidad con la version de llama.cpp/Ollama antes de desplegar.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Quants estaticos del mismo modelo: https://huggingface.co/mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF
- Guia de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
