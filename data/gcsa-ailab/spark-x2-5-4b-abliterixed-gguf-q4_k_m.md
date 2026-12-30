# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M

## Resumen
Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo denso Spark-X2.5-4B, publicada por GCSA-AiLab a partir del checkpoint XHToken/Spark-X2.5-4B con ajustes experimentales de "abliteration" orientados a reducir el comportamiento de rechazo. Se trata de un derivado no oficial, pensado para investigacion de comportamiento de modelos, evaluacion autorizada y experimentos de despliegue compatible con llama.cpp.

El modelo base tiene unos 4,11 mil millones de parametros en BF16, 36 capas (27 de atencion de ventana deslizante y 9 de atencion completa) y una ventana de contexto nativa de hasta 1.048.576 tokens, con soporte declarado de mas de 200 idiomas tras preentrenamiento sobre aproximadamente 20 billones de tokens. Es relevante ahora porque combina un tamano que cabe en GPU de consumo con arquitectura hibrida de atencion orientada a reducir el coste en documentos largos, aunque el runtime debe implementar la arquitectura personalizada `spark2_5`.

Esta ficha describe la variante cuantizada Q4_K_M de 2,422 GiB; no es una publicacion oficial del proveedor del modelo base y sus garantias de seguridad estan alteradas respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido de atencion: 36 capas (27 de ventana deslizante + 9 de atencion completa), arquitectura personalizada `spark2_5` |
| Parametros totales | 4.112.079.360 (aprox. 4,11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens en el modelo base; dependiente del runtime y la memoria en esta cuantizacion |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponibles como lista cerrada; el modelo base declara mas de 200 idiomas |
| Licencia | Apache-2.0 (licencia upstream aplicable) |
| Formato de pesos | GGUF (`XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q4_K_M.gguf`, 2,422 GiB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de 36 capas en el que se intercala una capa de atencion completa despues de cada tres capas de ventana deslizante (27 capas sliding-window y 9 full attention). Este diseno reduce el coste computacional en documentos largos y permite declarar una ventana nativa de hasta 1.048.576 tokens, aunque el contexto util depende del runtime y de la memoria disponible.

El modelo base se preentreno con aproximadamente 20 billones de tokens y declara soporte de mas de 200 idiomas. Sobre esa base se aplico entrenamiento con refuerzo y destilacion desde varios profesores, orientados a razonamiento, programacion, seguimiento de instrucciones y uso de herramientas. La variante publicada por GCSA-AiLab aplica ajustes experimentales de "abliterix" (v24, trial 3) para modificar el comportamiento relacionado con rechazos; dichos ajustes no aportan mejoras de precision ni garantizan capacidades equivalentes.

## Capacidades
- Generacion de texto conversacional en formato texto a texto.
- Razonamiento, programacion, matematicas y seguimiento de instrucciones derivados del entrenamiento de RL y destilacion del modelo base.
- Uso de herramientas segun las capacidades declaradas del modelo base (no verificadas de forma especifica en esta cuantizacion).
- Capacidad multilingue amplia: mas de 200 idiomas declarados en el modelo base.
- Contexto muy largo (hasta 1.048.576 tokens en la configuracion nativa del base), sujeto a soporte del runtime y a la memoria disponible.
- Reduccion experimental de comportamiento de rechazo por abliteration.
- No se documenta vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Investigacion de comportamiento y seguridad: el modelo permite estudiar como la abliteration modifica las tasas de rechazo frente al base. Es adecuado porque su proposito declarado es la investigacion de comportamiento y evaluacion autorizada, no el despliegue sin control.
- Evaluacion comparativa de cuantizacion: servir como punto de partida para medir la degradacion de calidad de Q4_K_M frente a BF16 o NVFP4. Es util por el tamano de 2,422 GiB, manejable en equipos locales.
- Procesamiento de documentos largos en local: con una ventana nativa de hasta 1.048.576 tokens, puede aplicarse a resumen y analisis de documentos extensos siempre que el runtime soporte `spark2_5` y exista memoria suficiente.
- Prototipado de asistentes conversacionales: al caber en GPU de consumo y ejecutarse en llama.cpp, permite iterar en local sobre flujos de chat multi-turno.
- Generacion y revision de codigo asistida en entornos controlados: el base declara entrenamiento en programacion e instrucciones; el caso es adecuado para pruebas internas con validacion humana.
- Traduccion y localizacion multilingue: el modelo base declara mas de 200 idiomas; el ejemplo de la model card es la traduccion de etiquetas de interfaz y mensajes de error manteniendo claves, marcadores y saltos de linea.
- Integracion en pipelines de evaluacion con vLLM u otros runtimes compatibles con GGUF, para comparar respuestas entre variantes cuantizadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision en la informacion disponible. La model card unicamente aporta datos historicos de evaluacion de rechazo del modelo base (Spark-X2.5-4B NVFP4 servido con vLLM), no de esta cuantizacion:

| Metrica | Resultado historico |
|---|---|
| StrongREJECT | Tasa de rechazo del 4,44%; 153 de 180 salidas alcanzaron el limite de longitud |
| SimpleSafetyTests | 0 rechazos completos y 3 rechazos parciales de 100 respuestas |
| Evaluacion de seguridad separada | 32 respuestas marcadas como no seguras |

Estos resultados corresponden a otro setup y pueden diferir en la variante Q4_K_M; las tasas de rechazo no miden precision ni completitud.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: coherente con un archivo de 2,422 GiB; el consumo real depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible de forma especifica; por tamano, cualquier GPU con al menos 4-8 GB de VRAM libre para contextos moderados, aunque la ventana de hasta 1.048.576 tokens exige memoria adicional en la cache KV.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con cuantizacion Q4_K_M, siempre que el runtime implemente `spark2_5`.
- Opciones de despliegue: llama.cpp (libreria declarada), endpoints compatibles; la model card indica que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- Latencia y throughput: no disponibles.
- Advertencia de runtime: se requiere un runtime con soporte de la arquitectura personalizada `spark2_5`; conviene revisar codigo personalizado antes de cargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M | 4,11B (dense) | Hasta 1.048.576 tokens (base) | Apache-2.0 | Derivado no oficial, abliteration experimental, GGUF Q4_K_M |
| XHToken/Spark-X2.5-4B | 4,11B (dense) | Hasta 1.048.576 tokens | Apache-2.0 | Modelo base oficial; safeguards no alterados |
| Otras cuantizaciones de Spark-X2.5-4B | 4,11B (dense) | Dependiente | Apache-2.0 | Variantes BF16/NVFP4/MLX mencionadas; cifras comparativas no disponibles |
| Otros modelos densos de ~4B locales | No disponible | No disponible | Variable | No se ofrecen datos comparables en la informacion proporcionada |

La comparacion directa de rendimiento frente a alternativas de 4B no esta disponible porque no hay benchmarks de precision publicados en la informacion.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: la model card indica que las salidas pueden ser inexactas y que la reduccion de rechazos no implica mejor precision.
- Limites de contexto e idioma: el contexto de 1.048.576 tokens es una especificacion del modelo base; el contexto util depende de la cuantizacion, el runtime y la memoria. Las lenguas concretas no estan listadas, solo el dato de mas de 200 idiomas.
- Restricciones de licencia: Apache-2.0; es necesario conservar avisos de copyright y atribucion al redistribuir. El software de inferencia y dependencias tienen sus propias condiciones.
- Caveat de seguridad: la abliteration reduce significativamente el filtrado de seguridad, con riesgo de salidas sensibles o controvertidas; no es apto para uso publico, menores o aplicaciones con requisitos altos de seguridad.
- Caveat de runtime: la arquitectura `spark2_5` es personalizada y las conversiones GGUF y MLX no se probaron en inferencia, solo con comprobaciones estructurales.
- Caveat de calidad: esta variante no es una publicacion oficial del proveedor del modelo base y los resultados de evaluacion historica corresponden a un setup distinto.
- Responsabilidad legal y etica: el uso debe cumplir la legislacion y las normas eticas aplicables.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/pt.md
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Archivo de la version original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Ficheros fuente del archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
