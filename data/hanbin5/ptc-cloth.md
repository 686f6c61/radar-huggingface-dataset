# hanbin5/ptc-cloth

## Resumen

PT-C es un conjunto de pesos, decodificadores y estadisticas correspondientes a los experimentos PT-C sobre un simulador de movimiento de tejidos (PyFleX), publicados por el usuario hanbin5 en Hugging Face. No se trata de un modelo de lenguaje, sino de un world model: un predictor que opera sobre los tokens de parche congelados de un codificador DINOv2 ViT-S/14 (196 tokens de 384 dimensiones por fotograma) y que aprende a predecir la evolucion de una escena fisica simulada. El repositorio incluye variantes PT-A, PT-B y PT-C (formas hamiltonianas A y B, y forma libre C), asi como PV-A, PV-B y PV-C sobre el token medio, con distintas semillas.

El modelo resuelve el problema de predecir la dinamica de un tejido en simulacion a partir de representaciones visuales congeladas, sin reentrenar el codificador. Es relevante en el contexto de la investigacion en world models y aprendizaje de dinamicas fisicas, donde interesa evaluar si un predictor sobre latentes preentrenados puede capturar la evolucion de un sistema deformable. El repositorio tiene 0,8 GB e incluye checkpoints en formato PyTorch (`.pt`) en cinco pasos de entrenamiento (53.014, 55.053, 57.092, 59.131 y 61.170), junto con configuraciones, logs y salidas de evaluacion.

La informacion disponible es escasa en cuanto a especificaciones formales: no se declara licencia, no hay pipeline definido, no se indican idiomas ni se publican resultados de benchmarks en la model card. La ficha refleja fielmente lo que el autor documenta y marca como no disponible todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor sobre tokens de parche congelados de DINOv2 ViT-S/14 (196 tokens de 384 dimensiones); variantes PT-A, PT-B, PT-C (formas hamiltonianas A, B y forma libre C) y PV-A, PV-B, PV-C (token medio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre clips de 13 fotogramas con frameskip 5) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (modelo de vision/dinamica, no linguistico) |
| Licencia | no disponible (el autor indica que no se ha elegido licencia) |
| Formato de pesos | PyTorch `.pt` (state dictionaries); checkpoints DINO-WM en `.pth` con pickling de modulos completos |

## Arquitectura y entrenamiento

Los predictores operan exclusivamente sobre los tokens de parche congelados de DINOv2 ViT-S/14 producidos por DINO-WM: 196 tokens de 384 numeros por fotograma. El codificador no se almacena en este repositorio. Las variantes PT-A y PT-B implementan formas hamiltonianas, PT-C una forma libre sobre los 196 tokens, y las variantes PV operan sobre el token medio. Los decodificadores compartidos D0 y D1 reconstruyen los pixeles del tejido a partir de los fotogramas de tokens predichos, alternando segun la paridad del episodio.

El entrenamiento usa lotes de 8, clips de 13 fotogramas con frameskip 5, una perdida autoalimentada de 7 pasos desde el fotograma real 3, 61.170 pasos, AdamW con lr 5e-5 y weight decay 1e-3, 611 pasos de warm-up seguidos de coseno, norma de gradiente 1, fp32 y dropout 0. Las variantes R-TF y R-TF-q sustituyen la perdida autoalimentada por teacher forcing. Los experimentos incluyen entrenamiento sobre nueve tamanos de tejido, cuatro tamanos (0,60, 0,80, 1,25 y 1,60x) y dos tamanos (0,80 y 1,25x), con semillas 0 a 2. La variante B-mid2 emplea la receta de DINO-WM (lote 24, 61.875 pasos, TF32 y autocast bf16) sobre los episodios de 0,80x y 1,25x.

## Capacidades

- Prediccion de la dinamica de un tejido en simulacion a partir de tokens visuales congelados de DINOv2 ViT-S/14.
- Generacion de fotogramas de tokens predichos y reconstruccion de pixeles del tejido mediante los decodificadores D0 y D1.
- Evaluacion de recuento de pixeles de tejido frente a los recuentos reales de cada episodio de evaluacion.
- Variantes con forma hamiltoniana (PT-A, PT-B) y forma libre (PT-C) para comparar inductivos fisicos.
- Variantes sobre token medio (PV-A, PV-B, PV-C) como linea base de representacion agregada.
- Entrenamiento multi-tamano (nueve, cuatro y dos tamanos de tejido) para estudiar generalizacion entre escalas.
- Reproducibilidad de los informes sin GPU a partir de los ficheros de evaluacion incluidos.
- No se documentan capacidades de tool calling, agentes, multilingue, vision general, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en world models fisicos: el predictor permite estudiar si un modelo sobre latentes congelados captura la dinamica de un sistema deformable, comparando formas hamiltonianas frente a forma libre con las variantes PT-A, PT-B y PT-C.
- Prediccion de simulaciones de tejidos: dado un clip de 13 fotogramas de una simulacion PyFleX, el modelo predice los fotogramas de tokens siguientes y los decodifica a pixeles para estimar la evolucion del tejido.
- Evaluacion de generalizacion entre escalas: los conjuntos de cuatro y dos tamanos permiten medir si el predictor entrenado en ciertas escalas se transfiere a tamanos no vistos, usando el conjunto de evaluacion externo.
- Reproduccion de resultados sin GPU: los ficheros de `eval/`, `eval_inputs/` y el codigo de la rama permiten regenerar los cinco informes y sus veredictos sin hardware grafico, util para revision por pares.
- Estudio de decodificadores: los decodificadores compartidos D0 y D1 permiten analizar como se reconstruyen los pixeles del tejido a partir de tokens predichos y comparar con la lectura de tokens reales (`vread.npz`).
- Benchmark de receta de entrenamiento: la variante M (predictor ViT de DINO-WM con la receta de PT-C) sirve para aislar el efecto de la receta frente al de la arquitectura del predictor.
- Analisis de estabilidad de checkpoints: los cinco checkpoints promediados por informe permiten estudiar la variacion del predictor a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los informes y veredictos en la rama del repositorio de codigo, pero no incluye cifras numericas de rendimiento en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,8 GB y los pesos se almacenan en fp32, lo que sugiere requisitos modestos, pero no se documenta una estimacion.
- GPU recomendadas: no disponible. El autor menciona que la semilla 0 de la division de recetas se entreno en una Colab A100.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se realizo en A100 y no se documenta inferencia en GPU de consumo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el codigo de la rama del repositorio es el unico mecanismo descrito.
- Latencia y throughput: no disponibles.
- Nota: los checkpoints DINO-WM `model_14.pth` y `model_15.pth` requieren `weights_only=False` y ejecutan codigo pickled; abrirlos solo si se confia en la fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PT-C (este) | no disponible | clips de 13 fotogramas | no disponible | no disponible | Hugging Face, 0,8 GB |
| DINO-WM (checkpoints en hanbin5/dino-wm-cloth-size) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Predictor ViT de DINO-WM con receta PT-C (variante M) | no disponible | no disponible | no disponible | no disponible | Hugging Face (en este repo) |

No se dispone de datos numericos para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se ha elegido licencia para los ficheros; el uso comercial queda sin marco legal explicito y debe consultarse con el autor.
- El modelo no es linguistico: no soporta generacion de texto, codigo, matematicas ni conversacion; su dominio es la prediccion de dinamica de tejidos en simulacion.
- El codificador DINOv2 ViT-S/14 no se almacena en el repositorio; sin el, los predictores no pueden usarse de forma autonoma.
- Los checkpoints DINO-WM en `.pth` usan pickling de modulos completos y requieren `weights_only=False`, lo que supone un riesgo de ejecucion de codigo si la fuente no es de confianza.
- Los ficheros de evaluacion conservan rutas absolutas de la maquina que los genero en sus entradas `meta`, lo que puede revelar informacion del entorno y complicar su reutilizacion directa.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; al ser un modelo de simulacion, el riesgo principal es la divergencia entre prediccion y dinamica real fuera de las condiciones de entrenamiento.
- La generalizacion a tamanos de tejido fuera de los conjuntos de entrenamiento no esta cuantificada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanbin5/ptc-cloth
- Codigo y rama del proyecto: https://github.com/jongmin-s-multicore/thread0/tree/hanbin5/ptc-cloth (carpeta `ptc_cloth/`)
- Dataset de entrenamiento: https://huggingface.co/datasets/hanbin5/cloth-sim
- Dataset de evaluacion: https://huggingface.co/datasets/hanbin5/cloth-sim-eval
- Checkpoints DINO-WM: https://huggingface.co/hanbin5/dino-wm-cloth-size
