# adhithyan15/neural-vm-036

## Resumen

neural-vm-036 es un modelo de regresión afín de un solo parámetro de entrada y uno de salida, publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: se trata de un regresor escalar que aproxima una función sintética conocida, `y = -1,625 * x + 0,375`, dentro de la suite de pruebas "Neural Graph VM" del proyecto `coding-adventures`.

Su relevancia no proviene de capacidades de generación, sino de servir como caso de validación reproducible de un sistema de entrenamiento (Neural VM): permite comprobar que el grafo de entrenamiento, el estado del optimizador, el cursor de muestras y la serialización de pesos (SafeTensors en F64) reproducen exactamente una ecuación conocida. La model card documenta una coincidencia entre la ecuación aprendida y la generadora a nivel de error de máquina.

El repositorio tiene 0 descargas y 0 me gusta, ocupa 0,0 GB y no declara integración con Transformers ni un pipeline asignado. Es, en la práctica, un artefacto de verificación numérica, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); no es un transformer ni una red neuronal multicapa |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); el recuento oficial no está verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo escalar sin contexto; acepta hasta 64 entradas escalares finitas por ejecución según la model card) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en SafeTensors con precisión F64 |
| Idiomas soportados | No disponible (no procesa texto; etiquetado solo con `synthetic`, `regression`, `neural-vm`) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es una regresión afín pura: dos parámetros escalares que definen `ŷ = weight * x + bias`. No hay capas de atención, normalización ni mecanismos de contexto. La model card indica que el ejemplo de Python utiliza aritmética escalar directa y que la integración con Transformers no está probada.

El entrenamiento se ejecutó en Python 3.12 mediante las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se inicializaron los parámetros y el estado del optimizador, y se enviaron las filas exactas y ordenadas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero. Se realizaron 200 actualizaciones con descenso de gradiente estocástico y tasa de aprendizaje 0,035, evaluando en cada paso la predicción previa a la actualización y el error cuadrático. La restauración del checkpoint en el paso 161 y la reproducción de las filas restantes reprodujeron el estado final serializado de la VM; la salida congelada del forward de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

La ecuación aprendida (`-1,6250000091513388 * x + 0,3749999235275271`) reproduce casi exactamente la ecuación generadora (`-1,625 * x + 0,375`). Con 4 entradas sintéticas de validación, el MAE fue de 7,64724729e-08, frente a 1,625 del baseline constante basado en la media de entrenamiento. No se menciona el uso de RLHF, DPO ni datasets reales: el conjunto de datos es sintético y aparece enlazado como dataset emparejado.

## Capacidades

- Regresión escalar de una entrada y una salida para funciones afines.
- Evaluación sobre hasta 64 entradas escalares finitas por ejecución, devolviendo el identificador del modelo y predicciones en JSON (`y = weight * x + bias`).
- Verificación numérica reproducible mediante el contrato de cursor de muestras y checkpoint de Neural VM.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas ni visión.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de pensamiento (etiquetas think u otras).

## Casos de uso

- Pruebas de humo de un pipeline de entrenamiento: sirve para comprobar que el grafo, el optimizador y la serialización de SafeTensors en F64 funcionan de extremo a extremo con una función de referencia conocida. Es adecuado porque el resultado esperado es exacto a nivel de máquina.
- Validación de reproducibilidad de checkpoints: restaurar el estado en el paso 161 y reproducir las filas restantes permite verificar que el cursor de muestras y el estado de la VM son deterministas, como documenta la autoría.
- Integración continua de librerías de entrenamiento numérico: el script `predict.py` con entrada limitada a 64 escalares finitos se puede ejecutar en un test de CI para detectar regresiones en la aritmética escalar o en la lectura de pesos F64.
- Enseñanza de regresión lineal con SGD: con 200 pasos y tasa 0,035 sobre filas ordenadas, el ejemplo ilustra la convergencia de un regresor afín frente a un baseline constante (MAE 7,6e-8 frente a 1,625).
- Verificación de wrappers en otros lenguajes: la model card define el contrato necesario (APIs equivalentes de grafo, entrenamiento y estado, respetando el orden de muestras y el checkpoint) para validar implementaciones alternativas de Neural VM.
- Comprobación de error numérico en inferencia: la coincidencia del forward congelado con el cálculo escalar dentro de 1e-12 sirve como guarda de tolerancia para validar cuantizaciones o conversiones de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos numéricos de evaluación son los de la validación sintética:

| Metrica | neural-vm-036 | Baseline (media de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 7,64724729e-08 | 1,625 |
| Error absoluto del forward congelado frente a aritmética escalar | < 1e-12 | No aplica |
| Reproducción del estado tras restaurar el paso 161 | Coincidencia exacta con el estado serializado final | No aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: tamaño despreciable; el repositorio ocupa 0,0 GB y los pesos son dos coeficientes F64.
- GPU recomendadas: no requiere GPU; la ejecución es aritmética escalar en CPU.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración, dado que el modelo no ejecuta operaciones matriciales.
- Opciones de despliegue: el método documentado es `predict.py` con Python 3.12 y la dependencia fijada en `requirements.txt`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers está sin probar.
- Latencia y throughput: no disponibles; la model card indica explícitamente que el rendimiento de despliegue y la transferencia a observaciones reales no se han medido.

## Comparativa con modelos similares

No disponible. El artefacto no pertenece a ninguna familia de modelos comparables: es un regresor escalar sintético de 2 coeficientes dentro de una suite de pruebas propia, sin pares publicados en la misma categoría.

## Limitaciones y advertencias

- Alcance estrictamente sintético: el modelo aproxima una única recta conocida; no se ha medido su transferencia a observaciones reales.
- La evaluación se limita a 4 entradas sintéticas de validación; no hay validación con conjuntos más amplios ni distribuciones distintas.
- Sesgos conocidos: no disponibles; no procesa datos de texto ni datos demográficos, por lo que no aplican sesgos de ese tipo, pero tampoco existe análisis de sesgo alguno.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo extrapola linealmente sin garantías fuera del rango de entrenamiento.
- Idioma y contexto: no procesa lenguaje natural ni mantiene contexto conversacional.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; véase el archivo `LICENSE` del repositorio para la atribución exigida.
- Para producción: no usar como componente de decisión real; el AVISO de la model card indica que el rendimiento en despliegue no está medido. La integración con Transformers no está probada y el recuento de parámetros no está verificado.
- El ejemplo de Python requiere Python 3.12 y ejecuta aritmética escalar directa, por lo que no ejerce el grafo de la VM en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-036
- Dataset emparejado (revisión fijada): https://huggingface.co/datasets/adhithyan15/neural-vm-036/tree/aaeb60fa926f7b92f56255c56ff95b3ded8552a2
- Código fuente (coding-adventures, revisión fijada): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/adhithyan15/neural-vm-036/blob/main/LICENSE
