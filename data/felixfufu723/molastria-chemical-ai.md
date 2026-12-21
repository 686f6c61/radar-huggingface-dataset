# felixfufu723/MolAstria-Chemical-AI

## Resumen

MolAstria Chemical AI es un modelo de regresion tabular para la prediccion de solubilidad acuosa a temperatura ambiente a partir de una cadena SMILES. Lo desarrolla el usuario felixfufu723 y se distribuye como un paquete de inferencia local que combina descriptores quimicos calculados con RDKit, un ensamblado de CatBoost, regresion kernel sobre caracteristicas de Monroe y una red de fusion entrenada localmente. No es un modelo de lenguaje: es un estimador numerico que devuelve un valor de logS con un intervalo nominal al 90 % y avisos de alcance.

El problema que resuelve es concreto: estimar rapidamente la solubilidad acuosa de una molecula candidata durante un cribado temprano, sin depender de una medicion experimental. El repositorio ocupa 0,6 GB, incluye los pesos y un entorno fijado (Python 3.12, PyTorch 2.13.0 con CUDA 12.6, RDKit 2026.09.1), y permite ejecutar predicciones por CLI, API de Python y una interfaz de escritorio en chino. La relevancia actual esta en que ofrece un flujo reproducible y offline para una tarea de quimica computacional que normalmente se resuelve con modelos propietarios o scripts ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado tabular: CatBoost, regresion kernel sobre caracteristicas de Monroe y red de fusion entrenada localmente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion tabular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (documentacion e interfaz) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el snapshot incluye todos los ficheros del modelo; se carga con el predictor incluido) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de regresion tabular. La modalidad de precision combina tres componentes: CatBoost, regresion kernel sobre caracteristicas de Monroe y una red de fusion entrenada localmente. Las entradas se construyen a partir de la estructura 2D (SMILES) y, en modo precision, de un conformero 3D calculado. El predictor se distribuye dentro del propio repositorio y es obligatorio usarlo para este ensamblado personalizado; no se documenta una ruta de carga generica.

Hay dos modos de precision: la version 1.1 (modo precision) y la version 1.0 (modo fast y checkpoint original). La comparacion entre ambas se realizo sobre las mismas entradas y con un conjunto de test filtrado de 605 estructuras EPA S2 excluidas del ajuste, de la seleccion de modelo y de la calibracion de intervalos. La version 1.1 mejora el MAE de 0,819 a 0,765 logS (una reduccion del 6,6 %) y el R² de 0,701 a 0,727. La diferencia emparejada fue de −0,054 logS con un intervalo bootstrap por scaffolds al 95 % de [−0,076, −0,024] en 288 grupos. El autor advierte que los datos de entrenamiento y los cambios de modelo variaron a la vez, por lo que la comparacion no aísla el efecto de la arquitectura. No se documenta el numero de tokens ni la composicion completa del dataset de entrenamiento.

## Capacidades

- Prediccion de solubilidad acuosa (logS) a temperatura ambiente a partir de una cadena SMILES.
- Estimacion en unidades de concentracion: mol/L y mg/L.
- Intervalo nominal al 90 % (lower90 y upper90) en la misma escala logS.
- Deteccion de si la conectividad de la molecula aparece en el conjunto de entrenamiento (campo in_training).
- Calculo de similitud por huella de Morgan (max_tanimoto) frente a las moleculas de referencia mas cercanas.
- Avisos de alcance generados por el propio modelo.
- Procesamiento por lotes desde CSV UTF-8 con columna SMILES y columna opcional id.
- Ejecucion en CPU o GPU (device="cpu" desactiva CUDA).
- Interfaz de escritorio opcional en chino (PySide6-Essentials).
- No es un modelo generativo: no genera texto, codigo ni razonamiento.

## Casos de uso

- Cribado temprano de bibliotecas de moleculas: se pasa un CSV con miles de SMILES en modo fast sobre CPU y se obtiene una estimacion de logS por compuesto para priorizar que moleculas merecen una medicion experimental.
- Filtrado de candidatos en descubrimiento de farmacos: el modelo descarta compuestos con solubilidad predicha muy baja antes de sintetizarlos, reduciendo costes de sintesis.
- Analisis de scaffolds novedosos: el campo max_tanimoto y el aviso de cobertura del intervalo permiten identificar predicciones extrapoladas sobre quimica poco representada en el entrenamiento.
- Verificacion de consistencia de datos: el campo in_training indica si una estructura ya estaba en el ajuste, util para auditar fugas de datos en pipelines propios.
- Integracion en pipelines de quimica computacional: la API de Python (Predictor.predict y predict_many) permite incorporar la estimacion dentro de un flujo automatizado que ya use RDKit.
- Uso offline en entornos aislados: el snapshot contiene todos los ficheros y se descarga una sola vez, por lo que las predicciones se ejecutan sin conexion, algo relevante en entornos con datos sensibles.
- Evaluacion docente o de prototipado: la interfaz de escritorio y el CLI facilitan demostraciones de propiedades moleculares sin escribir codigo.

## Benchmarks y rendimiento

Datos de la comparacion entre las versiones 1.0 y 1.1 sobre el conjunto de test filtrado de 605 estructuras EPA S2:

| Prueba emparejada | 1.0 | 1.1 |
|---|---:|---:|
| MAE, logS (menor es mejor) | 0,819 | 0,765 |
| RMSE, logS (menor es mejor) | 1,170 | 1,119 |
| R² (mayor es mejor) | 0,701 | 0,727 |
| MAE en 250 moleculas con scaffolds no vistos | 0,923 | 0,875 |
| Dentro de un factor de 10 | 430/605 | 452/605 |
| Cobertura del intervalo nominal al 90 % | 88,9 % | 88,9 % |
| Errores mayores que un factor de 100 | 46 | 47 |

La cobertura del intervalo fue del 87,6 % en el subconjunto de scaffolds no vistos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El snapshot del modelo ocupa unos 531 MiB, mas el espacio de PyTorch y sus dependencias.
- Entorno validado: Windows x64, PyTorch 2.13.0 con CUDA 12.6, RDKit 2026.09.1 y una RTX 2080.
- El modo fast puede ejecutarse en CPU; el modo precision calcula un conformero 3D y requiere que converja.
- No se especifican GPU recomendadas ni VRAM minima; el autor solo documenta la RTX 2080 como plataforma de prueba.
- Otras plataformas no han sido validadas.
- No se documentan latencias ni throughput.
- El despliegue no usa servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI: se ejecuta mediante el predictor incluido, el CLI (python -m molsol.cli) o la interfaz de escritorio (python -m molsol.desktop).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de prediccion de solubilidad.

## Limitaciones y advertencias

- Alcance quimico restringido: una sola molecula que contenga carbono, carga neta cero, entre 3 y 70 atomos pesados y elementos de la lista H, B, C, N, O, F, Si, P, S, Cl, Br, I.
- Quedan fuera sales, mezclas, etiquetas isotopicas y radicales; el smoke test verifica que una sal sea rechazada.
- Las predicciones no resuelven pH exacto, temperatura, forma cristalina ni equilibrio de ionizacion.
- El modo precision exige un conformero convergido; si no converge, la prediccion no es valida.
- La compilacion EPA a menudo carece de metadatos de temperatura y algunos proveedores upstream se solapan con colecciones anteriores.
- El intervalo nominal al 90 % es un objetivo de calibracion a nivel de poblacion, no una garantia para una estructura individual.
- Un max_tanimoto de 1 puede darse en moleculas distintas.
- Los errores pueden superar un factor de 100 en decenas de casos (47 de 605 en la version 1.1).
- Para decisiones que impliquen concentraciones precisas hay que confirmar con mediciones experimentales.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Solo se ha validado en Windows x64 con versiones fijadas de PyTorch y RDKit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI
- README en chino simplificado: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/README.zh-CN.md
- Codigo fuente: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI
- Resultados de evaluacion: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/results/comparison.json
- Paneles de evaluacion anteriores: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/results/retention.json
- Creditos y atribuciones: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/ATTRIBUTION.md
