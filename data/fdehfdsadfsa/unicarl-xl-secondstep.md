# fdehfdsadfsa/unicarl-xl-secondstep

## Resumen

uniCARL-XL, second step (tambien conocido como unicarl preview 2) es un modelo de registro de imagenes medicas 3D deformable desarrollado en el marco del proyecto uniGradICON, con pesos publicados por el usuario fdehfdsadfsa en Hugging Face. El modelo se utiliza para alinear volumetricamente imagenes de TC (CT), CBCT y resonancia magnetica (MR), resolviendo el problema de estimar campos de deformacion no rigidos entre pares de volumenes medicos.

Los pesos corresponden al punto de control denominado `secondstep_50k` y son cargados por la herramienta `unicarl-register` de la rama `unicarl-xl255` del repositorio uniGradICON, en el commit `a26cfbf`. El repositorio tiene un tamano de 2,6 GB y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial.

Su relevancia actual radica en que forma parte de un ecosistema de benchmarking abierto (fidopt) que evalua el registro en 72 conjuntos de datos (1.012 casos), lo que facilita la comparacion reproducible con otros metodos de registro de imagenes medicas. La informacion disponible no incluye detalles sobre arquitectura interna, numero de parametros ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de registro deformable 3D (familia uniGradICON); no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero `secondstep_50k` (formato no especificado; sha256 `ca331db44875620ec1ef08935c2deca4c6aa6b36b9972674b45003445592f4cc`) |
| Libreria | PyTorch |
| Modalidades de entrada | Imagenes volumetricas 3D: CT, CBCT y MR |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que uniCARL-XL es una red de registro deformable 3D perteneciente a la familia uniGradICON, disenada para operar sobre imagenes medicas volumetricas de CT, CBCT y MR. No se especifican en la informacion proporcionada detalles sobre la arquitectura concreta (tipo de encoder, decoder, campos de desplazamiento o funciones de perdida), el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de aprendizaje por refuerzo o preferencias.

El peso publicado corresponde al segundo paso de un entrenamiento por fases (`secondstep_50k`, presumiblemente 50.000 iteraciones o pasos), integrado en la rama `unicarl-xl255` del repositorio uniGradICON. La herramienta asociada, `unicarl-register`, produce un fichero de transformacion en formato HDF5 (`--transform_out=trans.hdf5`) y el volumen deformado resultante, lo que indica que el modelo estima un campo de transformacion deformable que puede aplicarse a la imagen en movimiento.

## Capacidades

- Registro deformable 3D de imagenes medicas entre pares de volumenes de CT, CBCT y MR.
- Estimacion de campos de transformacion deformables exportables a HDF5.
- Generacion del volumen deformado ("warped moving") alineado con el volumen fijo.
- Evaluacion visual del resultado mediante utilidades de tablero de ajedrez (`unigradicon-checkerboard`) que producen imagenes PNG.
- Ejecucion mediante linea de comandos (`unicarl-register`) con argumentos para imagen fija, imagen en movimiento, salidas de transformacion e iteraciones de E/S.
- Integracion con el framework de benchmarking fidopt como aplicacion KonfAI (`UniCARL_XL`).
- Compatibilidad con la visualizacion y preprocesamiento de unigradicon (`unigradicon-show`).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- **Registro multimodal CT-MR en planificacion oncologica**: el modelo alinea un TC de planificacion con una RM de seguimiento para fusionar informacion anatomica y funcional, usando la deformacion estimada para propagar contornos de organos de riesgo entre ambas modalidades.
- **Correccion de movimiento y registro de CBCT en radioterapia guiada por imagen**: permite alinear el CBCT diario de tratamiento con el CT de simulacion, lo que es adecuado para la verificacion de posicionamiento y la adaptacion de dosis diaria.
- **Benchmarking reproducible de algoritmos de registro**: el repositorio incluye la aplicacion fidopt que ejecuta el modelo sobre los casos de prueba de 72 conjuntos de datos (1.012 casos), proporcionando una evaluacion estandarizada para comparar metodos en igualdad de condiciones.
- **Investigacion en registro deformable de pelvis y torax**: el modelo se evalua en conjuntos como L2R_LungCT y en casos de pelvis, lo que lo hace util como linea base en estudios academicos de registro anatomico.
- **Generacion de atlas deformables**: aplicando repetidamente el campo de deformacion estimado entre un atlas de referencia y varios pacientes, se puede construir un atlas poblacional deformado para segmentacion automatica.
- **Evaluacion de calidad de alineacion mediante tableros de ajedrez**: el flujo `unigradicon-checkerboard` combina el volumen fijo con el deformado en una imagen de tablero de ajedrez, util para inspeccion visual rapida de la calidad del registro en revisiones clinicas preliminares o en validacion de pipelines.
- **Integracion en pipelines de validacion de imagen medica**: dado que el modelo produce transformaciones en HDF5, puede encadenarse con herramientas posteriores de cuantificacion morfometrica o de seguimiento longitudinal de lesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo se enmarca en el sistema de benchmarking fidopt (72 conjuntos de datos, 1.012 casos de prueba), pero la ficha no incluye puntuaciones numericas de dichos resultados.

## Requisitos de hardware

- VRAM recomendada: al menos 24 GB de memoria por GPU, segun los requisitos del servidor indicados en el repositorio.
- GPU recomendadas: NVIDIA A6000 (48 GB de VRAM) aparece como ejemplo en la configuracion del benchmark (`MACHINE=a6000x4`, 4 GPUs). No se especifican otras GPU recomendadas.
- Cabida en GPU de consumo: no disponible. Los requisitos de 24 GB por GPU describen la configuracion recomendada para el benchmark fidopt, no una cota minima para inferencia puntual.
- Requisito de controlador: NVIDIA driver para CUDA 13 (R580 o posterior). Con un controlador anterior se recomienda la variante cu128 configurando `TORCH_INDEX=https://download.pytorch.org/whl/cu128`.
- Entorno: Linux, Python 3.11 o posterior.
- Almacenamiento: disco rapido de cientos de GB para el corpus de datasets, pesos, caches y resultados, centralizado en una carpeta `ROOT`.
- Opciones de despliegue: linea de comandos `unicarl-register` (instalacion via `pip install "git+https://github.com/uncbiag/uniGradICON@unicarl-xl255"`); aplicacion KonfAI para fidopt; soporte PyTorch. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Licencia | Disponibilidad | Parametros | Contexto |
|---|---|---|---|---|---|---|
| uniCARL-XL, second step | Registro deformable 3D (familia uniGradICON) | CT, CBCT, MR | Apache 2.0 | Hugging Face (`fdehfdsadfsa/unicarl-xl-secondstep`), rama `unicarl-xl255` del repo uniGradICON | no disponible | no aplica |
| Otros modelos de la familia uniGradICON | Registro deformable 3D | no disponible en la informacion | no disponible | Repositorio uniGradICON (rama principal) | no disponible | no aplica |
| Metodos de registro evaluados en fidopt | Diversos (incluidos en apps.json del benchmark) | no disponible | variable | registro en `fidopt`/`apps.json` | no disponible | no aplica |

No se dispone en la informacion proporcionada de datos suficientes sobre modelos comparables concretos (parametros, contexto y rendimiento numerico) para elaborar una comparativa detallada.

## Limitaciones y advertencias

- La informacion de la model card indica que la mayor parte del README es texto interno ("claudish") para uso interno, y remite a la documentacion de uniGradICON para informacion verificada; conviene contrastar cualquier detalle tecnico con esa fuente.
- No se especifican datos de arquitectura, parametros ni entrenamiento, por lo que no es posible calcular costes de memoria o latencia con precision.
- El uso limite se centra en modalidades CT, CBCT y MR; su aplicacion a otras modalidades (ecografia, PET, radiografia) no esta documentada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia publica de validacion por terceros mas alla del pipeline fidopt.
- Los requisitos del servidor para ejecutar el benchmark (24 GB por GPU, driver R580+, cientos de GB de disco) suponen una barrera para entornos sin infraestructura dedicada.
- Dos conjuntos de datos del benchmark (PelvisLandmarksCT y PelvisLandmarksMRCT) no estan incluidos por su licencia CC BY-NC-ND, lo que limita la comparativa completa para usuarios de Hugging Face.
- Las metricas de registro (Dice, TRE, campos de desplazamiento) no estan publicadas en la informacion, por lo que no es posible verificar la calidad del modelo sin ejecuta el benchmark.
- La publicacion de resultados en fidopt requiere un token de escritura de Hugging Face y que la aplicacion sea aceptada en `apps.json` del benchmark; el flujo de validacion no esta completo en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero existe riesgo de deformaciones anatomicamente no plausibles en campos de registro sin validacion clinica.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento y las obligaciones de atribucion derivadas de terceros no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fdehfdsadfsa/unicarl-xl-secondstep
- Repositorio uniGradICON (rama `unicarl-xl255`, commit `a26cfbf`): https://github.com/uncbiag/uniGradICON/tree/a26cfbf1644c0e6a566a8a3d54be896e53399578
- README de uniGradICON: https://github.com/uncbiag/uniGradICON#readme
- Benchmark fidopt: https://fidopt.io
- Repositorios del corpus de test: https://huggingface.co/fideus-labs/fidopt y https://huggingface.co/fideus-labs/fidopt-restrictive
- Datos de ejemplo de registro (MRHead y RegLib C01-1): https://www.hgreer.com/assets/slicer_mirror/
