# Crossberry/linker-tiny-lm

## Resumen

Linker Tiny LM es un modelo de lenguaje a nivel de carácter desarrollado por Crossberry como demostración técnica del motor de tensores nativo en C llamado Linker. No es un transformer: se trata de un perceptrón multicapa (MLP) con una única capa oculta que recibe una ventana de 10 caracteres codificados en one-hot y predice el siguiente carácter mediante softmax. Con 183.361 parámetros en float32, su propósito es validar de extremo a extremo el motor Linker, el formato de empaquetado LINKM v1 y el pipeline de publicación, no competir con modelos generativos de gran escala.

El modelo se entrenó sobre el corpus público Tiny Shakespeare (1.115.394 bytes) durante 6.000 pasos de SGD en aproximadamente siete minutos sobre 2 vCPU. Alcanza una entropía cruzada de validación de 2,188 nats/carácter, mejor que las líneas base de unigramas (3,347) y bigramas suavizados (2,482), lo que confirma que aprende estructura estadística del corpus, aunque a nivel de palabra los textos generados siguen siendo ininteligibles.

Su relevancia es fundamentalmente educativa y de ingeniería: documenta un formato de paquete de modelo (LINKM v1) con verificación de integridad SHA-256 por tensor, un motor de autograd inverso en modo eager y una implementación de referencia en Python que se contrasta byte a byte con el codec nativo en C. Es útil para quienes quieran entender el ciclo completo de entrenamiento, serialización y carga de un modelo mínimo sin depender de PyTorch ni de infraestructura de transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP one-hot: linear → tanh → linear → softmax |
| Parámetros totales | 183.361 (todos F32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 caracteres |
| Tipos de cuantización | no disponible (pesos F32 en el paquete LINKM v1) |
| Idiomas soportados | en, ta (el tamil solo aparece en la documentación; el entrenamiento es exclusivamente en inglés shakespeariano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete LINKM v1 (`.lmt` tensores con cabecera SHA-256 de 128 bytes), archivo `.linkm.tar.gz`, y `weights.npz` en NumPy |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa sin atención ni embeddings. La entrada es una ventana de 10 caracteres codificada en one-hot con ancho 650 (10 posiciones × 65 caracteres de vocabulario). La primera capa lineal proyecta a una anchura oculta de 256, se aplica una activación tanh y una segunda capa lineal produce logits sobre los 65 caracteres del vocabulario, seguida de softmax. El vocabulario es el conjunto ordenado de caracteres presentes en el corpus de entrenamiento.

El entrenamiento usó el corpus Tiny Shakespeare con partición 90/10 (1.003.854 caracteres de entrenamiento y 111.540 de validación). El objetivo fue entropía cruzada media sobre objetivos one-hot de siguiente carácter, optimizado con SGD, tamaño de lote 64 y ventana aleatoria nueva en cada paso. La tasa de aprendizaje siguió un decaimiento escalonado de 0,40 a 0,25 en el paso 2.000 y a 0,12 en el paso 4.500, durante 6.000 pasos totales con semilla 1337. El motor subyacente es el núcleo nativo en C de Linker con backend AVX2 en x86-64. No hubo RLHF, DPO ni ajuste por preferencias; tampoco decodificación especulativa ni atención lineal, al no existir mecanismo de atención.

## Capacidades

- Predicción de siguiente carácter a partir de una ventana fija de 10 caracteres.
- Generación de texto por muestreo de la distribución softmax (temperatura configurable; el autor documenta muestras a temperatura 0,8).
- Reproducción de estructura superficial del corpus: nombres de hablante en mayúsculas seguidas de dos puntos, saltos de verso y secuencias de letras con estadística similar al inglés.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de capacidades multilingües reales: el tamil figura en los metadatos, pero el modelo solo se entrenó con texto en inglés.
- No tiene modo de razonamiento (thinking), visión, audio ni ninguna modalidad adicional.
- Carga y validación del paquete mediante el lector de referencia en Python (`read_linkm`), con verificación de integridad SHA-256 por tensor.

## Casos de uso

- Validación del motor Linker: sirve como prueba de extremo a extremo del autograd inverso, las operaciones de matmul con AVX2 y el codec de tensores en C, verificando que la salida del escritor de referencia en Python coincide byte a byte con la del codec nativo.
- Prueba de formatos de serialización: permite ejercitar el formato LINKM v1 (manifiesto, arquitectura, tensores `.lmt`, índice de integridad) en pipelines de publicación y verificación de artefactos.
- Docencia sobre modelos de lenguaje: ilustra con un ejemplo mínimo y reproducible (7 minutos en 2 vCPU) conceptos como codificación one-hot, entropía cruzada, SGD con decaimiento de tasa y comparación con líneas base de n-gramas.
- Referencia para implementaciones desde cero: el par `training-config.json` y `train_log.json` permite replicar el entrenamiento y contrastar curvas de pérdida sin infraestructura de deep learning.
- Verificación de integridad de artefactos: el comando `sha256sum -c` sobre `integrity/sha256.lm` y las cabeceras por tensor sirven como ejemplo de cadena de custodia de pesos en entornos de investigación.
- Prueba de carga en Python: el ejemplo `generate_tiny_lm.py` del repositorio Linker permite validar el lector de referencia y la reconstrucción manual del forward pass antes de que exista el cargador nativo MZX.

## Benchmarks y rendimiento

Resultados publicados por el autor en la partición de validación (entropía cruzada en nats/carácter):

| Modelo | Entropía cruzada de validación |
|---|---|
| Adivinanza uniforme | 4,174 |
| Unigrama (frecuencias de entrenamiento) | 3,347 |
| Bigrama (suavizado add-one) | 2,482 |
| Linker Tiny LM (paso 6.000) | 2,188 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en F32 (183.361 × 4 bytes ≈ 733 KB), más el estado de activaciones, despreciable en cualquier GPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se completó en 2 vCPU y la inferencia es viable en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: lector de referencia en Python del repositorio Linker; el cargador nativo MZX (`model_load`/`model_predict`) está en la hoja de ruta y no implementado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma medida; el entrenamiento completo (6.000 pasos, lote 64) tardó aproximadamente 7 minutos en 2 vCPU, lo que da una idea del orden de magnitud por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linker Tiny LM | 183.361 | 10 caracteres | MLP one-hot | Apache-2.0 | Hugging Face, paquete LINKM v1 |
| Modelos char-RNN tipo Karpathy | variable (típicamente 0,1–10 M) | 50–200 caracteres | RNN/LSTM | MIT (referencia) | Repositorios públicos |
| nanoGPT (char-level) | ~10 M | 256 caracteres | Transformer decoder | MIT | GitHub |
| n-gramas con suavizado | no paramétrico | n–1 caracteres | modelo estadístico | no aplica | implementaciones varias |

No se dispone de comparativas publicadas con métricas homogéneas frente a estos modelos en la información proporcionada; la comparación es estructural. Frente a un transformer char-level del orden de 10 M de parámetros, Linker Tiny LM es dos órdenes de magnitud menor y carece de atención, por lo que su calidad de generación es sustancialmente inferior.

## Limitaciones y advertencias

- Escala educativa: sin atención, sin embeddings y con contexto de solo 10 caracteres; el texto generado es estructuralmente plausible pero ininteligible a nivel de palabra.
- El modelo solo imita el dominio de Shakespeare en dominio público; no generaliza a otros registros ni a otros idiomas.
- El tamil aparece en los metadatos de idioma, pero no hay evidencia de entrenamiento en tamil; el resumen en tamil de la model card es documentación, no capacidad del modelo.
- LINKM v1 no define especificación de tokenizer; el archivo `vocab.txt` es una extensión pasiva y cada consumidor debe gestionar la codificación de caracteres por su cuenta.
- El cargador nativo MZX no está implementado; el uso en producción requiere el lector de referencia en Python y reconstruir manualmente el forward pass.
- Riesgo de alucinación irrelevante en el sentido habitual, pero sí de generar secuencias sin sentido semántico; no debe usarse para tareas de generación de contenido real.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es apto para producción por su calidad y por la ausencia de herramientas de despliegue maduras.
- Sesgos: al entrenarse solo con Shakespeare, reproduce sesgos de género, época y registro de ese corpus; no se documenta ninguna mitigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crossberry/linker-tiny-lm
- Repositorio del motor Linker: https://github.com/mozhi-cb/Linker
- Documentación del formato LINKM v1: https://github.com/mozhi-cb/Linker/blob/main/docs/linkm-format.md
- Ejemplo de generación: `python/examples/generate_tiny_lm.py` en el repositorio Linker
- Corpus Tiny Shakespeare (karpathy/char-rnn): https://github.com/karpathy/char-rnn
