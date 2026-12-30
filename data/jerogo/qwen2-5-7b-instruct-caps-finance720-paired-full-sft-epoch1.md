# jerogo/Qwen2.5-7B-Instruct-CAPS-Finance720-Paired-Full-SFT-Epoch1

## Resumen

El modelo `jerogo/Qwen2.5-7B-Instruct-CAPS-Finance720-Paired-Full-SFT-Epoch1` es un ajuste fino supervisado completo de `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario jerogo en Hugging Face el 24 de diciembre de 2026. Pertenece a la familia Qwen2.5, con arquitectura transformer densa y 7.615.616.512 parámetros en pesos BF16, y se distribuye bajo licencia Apache 2.0.

El checkpoint está especializado en razonamiento financiero mediante el metodo CAPS (finance reasoning with paired student drafts), entrenado exclusivamente con 720 ejemplos sinteticos en ingles generados a partir de 90 documentos fuente. Segun la model card, mejora el pass@1 en FinanceReasoning Hard del 10,0 % al 35,0 % respecto al modelo base, con un entrenamiento de solo 45 pasos (epoch 1 de un plan de cinco epocas) y 304.027 tokens supervisados por epoca.

Su relevancia reside en mostrar que un ajuste fino de bajo coste con datos sinteticos verificados aritmeticamente puede producir mejoras notables en dominios especializados. No obstante, la evaluacion se realizo sobre el mismo conjunto de 100 preguntas usado para el desarrollo, sin particion de validacion independiente, por lo que las cifras deben interpretarse como indicativas y no como medida de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5, `model_type: qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el repositorio contiene pesos completos en BF16 |
| Idiomas soportados | Ingles (`en` en metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct` en la revision `a09a35458c702b33eeacc393d103063234e8bc28` y conserva su plantilla de chat original. El ajuste fino supervisado completo utilizo los 720 ejemplos financieros sinteticos en ingles derivados de 90 elementos fuente. La preparacion de datos combino borradores procedentes de dos checkpoints financieros previos con calculos de referencia, ediciones locales revisadas por `infron/a-6.3` y comprobaciones aritmeticas en Python. Cada ejemplo incluye una solucion desarrollada y una respuesta final.

El entrenamiento empleo AdamW con tamano de lote 16, tasa de aprendizaje maxima de 5e-6, 12 pasos de calentamiento, decaimiento coseno y weight decay de 1e-4, con 304.027 tokens supervisados por epoca. Este repositorio corresponde al paso 45 de un plan de cinco epocas (epoch 1). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. La verificacion aritmetica de los datos no garantiza que la derivacion completa de cada solucion sea correcta, segun advierte el propio autor.

## Capacidades

- Generacion de texto y conversacion multi-turno con la plantilla de chat de Qwen2.5.
- Razonamiento financiero especializado: la model card reporta una mejora de +25,0 puntos porcentuales en pass@1 sobre FinanceReasoning Hard frente al modelo base.
- Resolucion de problemas con calculo aritmetico y respuesta final verificable (tolerancia numerica relativa del 0,2 % o coincidencia booleana exacta en la evaluacion).
- Razonamiento matematico general, codigo y otras areas heredadas de Qwen2.5-7B-Instruct, aunque las mejoras reportadas se centran en finanzas.
- Soporte de tool calling y function calling: no documentado en la model card (inherente al modelo base Qwen2.5-7B-Instruct).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`en`).

## Casos de uso

- Resolucion de problemas financieros con verificacion aritmetica: el modelo genera una solucion desarrollada y una respuesta final que puede validarse automaticamente con tolerancias numericas, lo que encaja en pipelines de evaluacion o correccion de ejercicios financieros.
- Prototipos de tutoria financiera en ingles: la mejora de 25 puntos porcentuales en FinanceReasoning Hard respecto al base lo hace util para experimentar con asistencia en ejercicios de valoracion, interes compuesto o ratios, siempre con revision humana.
- Generacion de datos de entrenamiento sinteticos: como checkpoint especializado, puede generar borradores de soluciones financieras que despues se filtran con comprobaciones en Python.
- Evaluacion comparativa de metodos de ajuste: sirve como referencia reproducible de que 720 ejemplos sinteticos y 45 pasos de SFT producen mejoras medibles frente al modelo base.
- Investigacion academica sobre razonamiento de bajo coste: el autor documenta hiperparametros, tamaños de dataset y receta, lo que facilita reproducir o replicar el experimento en otros dominios.
- Integracion en pipelines de transformers o text-generation-inference: al usar la libreria transformers y la plantilla de chat de Qwen2.5, puede desplegarse sin adaptadores adicionales en entornos que ya sirven modelos Qwen2.5.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una comparativa de pass@1 entre el modelo base y los checkpoints CAPS por dominio. La columna CAPS recoge los resultados del metodo; la fila de finanzas es la directamente atribuida a este checkpoint en la model card. La evaluacion principal se hizo sobre 100 preguntas fijas de FinanceReasoning Hard con una muestra por pregunta.

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS | Ganancia |
|---|---:|---:|---:|
| Math | 62,8 % | 74,4 % | +11,7 pp |
| Code | 16,0 % | 22,0 % | +6,0 pp |
| Finance | 10,0 % | 35,0 % | +25,0 pp |
| Medicine | 28,0 % | 61,0 % | +33,0 pp |
| Law | 72,0 % | 84,0 % | +12,0 pp |

En FinanceReasoning Hard, este checkpoint (epoch 1) acerto 35 de 100 preguntas frente a 10 del original, tanto con puntuador estricto como normalizado. Las 100 preguntas se reutilizaron durante el desarrollo y la comparacion de checkpoints, y no existe particion de validacion independiente; estas cifras no estiman generalizacion fuera de ese conjunto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15-16 GB solo para pesos (7.615 millones de parametros x 2 bytes), mas memoria para KV cache y activaciones; en la practica se recomiendan 20-24 GB o mas segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB, con degradacion de calidad no medida en esta model card.
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB, L40S 48 GB o dos RTX 4090 de 24 GB con reparto de tensores (no documentado por el autor).
- GPU de consumo: en BF16 cabe en una RTX 4090 de 24 GB con margen limitado; en cuantizacion de 4 u 8 bits cabe en GPUs de 8-12 GB (por ejemplo RTX 3080 o RTX 4070), aunque el autor no publica mediciones.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint, y no se incluyen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 15,2 GB, coherente con pesos BF16 completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Datos clave |
|---|---:|---|---|---|---|
| Este checkpoint (CAPS Finance) | 7,62 B | No disponible | Finanzas (ingles) | Apache 2.0 | FinanceReasoning Hard pass@1: 35,0 % |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | No disponible en esta informacion | Generalista, multilingue | Apache 2.0 | FinanceReasoning Hard pass@1: 10,0 % |
| Otros checkpoints CAPS del autor | No disponible | No disponible | Math, Code, Medicine, Law | Apache 2.0 (segun la model card del proyecto) | Mejoras de +6 a +33 pp por dominio |
| Alternativas financieras de 7 B | No disponible | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

La comparacion mas directa es con el propio modelo base: comparten arquitectura, tamano y licencia, y la diferencia se limita al ajuste fino con 720 ejemplos financieros. Frente a otros checkpoints CAPS del mismo proyecto, este destaca por su ganancia de +25,0 pp en finanzas, la segunda mayor tras medicina. No se dispone en la informacion proporcionada de resultados de modelos financieros comparables de terceros.

## Limitaciones y advertencias

- Evaluacion no independiente: las 100 preguntas de FinanceReasoning Hard se usaron repetidamente para desarrollo y seleccion de checkpoints, sin conjunto de validacion separado; los 35/100 no estiman generalizacion real.
- Riesgo de errores factuales, de razonamiento y de calculo, reconocido explicitamente por el autor. La verificacion aritmetica de los datos no garantiza derivaciones correctas.
- Sesgos: no se documenta analisis de sesgos; el entrenamiento se limita a datos sinteticos de 90 fuentes financieras, lo que puede introducir sesgos de dominio y estilo.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado ni respaldado en esta ficha.
- Longitud de contexto: no documentada para este checkpoint; depende de la configuracion heredada de Qwen2.5-7B-Instruct, no verificada aqui.
- Fase de entrenamiento intermedia: corresponde al epoch 1 de un plan de cinco epocas; el autor indica que lo retuvo explicitamente tras su evaluacion, pero no se documenta por que se detuvo en el paso 45.
- Licencia: Apache 2.0 permite uso comercial, pero la calidad del checkpoint investigacional no esta garantizada para produccion financiera.
- Sin adaptadores ni pesos cuantizados en el repositorio: solo hay BF16 completo (15,2 GB), lo que condiciona el despliegue en hardware limitado.
- Repositorio con muy bajo uso (2 descargas, 0 likes en el momento de la consulta): no hay evidencia externa de robustez ni auditoria por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS-Finance720-Paired-Full-SFT-Epoch1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revision del modelo base utilizada: a09a35458c702b33eeacc393d103063234e8bc28 (en el repositorio de Qwen/Qwen2.5-7B-Instruct)
- Figura comparativa referenciada en la model card: `./figure_pass_at_1.png` y `./figure_pass_at_1.pdf` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
