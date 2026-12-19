# AegisOSS/stage-2-lung-mlx-experimental

## Resumen

AegisOSS/stage-2-lung-mlx-experimental es un checkpoint experimental de clasificacion de imagenes histopatologicas desarrollado por AegisOSS, derivado por ajuste fino del modelo base AegisOSS/stage-2. Se trata de un ResNet-50 con backbone congelado en el que solo se adaptaron las filas del clasificador correspondientes a LUAD, LUSC y CRC, empleando caracteristicas cacheadas, entropia cruzada, una penalizacion sobre cambios de pesos y actualizaciones adaptativas. El checkpoint corresponde a la epoca 74 de 80 de un entrenamiento sobre los conjuntos LungHist700 y LC25000.

El modelo es relevante unicamente como material de analisis de errores: el propio autor advierte que su rendimiento en LungHist700 queda por debajo de una linea base trivial de clase mayoritaria (53,33 % de acierto frente al 75,24 % que se obtendria eligiendo siempre LUAD). Se publica de forma separada del modelo Aegis activo, que no se ha modificado. No es apto para decisiones clinicas bajo ninguna circunstancia.

La ficha describe un artefacto de investigacion con licencia no especificada, sin idiomas declarados (es un clasificador de imagenes, no un modelo de lenguaje) y con un repositorio de tamano practicamente nulo en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional) con backbone congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | no disponible |
| Formato de pesos | MLX (bundle `candidate.npz` acompanado de `candidate.json`) |

## Arquitectura y entrenamiento

El modelo parte de un ResNet-50 con el backbone congelado. Solo se adaptaron las filas del clasificador correspondientes a las clases LUAD, LUSC y CRC, utilizando caracteristicas previamente cacheadas, una funcion de perdida de entropia cruzada, una penalizacion sobre la magnitud de los cambios de pesos y actualizaciones adaptativas de los pesos. El criterio de seleccion del checkpoint combino el rendimiento macro en validacion con la exactitud en LungHist700 y LC25000. El checkpoint publicado es la epoca 74 de 80, y el autor indica que otras ejecuciones alternativas se evaluaron sobre las mismas imagenes de test, por lo que las comparaciones son exploratorias.

Los datos de entrenamiento provienen de dos conjuntos: LungHist700 aporto 327 imagenes de entrenamiento de 24 pacientes, 108 de validacion de ocho pacientes y 105 de test de otros ocho pacientes; LC25000 aporto 599 imagenes de entrenamiento, 298 de validacion y 297 de test. El agrupamiento por paciente y por imagen original es desconocido en LC25000, y no puede excluirse solapamiento con el preentrenamiento historico del backbone. La inferencia usa entradas RGB normalizadas con estadisticas de ImageNet, de 224 x 224 por vista, promediando cinco recortes de un redimensionado a 448 x 448 y mezclando a partes iguales con la imagen completa redimensionada cuando ambas dimensiones originales son al menos 224. El orden de salida es LUAD, LUSC, BRCA, PAAD, PRAD, GB, CRC, MEL, AML.

## Capacidades

- Clasificacion de imagenes histopatologicas en nueve clases tumorales (LUAD, LUSC, BRCA, PAAD, PRAD, GB, CRC, MEL, AML).
- Adaptacion especifica de las filas del clasificador para LUAD, LUSC y CRC sobre un backbone ResNet-50 congelado.
- Inferencia sobre backend MLX, orientado a hardware Apple Silicon.
- Pipeline de inferencia con multi-crop (cinco recortes de 448 x 448) y mezcla con la imagen completa redimensionada.
- Mecanismo de revision: una puntuacion baja puede disparar una revision manual, aunque las puntuaciones no son probabilidades clinicas calibradas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Analisis de errores en investigacion: el modelo se publica explicitamente para estudiar por que el ajuste fino degrada el rendimiento frente a una linea base trivial en LungHist700, comparando recall por clase (36/79 en LUAD, 20/26 en LUSC).
- Validacion de pipelines de clasificacion histopatologica: sirve como caso de prueba para verificar que el pipeline multi-crop, la normalizacion ImageNet y el orden de clases se implementan correctamente antes de desplegar modelos candidatos.
- Experimentacion con ajuste fino selectivo de filas del clasificador: el metodo de congelar el backbone y adaptar solo ciertas filas con penalizacion de cambios de pesos puede replicarse en otros dominios histopatologicos con pocos datos.
- Evaluacion de estrategias de seleccion de checkpoint: el criterio que combina rendimiento macro en validacion con exactitud en dos conjuntos externos es un ejemplo reproducible para estudiar sobreajuste a conjuntos pequenos.
- Pruebas de integracion del backend MLX: permite validar el flujo `scripts/predict_stage1.py` con `--backend mlx --cascade --stage2-bundle` en un checkout de Aegis con el modelo Stage 1 instalado.
- Estudio de calibracion y umbrales de revision: las puntuaciones sin calibrar y el disparo de revision por puntuacion baja son utiles para investigar como fijar umbrales en sistemas de triaje asistido, siempre fuera de entorno clinico.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Exactitud top-1 en LungHist700 (pipeline multi-crop, antes de filtrado de revision) | 56/105 (53,33 %) | 51/105 del ajuste fino experimental previo |
| Linea base de clase mayoritaria en LungHist700 (elegir siempre LUAD) | 79/105 (75,24 %) | supera al modelo |
| Recall LUAD en LungHist700 | 36/79 | no disponible |
| Recall LUSC en LungHist700 | 20/26 | no disponible |
| Exactitud en LC25000 | 285/297 (95,96 %) | 288/297 del ajuste fino previo |

El autor indica que la linea base del modelo original en `metrics.json` es distinta y que no se ha establecido mejora para otras clases ni para hospitales nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un ResNet-50 con backbone congelado y entradas de 224 x 224 por vista, la huella es moderada, pero no se publican cifras.
- GPU recomendadas: no disponible; el backend es MLX, orientado a Apple Silicon (chips de la serie M).
- Compatibilidad con GPU de consumo: no disponible de forma explicita; MLX requiere hardware Apple, no CUDA.
- Opciones de despliegue: backend MLX mediante `scripts/predict_stage1.py` con `--backend mlx --cascade --stage2-bundle /path/to/candidate.npz`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento LungHist700 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AegisOSS/stage-2-lung-mlx-experimental | ResNet-50 con backbone congelado | no disponible | no aplica | 56/105 (53,33 %) | no disponible | Hugging Face, MLX |
| AegisOSS/stage-2 (modelo base) | no disponible | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Ajuste fino experimental previo de Aegis | no disponible | no disponible | no aplica | 51/105 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de clasificacion histopatologica.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor declara explicitamente que el clasificador no es apto para decisiones clinicas.
- Rendimiento inferior a la linea base trivial: 53,33 % en LungHist700 frente al 75,24 % de elegir siempre LUAD.
- Riesgo de sobreajuste a conjuntos pequenos: solo 327 imagenes de entrenamiento de 24 pacientes en LungHist700 y 599 en LC25000.
- Agrupamiento por paciente desconocido en LC25000, con posible solapamiento entre particiones y con el preentrenamiento historico del backbone.
- No se ha establecido mejora para clases distintas de las adaptadas ni para hospitales nuevos.
- Las puntuaciones no son probabilidades clinicas calibradas; un umbral bajo puede disparar revisiones sin base estadistica solida.
- Licencia no disponible, por lo que no puede confirmarse el permiso de uso comercial.
- El checkpoint es la epoca 74 de 80 y las comparaciones con ejecuciones alternativas son exploratorias.
- Dependencia del backend MLX limita el despliegue a hardware Apple Silicon.
- El repositorio aparece con 0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o no haberse subido correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegisOSS/stage-2-lung-mlx-experimental
- Modelo base: https://huggingface.co/AegisOSS/stage-2
- Dataset LungHist700: https://huggingface.co/datasets/marlygotti/lunghist700
- Dataset LC25000: https://huggingface.co/datasets/1aurent/LC25000
