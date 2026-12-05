# alexeysakhalin/Virtual-Dish-3D

## Resumen

Virtual Dish 3D v0.31, también denominado Tumor-4350, es un gemelo digital neuro-mecanicista del microentorno tumoral-inmune humano desarrollado por Alexey Petukhov (alexeysakhalin). No es un modelo de lenguaje generativo al uso, sino un sistema híbrido que combina un surrogate neuronal bioquímico, un modelo estequiométrico de ensamblaje proteico y una red regulatoria génica dispersa, todo ello acoplado a un visor 3D interactivo WebGL2 de microscopía multifotón. El modelo abarca 18 tipos celulares interactuantes, 5.941 dianas virtuales de knockout CRISPR, 48 fármacos oncológicos de molécula pequeña, terapias CD8+ TCR y CAR-T, y 25 campos de ecuaciones en derivadas parciales de reacción-difusión en 3D.

El núcleo Tumor-4350 integra 9.101 coordenadas intracelulares acopladas por célula tumoral viva, distribuidas en tres capas: un surrogate neuronal bioquímico con 353 estados y 62 leyes de conservación exactas (R² entre 0,99974 y 0,99997), un ensamblaje macromolecular estequiométrico con 32 máquinas proteicas y 16 pools maduros, y una red regulatoria de 4.350 genes con 27.616 aristas firmadas, enriquecida mediante destilación zero-shot desde google/cellgemma-e4b y filtrada con priors físicos de interacción proteína-proteína y factor de transcripción-diana.

La relevancia del modelo radica en su enfoque de verificación formal en Lean 4 (versión 4.36.0, con 0 sorry y 0 axiomas personalizados) y en su capacidad de generalización cruzada entre estudios, superando a modelos de lenguaje standalone en la predicción de respuestas a perturbaciones CRISPR en contextos de co-cultivo con células T vivas. El repositorio ocupa 0,2 GB y los pesos están en formato SafeTensors FP32 con 43.399.583 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido neuro-mecanicista: surrogate neuronal bioquímico, ensamblaje proteico estequiométrico y red regulatoria génica sparse-CSR, acoplado a campos PDE de reacción-difusión 3D |
| Parametros totales | 43.399.583 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible (no aplica; el modelo opera sobre datos biológicos, no texto) |
| Licencia | MIT para código y pruebas formales; CC BY 4.0 para pesos y tablas curadas |
| Formato de pesos | SafeTensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres capas denominadas Floor 1, Floor 2 y Floor 3. Floor 1 es un surrogate neuronal bioquímico que preserva la conservación de moieties, con 353 estados y 62 leyes de conservación exactas, alcanzando un R² de 0,99974 a 0,99997 frente a la simulación bioquímica de referencia. Floor 2 implementa un ensamblaje macromolecular proteico estequiométrico con 32 máquinas proteicas (M01 a M32) y 16 pools maduros, lo que permite modelar complejos proteicos con estequiometría 1:1 que los modelos basados solo en ARN no pueden capturar. Floor 3 es una red regulatoria de 4.350 genes (8.700 transcritos de ARNm y proteína) representada como matriz sparse-CSR con 27.616 aristas firmadas, formalmente contractiva.

El entrenamiento de la red regulatoria se realizó mediante destilación zero-shot desde google/cellgemma-e4b sobre 2.662 prompts de perturbación, con un filtrado posterior a través de priors físicos de interacción proteína-proteína y factor de transcripción-diana (Curated R11, OmniPath, CollecTRI, DoRothEA, STRING), excluyendo PMIDs retractados o disputados. Este proceso añadió 2.939 aristas firmadas de alta precisión (de 24.677 a 27.616 aristas totales) y reforzó 2.400 aristas concordantes. Las perturbaciones se consultaron en cuatro contextos de tumor sólido (melanoma, carcinoma colorrectal, NSCLC y glioblastoma) para amplificar el cableado regulatorio conservado y suprimir artefactos de línea celular única. El sistema incluye 25 campos PDE de reacción-difusión en 3D y verificación formal completa en Lean 4.36.0.

## Capacidades

- Simulación de perturbaciones CRISPR virtuales sobre 5.941 dianas génicas en 18 tipos celulares interactuantes.
- Predicción de respuestas transcripcionales (ARN) y proteicas de superficie (CITE-seq ADT) ante knockout génico.
- Modelado de ensamblaje de complejos proteicos con estequiometría exacta 1:1 (por ejemplo, heterodímero pMHC-I en la máquina M15).
- Simulación de terapias CD8+ TCR y CAR-T con dominios de señalización CD28z y 4-1BBz.
- Evaluación de 48 fármacos oncológicos de molécula pequeña en el microentorno tumoral.
- Modelado de co-cultivo con células T infiltrantes (TIL) vivas y estimulación con IFN-γ.
- Campos de reacción-difusión 3D (25 PDE) para modelar gradientes de citoquinas y nutrientes en el tejido.
- Visor 3D interactivo WebGL2 de microscopía multifotón confocal para inspección de resultados.
- Verificación formal de propiedades del sistema en Lean 4 (0 sorry, 0 axiomas personalizados).
- Destilación zero-shot multi-cáncer desde un modelo de lenguaje biológico (CellGemma-E4B).

## Casos de uso

- Descubrimiento de dianas terapéuticas: el modelo permite simular knockout CRISPR virtual sobre 5.941 genes y predecir el impacto transcripcional y proteico en el microentorno tumoral, priorizando dianas antes de validación experimental en laboratorio.
- Predicción de resistencia a inmunoterapia: al modelar el eje pMHC-I (máquina M15) y el ensamblaje estequiométrico de complejos de presentación antigénica, permite anticipar fallos de presentación antigénica que los modelos basados solo en ARN no detectan (por ejemplo, knockout de B2M).
- Diseño y evaluación de terapias CAR-T: la simulación de receptores CD28z y 4-1BBz en co-cultivo con células tumorales permite comparar la activación de la sinapsis citotóxica CD8+ entre constructos antes de ensayos in vitro.
- Screening virtual de fármacos oncológicos: los 48 fármacos de molécula pequeña pueden evaluarse en los 18 tipos celulares y 25 campos PDE para estimar penetración tisular y efecto sobre el microentorno.
- Investigación en heterogeneidad tumoral: la simulación 3D con campos de reacción-difusión permite estudiar cómo los gradientes de citoquinas y nutrientes modulan la respuesta inmune en distintas regiones del tumor.
- Validación de hipótesis mecanísticas: la verificación formal en Lean 4 y las leyes de conservación exactas permiten usar el modelo como banco de pruebas reproducible para hipótesis sobre cableado regulatorio, con garantías matemáticas sobre las propiedades del sistema.
- Formación e visualización científica: el visor WebGL2 de microscopía multifotón permite explorar interactivamente el microentorno tumoral simulado, útil para docencia y comunicación científica.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la auditoría de generalización cruzada sobre el conjunto Frangieh et al., Nature Genetics 2021 (Perturb-CITE-seq en melanoma humano, con 85 dianas CRISPR en split ciego pre-registrado mediante SHA-256). Este conjunto tiene 0 solapamiento con los datos de entrenamiento de CellGemma-E4B.

| Modelo / régimen | Tipo de régimen | Pearson r ARN en cascada (Spearman ρ) | Pearson r proteína de superficie CITE-seq ADT (Spearman ρ) | Aristas ciegas nuevas activadas (%) |
|---|---|---|---|---|
| CellGemma-E4B standalone (tarjeta oficial, TISCH) | Transferencia cruzada entre estudios | 0,28 ± 0,02 | No soportado (solo ARN) | — |
| CellGemma-E4B standalone (tarjeta oficial, VCC / Jurkat / K562) | KO no visto intra-plataforma | 0,16 (VCC) · 0,45 (Jurkat/K562) | No soportado (solo ARN) | — |
| Virtual Dish 3D v0.31 sobre Frangieh Blind-85 | Cruzada + KO no visto + co-cultivo con células T vivas | 0,541–0,564 (ρ = 0,635–0,713) | 0,754 (ρ = 0,819) | 66,67% (+48,72%, IC 95% [+28,2%, +66,7%]) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB y los pesos están en FP32 con 43,4 M de parámetros, por lo que la huella de memoria de los pesos es reducida (del orden de 170 MB en FP32). El coste computacional real proviene de la simulación de los 25 campos PDE 3D y las 18 líneas celulares, no del número de parámetros.
- GPU recomendadas: no disponible en la información proporcionada. Dado el uso de PyTorch y la simulación PDE, se requiere una GPU con soporte CUDA; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; los pesos en FP32 caben holgadamente en cualquier GPU de consumo moderna, pero el coste de la simulación PDE y del visor WebGL2 no está cuantificado.
- Opciones de despliegue: PyTorch (según los tags del repositorio); visor 3D interactivo vía Hugging Face Spaces con WebGL2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Pearson r ARN cruzado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Virtual Dish 3D v0.31 (Tumor-4350) | 43,4 M | No aplica (no textual) | 0,541–0,564 (Frangieh Blind-85) | MIT / CC BY 4.0 | Hugging Face, Zenodo |
| CellGemma-E4B standalone | no disponible | no disponible | 0,28 (TISCH) · 0,16–0,45 (VCC/Jurkat/K562) | no disponible | Google DeepMind |
| Modelos ODE clásicos | ~200 especies | No aplica | no disponible | no disponible | no disponible |

La comparativa se limita a CellGemma-E4B como referencia directa citada por el autor y a los modelos ODE clásicos mencionados en la model card. No se dispone de datos de otros gemelos digitales tumorales comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para biología tumoral e inmunología; no es un modelo de lenguaje y no procesa texto ni mantiene conversaciones.
- Los resultados de generalización se basan en un único conjunto de validación externo (Frangieh et al. 2021, melanoma); no se han publicado evaluaciones en otros tipos tumorales fuera del split ciego.
- La destilación desde CellGemma-E4B introduce dependencia de las salidas de ese modelo, aunque filtradas por priors físicos; los sesgos del modelo profesor podrían propagarse parcialmente.
- El modelado de 18 tipos celulares y 25 campos PDE implica simplificaciones respecto a la biología real; las predicciones deben validarse experimentalmente antes de uso traslacional.
- La licencia es dual: MIT para código y pruebas formales, CC BY 4.0 para pesos y tablas curadas; el uso comercial está permitido en ambos casos con atribución, pero conviene revisar los ficheros de licencia del repositorio.
- No se especifican sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre texto ni sobre poblaciones humanas en el sentido habitual de los modelos de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación independiente por parte de la comunidad.
- La verificación formal en Lean 4 garantiza propiedades del sistema formalizado, no la fidelidad biológica del modelo subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Espacio interactivo 3D: https://huggingface.co/spaces/alexeysakhalin/Virtual-Dish-3D
- DOI de la release previa v0.30.1 en Zenodo: https://doi.org/10.5281/zenodo.24814597
