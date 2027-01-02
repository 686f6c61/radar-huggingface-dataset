# BurnyCoder/gphyt-attnres-standard

## Resumen

GPhyT-S Standard es la version base (sin Attention Residuals) del estudio de modelos GPhyT para simulacion fisica de Libor Burian (BurnyCoder). Se trata de un transformer de 12 capas y anchura 192 entrenado desde cero para predecir campos fisicos 2D en rejilla 128x64 (flujo radiativo y convectivo) sobre el conjunto de datos The Well. El modelo actua como surrogate aprendido: dado un historial de cuatro fotogramas de contexto, genera trayectorias autoregresivas de 12 y 24 pasos.

Su relevancia es metodologica: sirve como linea base controlada frente a las variantes con Block Attention Residuals del mismo estudio, con las que comparte semillas (0-5), inicializacion emparejada, AdamW, batch efectivo 16, autocast BF16 y 3175 actualizaciones fijas. El autor reporta que en el split completo de prueba radiativa esta version obtiene un NMSE medio a 12 pasos de 0,39277, frente a 0,28917 de la variante con Block Attention Residuals (un 26,38 % peor). El repositorio pesa 0,4 GB e incluye los seis checkpoints de semilla en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, anchura 192, anchura MLP 768, 3 cabezas de atencion, con residuales aditivos originales de GPhyT y self-attention estandar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4 fotogramas de contexto (entrada fija, no ventana de tokens) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16/FP32; no se documentan formatos cuantizados) |
| Idiomas soportados | no aplica (modelo de campos fisicos, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero `seedN/model.safetensors` por semilla, 0-5) |

## Arquitectura y entrenamiento

Transformer de 12 capas con anchura 192, MLP de anchura 768 y 3 cabezas de atencion, operando sobre campos de 128x64 con cinco canales canonicos y cuatro fotogramas de contexto. A diferencia de las variantes del estudio, esta version mantiene las conexiones residuales aditivas originales de GPhyT y la self-attention estandar, describiendo trayectorias mediante decodificacion autoregresiva con actualizacion fija. El tamano del repo (0,4 GB) sugiere un modelo pequeno, pero el numero exacto de parametros no esta publicado en la informacion disponible.

Entrenamiento desde cero sobre un subconjunto preregistrado de The Well (arxiv:2412.00568), con splits oficiales de trayectorias y normalizacion calculada solo con el conjunto de entrenamiento. Se usaron 3175 actualizaciones fijas, AdamW con el mismo scheduler que las demas variantes, batch efectivo 16 y autocast BF16. Las contracciones de routing de FLA heredan autocast pese a los casts explicitos a FP32; las sumas crudas de Block se acumulan en el flujo residual FP32. Existe una auditoria de arquitectura que documenta la correccion de una intervencion previa a la evaluacion y una divulgacion posterior al congelado sobre la descripcion de precision.

## Capacidades

- Prediccion autoregresiva de campos fisicos 2D en rejilla 128x64 con cinco canales canonicos (incluido flujo radiativo y convectivo; la flotabilidad es un canal independiente y no equivale a temperatura).
- Inferencia multi-step a 1, 12 y 24 pasos de pronostico con actualizacion fija.
- Normalizacion por dataset mediante `normalization.json`; los canales ausentes deben quedar a cero y enmascararse en metricas y en el feedback autoregresivo.
- Evaluacion reproducible con codigo de pronostico y puntuacion en `evaluation.py` y bateria de tests en `test_experiment.py`.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Linea base reproducible para investigacion en sustitutos fisicos: permite comparar arquitecturas alternativas (por ejemplo, variantes con Attention Residuals) bajo el mismo protocolo de 3175 actualizaciones, batch 16 y semillas emparejadas.
- Estudio de metodos de residuales: al mantener residuales aditivos y self-attention estandar, sirve como control para aislar el efecto de mecanismos propuestos en el flujo residual.
- Evaluacion de error de pronostico multi-paso: su codigo de evaluacion reporta errores a 1, 12 y 24 pasos por semilla, util para medir degradacion autoregresiva en modelos de rollouts.
- Analisis de fallos fisicos: permite estudiar el predominio de la primera ventana en el error de conveccion y la aparicion de densidades negativas en predicciones radiativas.
- Docencia y reproduccion: con un repo de 0,4 GB y un flujo `uv sync --locked` mas carga de safetensors, es viable reproducir el experimento en una sola GPU de consumo.
- Generacion de ejemplos comparativos: los ficheros de animaciones del estudio incluyen trayectorias de prueba y ventanas de pronostico de la semilla cero, utiles para presentar diferencias cualitativas entre variantes.

## Benchmarks y rendimiento

| Metrica (split radiativo completo) | GPhyT-S Standard (0,39277) | GPhyT + Block AttnRes (0,28917) | Persistencia (0,41901) |
|---|---|---|---|
| NMSE medio a 12 pasos | 0,39277 | 0,28917 | 0,41901 |
| Diferencia relativa frente a Block | +26,38 % de error | referencia | -30,99 % (Block vs persistencia) |

Nota: el ranking radiativo se eligio descriptivamente tras ver los resultados y varia por semilla; Standard y Block usan seis semillas cada una. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Todas las variantes entrenadas pierden frente a persistencia en conveccion bajo la metrica fija, y las predicciones radiativas presentan con frecuencia densidad negativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0,4 GB con seis checkpoints) es muy reducida, del orden de decenas a cientos de MB en BF16, y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponibles; el entrenamiento uso autocast BF16 y la inferencia puede ejecutarse en GPU consumer o incluso CPU con operaciones estandar de PyTorch.
- Caben en GPU consumer: si, con alta probabilidad cualquier GPU con soporte BF16/FP32; no se especifica un minimo.
- Opciones de despliegue: carga mediante `gphyt_attnres_study.model.make_model(config, residual_mode, seed)` y `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NMSE radiativo a 12 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPhyT-S Standard (este modelo) | no disponible | 4 fotogramas | 0,39277 | MIT | Hugging Face (6 semillas) |
| GPhyT + Block Attention Residuals | no disponible | 4 fotogramas | 0,28917 | MIT (mismo estudio) | Hugging Face / repo del estudio |
| GPhyT + Full / Uniform Block (exploratorias, 3 semillas c/u) | no disponible | 4 fotogramas | no disponible en la informacion proporcionada | MIT (mismo estudio) | repo del estudio |
| Persistencia (baseline no aprendido) | 0 | no aplica | 0,41901 | no aplica | no aplica |

## Limitaciones y advertencias

- Son sustitutos de investigacion: no son solvers numericos ni predictores validados para fisica no vista.
- El ranking radiativo se eligio tras ver los resultados y varia segun la semilla; la prueba preregistrada de dos datasets no establece significacion frente a todos los comparadores.
- Todas las variantes entrenadas pierden frente a persistencia en conveccion bajo la metrica fija, y las predicciones radiativas producen con frecuencia densidad negativa.
- La primera ventana domina el error medio de conveccion en los modelos entrenados.
- Resolucion espacial gruesa, presupuesto de computo local acotado y solo seis pares de semillas primarios limitan las conclusiones.
- Todas las trayectorias retenidas comparten el primer fotograma con el entrenamiento en otro parametro fisico, lo que puede inflar la evaluacion.
- La flotabilidad es un canal separado y no debe interpretarse como temperatura.
- Los canales ausentes deben permanecer a cero y enmascararse en metricas y en el feedback autoregresivo; ignorarlo invalida la evaluacion.
- La cuantizacion no esta documentada; el uso en produccion exige revalidar la precision, especialmente por las sutilezas de autocast BF16/FP32 descritas en la auditoria de arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/gphyt-attnres-standard
- Repositorio del estudio: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer
- Analisis primario: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/primary_analysis.json
- Protocolo: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/docs/protocol.md
- Resumen de precision (entrenados): https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/accuracy_summary.csv
- Resumen de precision (inicializados): https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/untrained/accuracy_summary.csv
- Errores por ventana: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/window_errors.csv
- Animaciones y ejemplos: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/animations/README.md
- Revision independiente: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/reviews/independent-study.md
- Codigo de evaluacion: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/src/gphyt_attnres_study/evaluation.py
- Tests: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/tests/test_experiment.py
- Interpretacion medida: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/interpretation.md
- Auditoria de arquitectura: https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/architecture-audit.md
- Dataset The Well: https://arxiv.org/abs/2412.00568
- Referencias adicionales citadas en las etiquetas: arxiv:2509.13805, arxiv:2603.15031
