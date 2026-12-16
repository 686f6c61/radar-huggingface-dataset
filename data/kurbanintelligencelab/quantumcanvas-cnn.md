# kurbanintelligencelab/QuantumCanvas-CNN

## Resumen

QuantumCanvas-CNN es una red neuronal convolucional pequena desarrollada por kurbanintelligencelab para predecir la brecha orbital (orbital gap) de pares de atomos a partir de diez canales de imagen. Forma parte del benchmark QuantumCanvas, presentado en un articulo de la revista Machine Learning Science and Technology, y se distribuye como ejemplo didactico reproducible con un script de entrenamiento incluido en el propio repositorio.

El modelo no es un modelo de lenguaje ni un transformer: es una CNN de dos capas convolucionales seguida de un pooling global promedio y un regresor lineal, entrenada con Adam y error cuadratico medio (MSE). El dataset asociado contiene 2.272 pares de entrenamiento y 568 de evaluacion, con diez canales de entrada que representan propiedades electronicas y mapas de carga/poblacion.

Su relevancia es acotada: se trata de una referencia docente para experimentos de ablacion y comparacion de protocolos en quimica cuantica asistida por aprendizaje profundo, no de un modelo listo para produccion. No se dispone de informacion sobre licencia, idiomas ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (2 capas convolucionales + global average pooling + regresor lineal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/regresion, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de 10 canales de imagen) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt, segun el script `train.py`) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es una CNN de dos capas convolucionales que alimentan un global average pooling y una capa lineal de regresion. La entrada son diez canales de imagen derivados de propiedades electronicas de pares de atomos. El entrenamiento utiliza el optimizador Adam con funcion de perdida MSE, estandarizando cada canal con estadisticas calculadas solo sobre el conjunto de entrenamiento.

El pipeline de datos filtra diez brechas orbitales faltantes, baraja los pares restantes con semilla 42 y divide en 2.272 pares de entrenamiento y 568 de evaluacion. La evaluacion reporta error absoluto medio (MAE) en eV. La model card advierte de que la particion aleatoria prueba interpolacion y puede compartir elementos entre particiones, y que los canales electronicos usan propiedades calculadas. Para comparaciones publicables se remite a los protocolos originales del repositorio y a un conjunto de test independiente. No se indica numero de tokens (no aplica), composicion detallada del dataset ni uso de RLHF/DPO.

## Capacidades

- Regresion sobre pares de atomos: predice la brecha orbital a partir de diez canales de imagen.
- Entrada multimodal de canales: maneja mapas de carga y poblacion junto con otras propiedades electronicas.
- Entrenamiento reproducible: incluye `train.py` con soporte de reanudacion (`--resume`), evaluacion (`--evaluate`) y salida configurable (`--out`).
- Experimentos de ablacion: la model card documenta como anular canales concretos (por ejemplo, `x[:, 6:] = 0`) para comparar errores de validacion.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a este tipo de modelo).
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Prediccion de brechas orbitales en cribado de pares atomicos: el modelo estima la brecha orbital en eV a partir de los diez canales electronicos, util como filtro rapido antes de calculos de quimica cuantica mas costosos.
- Experimentos de ablacion de canales: anulando los canales 6 a 9 (mapas de carga y poblacion) se puede medir su contribucion al MAE de validacion y decidir que descriptores electronicos son prescindibles.
- Docencia y formacion en ML para ciencias: el repositorio incluye un flujo completo (clonar, instalar, entrenar una epoca, reanudar, evaluar) pensado para que estudiantes reproduzcan el benchmark en CPU con Python 3.12.
- Linea base para comparar arquitecturas: al ser una CNN de dos capas con regresor lineal, sirve como referencia minima frente a modelos mas complejos sobre el mismo dataset QuantumCanvas.
- Validacion de protocolos de particion: permite reproducir la particion con semilla 42 y contrastar con particiones independientes para detectar fugas de datos entre entrenamiento y test.
- Prototipado de pipelines de datos cientificos: el codigo de carga (`load_pairs()`), estandarizacion por canal y filtrado de valores faltantes puede reutilizarse como plantilla en otros problemas de regresion sobre mapas electronicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion reporta MAE en eV, pero no incluye cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano descrito (dos capas convolucionales y un regresor lineal) es previsible que quepa en CPU y en GPU consumer, pero no se aportan cifras.
- GPU recomendadas: no disponible. El flujo documentado se ejecuta en CPU con Python 3.12.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de capas, aunque no se especifica.
- Opciones de despliegue: PyTorch nativo mediante `train.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (CNN de regresion sobre propiedades electronicas) ni datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- La particion aleatoria del dataset prueba interpolacion y puede compartir elementos entre entrenamiento y evaluacion, lo que puede inflar las metricas.
- Los canales electronicos de entrada usan propiedades calculadas, no medidas experimentales; el modelo hereda los sesgos y errores de esos calculos.
- La model card recomienda reservar un conjunto de test independiente y seguir los protocolos originales para comparaciones publicables.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- El modelo es un ejemplo didactico de un benchmark; no esta pensado para produccion ni para extrapolar a sistemas atomicos fuera de la distribucion del dataset.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un regresor) ni limitaciones de idioma (no aplica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurbanintelligencelab/QuantumCanvas-CNN
- Dataset QuantumCanvas: https://huggingface.co/datasets/kurbanintelligencelab/QuantumCanvas
- Articulo en Machine Learning Science and Technology: https://doi.org/10.1088/2632-2153/aea5d6
- Repositorio original: https://github.com/KurbanIntelligenceLab/QuantumCanvas
- Datos archivados en Zenodo: https://doi.org/10.5281/zenodo.20631934
