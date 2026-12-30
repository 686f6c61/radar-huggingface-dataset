# Gege-max/Regression_Logistic_Multinomiale

## Resumen

El repositorio Gege-max/Regression_Logistic_Multinomiale no contiene un modelo de lenguaje ni una red neuronal profunda, sino una implementación didáctica desde cero de una regresión logística multiclase (softmax regression) escrita únicamente con NumPy. El autor, Gege-max, lo publica como cuaderno de Jupyter para comprender las etapas matemáticas del algoritmo (softmax, entropía cruzada, cálculo de gradientes y descenso de gradiente) en lugar de invocar una clase ya implementada de Scikit-learn.

La tarea resuelta es la clasificación de siete variedades de judía seca (BARBUNYA, BOMBAY, CALI, DERMASON, HOROZ, SEKER y SIRA) a partir de 16 características numéricas físicas del conjunto de datos Dry Bean Dataset. La implementación propia alcanza un 86,53 % de accuracy en el conjunto de prueba, frente al 91,88 % de la regresión logística de Scikit-learn entrenada sobre los mismos datos.

Es relevante como material pedagógico de aprendizaje automático clásico, no como modelo generativo: no tiene arquitectura transformer, no procesa texto libre ni dispone de ventana de contexto, cuantización o pesos publicados en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase (softmax regression) implementada con NumPy |
| Parametros totales | No disponible (16 caracteristicas de entrada x 7 clases, mas sesgos, segun la formulacion softmax) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular sin contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion tabular); documentacion en frances |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se publican pesos; el codigo esta en Jupyter Notebook) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica multinomial entrenada por descenso de gradiente. El flujo del cuaderno incluye exploracion y analisis de los datos, tratamiento de duplicados, codificacion de las clases, particion en entrenamiento y prueba, estandarizacion de las 16 caracteristicas, inicializacion de pesos y sesgos, funcion softmax, calculo de la Cross-Entropy Loss, calculo de gradientes, entrenamiento, prediccion de clases y probabilidades, y evaluacion con analisis de errores.

El conjunto de datos es Dry Bean Dataset, con 16 variables numericas y una variable objetivo `Class` de siete categorias. Los archivos se guardan en el directorio `archive/` en formato ARFF y XLSX. No consta el numero de ejemplos, la proporcion de la particion de prueba, la tasa de aprendizaje ni el numero de epocas, por lo que no se puede detallar la configuracion de entrenamiento.

## Capacidades

- Clasificacion supervisada multiclase de datos tabulares en siete categorias de variedad de judia.
- Estandarizacion de caracteristicas numericas y prediccion de probabilidades por clase mediante softmax.
- Evaluacion con accuracy, macro precision, macro recall y macro F1-score.
- Comparacion directa con `LogisticRegression` de Scikit-learn sobre los mismos datos.
- No soporta generacion de texto, razonamiento, codigo, matematicas complejas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Aprendizaje academico de machine learning: sirve como ejemplo completo y reproducible de implementacion desde cero de softmax regression con NumPy, incluyendo derivacion de gradientes y descenso de gradiente.
- Docencia universitaria de clasificacion tabular: permite mostrar la brecha entre una implementacion manual (86,53 %) y una biblioteca optimizada como Scikit-learn (91,88 %).
- Auditoria de understandabilidad de gradientes: el cuaderno explicita cada paso matematico, lo que facilita revisar como se calcula la Cross-Entropy Loss y los gradientes.
- Prototipado de clasificacion de granos: como referencia inicial para tareas de clasificacion de productos agricolas con caracteristicas fisicas similares.
- Analisis de errores por clase: la model card senala dificultades especificas en la variedad SIRA, util para estudiar el impacto del desbalance o solapamiento entre clases.
- Material base para mejoras: cualquier desarrollador puede extender el cuaderno con regularizacion, descenso de gradiente estocastico, validacion cruzada o normalizacion alternativa.

## Benchmarks y rendimiento

Los datos publicados corresponden a la implementacion propia y a la comparacion con Scikit-learn sobre el conjunto de prueba:

| Metrica | Resultado |
|---|---:|
| Accuracy | 86,53 % |
| Macro Precision | 0,90 |
| Macro Recall | 0,88 |
| Macro F1-score | 0,88 |

| Modelo | Accuracy en test |
|---|---:|
| Implementacion NumPy | 86,53 % |
| Scikit-learn `LogisticRegression` | 91,88 % |

La model card indica que la variedad SIRA es especialmente dificil para la implementacion propia. No se publican metricas por clase ni desglose adicional.

## Requisitos de hardware

- No requiere GPU: tanto NumPy como el conjunto de datos Dry Bean son pequenos y se ejecutan en CPU en segundos o pocos minutos.
- Funciona en cualquier equipo capaz de ejecutar Python, NumPy, Pandas, Matplotlib, Scikit-learn y Jupyter Notebook.
- No aplican requisitos de VRAM, cuantizacion ni frameworks de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se han publicado latencias ni throughput.

## Comparativa con modelos similares

| Aspecto | Gege-max (NumPy) | Scikit-learn `LogisticRegression` | Otros clasificadores tabulares (no evaluados en la fuente) |
|---|---|---|---|
| Enfoque | Implementacion manual desde cero | Biblioteca optimizada | No disponible |
| Parametros | Pesos softmax + sesgos | Pesos softmax + sesgos | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Accuracy en Dry Bean | 86,53 % | 91,88 % | No disponible |
| Licencia | No disponible | Licencia BSD en Scikit-learn (fuera de la fuente) | No disponible |
| Disponibilidad | Cuaderno Jupyter en Hugging Face | Instalable via pip | No disponible |

Unica comparacion documentada en la model card: la regresion logistica de Scikit-learn supera a la implementacion propia en 5,35 puntos porcentuales de accuracy.

## Limitaciones y advertencias

- El objetivo declarado es pedagogico, no de produccion.
- La implementacion propia rinde por debajo de Scikit-learn (86,53 % frente a 91,88 %), con especial debilidad en la clase SIRA.
- No se publican pesos entrenados; el repositorio solo contiene el cuaderno y los archivos del dataset.
- La licencia no esta indicada, por lo que no se puede asumir su uso comercial.
- Los idiomas de la documentacion no estan declarados formalmente, aunque el contenido esta en frances.
- No se especifican hiperparametros, particion de datos ni numero de ejemplos, lo que dificulta reproducir exactamente los resultados.
- No debe confundirse con un modelo de lenguaje: no procesa texto, no tiene contexto y no soporta inferencia generativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gege-max/Regression_Logistic_Multinomiale
- No se han encontrado enlaces adicionales (paper, blog, demo o codigo alternativo) en la informacion disponible.
