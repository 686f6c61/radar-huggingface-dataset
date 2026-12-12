# dqkirby/malconv-antivirus

## Resumen

MalConv+ es un clasificador binario de malware para ejecutables de Windows (PE: .exe y .dll) que opera directamente sobre los bytes crudos del fichero, sin extraccion de caracteristicas ni desensamblado. Lo publica el usuario dqkirby en Hugging Face como proyecto de la asignatura CSIS 582 y se basa en MalConv (Raff et al., 2018), anadiendo una segunda escala de convolucion con puerta, pooling medio enmascarado junto al max pooling global y dropout de 0,5. El modelo tiene 1.157.897 parametros entrenables y procesa hasta 1.048.576 bytes (1 MB) por fichero, truncando los mas largos y rellenando los mas cortos.

El repositorio incluye los pesos entrenados (model.pt), la configuracion de arquitectura, un manifiesto de 9.932 ficheros con hashes SHA-256 y etiquetas, el script de reconstruccion del conjunto de datos a partir de DikeDataset y una aplicacion Gradio de arrastrar y soltar que muestra el veredicto y la probabilidad de malware. No contiene binarios maliciosos: solo codigo, hashes, etiquetas y pesos.

Es relevante como referencia docente y como punto de partida reproducible para deteccion de malware basada en bytes, pero sus propios resultados y limitaciones (conjunto de datos facil, atajos por entropia, conjunto benigno pequeno) lo sitian como prototipo, no como producto de seguridad listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MalConv+: embedding 257 a 8, dos convoluciones 1D con puerta (kernel/stride 500 y 32), max pooling global y mean pooling enmascarado, capa fully connected de 128 con ReLU, dropout 0,5, 1 salida |
| Parametros totales | 1.157.897 entrenables (MalConv base: 1.042.953) |
| Longitud de contexto | 1.048.576 bytes (1 MB) por fichero; truncado si es mayor, relleno si es menor |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; clasifica binarios PE) |
| Licencia | MIT |
| Formato de pesos | model.pt (PyTorch) y config.json |

## Arquitectura y entrenamiento

MalConv+ es una red neuronal convolucional 1D sobre bytes, no un transformer. Cada byte del fichero se proyecta mediante un embedding de 257 entradas (256 valores de byte mas un token de relleno) a 8 dimensiones. Sobre esa secuencia se aplican dos convoluciones con puerta: una con kernel y stride 500 (la original de MalConv, 128 filtros) y otra con kernel y stride 32, que aporta una escala mas fina. La agregacion combina max pooling global con mean pooling enmascarado para ignorar el relleno, seguida de dropout 0,5, una capa densa de 128 unidades con ReLU y una unica salida logit. El umbral de decision final es 0,05.

El entrenamiento usa Adam con learning rate 1e-3, tamano de lote 16, 6 epocas y `pos_weight` = 0,115 para compensar el desbalanceo de clases, sobre una GPU T4 de Google Colab. El conjunto de datos se reconstruye desde un commit fijado de DikeDataset, verificando el SHA-256 de cada fichero contra el manifiesto, y genera 9.932 ficheros en `data/<train|val|test>/<benign|malware>/<sha256>.bin`. El conjunto de prueba tiene 1.465 ficheros: 119 benignos y 1.346 maliciosos. No se documenta uso de RLHF ni DPO, logicos en una tarea de clasificacion.

## Capacidades

- Clasificacion binaria de ejecutables PE de Windows (.exe y .dll) como malware o benigno a partir de los bytes crudos.
- Salida de probabilidad de malware, ademas del veredicto con umbral configurable (0,05 por defecto).
- Procesamiento de ficheros de hasta 1 MB sin parsear cabeceras PE ni desensamblar; el fichero solo se lee, nunca se ejecuta.
- Inferencia en CPU, sin necesidad de GPU.
- Aplicacion Gradio de arrastrar y soltar con mensajes de error claros para ficheros vacios o que no son PE.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Filtro de primera linea en una pasarela de correo: clasificar adjuntos .exe y .dll antes de que lleguen al usuario, usando la probabilidad de malware para encolar los ficheros sospechosos en un analisis mas profundo.
- Triaje en un sandbox de analisis: preclasificar muestras con un modelo de 1,1 M de parametros que corre en CPU, reservando el sandbox y el analisis dinamico para los ficheros con puntuacion alta.
- Enriquecimiento de pipelines de threat intelligence: etiquetar automaticamente muestras nuevas y contrastar la prediccion con los hashes SHA-256 del manifiesto para detectar duplicados y familias ya vistas.
- Docencia y formacion en seguridad: el repositorio permite reproducir de extremo a extremo la construccion del conjunto de datos, el entrenamiento, la evaluacion y el umbral, con notebooks separados para exploracion y modelado.
- Prototipo de antivirus de escritorio o herramienta interna: la app Gradio sirve como interfaz de demostracion para que analistas comprueben ficheros sospechosos sin ejecutarlos.
- Investigacion sobre deteccion basada en bytes: punto de partida para estudiar atajos como la entropia (que por si sola alcanza AUC 0,974) y para probar defensas frente a ofuscacion y empaquetado.
- Control de calidad en entornos de build: escanear artefactos .exe y .dll generados en CI antes de publicarlos, aceptando el coste de falsos positivos en binarios empaquetados con PyInstaller.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (1.465 ficheros: 119 benignos, 1.346 maliciosos). Precision, recall y F1 corresponden a la clase malware.

| Modelo | Umbral | Exactitud | Exactitud balanceada | AUC | Precision | Recall | F1 | FP | FN |
|---|---|---|---|---|---|---|---|---|---|
| LightGBM (histograma de bytes + entropia + tamano) | 0,50 | 0,9945 | 0,9894 | 0,9996 | 0,9985 | 0,9955 | 0,9970 | 2 | 6 |
| MalConv base | 0,50 | 0,9918 | 0,9802 | 0,9991 | 0,9970 | 0,9941 | 0,9955 | 4 | 8 |
| MalConv+ | 0,50 | 0,9911 | 0,9875 | 0,9988 | 0,9985 | 0,9918 | 0,9952 | 2 | 11 |
| MalConv+ (final) | 0,05 | 0,9959 | 0,9901 | 0,9988 | 0,9985 | 0,9970 | 0,9978 | 2 | 4 |

El umbral 0,05 se eligio en validacion permitiendo como maximo 2 falsos positivos sobre los 119 ficheros benignos; 0,04 era ligeramente mejor en validacion, pero los falsos positivos empiezan en 0,03, de ahi el margen de seguridad.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el modelo tiene 1,1 M de parametros y procesa secuencias de hasta 1 MB de bytes, por lo que el cuello de botella es memoria del sistema y ancho de banda, no VRAM.
- GPU recomendadas: cualquiera con al menos 4 GB; el entrenamiento se realizo en una T4 de Google Colab. Para inferencia no se necesita GPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) y funciona en CPU.
- Despliegue: PyTorch nativo, script `app/app.py` con Gradio (local o `--share`), notebooks de Jupyter. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada maxima | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MalConv+ (este) | 1.157.897 | 1 MB de bytes | CNN 1D sobre bytes crudos | MIT | Pesos en Hugging Face |
| MalConv (Raff et al., 2018) | 1.042.953 | 1 MB de bytes | CNN 1D con una escala | No especificada en la informacion | Referencia academica |
| LightGBM con caracteristicas de bytes | no disponible | no disponible | Arboles sobre histograma, entropia y tamano | no disponible | Implementacion propia del autor |
| EMBER (Anderson & Roth, 2018) | no disponible | no disponible | Caracteristicas estaticas de PE | no disponible | Referencia academica |

En el conjunto de prueba los cuatro enfoques quedan practicamente empatados en AUC (0,9988-0,9996), lo que sugiere que la tarea es facil y que la ventaja de la red profunda sobre un modelo de arboles con caracteristicas simples es marginal.

## Limitaciones y advertencias

- DikeDataset es un conjunto facil: el 96,9 % del malware de validacion tiene un gemelo casi identico en entrenamiento, por lo que las puntuaciones de malware son optimistas.
- Atajos por entropia: la entropia de bytes por si sola alcanza AUC 0,974 y el modelo marca como sospechosos ficheros comprimidos o aleatorios; un programa Python benigno empaquetado con PyInstaller (entropia aproximada de 7,8 sobre 8) fue clasificado como malware con 99,9 % de probabilidad.
- Conjunto benigno pequeno: solo 962 ficheros benignos (119 en prueba), de modo que las tasas de falsos positivos son ruidosas.
- Solo cubre ejecutables PE de Windows; no analiza scripts, documentos, ELF ni otros formatos.
- Truncado a 1 MB: el contenido mas alla de ese limite no se inspecciona, lo que puede dejar pasar cargas maliciosas anadidas al final del fichero.
- Riesgo de evasion por ofuscacion, empaquetado o modificacion de bytes; no se documentan pruebas adversariales.
- Licencia MIT permite uso comercial, pero el modelo es un prototipo academico sin garantias de robustez; no debe sustituir a un antivirus en produccion.
- La reconstruccion del conjunto de datos descarga malware real: debe hacerse solo en Linux (Colab, maquina virtual o equipo de laboratorio), nunca en un Windows de uso diario, y sin abrir ni ejecutar ninguna muestra.
- El autor declara el uso de Claude (Anthropic) como asistente de investigacion y programacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dqkirby/malconv-antivirus
- Paper MalConv (Raff et al., 2018): https://arxiv.org/abs/1710.09435
- Paper EMBER (Anderson & Roth, 2018): https://arxiv.org/abs/1804.04637
- DikeDataset: https://github.com/iosifache/DikeDataset
