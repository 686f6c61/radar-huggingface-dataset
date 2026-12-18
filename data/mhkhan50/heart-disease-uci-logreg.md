# MHkhan50/heart-disease-uci-logreg

## Resumen

`MHkhan50/heart-disease-uci-logreg` es una regresion logistica entrenada sobre los 918 registros unicos del conjunto de datos UCI Heart Disease, procedente de cuatro hospitales (Cleveland, Hungria, Suiza y VA Long Beach). Lo publica MHkhan50 como modelo de referencia del articulo de Hussain (2026) sobre fugas de datos, desplazamiento entre hospitales y atajos de valores ausentes en este dataset. No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline de scikit-learn (imputacion, escalado, one-hot y regresion logistica) para clasificacion tabular binaria.

Su relevancia es metodologica, no clinica. El articulo demuestra que la conocida cifra de "99 % de precision" en modelos de enfermedad cardiaca proviene de un `heart.csv` de 1.025 filas que solo contiene 302 registros unicos: con particion aleatoria, el 97,1 % de las filas de test ya estan en entrenamiento (AUROC 0,999), y al eliminar duplicados el mismo pipeline cae a 0,909. Este modelo sirve como referencia honesta con validacion leave-one-hospital-out.

El autor lo publica para que los resultados del articulo puedan verificarse y reutilizarse, y advierte explicitamente de que no debe usarse para diagnosticar, cribar ni tratar a nadie: los datos son de los anos 80, la etiqueta es estenosis angiografica > 50 % en pacientes ya derivados a angiografia y la calibracion no se transfiere entre hospitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (pipeline scikit-learn: imputacion, escalado, one-hot, clasificador lineal) |
| Parametros totales | No disponible (13 atributos de entrada, coeficientes lineales; el numero exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, una fila por inferencia) |
| Tipos de cuantizacion | No aplica; se distribuye en `model.joblib` y `model.json` |
| Idiomas soportados | No disponible (no aplica; entrada numerica tabular) |
| Licencia | MIT (modelo y codigo); datos UCI Heart Disease bajo CC BY 4.0 |
| Formato de pesos | `model.joblib` (scikit-learn 1.6.1) y `model.json` (equivalente en JSON plano, sin dependencia de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica envuelta en un pipeline de scikit-learn que incluye imputacion de valores ausentes con indicadores de ausencia, escalado, codificacion one-hot de variables categoricas y el clasificador lineal. Se eligio regresion logistica porque obtuvo el mejor AUROC medio entre hospitales retenidos; gradient boosting, random forest y TabPFN no fueron mejores segun el articulo.

El entrenamiento usa los 920 registros procesados de los cuatro hospitales, con 2 duplicados exactos eliminados (918 finales). La variable objetivo es `num > 0`. La entrada son los 13 atributos UCI originales (`age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`), todos pasados como float. Los valores ausentes se admiten como `NaN`; un colesterol o presion arterial de 0 significa "no medido" y debe pasarse como `NaN`. La evaluacion principal es leave-one-hospital-out (entrenar con tres hospitales y testear con el cuarto), con intervalos bootstrap del 95 %.

## Capacidades

- Clasificacion tabular binaria: estima la probabilidad de enfermedad cardiaca a partir de 13 atributos clinicos codificados.
- Manejo de valores ausentes: imputa y anade indicadores de ausencia, relevante porque la ausencia difiere mucho entre hospitales.
- Inferencia sin scikit-learn: `model.json` reproduce el pipeline en JSON plano, verificado frente a `model.joblib` con tolerancia 1e-9 en los 918 registros.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de pensamiento; la entrada es exclusivamente numerica.

## Casos de uso

- Auditoria de fugas de datos en investigacion: usar el modelo como referencia para comprobar si un pipeline propio obtiene AUROC inflado por duplicados; el articulo documenta la caida de 0,999 a 0,909 al eliminarlos.
- Replicacion del articulo de Hussain (2026): el modelo y `model.json` permiten reproducir la tabla leave-one-hospital-out sin depender de scikit-learn.
- Comparacion de algoritmos en validacion externa: sirve como linea base lineal frente a gradient boosting, random forest o TabPFN en el mismo esquema de hospital retenido.
- Docencia sobre calibracion y desplazamiento de dominio: los valores de observed/expected (0,76 a 1,39) y pendientes de calibracion (0,54 a 1,22) ilustran por que un AUROC alto no garantiza probabilidades transferibles.
- Analisis de subgrupos: el modelo permite estudiar diferencias de AUROC por sexo (mujeres 0,916; hombres 0,882) y por edad (< 50: 0,920; 50-59: 0,898; >= 60: 0,837).
- Verificacion de codificacion de variables: al estar `cp` en one-hot, las predicciones no dependen de la lectura de las etiquetas, util para discutir la inversion de codigos documentada en Pattabhi (2026).

## Benchmarks y rendimiento

Validacion leave-one-hospital-out (entrenado con tres hospitales, testeado en el cuarto; 13 atributos, duplicados eliminados; intervalos bootstrap del 95 % entre corchetes):

| Hospital retenido | n | Prevalencia | AUROC | Brier | Observed/expected | Pendiente de calibracion |
|---|---|---|---|---|---|---|
| Cleveland | 303 | 46 % | 0,891 [0,853; 0,925] | 0,150 | 1,39 | 0,95 |
| Hungria | 293 | 36 % | 0,904 [0,865; 0,940] | 0,130 | 0,76 | 1,22 |
| Suiza | 123 | 93 % | 0,718 [0,488; 0,937] | 0,155 | 1,36 | 0,60 |
| VA Long Beach | 199 | 74 % | 0,717 [0,635; 0,802] | 0,181 | 1,05 | 0,54 |

Validacion cruzada agrupada 5x5 (todos los hospitales mezclados): AUROC 0,904 +/- 0,015; Brier 0,122 +/- 0,011. La brecha entre esta cifra y las filas de Suiza y VA Long Beach es el desplazamiento entre hospitales que describe el articulo. Un observed/expected alejado de 1 indica probabilidades demasiado bajas (> 1) o demasiado altas (< 1) para ese hospital.

AUROC out-of-fold por subgrupo: mujeres 0,916 [0,866; 0,955] (n = 193), hombres 0,882 [0,857; 0,907] (n = 725); edad < 50: 0,920; 50-59: 0,898; >= 60: 0,837 [0,774; 0,893].

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresion logistica sobre 13 atributos y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo, incluido un portatil de gama baja o un contenedor sin GPU.
- Despliegue: directamente con scikit-learn (`joblib.load`) o con cualquier runtime JSON para `model.json`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no publicados; por la naturaleza del pipeline (imputacion, escalado, one-hot y producto lineal sobre 13 variables) la inferencia es del orden de microsegundos por fila en CPU.
- Nota de seguridad: solo deben cargarse ficheros `joblib` de confianza; `model.json` es la alternativa segura.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MHkhan50/heart-disease-uci-logreg | Regresion logistica tabular | No disponible | No aplica | 0,717-0,904 leave-one-hospital-out; 0,904 en CV agrupada | MIT | Hugging Face |
| Gradient boosting (mismo articulo) | Arboles tabulares | No disponible | No aplica | Inferior en AUROC medio entre hospitales retenidos | No disponible | Referenciado en el articulo |
| Random forest (mismo articulo) | Arboles tabulares | No disponible | No aplica | Inferior en AUROC medio entre hospitales retenidos | No disponible | Referenciado en el articulo |
| TabPFN (mismo articulo) | Transformer tabular | No disponible | No aplica | Inferior en AUROC medio entre hospitales retenidos | No disponible | Referenciado en el articulo |

No se dispone de cifras concretas de los modelos alternativos en la informacion proporcionada; el articulo solo indica que no superaron a la regresion logistica en AUROC medio entre hospitales retenidos.

## Limitaciones y advertencias

- No es un dispositivo medico: no debe usarse para diagnosticar, cribar ni tratar. Los datos son de los anos 80 y la etiqueta es estenosis angiografica > 50 % en pacientes ya derivados a angiografia.
- La calibracion no se transfiere entre hospitales: observed/expected va de 0,76 a 1,39 y la pendiente de calibracion de 0,54 a 1,22. Una probabilidad del modelo no es el riesgo de un paciente.
- Riesgo de sobreestimacion por duplicados: el `heart.csv` de 1.025 filas solo tiene 302 registros unicos; con particion aleatoria el 97,1 % de test ya esta en entrenamiento.
- Codificacion de `cp`: la documentacion UCI llama `cp = 4` "asymptomatic", pero Pattabhi (2026) muestra que los codigos estan invertidos; no deben interpretarse los coeficientes segun las etiquetas de la documentacion.
- Sesgo de subgrupos: el AUROC cae a 0,837 en mayores de 60 anos y es menor en hombres (0,882) que en mujeres (0,916); las muestras de mujeres y de Suiza son pequenas (n = 193 y n = 123).
- Valores ausentes: un colesterol o presion arterial de 0 significa "no medido" y debe pasarse como `NaN`; tratarlo como 0 introduce sesgo.
- Licencia: modelo y codigo MIT permiten uso comercial, pero los datos UCI subyacentes estan bajo CC BY 4.0 y el uso clinico queda excluido por diseno.
- Seguridad de carga: `model.joblib` puede ejecutar codigo arbitrario al deserializarse; usar `model.json` si no se confia en el origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/heart-disease-uci-logreg
- Repositorio de codigo y tests: https://github.com/MHKhan50/Heart-Disease
- Articulo en Zenodo: https://doi.org/10.5281/zenodo.23841456
- Software en Zenodo: https://doi.org/10.5281/zenodo.23833910
- Dataset UCI Heart Disease: https://doi.org/10.24432/C52P4X
- Articulo sobre codificacion de `cp`: https://arxiv.org/abs/2611.33248
- Demo de comprobacion de fugas tabulares: https://huggingface.co/spaces/MHkhan50/tabular-leakage-check
