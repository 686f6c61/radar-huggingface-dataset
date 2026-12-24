# beileng/rewrite4-medium-nvfp4

## Resumen

rewrite4-medium-nvfp4 es la version cuantizada en NVFP4 de rewrite4-medium, un modelo de lenguaje de 27.000 millones de parametros en arquitectura densa desarrollado por el usuario beileng, afinado especificamente para la reescritura de texto en chino: novelas web, ficcion y textos de rol. Su objetivo es eliminar el llamado "sabor a IA" (expresiones formulaicas y estructuras repetitivas propias de los modelos generativos) manteniendo coherencia de persona, de hablante y de logica narrativa. Parte del modelo base Qwen/Qwen3.8-27B y se distribuye bajo licencia Apache-2.0.

La relevancia de esta variante concreta reside en su formato de pesos: NVFP4, un esquema de cuantizacion de 4 bits nativo para las GPU Blackwell, con un peso total de repositorio de 19,7 GB (aproximadamente 18,3 GiB segun el autor). Esto permite servir un modelo denso de 27B en tarjetas de 24 a 32 GiB, un umbral que en BF16 (50,9 GiB) quedaria fuera del alcance de hardware de consumo. El autor indica ademas que la receta v3 corrige el empaquetado de escala global fusionada de las capas GDN y mantiene la cabeza de prediccion multi-token (MTP) en BF16 para no degradar la decodificacion especulativa.

El modelo esta pensado exclusivamente para tareas de reescritura, no para creacion desde cero ni continuacion de texto, y el propio autor recomienda a nuevos usuarios una generacion posterior (rewrite4-flash, basada en un MoE de Qwen/Qwen4-35B-A3B) por ser mas rapida, mas ligera de desplegar y de mayor calidad en los ejes evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Qwen3.8, con capas GDN y cabeza MTP) |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato compressed-tensors); el autor publica tambien versiones BF16, FP8, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); el autor menciona refuerzo de coherencia multilingue, sin listado de idiomas |
| Licencia | Apache-2.0 (con la salvedad de que los terminos aplicables son los del modelo base Qwen) |
| Formato de pesos | safetensors (cuantizacion NVFP4, libreria compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B derivado de Qwen/Qwen3.8-27B. La model card menciona capas GDN (una variante de atencion lineal/state-space dentro de la familia Qwen) y una cabeza MTP (multi-token prediction) que actua como mecanismo de decodificacion especulativa; en esta variante NVFP4 la receta de cuantizacion v3 repara el empaquetado de escala global fusionada de las capas GDN y deja la cabeza MTP en BF16. El autor cita ademas un proceso de destilacion de MTP y un ajuste por rangos SVD jerarquicos en la cuantizacion, documentado en el informe tecnico del repositorio.

El ajuste se realizo sobre un dataset denominado v15, construido especificamente para la tarea de reescritura de novelas web en chino, con enfasis declarado en tres frentes: expresiones de dominio marginal, preservacion sin perdidas de barras de estado de interfaz y etiquetas HTML, y consistencia multilingue. La model card remite al TECHNICAL_REPORT.md para el detalle del corpus, de las dos fases de entrenamiento y de los parametros de muestreo, pero no ofrece cifras de tokens ni composicion del dataset en la informacion disponible. No se indica en la informacion disponible si se aplico RLHF o DPO a esta version concreta; la generacion posterior rewrite4-flash si describe alineamiento con GRM y BRPO.

Un detalle operativo relevante: el autor insiste en desactivar por completo top_p (1.0), top_k (-1) y las penalizaciones por repeticion (repetition_penalty 1.0, sin presence_penalty ni frequency_penalty) y truncar unicamente con min_p. El repo incluye un backend de codigo abierto (bei-leng/rewrite) que implementa la localizacion del cuerpo del texto (locate) y la puntuacion por frases JEVnovel, con interfaz web, integracion con SillyTavern y exposicion de una API.

## Capacidades

- Reescritura de texto en chino orientada a eliminar patrones formulaicos de IA ("去 AI 味") en novelas web y ficcion.
- Mantenimiento de consistencia de persona gramatical y de hablante a lo largo de pasajes largos.
- Preservacion sin perdidas de barras de estado de interfaz y etiquetas HTML presentes en el texto de entrada.
- Estabilidad logica en el texto reescrito y cobertura de expresiones de dominio marginal segun el autor.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Cabeza MTP para decodificacion especulativa.
- Coherencia multilingue mencionada por el autor, aunque el unico idioma declarado en los metadatos es chino.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Pulido de manuscritos de novelas web: el modelo reescribe parrafos generados o redactados con estilo formulaico y devuelve texto con variacion lexica y sintactica, que es exactamente la tarea para la que se construyo el dataset v15.
- Reescritura integrada en una interfaz de escritura: el backend bei-leng/rewrite localiza el cuerpo del texto y puntua frases con JEVnovel, de modo que el modelo solo procesa el fragmento seleccionado y devuelve el resto intacto.
- Preservacion de barras de estado en juegos de rol textuales: al mantener HTML y bloques de estado sin alteraciones, el modelo resulta adecuado para pipelines que deben reescribir narracion sin romper la interfaz del cliente.
- Integracion con SillyTavern: el backend permite conectar el modelo como motor de reescritura en conversaciones de rol, donde la consistencia de hablante y de persona es critica.
- Servicio de API de reescritura: el backend expone un puerto de API, de forma que una aplicacion editorial puede enviar capitulos y recibir versiones reescritas por lotes.
- Auditoria de estilo en contenidos generados: dado que el modelo esta afinado para detectar y eliminar marcas de generacion automatica, puede usarse como ultima etapa de una cadena de produccion para normalizar la salida de otros LLM.
- Despliegue en GPU Blackwell de gama workstation: con 18,3 GiB en NVFP4 y vLLM, cabe en tarjetas de 24-32 GiB, lo que permite servir la tarea en un solo equipo sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al TECHNICAL_REPORT.md del repositorio para los datos de evaluacion de entrenamiento y calidad, y afirma que la generacion posterior rewrite4-flash es superior en calidad, velocidad y facilidad de despliegue, pero no incluye cifras comparativas en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 18,3 GiB (19,7 GB) en NVFP4 segun el autor; el modelo esta pensado para GPU Blackwell con vLLM.
- GPU recomendadas: tarjetas Blackwell de 24 a 32 GiB para la version NVFP4. Para otras generaciones, el autor ofrece FP8 (28,3 GiB, recomendado para 48 GiB o mas), BF16 (50,9 GiB) y cuantizaciones GGUF: Q8_0 (27,1 GiB, 32 GiB o mas), Q4_K_M (15,8 GiB, 24 GiB), IQ4_XS (13,4 GiB, 16 GiB), Q3_K_M (12,8 GiB, 16 GiB con margen de contexto) e IQ3_XS (11,4 GiB, 12 GiB).
- GPU de consumo: si, mediante las variantes GGUF; Q4_K_M e IQ4_XS caben en tarjetas de 16-24 GiB. La variante NVFP4 depende de soporte NVFP4 en hardware Blackwell.
- Opciones de despliegue: vLLM (objetivo principal de la variante NVFP4, con soporte de MTP), llama.cpp/Ollama para las variantes GGUF, y transformers como libreria declarada. El autor ofrece el backend bei-leng/rewrite con interfaz web, integracion con SillyTavern y API.
- Aceleracion adicional: cabeza MTP incluida en el modelo y una cabeza borrador externa opcional DFlash2 (3,6 GiB) cuya mejora de velocidad el autor califica de limitada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-nvfp4 | 27B denso (base Qwen/Qwen3.8-27B) | No disponible | NVFP4, 18,3 GiB | Apache-2.0 | Hugging Face, 525 descargas |
| rewrite4-medium-bf16 | 27B denso | No disponible | BF16, 50,9 GiB | Apache-2.0 | Misma coleccion del autor |
| rewrite4-medium-fp8 | 27B denso | No disponible | FP8, 28,3 GiB | Apache-2.0 | Misma coleccion del autor |
| rewrite4-flash (BRPO, NVFP4) | MoE 35B, 3B activos, PLE de 20,5B (base Qwen/Qwen4-35B-A3B) | No disponible | NVFP4 | No disponible en la informacion | Coleccion rewrite4-flash brpo |

Las alternativas locales mas directas son las demas precisiones y generaciones del propio autor; no se dispone en la informacion proporcionada de modelos de terceros comparables en la tarea concreta de reescritura de novelas web en chino ni de resultados de benchmarks que permitan comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo es una herramienta de reescritura: el autor advierte explicitamente de que no es un modelo de creacion desde cero ni de continuacion de texto, por lo que usarlo fuera de esa tarea degrada la calidad de salida.
- Diseno centrado en chino: el unico idioma declarado es zh; la coherencia multilingue se menciona mencion solo como refuerzo, sin listado ni evaluacion de idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el comportamiento en pasajes muy largos.
- Riesgo de alucinacion y de deriva: al reescribir, un modelo puede introducir cambios semanticos no solicitados; el autor destaca los esfuerzos en consistencia de hablante y logica, pero no aporta metricas que los cuantifiquen.
- Parametros de muestreo obligatorios: el autor exige desactivar top_p, top_k y las penalizaciones por repeticion y usar unicamente min_p; no aplicar esta configuracion puede alterar la calidad esperada.
- LoRa de subidas y cuantizacion: el recuento de parametros esta marcado como no verificado por la plataforma; la receta NVFP4 requiere hardware Blackwell y vLLM con soporte de compressed-tensors.
- Licencia: los pesos se anuncian como Apache-2.0, pero la model card indica que los terminos vinculantes son los del modelo base Qwen; conviene revisar las condiciones de la licencia de Qwen/Qwen3.8-27B antes de uso comercial.
- Uso limitado: el autor declara que el modelo es solo para fines de investigacion y desaconseja usarlo para generacion ilegal o que vulnere normas.
- La generacion posterior rewrite4-flash es descrita por el propio autor como superior en calidad, velocidad y facilidad de despliegue, por lo que esta version debe considerarse legacy para nuevos despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-nvfp4/blob/main/TECHNICAL_REPORT.md
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Coleccion rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-q3km: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
