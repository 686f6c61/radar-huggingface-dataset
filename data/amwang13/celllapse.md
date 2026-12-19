# amwang13/CellLapse

## Resumen

CellLapse es un conjunto de pesos entrenados para reconstruir transcriptomas de celula unica a partir de cursos temporales de desarrollo muestreados de forma dispersa. Lo desarrolla el usuario amwang13 y se publica en Hugging Face bajo licencia MIT. El modelo anade un modulo generativo sobre el codificador congelado Stack-Large: un adaptador proyecta el embedding celular de 1.600 dimensiones a un espacio latente de 60 dimensiones, una ecuacion diferencial estocastica neuronal (SDE) transporta las celulas de un dia secuenciado al siguiente y un decodificador log-normal con inflacion de ceros muestrea un perfil de conteos enteros por celula.

Solo se entrenan y publican el adaptador, la SDE y el decodificador; el codificador Stack-Large no se redistribuye. El repositorio contiene 138 folds repartidos en seis cursos temporales (inner_ear, blood_vessel, epicardioid, fetal_adrenal, fetal_lung y hesc_endothelium), con tres semillas (42, 43 y 44) y disenos de muestreo variables. El tamano total del repositorio es de 15,1 GB.

Es relevante porque aborda un problema practico de biologia computacional: predecir estados transcriptomicos en dias no secuenciados de un experimento de desarrollo, algo que reduce el coste experimental y permite validar hipotesis sobre trayectorias celulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador + SDE neuronal latente + decodificador log-normal con inflacion de ceros sobre codificador congelado Stack-Large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `torch.load`, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dicts de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de un codificador congelado (`arcinstitute/Stack-Large`) que produce un embedding celular de 1.600 dimensiones. Sobre ese embedding se entrena un adaptador que lo proyecta a un espacio latente de 60 dimensiones. En ese espacio, una SDE neuronal transporta las celulas entre dias secuenciados consecutivos. Finalmente, un decodificador log-normal con inflacion de ceros genera un perfil de conteos enteros por celula sobre el conjunto completo de genes de salida del fold (definido como los genes detectados en al menos el 1 % de las celulas de los dias de entrenamiento).

El entrenamiento se organiza por folds: cada fold corresponde a un curso temporal, un diseno de muestreo y una semilla. Se ejecutaron 138 folds sobre seis cursos temporales. Los folds `in<N>` retienen un dia interior adicional para seleccionar el numero de pasos de la SDE (candidatos: 2.000, 4.000, 6.000, 10.000, 20.000 y 40.000), y los folds `outer` se reentrenan con ese numero fijado y son los que se evaluan. En los cursos de validacion (epicardioid, fetal_adrenal, fetal_lung y hesc_endothelium) se fija un numero de 40.000 pasos de SDE. No se reporta en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconstruccion de transcriptomas de celula unica en dias no secuenciados de un curso temporal de desarrollo.
- Generacion de perfiles de conteo enteros por celula mediante decodificador log-normal con inflacion de ceros.
- Transporte de estados celulares entre dias consecutivos mediante SDE neuronal en espacio latente de 60 dimensiones.
- Evaluacion leave-one-day-out sobre cursos de desarrollo (inner_ear, blood_vessel, epicardioid).
- Evaluacion con disenos de muestreo dispersos (`e0`, `ex2f`, `ex2b`) en cursos retenidos hasta fijar la configuracion (epicardioid, fetal_adrenal, fetal_lung, hesc_endothelium).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prediccion de dias intermedios en experimentos de organoides: dado un curso temporal con solo primer y ultimo dia secuenciados (diseno `e0`), el modelo genera los transcriptomas de los dias intermedios y permite priorizar que dias secuenciar experimentalmente.
- Reduccion de coste de secuenciacion en estudios de desarrollo: con un diseno disperso (`ex2f` o `ex2b`), se reconstruyen los dias no muestreados y se valida la coherencia biologica frente a datos reales.
- Analisis de trayectorias celulares: la SDE latente permite interpolar estados entre dias secuenciados y estudiar transiciones de diferenciacion.
- Validacion de hipotesis en transcriptomica de celula unica: los folds publicados permiten reproducir las cifras del paper (`interp_score2.py`) y comparar disenos de muestreo.
- Transferencia a nuevos cursos temporales: la arquitectura adaptador+SDE+decodificador es reutilizable; un fold nuevo se entrena sobre un curso con sus propios genes de salida.
- Benchmarking de metodos de imputacion temporal: los 138 folds con semillas multiples permiten comparar metodos de reconstruccion bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints del adaptador y decodificador ocupan 91-117 MB por fold, y cada paso de SDE se guarda como un archivo `.pt` (20 pasos por fold, hasta 40.000 pasos de entrenamiento). El codificador congelado Stack-Large no se incluye y anade sus propios requisitos.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; el cuello de botella previsible es el codificador congelado y el bucle de 40.000 pasos de SDE, no el tamano de los checkpoints publicados.
- Opciones de despliegue: carga directa con `torch.load(..., weights_only=False)` (los checkpoints contienen escalares numpy junto a los tensores, por lo que se requiere `weights_only=False`, valor por defecto antes de torch 2.6). El script `fetch_weights.py` del repositorio de GitHub descarga un fold completo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reconstruccion de transcriptomas de celula unica en cursos temporales).

## Limitaciones y advertencias

- El codificador Stack-Large no se redistribuye y tiene su propia licencia; el uso del modelo completo depende de aceptar esa licencia ademas de la MIT de los pesos publicados.
- Los checkpoints requieren `weights_only=False` al cargarse (contienen escalares numpy), lo que implica precauciones de seguridad al cargar archivos de origen no confiable.
- El conjunto de genes de salida es especifico de cada fold (genes detectados en al menos el 1 % de las celulas de los dias de entrenamiento); no es un vocabulario global reutilizable entre folds.
- La seleccion de pasos de la SDE se hizo sobre los folds `in<N>` de los dos cursos de desarrollo; el resto de cursos usan 40.000 pasos fijos, lo que puede no ser optimo para ellos.
- No se reportan datos de sesgo, alucinacion, contexto o idioma porque el modelo no es de lenguaje.
- No hay informacion sobre cuantizacion ni sobre requisitos de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/amwang13/CellLapse
- Repositorio de codigo: https://github.com/amwang13/CellLapse
- Codificador congelado: https://huggingface.co/arcinstitute/Stack-Large
