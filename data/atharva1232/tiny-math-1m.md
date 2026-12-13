# Atharva1232/tiny-math-1m

## Resumen

tiny-math-1m es un artefacto de investigacion publicado por Atharva Gupta (usuario Atharva1232) que responde a una pregunta concreta: cual es el modelo mas pequeno capaz de aprender aritmetica basica con precision casi perfecta. El repositorio contiene tanto el modelo entrenado desde cero (aproximadamente 805.632 parametros, TinyGPT con vocabulario a nivel de digito) como el resultado de un experimento complementario sobre TinyStories-1M (3,75M parametros) y pythia-14m (14,1M parametros) mediante ajuste fino.

El hallazgo central no es el modelo en si, sino la demostracion de que el limite de los LLM preentrenados en aritmetica no residia en la capacidad del modelo, sino en la tokenizacion BPE: al forzar que las secuencias numericas se tokenicen digito a digito (manteniendo el mismo vocabulario de 50.257 tokens y los mismos pesos), TinyStories-1M paso de un 0,2% a un 99,7% de acierto en sumas de 4 digitos. Es, por tanto, un trabajo de mecanistica interpretativa y de analisis de tokenizadores mas que un modelo de produccion.

El modelo no esta pensado para uso general: su ventana de contexto, idioma y dominio estan acotados al problema de la suma de enteros de una longitud fija. Su valor es pedagogico y experimental, y resulta relevante ahora porque cuestiona supuestos habituales sobre la relacion entre escala y capacidad en tareas aritmeticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyGPT (transformer decoder-only, entrenado desde cero); variante de ajuste fino sobre TinyStories-1M y pythia-14m |
| Parametros totales | 805.632 (modelo from-scratch); 3,75M (TinyStories-1M ajustado); 14,1M (pythia-14m ajustado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio con codigo en PyTorch; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo principal es un TinyGPT entrenado desde cero con un tokenizador a nivel de digito, disenado especificamente para sumas de 4 digitos. El entrenamiento se realizo con generacion de datos sinteticos en tres formatos, seleccionando el formato final mediante un bake-off medido (no por preferencia). La evaluacion se hizo siempre por coincidencia exacta (exact match), nunca por perdida de entrenamiento ni recompensas moldeadas. Se empleo una sola semilla por celda, hecho que se declara explicitamente.

El experimento complementario ajusta modelos preentrenados (TinyStories-1M y pythia-14m) con una modificacion minima del tokenizador: las secuencias de digitos se tokenizan digito a digito en lugar de en fragmentos inconsistentes de BPE (por ejemplo, `1842` pasa de `['18','42']` a `['1','8','4','2']`), sin anadir tokens nuevos y manteniendo el vocabulario de 50.257. En pythia-14m solo se entrenaron los bloques transformer (1,19M parametros), dejando el vocabulario congelado. El trabajo documenta tambien forenses de NaN en fp16/AdamW durante el ajuste de pythia-14m, y toda la metodologia, incluidos resultados nulos y errores, esta registrada en `STATUS.md`.

## Capacidades

- Suma de enteros de 4 digitos con precision del 100,0% (5000/5000) en el modelo from-scratch de 805.632 parametros.
- Ajuste fino de LLM preentrenados para la misma tarea: 99,7% (n=2000) en TinyStories-1M y 99,8% (n=2000) en pythia-14m.
- Razonamiento aritmetico limitado estrictamente a la longitud de digito entrenada: 0% en cualquier otra longitud (comportamiento de "coreografia posicional de slots fijos").
- Generacion de texto: no aplica como capacidad general; el modelo esta especializado en la tarea aritmetica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (segun metadatos).
- Capacidades especiales: ninguna mas alla del experimento de tokenizacion; no hay modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre tokenizacion aritmetica: usar el modelo y el codigo de `train.py` para reproducir el experimento de tokenizacion digito a digito y medir el impacto en la precision de sumas; es adecuado porque el repositorio incluye generacion de datos, entrenamiento y evaluacion completos.
- Docencia en mecanistica interpretativa: emplear el modelo de 805.632 parametros como ejemplo minimo para explicar el fenomeno de "cliff" de capacidad (transicion de 0,2% a 100% entre 357k y 1,78M problemas) en un aula o laboratorio.
- Estudio de eficiencia de muestras: comparar curvas de aprendizaje entre 0,81M, 3,58M y 6,34M parametros con los datos de `results/` para analizar como la capacidad compra eficiencia de muestras.
- Auditoria de tokenizadores en pipelines de LLM: replicar el ajuste de TinyStories-1M sobre un tokenizador propio para verificar si los cortes BPE degradan tareas numericas en un modelo en produccion.
- Reproducibilidad de experimentos: usar `make_kernel.py` para generar kernels de Kaggle autocontenidos y validar los resultados en GPU sin dependencias locales.
- Analisis de estabilidad numerica: reutilizar `nan_autopsy.py` como referencia para diagnosticar NaN en entrenamiento fp16 con AdamW en modelos pequenos.
- Baseline para evaluacion aritmetica: emplear el modelo como referencia minima (0,81M parametros, 100% exact match) frente a la que comparar modelos mayores en tareas de suma de 4 digitos.

## Benchmarks y rendimiento

Resultados de suma de 4 digitos (exact match) publicados en la model card:

| Modelo (parametros reales) | 71k problemas | 357k problemas | 1,78M problemas |
|---|---|---|---|
| 0,81M from-scratch | 0,0% | 0,2% | 100,0% |
| 3,58M from-scratch | 0,0% | 95,7% | 100,0% |
| 6,34M from-scratch | 0,0% | 98,8% | 100,0% |

| Configuracion | Precision | n |
|---|---|---|
| From-scratch, vocabulario por digito | 100,0% | 5000 |
| TinyStories-1M ajustado (tokenizer corregido) | 99,7% | 2000 |
| pythia-14m ajustado (BPE nativo) | 99,8% | 2000 |
| Bigram count model (baseline) | 0,0% | no disponible |
| Modelo sin entrenar (baseline) | 0,0% | no disponible |
| LLM preentrenados zero-shot hasta 134,5M | 0% | no disponible |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo from-scratch de 805.632 parametros en fp32; el ajuste fino de pythia-14m requiere muy poca memoria adicional sobre el modelo base.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el trabajo se ejecuto en entornos tipo Kaggle (kernels en GPU) segun el repositorio.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o superior, y probablemente en CPU para inferencia del modelo pequeno.
- Opciones de despliegue: el repositorio proporciona codigo PyTorch propio (`train.py`, `verdict.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Precision (suma 4 digitos) | Licencia |
|---|---|---|---|---|---|
| tiny-math-1m (from-scratch) | 805.632 | no disponible | Suma 4 digitos | 100,0% (n=5000) | apache-2.0 |
| TinyStories-1M (ajustado, tokenizer corregido) | 3,75M | no disponible | Suma 4 digitos | 99,7% (n=2000) | no disponible |
| pythia-14m (ajustado) | 14,1M | no disponible | Suma 4 digitos | 99,8% (n=2000) | no disponible |
| LLM preentrenados hasta 134,5M (zero-shot) | hasta 134,5M | no disponible | Suma 4 digitos | 0% | no disponible |

La comparativa se limita a los modelos evaluados en el propio trabajo; no se dispone de datos de otros modelos aritmeticos especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Generalizacion nula fuera de la longitud entrenada: 100% de acierto a 4 digitos y 0% en cualquier otra longitud, lo que indica coreografia posicional de slots fijos en lugar de aprendizaje algoritmico.
- No es un modelo de proposito general: no se documentan capacidades de generacion libre, codigo, vision ni tool calling.
- Idioma limitado al ingles segun los metadatos; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinacion: no evaluado formalmente; el modelo esta disenado para producir una unica respuesta exacta en un formato fijo, por lo que fuera de distribucion el riesgo es alto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero el modelo carece de utilidad practica fuera de investigacion y docencia.
- Resultados con una sola semilla por celda (declarado por el autor): la variabilidad entre semillas no se ha medido.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB; conviene verificar la integridad de los artefactos antes de reutilizarlos.
- Los datos de la model card incluyen una fecha de creacion futura (2026-10-10) que debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Atharva1232/tiny-math-1m
- Repositorio GitHub citado: https://github.com/Its-Atharva-Gupta/tiny-math
- Documento VERDICT.md: referenciado en el repositorio anterior (no se dispone de URL directa)
- Documento STATUS.md: referenciado en el repositorio anterior (no se dispone de URL directa)
