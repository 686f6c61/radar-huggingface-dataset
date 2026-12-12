# kordelfrance/picofoldGPCR

## Resumen

PicoFold-GPCR (también denominado OlfaFold en su versión precursora) es un generador geométrico de receptores acoplados a proteína G (GPCR) condicionado por moléculas pequeñas, desarrollado por kordelfrance. Se trata de un modelo de difusión condicional de tamaño extremadamente reducido, con solo 367.000 parámetros, cuyo objetivo es deformar una traza de carbono alfa fija de un receptor olfativo (OR51E2, PDB 8F76) generando poses de sus siete hélices transmembrana. El modelo no genera secuencias de aminoácidos ni estructura atómica completa: produce un vector latente de 42 valores (seis por hélice: tres de traslación y tres de rotación eje-ángulo) que deforman el esqueleto de referencia.

El proyecto nace con una vocación educativa y de prototipado para aplicaciones móviles (iOS y Android) dentro del contexto de Scentience, una iniciativa centrada en la olfacción. La restricción de exportabilidad a hardware de borde condicionó la arquitectura: pocas operaciones y capas, con el objetivo de que el modelo sea inspeccionable, explicable y ejecutable en dispositivos móviles. Se inspira en el trabajo previo picofold de Dave Burke y sigue un enfoque de "aprender haciendo" documentado en código y matemáticas.

La relevancia actual del modelo es doble: por un lado, demuestra que es posible abordar la generación de geometría proteica con modelos de difusión minúsculos cuando se impone una representación fuertemente constreñida (hélices rígidas); por otro, sirve como banco de pruebas reproducible para entender la difusión condicional aplicada a bioestructura. El repositorio ocupa 0,4 GB y el modelo se distribuye en formato safetensors con pesos PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de difusión condicional (denoiser) sobre latente de 42 dimensiones; no es un transformer ni un modelo de lenguaje |
| Parametros totales | 367.000 (367k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada: latente ruidoso de 42 valores + features de molécula de 265 dimensiones + 16 features sinusoidales de tiempo |
| Tipos de cuantizacion | no disponible (el autor menciona exportación a móvil, pero no se documentan formatos de cuantización) |
| Idiomas soportados | no aplica (modelo geométrico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un denoiser de difusión condicional que aprende a recuperar un latente limpio \(z_0 \in \mathbb{R}^{42}\) a partir de una versión ruidosa \(z_t\), condicionado por features de molécula \(c \in \mathbb{R}^{265}\) y 16 features sinusoidales de tiempo \(\phi(t)\). El objetivo de entrenamiento es la predicción del latente limpio (no del ruido), con pérdida MSE normalizada por las 42 dimensiones. Se emplea un schedule de ruido coseno de 200 niveles y se forma \(z_t = \sqrt{\bar{\alpha}_t}\,z_0 + \sqrt{1-\bar{\alpha}_t}\,\epsilon\). El 20% de los ejemplos de entrenamiento se presentan sin condicionamiento molecular (features a cero) para que el modelo aprenda también la distribución marginal.

El entrenamiento usa batches de 64, optimizador AdamW con learning rate 0,001 y weight decay 0,0001, recorte de gradiente en 1 y una media móvil exponencial de pesos con decay 0,99 para la generación. La generación parte de un vector gaussiano sembrado y aplica 40 pasos DDIM por defecto. La representación constriñe el problema: cada una de las siete hélices se mantiene internamente rígida y solo se modifican su traslación y rotación; los bucles conectores reciben desplazamientos interpolados desde la geometría de referencia. La traza de referencia contiene 302 posiciones de carbono alfa de OR51E2 (PDB 8F76, cadena A, con propionato unido). Existen dos modos de ejecución: el modo A aprende poses artificiales y el modo B aprende poses proyectadas desde fotogramas de dinámica molecular publicados.

## Capacidades

- Generación de geometría de hélices GPCR: produce 42 valores de pose (6 por hélice) que deforman una traza de carbono alfa de referencia.
- Condicionamiento por molécula pequeña: acepta un vector de 265 features moleculares para guiar la generación.
- Generación incondicional: al entrenarse con dropout de condicionamiento del 20%, puede muestrear sin features de molécula.
- Muestreo por difusión con DDIM: 40 pasos por defecto, con schedule coseno de 200 niveles.
- Visualización de estructuras: el repositorio incluye visor y utilidades para representar la traza deformada.
- Exportabilidad a hardware de borde: arquitectura deliberadamente simple para su integración en apps iOS y Android.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Prototipado educativo de difusión aplicada a bioestructura: el modelo permite recorrer en ~200 líneas de código la carga de datos, el entrenamiento y la visualización de la pérdida junto a una estructura generada, lo que lo hace idóneo para docencia y talleres.
- Exploración de geometría de receptores olfativos: dado un vector de features de odorante, generar poses de las siete hélices de OR51E2 para estudiar cómo la química del ligando podría correlacionar con deformaciones del esqueleto.
- Generación condicionada en aplicaciones móviles: al ser exportable a iOS y Android, puede integrarse en apps de divulgación o herramientas de campo que visualicen estructuras GPCR deformadas a partir de descriptores moleculares.
- Banco de pruebas de arquitecturas de difusión minimalistas: sirve para validar schedules de ruido, objetivos de predicción (latente limpio frente a ruido) y estrategias de condicionamiento con un coste computacional mínimo.
- Comparación de modos de datos (poses artificiales frente a proyecciones de MD): permite evaluar cómo afecta la fuente de datos de entrenamiento a la variedad y plausibilidad de las geometrías generadas.
- Generación de estructuras incondicionales como línea base: el modo sin condicionamiento molecular proporciona una referencia para medir la influencia de la molécula en la distribución generada.
- Visualización interactiva en el navegador o en dispositivo: el visor incluido permite inspeccionar la traza de 302 carbonos alfa deformada por el latente generado, útil para comunicación científica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el entrenamiento y la generación, pero no reporta métricas cuantitativas (RMSD, TM-score, validez estructural ni comparaciones numéricas con otros métodos).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 367k parámetros, los pesos ocupan del orden de 1,5 MB en fp32 y menos de 0,5 MB en fp16, por lo que la memoria dominante es la de activaciones y buffers, insignificante.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo está pensado para CPU y hardware de borde. Funciona en A100, H100, RTX 4090 y también en GPUs integradas.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en móviles de gama media, que es el objetivo declarado del autor.
- Opciones de despliegue: PyTorch nativo (librería declarada), exportación a formatos móviles (Core ML, ONNX, TensorFlow Lite o ExecuTorch) según la mención del autor sobre apps iOS y Android; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles numéricamente; con 40 pasos DDIM y una red de 367k parámetros, la inferencia debería ser del orden de milisegundos en CPU moderna y sub-milisegundo en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoFold-GPCR (OlfaFold) | 367k | Difusión condicional sobre latente de poses de hélices | 42 latentes + 265 features de molécula | no disponible | Hugging Face |
| picofold (Dave Burke) | no disponible | Modelo educativo de plegamiento (precursor conceptual) | no disponible | no disponible | GitHub |
| AlphaFold2 | ~93M (Evoformer) | Predicción de estructura atómica completa desde secuencia | Secuencia de aminoácidos | no disponible en esta ficha | Código y pesos publicados |
| RoseTTAFold | ~60M-100M | Predicción de estructura desde secuencia | Secuencia de aminoácidos | no disponible en esta ficha | Código y pesos publicados |

La comparación es asimétrica por diseño: PicoFold-GPCR no pretende competir con predictores de estructura completa, sino ofrecer un modelo de difusión mínimo, condicionado por ligando y restringido a la geometría de hélices de un único receptor de referencia. Frente a AlphaFold2 y RoseTTAFold, la diferencia de escala es de dos a tres órdenes de magnitud en parámetros y de alcance funcional (geometría de esqueleto constreñida frente a estructura atómica completa).

## Limitaciones y advertencias

- No genera secuencias de aminoácidos ni estructura atómica completa: solo produce poses de siete hélices sobre una traza fija de OR51E2 (PDB 8F76).
- Dependencia de un único scaffold: el modelo está atado a la geometría de referencia de un receptor concreto; no generaliza a otras proteínas sin reentrenamiento.
- Representación fuertemente constreñida: las hélices se mantienen rígidas y los bucles se interpolan, lo que limita la fidelidad física de las conformaciones generadas.
- Riesgo de sobreinterpretación: las poses generadas no han sido validadas experimentalmente ni con métricas estructurales publicadas; no deben tratarse como predicciones biológicas fiables.
- Sin datos de sesgo: al no ser un modelo lingüístico ni entrenarse con datos humanos, no aplican sesgos sociales, pero tampoco se documenta la composición del dataset más allá de las poses artificiales y las proyecciones de MD.
- Licencia no especificada: la ausencia de licencia explícita impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no aplicables: no es un modelo multilingüe ni de texto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad estructural, lo que desaconseja su uso en pipelines científicos sin validación independiente.
- Madurez temprana: 0 descargas y 1 like en el momento de la ficha; el proyecto se describe como precursor educativo de OlfaFold, no como herramienta de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kordelfrance/picofoldGPCR
- Paper de referencia (arXiv 2506.00455v3): https://arxiv.org/abs/2506.00455v3
- Paper DDIM (arXiv 2010.02502): https://arxiv.org/abs/2010.02502
- Estructura OR51E2, PDB 8F76: https://www.rcsb.org/structure/8F76
- Estudio OR51E2 de referencia (Nature): https://doi.org/10.1038/s41586-023-05798-y
- picofold de Dave Burke (inspiración): https://github.com/daveyburke/picofold
- DOI del modelo: https://doi.org/10.57967/hf/11420
