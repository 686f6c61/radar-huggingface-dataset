# MKhlystun/longvqu-eval-adapters

## Resumen

LongVQU-Eval adapters es un conjunto de 26 adaptadores LoRA (PEFT) desarrollados por M. Khlystun (Hofstra University) para la competicion LongVQU-Eval, centrada en la evaluacion de calidad de video de larga duracion mediante modelos de vision-lenguaje. El repositorio no contiene un modelo completo, sino los pesos de adaptadores de rango 16 y alpha 32 aplicados sobre las capas de proyeccion de dos modelos base publicos: Qwen/Qwen3.8-27B (25 adaptadores) y google/gemma-4-31B-it (1 adaptador). El objetivo es responder preguntas de opcion multiple sobre la calidad perceptiva, la deteccion de distorsiones y las relaciones temporales en videos largos.

La solucion combina un ensemble de adaptadores con enrutamiento por categoria, apilamiento con LightGBM y un prior de polaridad para preguntas de tipo si/no graduadas. El sistema obtuvo una puntuacion final de 0,62 en la fase de test de Codabench (LQU 0,65, CQR 0,48, GQU 0,73). Es relevante para investigadores que trabajen en evaluacion automatica de calidad de video (VQA de calidad) y en el uso de ensembles de VLM con adaptadores ligeros, ya que documenta un pipeline completo reproducible, aunque con requisitos de hardware elevados (GPU de 80 GB).

El repositorio incluye codigo de extraccion de caracteristicas de senal, puntuacion zero-shot con vLLM, entrenamiento e inferencia LoRA, scripts de ensemble y predicciones de referencia para verificacion. Su licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y Gemma-4-31B-it tienen sus propias condiciones que deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers de vision-lenguaje Qwen3.8-27B y Gemma-4-31B-it |
| Parametros totales | no disponible (adaptadores: rango 16, alpha 32; ~7,9 GB en total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors por adaptador) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente adaptadores LoRA de rango 16 y alpha 32 insertados en todas las capas de proyeccion del modelo de lenguaje de dos VLM base: Qwen3.8-27B (25 adaptadores) y Gemma-4-31B-it (1 adaptador, `ft_full_Gm`). No se entrena ni se publica el modelo completo; el peso de los adaptadores es de aproximadamente 7,9 GB en total. Cada adaptador se entrena con un esquema de muestreo de fotogramas especifico (numero de fotogramas uniformes, de intervalo y eventos, y resolucion de lado mayor o de intervalo), que debe replicarse en inferencia mediante los flags correspondientes de `code/src/ft_lora.py`.

El pipeline completo incluye extraccion de caracteristicas de senal por fotograma y por candidato, puntuacion zero-shot de opciones con Qwen3.8 mediante vLLM, generacion de curvas de calidad, prediccion con los adaptadores completos y un apilador LightGBM entrenado sobre predicciones out-of-fold del conjunto de desarrollo. Los adaptadores `fold_*` se entrenaron sobre 4/5 del conjunto de desarrollo con validacion cruzada de 5 folds, y en test se promedian los cinco folds de cada grupo. El enrutamiento final asigna categorias concretas (Comparison y Temporal relationship a HF; Severity a HL+HL0; Detection a HC+H0) y aplica un prior de polaridad para preguntas si/no graduadas.

## Capacidades

- Evaluacion de calidad de video de larga duracion mediante preguntas de opcion multiple (LQU, CQR, GQU).
- Deteccion de distorsiones y cambios de grado en la calidad del video.
- Razonamiento sobre relaciones temporales entre segmentos de video.
- Comparacion de calidad entre videos o fragmentos.
- Estimacion de severidad y confort perceptual.
- Puntuacion zero-shot de opciones con vLLM sobre el modelo base Qwen3.8-27B.
- Ensemble de multiples adaptadores con enrutamiento por categoria.
- Calibracion de preguntas si/no graduadas mediante prior de polaridad.
- Procesamiento de video a 2 fps con cache de fotogramas JPEG a 640 px.
- No soporta tool calling, agentes ni generacion de texto general: es un sistema especializado de clasificacion de opciones.

## Casos de uso

- Evaluacion automatica de calidad de video en plataformas de streaming: el ensemble de adaptadores permite puntuar la calidad percibida de videos largos y detectar degradaciones, usando el pipeline de extraccion de fotogramas y el stacker LightGBM para producir una opcion por pregunta.
- Control de calidad en pipelines de transcodificacion: los adaptadores de deteccion (HC+H0) identifican cambios de grado en la calidad tras recodificar, lo que permite validar configuraciones de bitrate y codec antes de publicar.
- Investigacion en VQA de calidad: el repositorio ofrece codigo reproducible, predicciones de referencia y caracteristicas de senal para comparar metodos de evaluacion de calidad de video con VLM.
- Monitorizacion de calidad en directo grabado: el modelo puede analizar relaciones temporales y comparar segmentos, util para detectar caidas de calidad intermitentes en grabaciones largas.
- Benchmarking de modelos de vision-lenguaje: sirve como base para experimentar con adaptadores LoRA sobre Qwen3.8-27B y Gemma-4-31B-it en tareas de evaluacion perceptual.
- Generacion de informes de severidad y confort: los adaptadores HL+HL0 estiman el grado de molestia perceptual, aplicable a estudios de experiencia de usuario con contenido audiovisual.
- Verificacion de submissions en competiciones: las predicciones de test incluidas permiten validar la reproducibilidad del pipeline sin GPU, copiando los archivos y ejecutando el enrutamiento final.

## Benchmarks y rendimiento

Resultados de la fase de test de LongVQU-Eval (Codabench, usuario mkhlystun):

| Metrica | Puntuacion |
|---|---|
| Final | 0,62 |
| LQU | 0,65 |
| CQR | 0,48 |
| GQU | 0,73 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: GPU con 80 GB (A100/H100) para Qwen3.8-27B; Gemma-4-31B-it requiere dos GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB. No cabe en GPU de consumo (RTX 4090 de 24 GB) con los modelos base completos.
- Despliegue: scripts propios con PyTorch 2.13, transformers 5.19, peft 0.21 y vLLM 0.32 (solo para puntuacion zero-shot). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 4 segundos por pregunta en el pipeline completo.
- Entorno: Linux, Python 3.11, CUDA; decodificacion de video con decord y av; SLURM para trabajos de una GPU (dos para Gemma).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongVQU-Eval adapters (este) | Adaptadores LoRA sobre 27B y 31B | no disponible | Evaluacion de calidad de video | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | VLM general | no disponible | Hugging Face |
| google/gemma-4-31B-it (base) | 31B | no disponible | VLM general | no disponible | Hugging Face |

No se dispone de datos de rendimiento de alternativas especializadas en evaluacion de calidad de video en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen adaptadores LoRA; es imprescindible descargar por separado los modelos base Qwen3.8-27B y Gemma-4-31B-it y respetar sus licencias.
- Requiere hardware de gama alta (GPU de 80 GB; dos para Gemma), lo que limita su uso a entornos de investigacion o produccion con infraestructura dedicada.
- El rendimiento en CQR es bajo (0,48), lo que indica dificultades en preguntas de razonamiento de calidad complejas.
- Los flags de muestreo de fotogramas deben coincidir exactamente con los usados en entrenamiento para cada adaptador; un uso incorrecto degrada las predicciones.
- No es un modelo de proposito general: no genera texto libre, no soporta tool calling ni agentes.
- Riesgo de alucinacion en la seleccion de opciones, mitigado parcialmente por el ensemble y el stacker, pero no eliminado.
- No se documentan sesgos conocidos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- El pipeline depende de versiones muy concretas de librerias (torch 2.13, transformers 5.19, peft 0.21, vllm 0.32), lo que puede complicar la reproducibilidad futura.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial esta condicionado por las licencias de los modelos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MKhlystun/longvqu-eval-adapters
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B-it
- Dataset de test: https://huggingface.co/datasets/Aarna004/LongVQU-Eval
- Dataset de desarrollo: https://huggingface.co/datasets/Aarna004/LongVQUBench
- Paper de referencia: arXiv:2607.01086
